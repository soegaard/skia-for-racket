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
        commit='6eade61ef5ce7132a317338849abd08078bd5c24', tree='ea48311700c83160b045749429440939cd28ba3e'),
    'skia-native-x86_64-macosx-1': dict(branch='macos-x86_64-1',
        commit='5237ee24ad230222186590b0b275f6f933eae2f4', tree='9b7e857415e1f6347896d50ff4f6843e6326f33b'),
    'skia-native-x86_64-linux-1': dict(branch='linux-x86_64-1',
        commit='b7dc2c99dad36ad672f62aeaa46b491779d99555', tree='b826d7206fddd485659e2f595396602c24fe8dbb'),
    'skia-native-aarch64-linux-1': dict(branch='linux-aarch64-1',
        commit='b1f43c4982b7293dba80844f2afe066a665fdf28', tree='4a927189fa98207dc3604df2bdb062459e1712c4'),
    'skia-native-win32-x86_64-1': dict(branch='windows-x86_64-1',
        commit='39d5ddf9a23a155eb983f9b55aeb5b7153976321', tree='661d72c872143a813d3cbfa40a3a6a44e8cc2417'),
    'skia-native-win32-arm64-1': dict(branch='windows-aarch64-1',
        commit='0233f64bc0dc8deb8032007c4a08f2ab7534de08', tree='e4ddb5bbf637d200d5fafc884a2eabc616dc6fea'),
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
