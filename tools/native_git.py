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
        commit='8b8a8a9385786b5896c4434f5e76c38f7dfaa069', tree='b3c7e5a9a9637a21fc7a7563324bcdf41a85165a'),
    'skia-native-x86_64-macosx-1': dict(branch='macos-x86_64-1',
        commit='c5c8187653ab4f850fc9af12313734d4a533f5c3', tree='74acd9607dd2822ba04c590f7567bd4516668d03'),
    'skia-native-x86_64-linux-1': dict(branch='linux-x86_64-1',
        commit='1227b8f7b8d54a09ec97d84def0de3bf43599278', tree='c281b20e2ffafaefd84a0fb712148ba05f5ec6e3'),
    'skia-native-aarch64-linux-1': dict(branch='linux-aarch64-1',
        commit='65a12352604caa5e1b612c696056944d49d0a587', tree='d91c25b55bb78db2060ae75e13116b56aefe5637'),
    'skia-native-win32-x86_64-1': dict(branch='windows-x86_64-1',
        commit='30facb54566edbea119dd26838997e7d82bbb155', tree='4f5fe7f6f44958bde5604942d0e02768a4198c55'),
    'skia-native-win32-arm64-1': dict(branch='windows-aarch64-1',
        commit='0877b7aec16d8cc39132f569667ed5a1f3a42247', tree='eb28bd36101303820a29fbab616e2c69d1c02b27'),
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
