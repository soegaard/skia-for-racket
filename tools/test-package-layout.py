#!/usr/bin/env python3
"""Concrete package ownership and prepared public Git-source regressions."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import catalog_fonts
import release_candidate
import dc_validation
from native_packages import ROOT, json_bytes, read_json


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace('-','_'), ROOT / 'tools' / (name + '.py'))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


class Layout(unittest.TestCase):
    def test_raster_gates_fingerprint_concrete_split_sources(self):
        # These gates run beside installed packages as well as in a checkout.
        # Reading every required input catches stale collection-root assumptions.
        for module in (dc_validation, load('validate-skia-canvas')):
            with self.subTest(gate=module.__name__):
                hashes = module.source_fingerprint(ROOT)
                self.assertEqual(set(hashes), set(module.SOURCE_PATHS))
                self.assertEqual(len(hashes['dc.rkt']), 64)

    def test_actual_boundary_and_data_inventory(self):
        result = load('check-package-layout').check()
        self.assertEqual(result['fonts'], 3)
        self.assertEqual(result['editable_assets'], 43)
        self.assertEqual(result['source_packages'], ['skia','skia-core-lib','skia-lib','skia-doc'])

    def test_docs_exclude_ci_font_even_though_it_is_pinned(self):
        lock = read_json(ROOT / 'packaging/native-assets.json')
        fonts, fixture = catalog_fonts.font_roles(lock)
        self.assertEqual(len(fonts), 3)
        self.assertEqual(fixture['filename'], 'NotoSansCJKjp-Regular.otf')
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / 'doc.zip'
            with zipfile.ZipFile(archive, 'w') as package:
                for f in fonts:
                    member = 'fonts/' + f['filename']
                    package.write(ROOT / 'skia-doc' / member, member)
            with zipfile.ZipFile(archive) as package:
                catalog_fonts.verify_doc_archive(package, lock)
            with zipfile.ZipFile(archive, 'a') as package:
                package.writestr('fonts/' + fixture['filename'], b'unexpected')
            with zipfile.ZipFile(archive) as package, self.assertRaisesRegex(ValueError, 'inventory'):
                catalog_fonts.verify_doc_archive(package, lock)
        with self.assertRaisesRegex(ValueError, 'unapproved font'):
            release_candidate.approved_documentation_font(ROOT, 'skia-doc/fonts/' + fixture['filename'])

    def test_invalid_cached_fixture_fails_without_network(self):
        prepare = load('prepare-native-packages')
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)
            (source / catalog_fonts.CI_FONT).write_bytes(b'truncated')
            target = source / 'ci-fixtures'
            with patch.object(prepare.urllib.request, 'build_opener') as opener:
                with self.assertRaisesRegex(ValueError, 'wrong font input size'):
                    prepare.prepare_ci_font(ROOT / 'packaging/native-assets.json', target, source=source)
                opener.assert_not_called()
            self.assertFalse(list(target.iterdir()))

    def test_public_sources_and_catalog_checksums(self):
        module = load('prepare-git-catalog')
        native = {'skia-native-aarch64-macosx-1': 'macos-aarch64-1',
                  'skia-native-x86_64-macosx-1': 'macos-x86_64-1',
                  'skia-native-x86_64-linux-1': 'linux-x86_64-1',
                  'skia-native-aarch64-linux-1': 'linux-aarch64-1',
                  'skia-native-win32-x86_64-1': 'windows-x86_64-1',
                  'skia-native-win32-arm64-1': 'windows-aarch64-1'}
        expected = {name: 'https://github.com/soegaard/skia-libs.git#' + branch
                    for name, branch in native.items()}
        for name in ('skia', 'skia-core-lib', 'skia-lib', 'skia-doc'):
            expected[name] = 'https://github.com/soegaard/skia-for-racket.git?path=' + name + '#main'
        self.assertEqual(module.SOURCES, expected)
        metadata = ROOT / 'output/fixture'
        rows = module.rows('a'*40, metadata_root=metadata)
        self.assertEqual(len(rows), 10)
        self.assertEqual(len({row['sha1'] for row in rows}), 7)
        for row in rows:
            name = row['name']
            self.assertEqual(row['source'], expected[name])
            self.assertEqual(Path(row['metadata_directory']), metadata / name)
            self.assertNotIn('archive', row)
            if name in native:
                pin = module.native_git.PINS[name]
                self.assertEqual(row['sha1'], module.commit(pin['commit']))
                module.commit(pin['tree'])
            else:
                self.assertEqual(row['sha1'], 'a'*40)
        for value in ('a'*64, 'main', '../HEAD', ''):
            with self.assertRaises(ValueError): module.commit(value)

    def test_source_builder_rejects_runtime_font_even_with_doc_font_filename(self):
        stage = load('stage-native-catalog')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'skia-lib/fonts').mkdir(parents=True)
            (root / 'packaging').mkdir()
            (root / 'packaging/native-assets.json').write_bytes(json_bytes(read_json(ROOT / 'packaging/native-assets.json')))
            (root / 'skia-lib/info.rkt').write_text('#lang info\n')
            (root / 'skia-lib/LICENSE').write_text('fixture\n')
            (root / 'skia-lib/fonts/NotoSans-Regular.ttf').write_bytes(b'not a font')
            subprocess.run(['git','init','-q',str(root)],check=True)
            with self.assertRaisesRegex(ValueError, 'font outside documentation'):
                stage.source_archive(root, root / 'bad.zip', package='skia-lib', allow_dirty=True)
            self.assertFalse((root / 'bad.zip').exists())


if __name__ == '__main__': unittest.main()
