#!/usr/bin/env python3
"""Build locked data-only packages offline; unreviewed local experiments are labelled.

This tool has no network code. Release assembly requires completed input,
component-license and transitive-library review. --local-candidate is only for
disposable validation; its receipt can never certify a release candidate.
"""
from __future__ import annotations
from repository_layout import source_path, library_root, documentation_root

import argparse
from pathlib import Path
import re
import subprocess
import zipfile

from native_packages import (ROOT, GENERATOR_VERSION, DISTRIBUTED_TARGETS, check_locked_input,
                             json_bytes, read_json, need, sha256, write_zip,
                             zip_index, bounded_member, MAX_METADATA, validate_observations,
                             validate_distribution_lock, check_font_input, TARGETS,
                             library_filename, expected_library, check_transformed_library)


def racket_license_expression(expression):
    """Render the lock's flat SPDX conjunctions as binary Racket forms."""
    if not (expression.startswith('(') and expression.endswith(')')):
        return expression
    terms = expression[1:-1].split(' AND ')
    # The lock combines SPDX identifiers and parenthesized WITH clauses.
    term_pattern = r'[^()\s]+|\([^()\s]+ WITH [^()\s]+\)'
    if len(terms) < 3 or not all(re.fullmatch(term_pattern, term) for term in terms):
        return expression
    result = terms[-1]
    for term in reversed(terms[:-1]):
        result = f'({term} AND {result})'
    return result


def native_info(target, version, *, reviewed, lock=None):
    # Preserve the libraries, manifest and notices in every Racket package form.
    # Templates are generated text, never nested info.rkt modules in this repo.
    support = ''.join(f' ("{d["name"]}" #:platform {d["platform"]})'
                      for d in (lock or {}).get('support_dependencies', {}).get(target.get('id'), []))
    expression = (lock or {}).get('native_license', {}).get(target.get('id'), 'MIT')
    license = racket_license_expression(expression)
    libraries = [library_filename(kind, target['id']) for kind in ('skia', 'harfbuzz')]
    shared = [c['filename'] for c in (lock or {}).get('configurations', {}).values()
              if target.get('id') in c.get('targets', [])]
    def strings(items):
        return "'(" + ' '.join(f'"{i}"' for i in items) + ')'
    omit = strings(libraries + shared + ['manifest.json', 'licenses'])
    keep = strings(libraries + shared + ['manifest.json', 'licenses', 'README.md'])
    shared_text = ''.join(f'''; The natipkg Fontconfig template is installed in Racket's "share" directory.
(define copy-shared-files {strings(shared)})
''' for _ in shared[:1])
    return f'''#lang info
(define collection "{target['package']}")
(define version "{version}")
(define pkg-desc "Pinned SkiaSharp and HarfBuzzSharp native libraries (generation 1)")
(define pkg-authors '(soegaard))
(define deps '(("base" #:version "8.18"){support}))
(define license '{license})
(define install-platform {target['selector']})
; The libraries are installed directly in Racket's "lib" directory under their upstream names.
(define copy-foreign-libs {strings(libraries)})
{shared_text}(define compile-omit-paths {omit})
(define test-omit-paths {omit})
(define source-keep-files {keep})
(define binary-keep-files {keep})
(define binary-lib-keep-files {keep})
(define distribution-preference 'binary)
; Redistribution review: {'approved' if reviewed else 'PENDING: LOCAL EXPERIMENT ONLY'}.
; The component/license expression is taken from the reviewed input inventory.
'''.encode()


