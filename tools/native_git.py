"""Reviewed native Git sources and offline verification of rebuilt packages."""
from __future__ import annotations

import hashlib
import os
import subprocess
import tempfile

from native_packages import TARGETS, bounded_member, check_transformed_library, need, zip_index
from repository_layout import NATIVE_PACKAGES

REPOSITORY = 'https://github.com/soegaard/skia-libs.git'
PINS = {
    'skia-native-aarch64-macosx-1': dict(branch='macos-aarch64-1',
        commit='ed60c14b4ebdc487feaded535fbadf8b213ebcd5', tree='b999656ee5e12d3f9238f600b762a62ef62d176a'),
    'skia-native-x86_64-macosx-1': dict(branch='macos-x86_64-1',
        commit='8f7c38399aac17687a1235a2e6063c42c6d66bb1', tree='34b2b09d7012e6524cde5974763ffc21363187f0'),
    'skia-native-x86_64-linux-1': dict(branch='linux-x86_64-1',
        commit='134652376e10c401639a41c2a34f23686c5d4341', tree='d1337d8f272f083b707497d6e13db4351c914276'),
    'skia-native-aarch64-linux-1': dict(branch='linux-aarch64-1',
        commit='c2bbe19c8f60f8da9a2b369699309ea8e1313b39', tree='6e2f3c0c43a8289b938495e5dd31e91e0d188cc8'),
    'skia-native-win32-x86_64-1': dict(branch='windows-x86_64-1',
        commit='b9e9ff2d079003bad9aef22286dbaebef2dd2170', tree='3a1fd250dccfaba0f43364998e27f1133757fbc1'),
    'skia-native-win32-arm64-1': dict(branch='windows-aarch64-1',
        commit='2025bf60bcbe04cea01bb7031cd5eb9cdb5f3b9e', tree='ac0ef595884a58779ba250621eb5d2218979eb52'),
}
need(set(PINS) == set(NATIVE_PACKAGES), 'native Git pins do not cover the distribution')


def git(directory, *args, data=None):
    # Isolate the temporary index, credentials and URL rewriting from the checkout.
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_TERMINAL_PROMPT='0', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull,
               GIT_ASKPASS='', GIT_DEFAULT_HASH='sha1')
    return subprocess.check_output(['git', *args], cwd=directory, env=env, input=data, timeout=120)


def verify_native_git_package(package, archive):
    """Reconstruct the full Git tree without a checkout, network or file filters."""
    need(package in PINS, 'unknown native Git package: ' + package)
    entries = zip_index(archive)
    index = bytearray()
    for name in sorted(entries):
        data = bounded_member(archive, entries, name)
        blob = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
        index.extend(f'100644 {blob}\t{name}\0'.encode('utf-8'))
    with tempfile.TemporaryDirectory() as repo:
        git(repo, 'init', '--bare', '-q')
        git(repo, 'update-index', '-z', '--index-info', data=bytes(index))
        # Only the object IDs are needed. Never store a second copy of the binaries.
        tree = git(repo, 'write-tree', '--missing-ok').decode().strip()
    need(tree == PINS[package]['tree'], f'{package} native Git tree differs: {tree}')


def fetch_metadata():
    """Check all public branch tips and root trees before returning any metadata."""
    with tempfile.TemporaryDirectory() as repo:
        git(repo, 'init', '--bare', '-q')
        refs = ['refs/heads/' + pin['branch'] for pin in PINS.values()]
        git(repo, 'fetch', '-q', '--no-tags', '--depth=1', REPOSITORY, *(r + ':' + r for r in refs))
        for name, pin in PINS.items():
            ref = 'refs/heads/' + pin['branch']
            head, tree = git(repo, 'rev-parse', ref, ref + '^{tree}').decode().splitlines()
            need(head == pin['commit'], f'{name} public branch moved to {head}')
            need(tree == pin['tree'], f'{name} public Git tree differs: {tree}')
        return {name: git(repo, 'cat-file', 'blob', pin['commit'] + ':info.rkt')
                for name, pin in PINS.items()}


def fetch_transformed(lock, destination):
    """Write <destination>/<target>/<library> for the lock's transformed (thinned and signed
    macOS) libraries, taken from the pinned native branches, and check them against the lock."""
    need(not destination.exists(), 'transformed-library destination must be new')
    rows = lock.get('transformed_libraries', {})
    with tempfile.TemporaryDirectory() as repo:
        git(repo, 'init', '--bare', '-q')
        pins = {target: PINS[TARGETS[target]['package']] for target in rows}
        refs = ['refs/heads/' + pin['branch'] for pin in pins.values()]
        if refs:
            git(repo, 'fetch', '-q', '--no-tags', '--depth=1', REPOSITORY, *(r + ':' + r for r in refs))
        for target, pair in rows.items():
            pin = pins[target]
            head = git(repo, 'rev-parse', 'refs/heads/' + pin['branch']).decode().strip()
            need(head == pin['commit'], f'{TARGETS[target]["package"]} public branch moved to {head}')
            for record in pair.values():
                path = destination / target / record['filename']
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(git(repo, 'cat-file', 'blob', pin['commit'] + ':' + record['filename']))
                check_transformed_library(path, target, record)
