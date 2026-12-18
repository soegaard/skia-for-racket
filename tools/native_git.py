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
        commit='d38fead921bcdc91b1d47fe81f849d749a3da6a6', tree='0f5ee4b1dec29ca87b70f16ee9604c1cceb6e20b'),
    'skia-native-x86_64-macosx-1': dict(branch='macos-x86_64-1',
        commit='50304d39f9d62fe3277c47d77dc2fdbce55769a3', tree='f3a84283e397adb9cee1ca14c6d0d63a38e34ca5'),
    'skia-native-x86_64-linux-1': dict(branch='linux-x86_64-1',
        commit='cafe3b1474d327c3bf2899ebabf4591c8fa850f4', tree='48b276a8f8b528c40d53b40d40e7ce9c5c960df5'),
    'skia-native-aarch64-linux-1': dict(branch='linux-aarch64-1',
        commit='ad04a2ead068f10947b69f9ca323b535070ea172', tree='e6850585087a2b102ba974e310fedceeb972f033'),
    'skia-native-win32-x86_64-1': dict(branch='windows-x86_64-1',
        commit='8bf224e433871c3f435e0815119bdc8726f4a1f7', tree='b2117f4f40e1f2346eb0625a306307ebf0246534'),
    'skia-native-win32-arm64-1': dict(branch='windows-aarch64-1',
        commit='f9d6ad9e7f0312f55bb07258c437cd21b587271b', tree='832c26f20efef37cd3879cc136a32e58c05e655c'),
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
