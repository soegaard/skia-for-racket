#!/usr/bin/env python3
"""Inspect explicitly acquired inputs. Emit observations, never approve a lock."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import zipfile

from native_packages import (ROOT, TARGETS, inspect_input, json_bytes, sha256, archive_name,
                             required_archives, upstream_overrides, PACKAGE_VERSION_OVERRIDES,
                             bounded_member, zip_index, MAX_METADATA, need, native_pins)


def observe(inputs):
    pins = dict(upstream_versions=native_pins(), upstream_version_overrides=upstream_overrides())
    records, components = {}, {}
    for kind, target, version in sorted(set(required_archives(pins))):
        name = archive_name(kind, target, version)
        record = inspect_input(inputs / name, kind, target, version)
        records[name] = record
        with zipfile.ZipFile(inputs / name) as archive:
            notices = bounded_member(archive, zip_index(archive), 'THIRD-PARTY-NOTICES.txt', MAX_METADATA)
        text = notices.decode('utf-8-sig')
        names = re.findall(r'^# ([^#\r\n]+)\r?$', text, re.M)
        for component in names:
            if component.startswith(('END:', 'http')):
                continue
            components.setdefault(component, []).append(dict(archive=name, notices_sha256=sha256(notices)))
    return dict(schema=1, generation=1,
                proposed_source_version='0.80', native_package_version='1.0',
                **pins, native_package_version_overrides=PACKAGE_VERSION_OVERRIDES,
                targets=TARGETS, archives=records,
                notice_components=components,
                review=dict(status='pending',
                            authenticity_basis='HTTPS from NuGet; nuspec repository commit inspected; no independent signature verification',
                            redistribution_approved=False,
                            component_license_mapping_complete=False,
                            transitive_resolution_qualified=False),
                # The macOS transformations need maintainer-signed results; see thin-macos-natives.py
                transformations={t: [] for t in TARGETS},
                qualification=dict(catalog_candidate_validated=False,
                                   linux_natipkg='not-run', linux='not-run', linux_aarch64='not-run',
                                   macos_aarch64='not-run', macos_x86_64='not-run', win32='not-run',
                                   win32_arm64='not-run'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    need(not args.output.exists(), 'refusing to overwrite audit evidence')
    report = observe(args.inputs)
    report['source_commit_observed'] = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    args.output.write_bytes(json_bytes(report))
    print(f"Observed {len(report['archives'])} archives, review remains pending", args.output)


if __name__ == '__main__':
    main()
