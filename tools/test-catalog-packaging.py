#!/usr/bin/env python3
"""Catalog evidence must reject partial, mismatched and fabricated receipts."""
from repository_layout import source_path, library_root, documentation_root, SOURCE_PACKAGES
import copy
import hashlib
import importlib.util
import io
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath, PureWindowsPath
from types import SimpleNamespace
from unittest.mock import patch
import catalog_release as c
import catalog_asset_evidence as asset_evidence
import catalog_snapshot as snapshot
import native_packages as n
import native_git
import catalog_fonts
from catalog_execution import (PKG_BUILD_PROFILE, PROFILE_FILE, RUNTIME_ENVIRONMENTS,
                               NATIPKG_RUNTIMES, qualification_catalog,
                               preserved_package_files, racket_command,
                               relocatable_runtime, relocate_runtime_cache,
                               runtime_child_environment, windows_network_programs)

SHA = 'a'*64
COMMIT = 'b'*40
NATIPKG_VERSION = next(iter(NATIPKG_RUNTIMES))


def tool(name):
    spec = importlib.util.spec_from_file_location(name.replace('-', '_'), n.ROOT / 'tools' / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def installed(target, kind, directory):
    expected = n.expected_library(n.read_json(n.ROOT / 'packaging/native-assets.json'), target, kind)
    return dict(origin='installed', absolute_path=directory + '/' + expected['filename'],
                installed_sha256=expected['sha256'], native_generation=1)


def fixtures():
    smokes = [dict(status='passed', source_version='0.80', text_load_order=order,
                   skia=dict(loader=installed('linux-x86_64', 'skia', '/home/test/lib')),
                   harfbuzz=installed('linux-x86_64', 'harfbuzz', '/home/test/lib'),
                   source_identity=False, default_font_verified=True,
                   shapes=[dict(font='procedural-AV', glyphs=[2,3], advance=20)])
              for order in ('skia-first','draw-first')]
    report = dict(status='passed-local-selected-checks', checks={key:True for key in c.REQUIRED_CHECKS},
                  execution_uid=1001,
                  identity=dict(version='9.3', target='x86_64-linux'), drdr_seconds=37.4,
                  network_denial=[dict(address=address,errno=101) for address in ('1.1.1.1','8.8.8.8')],
                  smoke=smokes, rebuilt_smoke={form:copy.deepcopy(smokes) for form in ('source','built','binary-lib')})
    fonts, fixture = catalog_fonts.font_roles(n.read_json(n.ROOT / 'packaging/native-assets.json'))
    doc = dict(status='passed', ci_cjk=dict(font_sha256=fixture['sha256'], glyphs=[8,9], advance=22),
               shapes=[dict(font=f['filename'], font_sha256=f['sha256'],
                                           glyphs=[1,2], advance=20) for f in fonts])
    report['documentation_navigation'] = {k:dict(status='passed', tutorials=22, landing_checked=True)
                                          for k in ('source','rebuilt-source','rebuilt-built','rebuilt-binary-lib')}
    report['documentation_navigation']['rebuilt-binary-lib'] = dict(status='racket-binary-lib-documentation-omitted',
        manuals=0, content_state='(binary-lib \"9.3\")', fonts_and_editable_assets_checked_separately=True)
    report.update(documentation_smoke=copy.deepcopy(doc), added_documentation_smoke=copy.deepcopy(doc),
                  rebuilt_documentation_smoke={form:copy.deepcopy(doc) for form in ('source','built','binary-lib')})
    staging = dict(lock_sha256=SHA, ci_font=dict(filename=fixture['filename'], sha256=fixture['sha256']),
                   native_git_pins=copy.deepcopy(native_git.PINS), snapshot_candidates_preserved=True, source=dict(sha256=SHA, source_worktree_clean=True, source_commit_observed=COMMIT),
                   dependency_snapshot=dict(packages=[dict(package='base', sha256=SHA)], catalog_racket_datum='#hash()',
                                            catalog_sha256=hashlib.sha256(b'#hash()').hexdigest()),
                   identity=report['identity'], artifacts=dict(artifacts=[dict(archive='native.zip',sha256=SHA)]))
    return report, staging


def cache_fixture(report):
    source = PurePosixPath('/qualification/prepared runtime')
    report['runtime_source'] = str(source)
    report['runtime_cache_relocations'] = []
    for name in RUNTIME_ENVIRONMENTS:
        copied = PurePosixPath('/qualification/execution') / name / 'Racket runtime'
        report['runtime_cache_relocations'].append(dict(
            environment=name, source_runtime=str(source), copied_runtime=str(copied),
            old_cache=str(copied / 'zo' / source.relative_to('/')),
            new_cache=str(copied / 'zo' / copied.relative_to('/')), bytecode_files=143))
    first = PurePosixPath(report['runtime_cache_relocations'][0]['copied_runtime'])
    report['drdr_child_runtime'] = dict(version=report['identity']['version'], target='x86_64-linux-natipkg',
        running_machine='ta6le', compile_target_machine='ta6le', executable=str(first / 'bin/racket'),
        compiled_roots=[str(first / 'zo'), 'same'], compiled_roots_environment=str(first / 'zo') + ':')
    report['commands'] = [dict(command=[str(first / 'bin/racket'), '-MCR', str(first / 'zo') + ':',
                                       '-l', 'raco', 'test', '--drdr', '--package', 'skia-lib', 'skia-doc'],
                              exit_code=0, runtime_child_environment={
                                  'PLTCOMPILEDROOTS': str(first / 'zo') + ':'})]


def windows_fixture():
    report, staging = fixtures()
    report['identity']['target'] = staging['identity']['target'] = 'win32\\x86_64'
    for group in [report['smoke'], *report['rebuilt_smoke'].values()]:
        for smoke in group:
            smoke['skia']['loader'] = installed('win32-x86_64', 'skia', 'C:/qualification/lib')
            smoke['harfbuzz'] = installed('win32-x86_64', 'harfbuzz', 'C:/qualification/lib')
    return report, staging


class Evidence(unittest.TestCase):
    def verify(self, report, staging):
        return c.verify_lane(report, staging, source_sha256=SHA, artifacts={'native.zip':SHA}, lock_sha256=SHA, commit=COMMIT)
    def test_complete_selected_receipt(self):
        self.assertEqual(self.verify(*fixtures()), ('x86_64-linux','9.3'))
    def test_ci_font_is_required_separately_for_all_installations(self):
        report, stage = fixtures()
        docs = [report['documentation_smoke'], report['added_documentation_smoke'],
                *report['rebuilt_documentation_smoke'].values()]
        for doc in docs:
            with patch.dict(doc, ci_cjk=None), self.assertRaisesRegex(ValueError, 'Han/kana'):
                self.verify(report, stage)
            with patch.dict(doc['ci_cjk'], glyphs=[0]), self.assertRaisesRegex(ValueError, 'glyphs'):
                self.verify(report, stage)
            with patch.dict(doc, shapes=doc['shapes'][:2]), self.assertRaisesRegex(ValueError, 'documentation font'):
                self.verify(report, stage)
        del stage['ci_font']
        with self.assertRaisesRegex(ValueError, 'CI font staging'):
            self.verify(report, stage)

    def test_stale_native_pin_is_rejected(self):
        report, stage = fixtures()
        stage['native_git_pins']['skia-native-aarch64-macosx-1']['commit'] = '0'*40
        with self.assertRaisesRegex(ValueError, 'different native Git pins'):
            self.verify(report, stage)
    def test_complete_windows_managed_receipt(self):
        self.assertEqual(self.verify(*windows_fixture()), ('win32\\x86_64', '9.3'))
    def test_windows_never_accepts_the_optional_installer_as_managed_qualification(self):
        report, stage = windows_fixture()
        report['smoke'][0]['harfbuzz']['origin'] = 'upstream-download'
        with self.assertRaises(ValueError): self.verify(report, stage)
    def test_windows_requires_every_managed_lifecycle_check(self):
        for key in c.REQUIRED_CHECKS:
            report, stage = windows_fixture();report['checks'][key] = False
            with self.subTest(key=key), self.assertRaises(ValueError): self.verify(report, stage)
    def test_windows_rebuilt_smoke_must_use_exact_managed_members(self):
        for defect in ('upstream-download', 'wrong-bytes', 'relative-path', 'wrong-name',
                       'other-architecture', 'optional-installer'):
            report, stage = windows_fixture()
            native = report['rebuilt_smoke']['binary-lib'][0]['harfbuzz']
            if defect == 'upstream-download': native['origin'] = defect
            elif defect == 'wrong-bytes': native['installed_sha256'] = '0'*64
            elif defect == 'relative-path': native['absolute_path'] = 'libHarfBuzzSharp.dll'
            elif defect == 'wrong-name': native['absolute_path'] = 'C:/qualification/lib/libHarfBuzzSharp.1.dll'
            elif defect == 'other-architecture':
                native.update(installed('win32-arm64', 'harfbuzz', 'C:/qualification/lib'))
            else: native['download_directory'] = 'C:/qualification/lib/skia-upstream-1'
            with self.subTest(defect=defect), self.assertRaises(ValueError): self.verify(report, stage)
    def test_each_required_check_must_be_true(self):
        for key in c.REQUIRED_CHECKS:
            for value in (False, 'unrun', 'true', None):
                report, stage = fixtures()
                report['checks'][key] = value
                with self.subTest(key=key,value=value), self.assertRaises(ValueError): self.verify(report,stage)
    def test_missing_form_is_not_a_roundtrip(self):
        report, stage = fixtures(); del report['rebuilt_smoke']['binary-lib']
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_rebuilt_form_must_really_select_managed(self):
        report, stage = fixtures(); report['rebuilt_smoke']['binary-lib'][0]['harfbuzz']['origin']='system'
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_missing_order_is_not_proof(self):
        report, stage = fixtures(); report['smoke'] = report['smoke'][:1]
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_bare_search_string_is_not_an_absolute_library(self):
        report, stage = fixtures(); report['smoke'][0]['harfbuzz']['absolute_path']='libHarfBuzzSharp'
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_other_generation_path_is_not_accepted(self):
        report, stage = fixtures(); report['smoke'][0]['harfbuzz']['absolute_path']='/host/lib.so'
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_wrong_candidate_sha(self):
        report, stage = fixtures(); stage['source']['sha256']='c'*64
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_repacked_snapshot_is_rejected(self):
        report, stage = fixtures(); stage['snapshot_candidates_preserved']=False
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_dependency_graph_receipt_is_bound_to_its_bytes(self):
        report, stage = fixtures(); stage['dependency_snapshot']['catalog_racket_datum'] += 'changed'
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_dirty_source_is_not_same_commit(self):
        report, stage = fixtures(); stage['source']['source_worktree_clean']=False
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_dependency_snapshot_target_must_match(self):
        report, stage = fixtures(); stage['identity']=dict(version='9.3',target='x86_64-linux-natipkg')
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_natipkg_requires_derived_configuration_and_support_provenance(self):
        report, stage = fixtures()
        report['identity'].update(target='x86_64-linux-natipkg', version=NATIPKG_VERSION)
        report['identity']['compile_target_machine']=False
        report['runtime_profile']=stage['runtime_profile']=copy.deepcopy(PKG_BUILD_PROFILE)
        cache_fixture(report)
        with self.assertRaises(ValueError): self.verify(report,stage)
        for group in [report['smoke'], *report['rebuilt_smoke'].values()]:
            for smoke in group:
                template = n.read_json(n.ROOT / 'packaging/native-assets.json')['configurations']['linux-fontconfig']['sha256']
                smoke['skia'].update(support_library='/home/test/lib/libfontconfig.so.1',support_library_sha256=SHA,
                    fontconfig=dict(origin='managed-cache',template_sha256=template,materialized_sha256=SHA))
        self.assertEqual(self.verify(report,stage), ('x86_64-linux-natipkg', NATIPKG_VERSION))
        report['identity']['version'] = '9.4.0.10'
        with self.assertRaisesRegex(ValueError, 'unpinned runtime'):
            self.verify(report, stage)
    def test_natipkg_copied_caches_cannot_be_missing_or_keyed_to_an_old_runtime(self):
        for defect in ('missing', 'old-key', 'source-mismatch', 'empty'):
            report, stage = fixtures()
            report['identity'].update(target='x86_64-linux-natipkg', version=NATIPKG_VERSION, compile_target_machine=False)
            report['runtime_profile']=stage['runtime_profile']=copy.deepcopy(PKG_BUILD_PROFILE)
            cache_fixture(report)
            rows = report['runtime_cache_relocations']
            if defect == 'missing': rows.pop()
            elif defect == 'old-key': rows[0]['new_cache'] = rows[0]['old_cache']
            elif defect == 'source-mismatch': rows[0]['source_runtime'] = '/another runtime'
            elif defect == 'empty': rows[0]['bytecode_files'] = 0
            with self.subTest(defect=defect), self.assertRaisesRegex(ValueError, 'runtime cache'):
                self.verify(report, stage)
    def test_timeout_is_not_os_network_denial(self):
        report, stage = fixtures(); report['network_denial'][0]['errno']=None
        with self.assertRaises(ValueError): self.verify(report,stage)
    def test_natipkg_drdr_requires_observed_child_cache_reuse(self):
        for defect in ('missing', 'roots', 'target', 'executable', 'version'):
            report, stage = fixtures()
            report['identity'].update(target='x86_64-linux-natipkg', version=NATIPKG_VERSION, compile_target_machine=False)
            report['runtime_profile']=stage['runtime_profile']=copy.deepcopy(PKG_BUILD_PROFILE)
            cache_fixture(report)
            child = report['drdr_child_runtime']
            if defect == 'missing': del report['drdr_child_runtime']
            elif defect == 'roots': child['compiled_roots'] = ['same']
            elif defect == 'target': child['compile_target_machine'] = False
            elif defect == 'executable': child['executable'] = '/unrelated/racket'
            elif defect == 'version': child['version'] = '9.3.0.8'
            with self.subTest(defect=defect), self.assertRaisesRegex(ValueError, 'DrDr subprocess'):
                self.verify(report, stage)
    def test_natipkg_full_drdr_cannot_drop_the_preflight_environment(self):
        report, stage = fixtures()
        report['identity'].update(target='x86_64-linux-natipkg', version=NATIPKG_VERSION, compile_target_machine=False)
        report['runtime_profile']=stage['runtime_profile']=copy.deepcopy(PKG_BUILD_PROFILE)
        cache_fixture(report)
        del report['commands'][0]['runtime_child_environment']
        with self.assertRaisesRegex(ValueError, 'DrDr package command'):
            self.verify(report, stage)
    def test_linux_root_cannot_claim_readonly_qualification(self):
        for uid in (0, None, '1001', True):
            report, stage = fixtures(); report['execution_uid'] = uid
            with self.subTest(uid=uid), self.assertRaisesRegex(ValueError, 'unprivileged execution UID'):
                self.verify(report, stage)
    def test_natipkg_plain_or_unobserved_compilation_mode_is_not_service_evidence(self):
        for profile, machine in ((None, False), (PKG_BUILD_PROFILE, 'ta6le'),
                                 (dict(PKG_BUILD_PROFILE, upstream_commit='0'*40), False)):
            report, stage = fixtures()
            report['identity'].update(target='x86_64-linux-natipkg', version=NATIPKG_VERSION, compile_target_machine=machine)
            report['runtime_profile']=stage['runtime_profile']=profile
            with self.subTest(profile=profile,machine=machine), self.assertRaisesRegex(ValueError, 'machine-independent execution profile'):
                self.verify(report, stage)
    def test_partial_review_cannot_approve_this_checkout(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            shutil.copytree(n.ROOT/'packaging',root / 'packaging')
            path = root / 'packaging/native-assets.json'
            lock = n.read_json(path)
            lock['review']['redistribution_approved']=False
            path.write_text(json.dumps(lock))
            with self.assertRaisesRegex(ValueError,'review is pending'): c.reviewed_lock(root)


class Lock(unittest.TestCase):
    def test_native_license_uses_binary_racket_conjunctions(self):
        builder = tool('build-native-packages')
        target = dict(n.TARGETS['linux-x86_64'], id='linux-x86_64')
        lock = {'native_license': {
            'linux-x86_64': '(MIT AND BSD-3-Clause AND (GPL-3.0-or-later WITH GCC-exception-3.1))',
        }}
        metadata = builder.native_info(target, '1.0', reviewed=True, lock=lock)
        self.assertIn(
            b"(define license '(MIT AND (BSD-3-Clause AND "
            b"(GPL-3.0-or-later WITH GCC-exception-3.1))))\n",
            metadata)

    def test_build_evidence_and_review_text_are_bound_before_assembly(self):
        for key in ('component_build_evidence', 'redistribution_review_document'):
            lock = n.read_json(n.ROOT/'packaging/native-assets.json')
            lock[key]['sha256'] = '0' * 64
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'build evidence differs'):
                n.validate_distribution_lock(lock)

    def test_configuration_template_must_match_lock(self):
        lock = n.read_json(n.ROOT/'packaging/native-assets.json')
        lock['configurations']['linux-fontconfig']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'configuration differs'): n.validate_distribution_lock(lock)
    def test_all_notice_hashes_and_font_provenance_are_checked(self):
        lock = n.read_json(n.ROOT/'packaging/native-assets.json')
        n.validate_distribution_lock(lock)
        lock['supplemental_notices']['wuffs']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'notice drift'): n.validate_distribution_lock(lock)
    def test_supplemental_notice_cannot_be_omitted(self):
        lock = n.read_json(n.ROOT/'packaging/native-assets.json')
        del lock['supplemental_notices']['dng-PATENTS']
        with self.assertRaisesRegex(ValueError,'notice set'): n.validate_distribution_lock(lock)
    def test_unpinned_font_source_is_rejected(self):
        lock = n.read_json(n.ROOT/'packaging/native-assets.json')
        lock['documentation_fonts']['files'][0]['url']='https://example.com/latest.ttf'
        with self.assertRaisesRegex(ValueError,'not immutable'): n.validate_distribution_lock(lock)


