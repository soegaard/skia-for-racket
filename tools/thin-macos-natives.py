#!/usr/bin/env python3
"""Thin the locked universal macOS libraries for the per-architecture native packages.

Writes <output>/<target>/<library> for each macOS target: the slice for the target's
architecture (`lipo -thin`), without the upstream signature (`codesign --remove-signature`),
and with its install name set to the bare file name (`install_name_tool -id`), so that
Racket's "lib" directory or an executable's copy is found by name.

The results must then be signed, for example with `codesign -s <identity> <file>`; an arm64
library needs at least an ad-hoc signature to load. `--record` prints the
`transformed_libraries` entries for packaging/native-assets.json from already signed files.
Then `build-native-packages.py --transformed <output>` checks them against the lock.
Requires macOS's command-line tools; it has no network code.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

from native_packages import (TARGETS, bounded_member, check_locked_input, inspect_macho,
                             library_filename, need, read_json, sha256, zip_index)


def macos_targets():
    return [name for name, target in TARGETS.items() if target['platform'] == 'macos']


def thin(lock_path, inputs, output):
    lock = read_json(lock_path)
    need(not output.exists(), 'output must be a new directory')
    universal = {}
    for name, record in lock['archives'].items():
        if record['target'] == 'macos':
            check_locked_input(inputs / name, record)
            with zipfile.ZipFile(inputs / name) as archive:
                member = record['libraries']['osx']['member']
                universal[record['kind']] = bounded_member(archive, zip_index(archive), member)
    need(set(universal) == {'skia', 'harfbuzz'}, 'incomplete macOS archive pair')
    with tempfile.TemporaryDirectory() as tmp:
        for target in macos_targets():
            arch = 'arm64' if TARGETS[target]['architecture'] == 'aarch64' else 'x86_64'
            for kind, data in universal.items():
                filename = library_filename(kind, target)
                source = Path(tmp) / (target + '-' + filename)
                source.write_bytes(data)
                destination = output / target / filename
                destination.parent.mkdir(parents=True, exist_ok=True)
                subprocess.run(['lipo', str(source), '-thin', arch, '-output', str(destination)], check=True)
                subprocess.run(['codesign', '--remove-signature', str(destination)], check=True)
                subprocess.run(['install_name_tool', '-id', filename, str(destination)], check=True)


def record(directory):
    result = {}
    for target in macos_targets():
        result[target] = {}
        for kind in ('skia', 'harfbuzz'):
            filename = library_filename(kind, target)
            data = (directory / target / filename).read_bytes()
            inspection = inspect_macho(data, TARGETS[target]['architecture'])
            need(inspection['slices'][0]['signed'], 'library is not signed: ' + filename)
            result[target][kind] = dict(filename=filename, size=len(data), sha256=sha256(data),
                                        inspection=inspection)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lock', type=Path, default=Path(__file__).resolve().parents[1] / 'packaging/native-assets.json')
    parser.add_argument('--inputs', type=Path, help='directory containing the locked NuGet archives')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--record', action='store_true',
                        help='print lock entries for the signed libraries in --output')
    args = parser.parse_args()
    if args.record:
        print(json.dumps(record(args.output), indent=2, sort_keys=True))
    else:
        need(args.inputs is not None, '--inputs is required to thin libraries')
        thin(args.lock, args.inputs, args.output)


if __name__ == '__main__':
    main()