def native_readme(name, target, lock):
    skia, harfbuzz = (library_filename(kind, name) for kind in ('skia', 'harfbuzz'))
    text = (f"# {target['package']} — native generation 1\n\n"
            'This package redistributes binaries from the [SkiaSharp project](https://github.com/mono/SkiaSharp)\n'
            f"(the `{target['rid']}` libraries of the SkiaSharp {lock['upstream_versions']['skia']} and "
            f"HarfBuzzSharp {lock['upstream_versions']['harfbuzz']} NuGet packages).\n")
    transformations = lock['transformations'][name]
    if transformations:
        text += ('The libraries are modified only as `manifest.json` records: '
                 + '; '.join(transformations) + '.\n')
    else:
        text += 'The libraries are unmodified.\n'
    text += ('Original licenses and third-party notices are included in licenses/.\n'
             'Publication awaits the full manual release gate and separate authorization.\n'
             'This product includes DNG technology under license by Adobe Systems Incorporated.\n'
             'Portions of this software are copyright The FreeType Project (www.freetype.org). All rights reserved.\n')
    if name == 'linux-x86_64':
        text += ('Ordinary Linux requires the OS\'s fontconfig library and glibc >= 2.27.\n'
                 'On natipkg, Skia\'s fontconfig library comes from the declared draw natipkg package, and\n')
    elif name == 'linux-aarch64':
        text += ('Requires glibc >= 2.27. This build of Skia links fontconfig (with FreeType and expat)\n'
                 'statically, so it needs no fontconfig library from the OS; its fontconfig reads the OS\n'
                 'configuration from /etc/fonts. On natipkg,\n')
    if TARGETS[name]['platform'] == 'linux':
        text += ('the loader materializes `skia-fonts-1.conf.in` with font and cache paths in the\n'
                 'addon font cache, selecting it with FONTCONFIG_FILE unless that is already set.\n')
    text += (f'The libraries are installed directly in Racket\'s "lib" directory as `{skia}` and\n'
             f'`{harfbuzz}`, their upstream names. `manifest.json` records their\n'
             'provenance and checksums; it stays in the package.\n')
    return text.encode()