class ManagedWindowsInstallation(unittest.TestCase):
    def test_windows_uses_ordinary_dependency_setup_without_an_installer(self):
        module = tool('validate-catalog-package')
        validator = module.Validator.__new__(module.Validator)
        validator.windows = True
        validator.base_catalog = Path('/staged/standard-catalog')
        calls = []
        validator.raco = lambda environment, *args, **options: calls.append(args)
        for package in ('skia', 'skia-lib'):
            calls.clear()
            validator.install('disposable', Path('/staged/candidate-catalog'), package=package)
            self.assertEqual(len(calls), 2)
            install = calls[-1]
            self.assertEqual(install[:2], ('pkg', 'install'))
            self.assertIn('--auto', install)
            self.assertNotIn('--no-setup', install)
            self.assertEqual(install[-1], package)


class WindowsNetworkCoverage(unittest.TestCase):
    def test_foreign_target_and_all_rebuilt_runtimes_are_denied(self):
        output = Path('/disposable CI output with spaces æ')
        python = Path('/selected Python/python.exe')
        programs = windows_network_programs(output, python)
        self.assertEqual(programs[0], python)
        for name in ('source installation', 'scope lifecycle', 'foreign target data',
                     'reinstalled source', 'reinstalled built', 'reinstalled binary-lib'):
            for executable in ('Racket.exe', 'racket.exe'):
                self.assertIn(output / 'execution' / name / 'Racket runtime' / executable, programs)
        self.assertEqual(len(programs), 1 + 2 * len(RUNTIME_ENVIRONMENTS))

    def test_unregistered_runtime_is_rejected_before_filesystem_changes(self):
        spec = importlib.util.spec_from_file_location('catalog_validator_network_test',
                                                     n.ROOT / 'tools/validate-catalog-package.py')
        validator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(validator)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / 'must not be created'
            instance = SimpleNamespace(root=root, runtime=Path(temporary) / 'unused')
            with self.assertRaisesRegex(ValueError, 'network-denial coverage'):
                validator.Validator.environment(instance, 'a future uncovered runtime')
            self.assertFalse(root.exists())

    def test_runtime_names_are_distinct_safe_directory_components(self):
        self.assertEqual(len(RUNTIME_ENVIRONMENTS), len(set(RUNTIME_ENVIRONMENTS)))
        self.assertTrue(all(Path(name).name == name and name not in ('.', '..')
                            for name in RUNTIME_ENVIRONMENTS))


