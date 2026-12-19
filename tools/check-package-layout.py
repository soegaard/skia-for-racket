#!/usr/bin/env python3
"""Check the reviewed package boundaries, approved data and installed helpers."""
from __future__ import annotations
import json
from pathlib import Path
import re
from native_packages import ROOT, check_font_input, need, read_json, sha256, package_version
from repository_layout import SOURCE_PACKAGES, NATIVE_PACKAGES
from catalog_fonts import font_roles

HELPERS = ('native_abi.py', 'native_packages.py', 'windows_native.py',
           'install-native-windows.py', 'install-native-windows.ps1', 'repository_layout.py')


def check(root=ROOT):
    lib, core, doc, meta = (root / name for name in ('skia-lib', 'skia-core-lib', 'skia-doc', 'skia'))
    lock = read_json(root / 'packaging/native-assets.json')
    version = '0.80'
    need(lock['proposed_source_version'] == lock['documentation_fonts']['version'] == version,
         'source version in native lock differs from package version')
    for name in SOURCE_PACKAGES:
        info = (root / name / 'info.rkt').read_text()
        need(re.findall(r'\(define version "([^"]+)"\)', info) == [version], 'package version drift: ' + name)
    for package, dependencies in ((lib, ('skia-core-lib',)),
                                  (doc, ('skia-core-lib', 'skia-lib')),
                                  (meta, ('skia-core-lib', 'skia-lib', 'skia-doc'))):
        metadata = (package / 'info.rkt').read_text()
        for dependency in dependencies:
            need(f'("{dependency}" #:version "{version}")' in metadata,
                 f'missing or outdated dependency in {package.name}: {dependency}')
    info = (lib / 'info.rkt').read_text()
    core_info = (core / 'info.rkt').read_text()
    for text in (info, core_info):
        need('(define collection "skia")' in text, 'public collection changed')
        for dependency in ('skia-doc', 'skia-fonts-1', 'scribble-lib', 'racket-index'):
            need('"' + dependency + '"' not in text, 'documentation dependency in library: ' + dependency)
        need('(define build-deps \'())' in text, 'library acquired build dependencies')
    # The native packages are dependencies of "skia-core-lib", which "skia-lib" depends on
    versions = {row['package']: package_version(lock, target) for target, row in lock['targets'].items()}
    for package in NATIVE_PACKAGES:
        need(f'("{package}" #:version "{versions[package]}"' in core_info, 'missing native dependency: ' + package)
        need('"' + package + '"' not in info, 'native dependency outside the core library: ' + package)
    need('("draw-lib"' not in core_info, 'core library depends on racket/draw')
    need('(define collection \'multi)' in (meta / 'info.rkt').read_text(), 'meta-package is not multi')
    need('(define collection "skia-doc")' in (doc / 'info.rkt').read_text(), 'documentation collection changed')
    records, _ = font_roles(lock)
    fonts = {f['filename']: f for f in records}
    need(read_json(doc / 'fonts/manifest.json') == dict(schema=1, fonts=records,
         lock_sha256=sha256((root / 'packaging/native-assets.json').read_bytes())), 'documentation font manifest drift')
    need(read_json(doc / 'licenses/COPYRIGHTS.json') == {f['filename']: f['names'] for f in records},
         'documentation font copyright drift')
    observed = set()
    for package in SOURCE_PACKAGES:
        for path in (root / package).rglob('*'):
            if not path.is_file() or set(path.relative_to(root / package).parts) & {'compiled','doc','html','__pycache__','native'}:
                continue  # Developer outputs are independently excluded by archive assembly.
            need(not path.is_symlink(), 'symlink in package source')
            need(path.suffix.lower() not in ('.dll','.dylib','.so','.nupkg','.exe','.pyc','.zo'), 'native/generated source member')
            if path.suffix.lower() in ('.ttf','.otf','.ttc'):
                need(package == 'skia-doc' and path.parent == doc / 'fonts' and path.name in fonts,
                     'font outside approved documentation payload')
                check_font_input(path, fonts[path.name]); observed.add(path.name)
    need(observed == set(fonts), 'missing approved font')
    need(sha256((doc / 'licenses/noto-ofl.txt').read_bytes()) == lock['supplemental_notices']['noto-ofl']['sha256'],
         'documentation font notice drift')
    notice = (root / 'NOTICE.md').read_bytes()
    need(b'skia-doc' in notice and b'skia-fonts-1' not in notice, 'obsolete font-package attribution')
    for package in (lib, core, doc):
        need((package / 'NOTICE.md').read_bytes() == notice, 'installed project notice drift')
    for name in HELPERS:
        need((lib / 'tools' / name).read_bytes() == (root / 'tools' / name).read_bytes(), 'installed helper drift: ' + name)
    # The installed doctor's helpers and the pure reflection fixture have one
    # canonical maintenance source. Only their collection-relative imports differ.
    for path in (lib / 'tools').glob('*.rkt'):
        canonical = root / 'tools' / path.name
        if canonical.is_file():
            need(path.read_text() == canonical.read_text().replace('../skia-lib/', '../'), 'installed Racket helper drift: ' + path.name)
    need((lib / 'tests/public-api-reflect.rkt').read_bytes() == (root / 'tools/public-api-reflect.rkt').read_bytes(),
         'reflection fixture drift')
    for path in (root / 'packaging').rglob('*'):
        if path.is_file() and not set(path.parts) & {'__pycache__', 'prototypes'}:
            need(path.read_bytes() == (lib / path.relative_to(root)).read_bytes(), 'installed lock/notice drift: ' + path.name)
    catalog = read_json(doc / 'scribblings/tutorials/support/catalog.json')
    assets = {name for row in catalog['tutorials'] for name in row['files']}
    need(len(assets) == 43, 'advertised editable asset inventory changed')
    for name in assets:
        relative = 'scribblings/' + (name if name.startswith('quick/') else 'tutorials/' + name)
        need((doc / relative).is_file(), 'missing editable asset: ' + name)
    return dict(source_packages=list(SOURCE_PACKAGES), fonts=len(fonts), editable_assets=len(assets), installed_helpers='synchronized')


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