def build(lock_path, inputs, output, *, local_candidate=False, transformed=None):
    lock = read_json(lock_path)
    need(lock.get('schema') == 1 and lock.get('generation') == 1, 'unsupported native lock')
    review = lock.get('review', {})
    reviewed = all(review.get(k) is True for k in ('redistribution_approved',
                                                  'component_license_mapping_complete',
                                                  'transitive_resolution_qualified'))
    reviewed = reviewed and review.get('status') == 'approved'
    need(reviewed or local_candidate,
         'native lock has unresolved redistribution/transitive review; release assembly refused')
    validate_distribution_lock(lock)
    pending = review.get('pending_redistribution_targets', [])
    need(not pending or local_candidate,
         'native lock has unresolved redistribution review for ' + ', '.join(pending)
         + '; release assembly refused')
    need(not output.exists(), 'output must be a new directory')
    records = lock['archives']
    for name, record in records.items():
        need(Path(name).name == name, 'unsafe input filename')
        check_locked_input(inputs / name, record)
    transformed_data = {}
    for name, pair in lock['transformed_libraries'].items():
        need(transformed is not None, 'transformed (thinned and signed) macOS libraries are required')
        for kind, record in pair.items():
            transformed_data[name, kind] = check_transformed_library(
                transformed / name / record['filename'], name, record)
    # Validate all inputs before writing the first payload.
    output.mkdir(parents=True)
    lock_digest = sha256(lock_path.read_bytes())
    generator_digest = sha256(Path(__file__).read_bytes() + (ROOT / 'tools/native_packages.py').read_bytes())
    source_commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    receipts = []
    for name, target in lock['targets'].items():
        if name not in DISTRIBUTED_TARGETS:
            continue
        target_reviewed = reviewed and name in review['redistribution_targets']
        selected = {n: r for n, r in records.items() if r['target'] == target['platform']}
        need(sorted(r['kind'] for r in selected.values()) == ['harfbuzz', 'skia'], 'incomplete native pair')
        members = {}
        files = {}
        for archive_name, record in selected.items():
            kind = record['kind']
            with zipfile.ZipFile(inputs / archive_name) as archive:
                index = zip_index(archive)
                library_record = record['libraries'][target['rid']]
                if (name, kind) in transformed_data:
                    library = transformed_data[name, kind]
                else:
                    library = bounded_member(archive, index, library_record['member'])
                filename = library_filename(kind, name)
                expected = expected_library(lock, name, kind)
                need(expected == dict(filename=filename, size=len(library), sha256=sha256(library)),
                     'library differs from lock: ' + filename)
                members[filename] = library
                files[kind] = dict(filename=filename, sha256=sha256(library), size=len(library),
                                   asset_version=record['version'], archive_sha256=record['sha256'],
                                   archive_member=library_record['member'])
                for notice in ('LICENSE.txt', 'THIRD-PARTY-NOTICES.txt', record['nuspec']):
                    members[f"licenses/{kind}/{notice}"] = bounded_member(archive, index, notice, MAX_METADATA)
        manifest = dict(schema=1, generation=1, package=target['package'],
                        package_version=lock['native_package_version'], target=name,
                        upstream_versions=lock['upstream_versions'], files=files,
                        lock_sha256=lock_digest, transformations=lock['transformations'][name],
                        redistribution_review='approved' if target_reviewed else 'pending',
                        local_experiment=not target_reviewed,
                        support_dependencies=lock['support_dependencies'].get(name, []))
        for configuration in lock['configurations'].values():
            if name in configuration['targets']:
                members[configuration['filename']] = (source_path(ROOT, configuration['path'])).read_bytes()
                manifest['support_configuration'] = {k: configuration[k] for k in ('filename', 'sha256', 'size', 'license')}
        for key, record in lock['supplemental_notices'].items():
            if key not in ('noto-ofl', 'cjk-ofl'):
                members['licenses/components/' + key + '.txt'] = (source_path(ROOT, record['path'])).read_bytes()
        members['licenses/COMPONENTS.json'] = json_bytes(lock['component_inventory'])
        members['licenses/BUILD-EVIDENCE.json'] = (source_path(ROOT, lock['component_build_evidence']['path'])).read_bytes()
        members['licenses/REDISTRIBUTION-REVIEW.md'] = (source_path(ROOT, lock['redistribution_review_document']['path'])).read_bytes()
        members['licenses/skia-for-racket-MIT.txt'] = (ROOT / 'LICENSE').read_bytes()
        members['manifest.json'] = json_bytes(manifest)
        members['info.rkt'] = native_info(dict(target, id=name), lock['native_package_version'],
                                          reviewed=target_reviewed, lock=lock)
        members['README.md'] = native_readme(name, target, lock)
        members['.gitignore'] = b'compiled/\n'
        archive = output / (target['package'] + '.zip')
        identity = write_zip(archive, members)
        receipt = dict(schema=1, package=target['package'], archive=archive.name,
                       **identity, source_commit_observed=source_commit,
                       source_worktree_clean=not bool(subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT)),
                       generator_version=GENERATOR_VERSION, generator_sha256=generator_digest,
                       lock_sha256=lock_digest, upstream_archives=selected,
                       payload=manifest, local_experiment=not target_reviewed,
                       catalog_candidate_validated=False, redistribution_approved=target_reviewed)
        (output / (target['package'] + '.receipt.json')).write_bytes(json_bytes(receipt))
        receipts.append(receipt)
    (output / 'native-artifacts.json').write_bytes(json_bytes(dict(
        schema=1, artifacts=receipts, catalog_candidate_validated=False)))
    return receipts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lock', type=Path, required=True)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--transformed', type=Path,
                        help='directory with <target>/<library> for the thinned, signed macOS libraries')
    parser.add_argument('--local-candidate', action='store_true',
                        help='produce explicitly unreviewed local lifecycle fixtures; cannot validate a release')
    args = parser.parse_args()
    build(args.lock, args.inputs, args.output, local_candidate=args.local_candidate,
          transformed=args.transformed)


if __name__ == '__main__':
    main()