class CatalogRuntime(unittest.TestCase):
    def test_profile_child_cache_environment_relocates_without_changing_child_compile_mode(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / 'Racket runtime æ'
            executable = root / 'bin/racket'
            self.assertEqual(runtime_child_environment(executable), {})
            self.assertEqual(runtime_child_environment(executable, profile=PKG_BUILD_PROFILE),
                             {'PLTCOMPILEDROOTS': str(root / 'zo') + os.pathsep})
            (root / 'etc').mkdir(parents=True)
            (source_path(root, PROFILE_FILE)).write_bytes(n.json_bytes(PKG_BUILD_PROFILE))
            moved = root.with_name('copied runtime with spaces æ')
            shutil.copytree(root, moved)
            self.assertEqual(runtime_child_environment(moved / 'bin/racket'),
                             {'PLTCOMPILEDROOTS': str(moved / 'zo') + os.pathsep})

    def test_runtime_child_cache_reaches_real_descendants_over_ambient_values(self):
        validator = tool('validate-catalog-package')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'etc').mkdir()
            (source_path(root, PROFILE_FILE)).write_bytes(n.json_bytes(PKG_BUILD_PROFILE))
            instance = object.__new__(validator.Validator)
            instance.root = instance.away = root
            instance.report = dict(commands=[])
            code = 'import os,subprocess,sys; subprocess.run([sys.executable,"-c","import os; print(os.environ[\\\"PLTCOMPILEDROOTS\\\"])"])'
            with patch.object(validator, 'racket_command', return_value=[sys.executable]):
                output = instance.run((root / 'bin/racket', dict(os.environ), root), '-c', code,
                                      extra_env={'PLTCOMPILEDROOTS': 'unreviewed ambient cache'})
            self.assertEqual(output.strip(), str(root / 'zo') + os.pathsep)
            self.assertEqual(instance.report['commands'][0]['runtime_child_environment'],
                             {'PLTCOMPILEDROOTS': str(root / 'zo') + os.pathsep})

    def test_runtime_cache_copy_survives_original_removal_without_changing_bytecode(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary).resolve() / 'prepared runtime æ'
            (source / 'etc').mkdir(parents=True)
            (source / PROFILE_FILE).write_bytes(n.json_bytes(PKG_BUILD_PROFILE))
            relative = source.relative_to(source.anchor) / 'collects/racket/compiled/base_rkt.zo'
            original = source / 'zo' / relative
            original.parent.mkdir(parents=True)
            original.write_bytes(b'opaque compiled fixture, never executed')
            copied = source.with_name('copied runtime with spaces æ')
            shutil.copytree(source, copied)
            relocation = relocate_runtime_cache(source, copied)
            self.assertEqual(relocation['bytecode_files'], 1)
            self.assertFalse((copied / 'zo' / relative).exists())
            moved = Path(relocation['new_cache']) / 'collects/racket/compiled/base_rkt.zo'
            self.assertEqual(moved.read_bytes(), original.read_bytes())
            shutil.rmtree(source)
            self.assertEqual(moved.read_bytes(), b'opaque compiled fixture, never executed')
            self.assertEqual(racket_command(copied / 'bin/racket')[-1], str(copied / 'zo') + os.pathsep)

    def test_runtime_cache_copy_rejects_collision_and_symlinks(self):
        for defect in ('collision', 'symlink', 'missing-cache'):
            with self.subTest(defect=defect), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary).resolve()
                source, copied = root / 'prepared', root / 'copied'
                (source / 'etc').mkdir(parents=True)
                (source / PROFILE_FILE).write_bytes(n.json_bytes(PKG_BUILD_PROFILE))
                shutil.copytree(source, copied)
                old = copied / 'zo' / source.relative_to(source.anchor)
                old.mkdir(parents=True)
                if defect != 'missing-cache':
                    (old / 'module.zo').write_bytes(b'fixture')
                if defect == 'collision':
                    (copied / 'zo' / copied.relative_to(copied.anchor)).mkdir(parents=True)
                elif defect == 'symlink':
                    (old / 'escaped.dep').symlink_to(root / 'outside')
                with self.assertRaises(ValueError):
                    relocate_runtime_cache(source, copied)
                self.assertTrue(old.exists())

    def test_plain_runtime_needs_no_separate_cache(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertIsNone(relocate_runtime_cache(root / 'plain', root / 'copy'))

    def test_pkg_build_profile_uses_upstream_flags_and_a_relocatable_cache(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / 'Racket runtime æ'
            (root / 'etc').mkdir(parents=True)
            executable = root / 'bin/racket'
            self.assertEqual(racket_command(executable), [str(executable)])
            (source_path(root, PROFILE_FILE)).write_bytes(n.json_bytes(PKG_BUILD_PROFILE))
            self.assertEqual(racket_command(executable),
                             [str(executable), '-MCR', str(root / 'zo') + os.pathsep])
            moved = root.with_name('copied Racket runtime æ')
            shutil.copytree(root, moved)
            self.assertEqual(racket_command(moved / 'bin/racket')[-1], str(moved / 'zo') + os.pathsep)

    def test_unknown_runtime_profile_cannot_inject_flags_or_silently_fall_back(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'etc').mkdir()
            profile = dict(PKG_BUILD_PROFILE, arguments=['--no-docs'])
            (source_path(root, PROFILE_FILE)).write_bytes(n.json_bytes(profile))
            with self.assertRaisesRegex(ValueError, 'unreviewed catalog runtime execution profile'):
                racket_command(root / 'bin/racket')
            with self.assertRaisesRegex(ValueError, 'unreviewed catalog runtime execution profile'):
                runtime_child_environment(root / 'bin/racket')

    def test_staging_failure_retains_bounded_cause_without_native_archives(self):
        runner = tool('run-catalog-ci')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            runtime = root / 'runtime'
            (runtime / 'bin').mkdir(parents=True)
            executable = runtime / 'bin/racket'
            executable.write_bytes(b'fixture, never executed')
            (runtime / 'collects/racket').mkdir(parents=True)
            (runtime / 'collects/racket/base.rkt').write_bytes(b'#lang racket/base\n')
            output = root / 'ci'
            def fail_staging(*args, **kwargs):
                stage = output / 'staged'
                stage.mkdir()
                (stage / 'catalog-metadata.log').write_bytes(b'compile: fixture failure\n')
                (stage / 'dependency-staging.json').write_bytes(n.json_bytes(dict(status='failed', attempts=[1, 2, 3])))
                (stage / 'native.zip').write_bytes(b'never upload this payload')
                raise ValueError('fixture metadata failed')
            with patch.object(runner, 'load', return_value=SimpleNamespace(stage=fail_staging)):
                with self.assertRaisesRegex(ValueError, 'fixture metadata failed'):
                    runner.execute(str(executable), output, runtime)
            evidence = output / 'evidence'
            report = n.read_json(evidence / 'preparation-failure.json')
            self.assertEqual(report['status'], 'failed-preparation')
            self.assertFalse(report['catalog_candidate_validated'])
            self.assertEqual((evidence / 'catalog-metadata.log').read_bytes(), b'compile: fixture failure\n')
            self.assertEqual(n.read_json(evidence / 'dependency-staging.json')['attempts'], [1, 2, 3])
            self.assertFalse(any(path.suffix == '.zip' for path in evidence.iterdir()))

    def test_windows_relative_files_are_checked_with_full_zip_member_names(self):
        class WindowsRelativePath(type(Path())):
            def relative_to(self, *args, **kwargs):
                return PureWindowsPath(super().relative_to(*args, **kwargs))

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = WindowsRelativePath(root / 'package')
            members = {'libSkiaSharp.dll': b'fixture library, never loaded',
                       'licenses/.gitignore': b'nested file',
                       'licenses/skia/LICENSE.txt': b'Skia notice',
                       'licenses/harfbuzz/LICENSE.txt': b'HarfBuzz notice',
                       'licenses/BUILD-EVIDENCE.json': b'{"fixture":true}'}
            for name, data in {**members, 'info.rkt':b'#lang info\n',
                               '.gitignore': b'compiled/\n',
                               'compiled/metadata.zo':b'bytecode', 'compiled/metadata.dep':b'dependencies'}.items():
                path = package / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            expected = preserved_package_files(package)
            self.assertEqual(set(expected), set(members))
            archive = root / 'rebuilt.zip'
            n.write_zip(archive, members)
            with zipfile.ZipFile(archive) as rebuilt:
                for name, digest in expected.items():
                    self.assertEqual(hashlib.sha256(rebuilt.read(name)).hexdigest(), digest)

    def test_catalog_requires_both_library_packages_inside_the_installation(self):
        validator = tool('validate-catalog-package').Validator
        instance = object.__new__(validator)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'installation'
            core, adapters = root / 'skia-core-lib', root / 'skia-lib'
            core.mkdir(parents=True)
            adapters.mkdir()
            paths = {'skia-core-lib': core, 'skia-lib': adapters}
            def lookup(environment, option, expr):
                return next(str(path) for name, path in paths.items() if f'(pkg-directory "{name}")' in expr)
            with patch.object(instance, 'run', side_effect=lookup):
                self.assertEqual(instance.library_directories((None, None, root)), paths)
                paths['skia-core-lib'] = root.parent
                with self.assertRaisesRegex(ValueError, 'outside disposable installation'):
                    instance.library_directories((None, None, root))

    def test_native_removal_checks_both_files_in_shared_lib_directory(self):
        verify = tool('validate-catalog-package').verify_native_removal
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'unrelated').touch()
            pair = [installed('linux-x86_64', kind, temporary) for kind in ('skia', 'harfbuzz')]
            smoke = dict(skia=dict(loader=pair[0]), harfbuzz=pair[1])
            for library in pair:
                path = Path(library['absolute_path'])
                path.touch()
                with self.assertRaisesRegex(ValueError, 'left a library'):
                    verify(smoke)
                path.unlink()
            verify(smoke)
            self.assertTrue((root / 'unrelated').exists())

    def test_linux_root_is_rejected_before_any_installation(self):
        validator = tool('validate-catalog-package')
        instance = object.__new__(validator.Validator)
        instance.report = {}
        with patch.object(validator.sys, 'platform', 'linux'), \
             patch.object(validator.os, 'geteuid', return_value=0, create=True):
            with self.assertRaisesRegex(ValueError, 'must run unprivileged'):
                instance.execute()
        self.assertEqual(instance.report['execution_uid'], 0)

    def test_system_prefix_is_rejected_before_creating_an_execution_tree(self):
        validator = tool('validate-catalog-package')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            work = root / 'must not be created'
            with self.assertRaisesRegex(ValueError, 'self-contained relocatable Racket'):
                validator.Validator(Path('/usr'), root / 'catalog', work)
            self.assertFalse(work.exists())

    def test_self_contained_runtime_is_accepted(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'bin').mkdir()
            (root / 'bin/racket').write_bytes(b'fixture executable')
            (root / 'collects/racket').mkdir(parents=True)
            (root / 'collects/racket/base.rkt').write_bytes(b'#lang racket/base\n')
            self.assertEqual(relocatable_runtime(root), root.resolve())

    def test_utf8_command_paths_survive_a_windows_default_text_encoding(self):
        validator = tool('validate-catalog-package')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            payload = root / 'user home with spaces æ' / 'libSkiaSharp.dll'
            payload.parent.mkdir()
            payload.write_bytes(b'path fixture, never loaded')
            instance = object.__new__(validator.Validator)
            instance.root = instance.away = root
            instance.report = dict(commands=[])
            data = json.dumps(dict(absolute_path=str(payload)), ensure_ascii=False).encode('utf-8')
            code = 'import sys; sys.stdout.buffer.write(' + repr(data) + ')'
            # Exercise real subprocess output while simulating Python 3.12's
            # default Windows text codec, independently of this test host.
            with patch('io.text_encoding', side_effect=lambda encoding, *args:
                       'cp1252' if encoding in (None, 'locale') else encoding):
                report = json.loads(instance.run((Path(sys.executable), dict(os.environ), root), '-c', code))
            self.assertEqual(report['absolute_path'], str(payload))
            self.assertTrue(Path(report['absolute_path']).is_file())
            self.assertNotEqual(json.loads((root / '001.log').read_text(encoding='cp1252'))['absolute_path'],
                                str(payload))


class DependencyStaging(unittest.TestCase):
    def test_natipkg_catalog_matches_the_pinned_runtime(self):
        self.assertEqual(set(NATIPKG_RUNTIMES), {'8.18', '9.3'})
        for version, pin in NATIPKG_RUNTIMES.items():
            catalog = qualification_catalog(dict(target='x86_64-linux-natipkg', version=version))
            self.assertEqual(catalog, pin['url'].split('/installers/')[0] + '/catalog/')
            self.assertEqual(catalog, f'https://download.racket-lang.org/releases/{version}/catalog/')
            self.assertEqual(catalog, qualification_catalog(dict(target='x86_64-linux', version=version)))
        for target in ('x86_64-linux', 'x86_64-linux-natipkg'):
            with self.assertRaisesRegex(ValueError, 'released Racket'):
                qualification_catalog(dict(target=target, version='9.4.0.10'))

    def test_natipkg_native_packages_only_declare_draw_fonts(self):
        lock = n.read_json(n.ROOT / 'packaging/native-assets.json')
        build = tool('build-native-packages')
        for arch in ('x86_64', 'aarch64'):
            target = f'linux-{arch}'
            platform = f'"{arch}-linux-natipkg"'
            with self.subTest(target=target):
                self.assertEqual(lock['support_dependencies'][target], [
                    dict(name=f'draw-ttf-{arch}-linux-natipkg', platform=platform)])
                info = build.native_info(dict(n.TARGETS[target], id=target),
                                         n.package_version(lock, target), reviewed=True, lock=lock)
                self.assertIn(f'(define deps \'(("base" #:version "8.18") '
                              f'("draw-ttf-{arch}-linux-natipkg" #:platform {platform})))'.encode(), info)

    def test_locked_download_retries_dns_but_not_invalid_data(self):
        module = tool('prepare-native-packages')
        record = dict(url='https://example.invalid/locked', size=3)
        with tempfile.TemporaryDirectory() as tmp, patch.object(module.time, 'sleep') as sleep, \
                patch.object(module.urllib.request, 'build_opener') as build:
            destination = Path(tmp) / 'asset'
            response = io.BytesIO(b'abc')
            response.geturl = lambda: record['url']
            opening = build.return_value.open
            failure = urllib.error.URLError(socket.gaierror('DNS failed'))
            opening.side_effect = [failure, response]
            module.download(record, destination, 3)
            self.assertEqual(destination.read_bytes(), b'abc')
            sleep.assert_called_once_with(1)
            opening.side_effect = failure
            with self.assertRaises(urllib.error.URLError):
                module.download(record, Path(tmp) / 'failed', 3)
            self.assertEqual(opening.call_count, 5)
            response = io.BytesIO(b'oversize')
            response.geturl = lambda: record['url']
            opening.side_effect = [response]
            with self.assertRaisesRegex(ValueError, 'exceeds locked size'):
                module.download(record, Path(tmp) / 'invalid', 3)
            self.assertEqual(opening.call_count, 6)

    def stage(self, root, *, windows=False, run=None):
        identity = dict(version='9.3', os='windows' if windows else 'unix',
                        target='win32\\x86_64' if windows else 'x86_64-linux-natipkg')
        with patch.object(snapshot.sys, 'platform', 'win32' if windows else 'linux'), \
             patch.object(snapshot, 'STAGING_RETRY_DELAY', 0), \
             patch.object(snapshot.subprocess, 'run', side_effect=run or self.success) as process:
            result = snapshot.stage_dependencies(['racket', '-MCR', '/runtime/zo:'], root, identity,
                root / 'catalog', 'https://download.racket-lang.org/releases/9.3/catalog/',
                dict(PLTCOMPILEDROOTS='/runtime/zo:', KEEP_ENVIRONMENT='yes'))
        return result, process.call_args_list

    @staticmethod
    def success(command, **kwargs):
        if 'catalog-copy' in command:
            destination = Path(command[-1])
            destination.mkdir(exist_ok=True)
            (destination / 'pkgs-all').write_bytes(b'fixture frozen catalog')

    def test_success_freezes_metadata_and_preserves_runtime_arguments(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report, calls = self.stage(root)
            self.assertEqual(report['status'], 'passed')
            self.assertEqual([a['phase'] for a in report['attempts']], ['catalog', 'archives'])
            command = calls[1].args[0]
            self.assertEqual(command[:3], ['racket', '-MCR', '/runtime/zo:'])
            self.assertEqual(command[3:6], [str(n.ROOT / 'tools/catalog-raco.rkt'),
                                           str(root / 'dependency-staging/downloads'), '-'])
            self.assertIn('--state', command)
            self.assertEqual(command[-1], str(root / 'dependency-staging/source-catalog'))
            self.assertIn('x86_64-linux-natipkg', command)
            self.assertNotIn('https://download.racket-lang.org/releases/9.3/catalog/', command)
            child = calls[1].kwargs['env']
            self.assertEqual(child['PLTADDONDIR'], str(root / 'dependency-staging/addon'))
            self.assertEqual(child['PLTUSERHOME'], str(root / 'dependency-staging/user'))
            self.assertEqual(child['PLTCOMPILEDROOTS'], '/runtime/zo:')
            self.assertEqual(child['KEEP_ENVIRONMENT'], 'yes')
            self.assertTrue(calls[1].kwargs['check'])
            self.assertEqual(calls[1].kwargs['timeout'], snapshot.STAGING_TIMEOUT)
            self.assertEqual(n.read_json(root / 'dependency-staging.json'), report)

    def test_checksum_retry_resumes_the_identical_frozen_catalog(self):
        attempts = []
        def run(command, **kwargs):
            self.success(command, **kwargs)
            if 'catalog-archive' in command:
                attempts.append(command)
                if len(attempts) == 1:
                    kwargs['stdout'].write(b'unexpected checksum on package\n')
                    raise snapshot.subprocess.CalledProcessError(1, command)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report, calls = self.stage(root, run=run)
            self.assertEqual(attempts[0], attempts[1])
            self.assertEqual(sum('catalog-copy' in call.args[0] for call in calls), 1)
            self.assertEqual([a['exit_code'] for a in report['attempts']], [0, 1, 0])
            self.assertIn('unexpected checksum', (root / 'dependency-staging.log').read_text())

    def test_persistent_failure_is_bounded_and_retains_all_attempts(self):
        def run(command, **kwargs):
            self.success(command, **kwargs)
            if 'catalog-archive' in command:
                raise snapshot.subprocess.CalledProcessError(1, command)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaises(snapshot.subprocess.CalledProcessError):
                self.stage(root, run=run)
            report = n.read_json(root / 'dependency-staging.json')
            self.assertEqual(report['status'], 'failed')
            self.assertEqual(len(report['attempts']), 1 + snapshot.STAGING_ATTEMPTS)
            self.assertTrue(all(a['exit_code'] == 1 for a in report['attempts'][1:]))

    def test_timeout_is_bounded_and_does_not_approve_a_partial_snapshot(self):
        def run(command, **kwargs):
            self.success(command, **kwargs)
            if 'catalog-archive' in command:
                raise snapshot.subprocess.TimeoutExpired(command, kwargs['timeout'])
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaises(snapshot.subprocess.TimeoutExpired):
                self.stage(root, run=run)
            report = n.read_json(root / 'dependency-staging.json')
            self.assertEqual(report['status'], 'failed')
            self.assertEqual(len(report['attempts']), 1 + snapshot.STAGING_ATTEMPTS)
            self.assertTrue(all(a['timed_out'] for a in report['attempts'][1:]))

    def test_a_retry_cannot_change_the_frozen_catalog(self):
        def run(command, **kwargs):
            self.success(command, **kwargs)
            if 'catalog-archive' in command:
                (Path(command[-1]) / 'pkgs-all').write_bytes(b'different checksums')
                raise snapshot.subprocess.CalledProcessError(1, command)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaisesRegex(ValueError, 'frozen dependency catalog changed'):
                self.stage(root, run=run)
            self.assertEqual(len(n.read_json(root / 'dependency-staging.json')['attempts']), 2)

    def test_catalog_acquisition_can_retry_before_freezing(self):
        attempts = []
        def run(command, **kwargs):
            if 'catalog-copy' in command:
                attempts.append(command)
                if len(attempts) == 1:
                    raise snapshot.subprocess.CalledProcessError(1, command)
            self.success(command, **kwargs)
        with tempfile.TemporaryDirectory() as temporary:
            report, _ = self.stage(Path(temporary), run=run)
            self.assertEqual(report['status'], 'passed')
            self.assertEqual([a['phase'] for a in report['attempts']], ['catalog', 'catalog', 'archives'])

    def test_verification_bypass_is_rejected_before_running_racket(self):
        for variable in ('PLT_PKG_SSL_NO_VERIFY', 'GIT_SSL_NO_VERIFY'):
            with self.subTest(variable=variable), tempfile.TemporaryDirectory() as temporary, \
                 patch.object(snapshot.subprocess, 'run') as process:
                root = Path(temporary)
                with self.assertRaisesRegex(ValueError, 'requires HTTPS certificate verification'):
                    snapshot.stage_dependencies(['racket'], root, {}, root, root, {variable: ''})
                process.assert_not_called()
                self.assertFalse((root / 'dependency-staging').exists())

    def test_windows_uses_exported_roots_only_in_the_staging_subprocess(self):
        with tempfile.TemporaryDirectory() as temporary, patch.object(snapshot.ssl, 'create_default_context') as make:
            # Fixture bytes test PEM transport only; actual TLS is exercised separately.
            make.return_value.get_ca_certs.return_value = [b'root-b', b'root-a', b'root-a']
            root = Path(temporary)
            report, calls = self.stage(root, windows=True)
            roots = root / 'dependency-staging/trusted-roots.pem'
            self.assertEqual(report['trust']['certificates'], 2)
            self.assertEqual(report['trust']['sha256'], n.sha256(roots.read_bytes()))
            self.assertEqual(report['trust']['source'], 'python-default-verified-roots')
            make.assert_called_once_with()
            make.return_value.get_ca_certs.assert_called_once_with(binary_form=True)
            for call in calls:
                self.assertEqual(call.args[0][3:6], [str(n.ROOT / 'tools/catalog-raco.rkt'),
                                                   str(root / 'dependency-staging/downloads'), str(roots)])
                self.assertNotIn('SSL_CERT_FILE', call.kwargs['env'])
                self.assertNotIn('PLT_PKG_SSL_NO_VERIFY', call.kwargs['env'])

    def test_empty_or_oversized_trust_store_fails_without_a_bundle(self):
        for roots in ([], [b'x' * 65537]):
            with self.subTest(size=len(roots)), tempfile.TemporaryDirectory() as temporary, \
                 patch.object(snapshot.ssl, 'create_default_context') as make:
                make.return_value.get_ca_certs.return_value = roots
                path = Path(temporary) / 'roots.pem'
                with self.assertRaisesRegex(ValueError, 'trusted certificate roots'):
                    snapshot.export_trusted_roots(path)
                self.assertFalse(path.exists())

    def test_trust_export_does_not_replace_existing_files(self):
        with tempfile.TemporaryDirectory() as temporary, patch.object(snapshot.ssl, 'create_default_context') as make:
            make.return_value.get_ca_certs.return_value = [b'fixture']
            path = Path(temporary) / 'roots.pem'
            path.write_bytes(b'unrelated')
            with self.assertRaises(FileExistsError):
                snapshot.export_trusted_roots(path)
            self.assertEqual(path.read_bytes(), b'unrelated')


class RuntimeAcquisition(unittest.TestCase):
    class Response(io.BytesIO):
        def __init__(self, data, url):
            super().__init__(data)
            self.url = url

        def geturl(self):
            return self.url

    def fixture(self, root):
        module = tool('prepare-natipkg-runtime')
        data = b'hash-pinned installer fixture, never executed'
        pin = dict(url='https://primary.example/runtime.sh', mirrors=['https://mirror.example/runtime.sh'],
                   sha256=hashlib.sha256(data).hexdigest())
        lock = root / 'runtimes.json'
        lock.write_bytes(n.json_bytes(dict(natipkg={'9.3':pin}, execution_profile=PKG_BUILD_PROFILE)))
        return module, data, pin, lock

    def test_transport_failure_uses_only_a_locked_mirror_before_installing(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            module, data, pin, lock = self.fixture(root)
            with patch.object(module.urllib.request, 'build_opener') as make_opener, \
                 patch.object(module.subprocess, 'run') as install:
                def installed_runtime(command, **kwargs):
                    if command[0] == 'sh':
                        (root / 'runtime/etc').mkdir(parents=True)
                    return SimpleNamespace(returncode=0)
                install.side_effect = installed_runtime
                make_opener.return_value.open.side_effect = [
                    urllib.error.HTTPError(pin['url'], 403, 'Forbidden', None, None),
                    self.Response(data, pin['mirrors'][0])]
                report = module.prepare('9.3', root / 'runtime', lock_path=lock)
                self.assertEqual([call.args[0] for call in make_opener.return_value.open.call_args_list],
                                 [pin['url'], *pin['mirrors']])
                self.assertEqual(install.call_count, 3)
                self.assertEqual(install.call_args_list[1].args[0][-4:], ['-l-', 'raco', 'setup', '--recompile-only'])
                self.assertIn('-MCR', install.call_args_list[2].args[0])
                self.assertTrue(Path(install.call_args_list[1].kwargs['env']['PLTADDONDIR']).is_absolute())
                self.assertEqual(install.call_args_list[1].kwargs['env']['PLTCOMPILEDROOTS'],
                                 str(root.resolve() / 'runtime/zo') + os.pathsep)
            self.assertEqual(report['status'], 'installed')
            self.assertEqual(report['sha256'], pin['sha256'])
            self.assertEqual(report['selected_url'], pin['mirrors'][0])
            self.assertEqual(report['attempts'][0]['status'], 'transport-failed')
            self.assertFalse(report['catalog_candidate_validated'])
            self.assertEqual(n.read_json(root / 'runtime.acquisition.json'), report)

    def test_changed_bytes_are_never_executed_or_hidden_by_mirror_retry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            module, data, pin, lock = self.fixture(root)
            with patch.object(module.urllib.request, 'build_opener') as make_opener, \
                 patch.object(module.subprocess, 'run') as install:
                make_opener.return_value.open.return_value = self.Response(data + b'changed', pin['url'])
                with self.assertRaisesRegex(ValueError, 'digest differs'):
                    module.prepare('9.3', root / 'runtime', lock_path=lock)
                install.assert_not_called()
                self.assertEqual(make_opener.return_value.open.call_count, 1)
            self.assertEqual(n.read_json(root / 'runtime.acquisition.json')['status'], 'failed')
            self.assertFalse((root / 'runtime').exists())

    def test_failed_bootstrap_never_publishes_a_ready_runtime_profile(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            module, data, pin, lock = self.fixture(root)
            def run(command, **kwargs):
                if command[0] == 'sh':
                    (root / 'runtime/etc').mkdir(parents=True)
                    return SimpleNamespace(returncode=0)
                kwargs['stdout'].write(b'fixture bootstrap failed\n')
                raise module.subprocess.CalledProcessError(1, command)
            with patch.object(module.urllib.request, 'build_opener') as make_opener, \
                 patch.object(module.subprocess, 'run', side_effect=run):
                make_opener.return_value.open.return_value = self.Response(data, pin['url'])
                with self.assertRaises(module.subprocess.CalledProcessError):
                    module.prepare('9.3', root / 'runtime', lock_path=lock)
            self.assertFalse((root / 'runtime' / PROFILE_FILE).exists())
            receipt = n.read_json(root / 'runtime.acquisition.json')
            self.assertEqual(receipt['status'], 'failed')
            self.assertIn('fixture bootstrap failed', receipt['bootstrap.log_tail'])

    def test_oversized_bytes_fail_before_installing(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            module, data, pin, lock = self.fixture(root)
            with patch.object(module.urllib.request, 'build_opener') as make_opener, \
                 patch.object(module.subprocess, 'run') as install, \
                 patch.object(module, 'MAX_INSTALLER', len(data) - 1):
                make_opener.return_value.open.return_value = self.Response(data, pin['url'])
                with self.assertRaisesRegex(ValueError, 'exceeds limit'):
                    module.prepare('9.3', root / 'runtime', lock_path=lock)
                install.assert_not_called()
                self.assertEqual(make_opener.return_value.open.call_count, 1)

    def test_existing_installer_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            module, _, _, lock = self.fixture(root)
            installer = root / 'runtime.sh'
            installer.write_bytes(b'keep this unrelated file')
            with patch.object(module.urllib.request, 'build_opener') as make_opener:
                with self.assertRaisesRegex(ValueError, 'must be new'):
                    module.prepare('9.3', root / 'runtime', lock_path=lock)
                make_opener.assert_not_called()
            self.assertEqual(installer.read_bytes(), b'keep this unrelated file')

    def test_http_redirect_is_rejected_before_it_can_be_followed(self):
        module = tool('prepare-natipkg-runtime')
        request = urllib.request.Request('https://primary.example/runtime.sh')
        with self.assertRaisesRegex(ValueError, 'insecure runtime redirect'):
            module.HTTPSOnly().redirect_request(request, None, 302, 'Moved', {}, 'http://mirror.example/runtime.sh')


class NativeGitPackage(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.package = n.TARGETS['win32-x86_64']['package']
        self.directory = self.root / self.package
        self.archive = self.root / 'qualified.zip'
        self.members = {'info.rkt': b'#lang info\n', 'licenses/NOTICE.txt': b'original notice\r\n',
                        'libSkiaSharp.dll': b'original native bytes'}
        for name, data in self.members.items():
            path = self.directory / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        def git(*args):
            return native_git.git(self.directory, *args).decode().strip()
        git('init', '-q', '-b', 'fixture')
        git('-c', 'core.autocrlf=false', 'add', '-f', '.')
        git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'fixture')
        self.pin = dict(branch='fixture', commit=git('rev-parse', 'HEAD'), tree=git('rev-parse', 'HEAD^{tree}'))
        pins = patch.object(native_git, 'PINS', {self.package: self.pin})
        pins.start()
        self.addCleanup(pins.stop)
        url = patch.object(native_git, 'REPOSITORY', self.directory.as_uri())
        url.start()
        self.addCleanup(url.stop)

    def verify(self):
        n.write_zip(self.archive, self.members)
        with zipfile.ZipFile(self.archive) as archive:
            native_git.verify_native_git_package(self.package, archive)

    def test_exact_native_git_package_is_accepted(self):
        self.verify()
        self.assertEqual(native_git.fetch_metadata(), {self.package: self.members['info.rkt']})

    def test_branch_drift_and_wrong_tree_are_rejected(self):
        for key, message in [('commit', 'branch moved'), ('tree', 'tree differs')]:
            with patch.dict(self.pin, {key: '0'*40}), self.assertRaisesRegex(ValueError, message):
                native_git.fetch_metadata()

    def test_line_ending_conversion_in_notice_is_rejected(self):
        self.members['licenses/NOTICE.txt'] = b'original notice\n'
        with self.assertRaisesRegex(ValueError, 'tree differs'):
            self.verify()

    def test_extra_binary_is_rejected(self):
        self.members['unreviewed.dll'] = b'other binary'
        with self.assertRaisesRegex(ValueError, 'tree differs'):
            self.verify()

    def test_missing_metadata_is_rejected(self):
        del self.members['info.rkt']
        with self.assertRaisesRegex(ValueError, 'tree differs'):
            self.verify()


class ReceiptOnlyAssets(unittest.TestCase):
    def assets(self, root, *, clean=True, source_commit=COMMIT):
        folder = root / 'artifacts'
        folder.mkdir()
        rows = []
        names = [n.TARGETS[name]['package'] for name in n.DISTRIBUTED_TARGETS]
        for name in names:
            archive = folder / (name + '.zip')
            identity = n.write_zip(archive, {'payload/private-library.dll': b'NATIVE-PAYLOAD-SENTINEL'})
            row = dict(identity, archive=archive.name, source_commit_observed=COMMIT,
                       catalog_candidate_validated=False)
            (folder / (name + '.receipt.json')).write_bytes(n.json_bytes(row))
            rows.append(row)
        (folder / 'native-artifacts.json').write_bytes(n.json_bytes(dict(schema=1, artifacts=rows)))
        sources = []
        for name in SOURCE_PACKAGES:
            identity = n.write_zip(folder / (name + '.zip'), {'info.rkt': b'#lang info\n'})
            sources.append(dict(identity, package=name, archive=name + '.zip',
                                source_commit_observed=source_commit, source_worktree_clean=clean))
        source = dict(schema=1, packages=sources, source_commit_observed=source_commit,
                      source_worktree_clean=clean, sha256=n.sha256(n.json_bytes(sources)))
        (folder / 'source-packages.json').write_bytes(n.json_bytes(source))
        return folder

    def test_only_receipts_and_digests_leave_the_artifact_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifacts = self.assets(root)
            (artifacts / 'extra.dll').write_bytes(b'NATIVE-PAYLOAD-SENTINEL')
            (artifacts / 'extra.json').write_text('{"do_not_copy": true}')
            output = root / 'evidence'
            report = asset_evidence.collect(artifacts, output)
            self.assertEqual({p.name for p in output.iterdir()}, {
                *(t['package'] + '.receipt.json' for t in n.TARGETS.values()),
                'source-packages.json', 'native-artifacts.json', 'artifact-digests.json'})
            self.assertTrue(all(p.suffix == '.json' for p in output.iterdir()))
            self.assertFalse((output / 'extra.json').exists())
            self.assertFalse(any(b'NATIVE-PAYLOAD-SENTINEL' in p.read_bytes() for p in output.iterdir()))
            self.assertEqual(len(report['archives']), len(n.TARGETS) + len(SOURCE_PACKAGES))
            self.assertIn('skia-native-win32-x86_64-1.zip', {row['archive'] for row in report['archives']})
            self.assertEqual(report['source']['source_commit_observed'], COMMIT)
            self.assertFalse(report['catalog_candidate_validated'])
            self.assertFalse(report['native_payloads_uploaded'])

    def test_modified_archive_is_rejected_even_with_a_new_checksum(self):
        for target in n.DISTRIBUTED_TARGETS:
            with self.subTest(target=target), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                artifacts = self.assets(root)
                archive = artifacts / (n.TARGETS[target]['package'] + '.zip')
                data = archive.read_bytes() + b'changed'
                archive.write_bytes(data)
                archive.with_suffix('.zip.CHECKSUM').write_text(hashlib.sha1(data).hexdigest())
                with self.assertRaisesRegex(ValueError, 'differs from receipt'):
                    asset_evidence.collect(artifacts, root / 'evidence')
                self.assertFalse((root / 'evidence').exists())

    def test_modified_source_archives_are_rejected_even_with_new_checksums(self):
        for package in SOURCE_PACKAGES:
            with self.subTest(package=package), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                artifacts = self.assets(root)
                archive = artifacts / (package + '.zip')
                data = archive.read_bytes() + b'changed'
                archive.write_bytes(data)
                archive.with_suffix('.zip.CHECKSUM').write_text(hashlib.sha1(data).hexdigest())
                with self.assertRaisesRegex(ValueError, 'source archive differs'):
                    asset_evidence.collect(artifacts, root / 'evidence')
                self.assertFalse((root / 'evidence').exists())

    def test_individual_and_aggregate_receipts_must_agree(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifacts = self.assets(root)
            receipt = next(artifacts.glob('*.receipt.json'))
            data = n.read_json(receipt)
            data['source_commit_observed'] = 'c' * 40
            receipt.write_bytes(n.json_bytes(data))
            with self.assertRaisesRegex(ValueError, 'receipts differ'):
                asset_evidence.collect(artifacts, root / 'evidence')

    def test_archive_names_cannot_escape_the_allowlist(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifacts = self.assets(root)
            manifest = n.read_json(artifacts / 'native-artifacts.json')
            manifest['artifacts'][0]['archive'] = '../outside.zip'
            (artifacts / 'native-artifacts.json').write_bytes(n.json_bytes(manifest))
            with self.assertRaisesRegex(ValueError, 'unknown/duplicate'):
                asset_evidence.collect(artifacts, root / 'evidence')
            self.assertFalse((root / 'evidence').exists())

    def test_dirty_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaisesRegex(ValueError, 'clean committed'):
                asset_evidence.collect(self.assets(root, clean=False), root / 'evidence')

    def test_data_and_source_must_name_the_same_commit(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaisesRegex(ValueError, 'different commits'):
                asset_evidence.collect(self.assets(root, source_commit='c' * 40), root / 'evidence')

    def test_dirty_data_package_receipt_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifacts = self.assets(root)
            native = n.read_json(artifacts / 'native-artifacts.json')
            row = native['artifacts'][0]
            row['source_worktree_clean'] = False
            (artifacts / (row['archive'].removesuffix('.zip') + '.receipt.json')).write_bytes(n.json_bytes(row))
            (artifacts / 'native-artifacts.json').write_bytes(n.json_bytes(native))
            with self.assertRaisesRegex(ValueError, 'dirty worktree'):
                asset_evidence.collect(artifacts, root / 'evidence')
            self.assertFalse((root / 'evidence').exists())

    def test_receipt_only_artifact_cannot_replace_full_release_archives(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            output = root / 'evidence'
            asset_evidence.collect(self.assets(root), output)
            n.write_zip(root / 'receipt-only.zip', {p.name: p.read_bytes() for p in output.iterdir()})
            (root / 'artifact-index.json').write_text(json.dumps({'catalog-assets-1': {'file': 'receipt-only.zip'}}))
            with patch.object(c, 'reviewed_lock', return_value=({}, SHA)):
                with self.assertRaises((KeyError, ValueError)):
                    c.verify(root, root, commit=COMMIT, attempt=1)


if __name__ == '__main__': unittest.main()
