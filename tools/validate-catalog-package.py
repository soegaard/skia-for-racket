#!/usr/bin/env python3
"""Validate unpublished catalog packages in disposable runtime/user copies.

Run this process inside a network-denied OS sandbox/container AFTER staging the
catalog. It refuses to certify a run with an available outbound route. Native
bytes and standard dependencies come exclusively from the supplied catalogs.
Never changes the original runtime, real user home, or public catalog.
"""
from __future__ import annotations
from repository_layout import source_path
import argparse
import errno
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import signal
import struct
import sys
import time
import tempfile
import zipfile
from repository_layout import LIBRARY_PACKAGES, SOURCE_PACKAGES
from native_packages import (ROOT, DISTRIBUTED_TARGETS, TARGETS, need, json_bytes, read_json, sha256, write_zip,
                             check_font_input, expected_library, library_filename, target_for_subpath)
from catalog_snapshot import inventory
from catalog_fonts import font_roles, verify_doc_archive, verify_shapes
from catalog_execution import (qualification_catalog, RUNTIME_ENVIRONMENTS, preserved_package_files,
                               racket_command, relocatable_runtime, relocate_runtime_cache,
                               runtime_child_environment, runtime_profile, runtime_root,
                               verify_drdr_child)


def verify_native_removal(smoke):
    # The two libraries share Racket's lib directory with unrelated packages.
    for library in (smoke['skia']['loader'], smoke['harfbuzz']):
        path = Path(library['absolute_path'])
        need(not path.exists() and not path.is_symlink(), 'native removal left a library: ' + str(path))


def network_evidence():
    failures = []
    for address in ('1.1.1.1', '8.8.8.8'):
        with socket.socket() as sock:
            sock.settimeout(3)
            try:
                sock.connect((address, 443))
            except OSError as e:
                failures.append(dict(address=address, errno=e.errno, winerror=getattr(e, 'winerror', None), message=str(e)))
            else:
                raise ValueError('outbound connection succeeded; execution must be OS-network-denied')
    need(all(f['errno'] in (errno.EPERM, errno.EACCES, errno.ENETUNREACH, errno.EHOSTUNREACH) or f['winerror'] == 10013 for f in failures),
         'timeouts/refused connections do not establish OS network denial')
    return failures


class Validator:
    def __init__(self, runtime, catalog, directory, *, base_catalog=None, forms=True, drdr=True, wrong_abi=None, owned_stage=None):
        runtime = relocatable_runtime(runtime)
        need(not directory.exists(), 'validation directory must be new')
        directory.mkdir(parents=True)
        self.root = directory.resolve()
        self.runtime = runtime
        self.catalog = catalog.resolve()
        self.base_catalog = base_catalog.resolve() if base_catalog else self.catalog
        self.forms = forms
        self.drdr = drdr
        self.wrong_abi = wrong_abi.resolve() if wrong_abi else None
        self.owned_stage = owned_stage.resolve() if owned_stage else None
        self.windows = os.name == 'nt'
        snapshot_verified = False
        if self.owned_stage:
            need(self.catalog == self.owned_stage / 'snapshot/catalog' and
                 (self.owned_stage / 'staging-receipt.json').is_file(), 'owned-stage must be this disposable candidate snapshot')
            staged = json.loads((self.owned_stage / 'staging-receipt.json').read_text())
            need(staged.get('snapshot_candidates_preserved') is True, 'staging did not preserve exact candidate archive bytes')
            need(staged.get('dependency_snapshot') == inventory(self.owned_stage / 'snapshot'),
                 'staged dependency closure/graph differs from acquisition receipt')
            snapshot_verified = True
            for name, identity in staged['snapshot_candidates'].items():
                archive = self.owned_stage / 'snapshot/pkgs' / (name + '.zip')
                need(sha256(archive.read_bytes()) == identity['sha256'] and
                     archive.with_suffix('.zip.CHECKSUM').read_text() == identity['sha1'],
                     'execution candidate archive differs from staging identity')
        self.report = dict(schema=1, status='running', commands=[], checks={},
                           runtime_profile=runtime_profile(self.runtime / 'bin/racket'),
                           catalog_candidate_validated=False, publication_performed=False,
                           runtime_source=str(self.runtime), catalog=str(self.catalog))
        self.report['checks']['staged_dependency_snapshot_verified'] = snapshot_verified
        self.away = Path(tempfile.mkdtemp(prefix='skia catalog outside checkout æ ')).resolve()
        self.report['execution_cwd'] = str(self.away)
        self.save()

    def save(self):
        (self.root / 'result.json').write_bytes(json_bytes(self.report))

    def environment(self, name):
        need(name in RUNTIME_ENVIRONMENTS,
             'unregistered disposable runtime; add its network-denial coverage before use')
        directory = source_path(self.root, name)
        directory.mkdir()
        runtime = directory / 'Racket runtime'
        shutil.copytree(self.runtime, runtime, symlinks=True)
        relocation = relocate_runtime_cache(self.runtime, runtime)
        if relocation:
            self.report.setdefault('runtime_cache_relocations', []).append(dict(environment=name, **relocation))
            self.save()
        home = directory / 'user home with spaces æ'
        home.mkdir()
        env = {k:v for k,v in os.environ.items()
               if not k.startswith(('PLT', 'RACKET_', 'DYLD_', 'LD_'))
               and k not in ('DISPLAY', 'WAYLAND_DISPLAY', 'MIR_SOCKET', 'FC_DEBUG')
               and not k.startswith('FONTCONFIG_')}
        env.update(HOME=str(home), USERPROFILE=str(home), PLTUSERHOME=str(home),
                   PLTADDONDIR=str(home / 'addon'), XDG_CONFIG_HOME=str(home / 'config'),
                   XDG_CACHE_HOME=str(home / 'cache'), PYTHONDONTWRITEBYTECODE='1')
        if sys.platform.startswith('linux'):
            env.update(LANG='C.UTF-8', LC_ALL='C.UTF-8')
        executable = runtime / ('Racket.exe' if os.name == 'nt' else 'bin/racket')
        if not executable.exists() and os.name == 'nt':
            executable = runtime / 'racket.exe'
        need(executable.is_file(), 'expected relocatable Racket runtime')
        if os.name == 'nt':
            system_root = Path(os.environ['SystemRoot'])
            env['PATH'] = os.pathsep.join(map(str, (runtime, runtime / 'lib', system_root / 'System32',
                                                  system_root, system_root / 'System32/Wbem')))
            self.report['windows_clean_path'] = env['PATH']
        return executable, env, directory

    def run(self, environment, *arguments, timeout=900, failure=False, extra_env=None, python=False):
        executable, env, _ = environment
        command = [*([sys.executable] if python else racket_command(executable)), *map(str, arguments)]
        inherited = {} if python else runtime_child_environment(executable)
        start = time.monotonic()
        number = len(self.report['commands']) + 1
        log = source_path(self.root, f'{number:03}.log')
        print(f'[{number:03}] ' + ' '.join(map(str, arguments[:7])), flush=True)
        with log.open('wb') as stream:
            process = subprocess.Popen(command, cwd=self.away, env={**env, **(extra_env or {}), **inherited},
                                       stdout=stream, stderr=subprocess.STDOUT,
                                       start_new_session=os.name != 'nt')
            try:
                code = process.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                if os.name == 'nt':
                    subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'], stdout=stream, stderr=subprocess.STDOUT)
                else:
                    os.killpg(process.pid, signal.SIGKILL)
                process.wait()
                code = 'timeout'
        self.report['commands'].append(dict(command=command, log=log.name, exit_code=code,
                                            seconds=round(time.monotonic()-start, 3)))
        if inherited:
            self.report['commands'][-1]['runtime_child_environment'] = inherited
        self.save()
        need((isinstance(code, int) and code != 0) if failure else code == 0,
             f'unexpected exit {code}; see {log}')
        # Racket writes UTF-8. Windows' default Python 3.12 text encoding can
        # otherwise turn the deliberately non-ASCII disposable path into mojibake.
        return log.read_text(encoding='utf-8', errors='replace').strip()

    def raco(self, env, *args, **kw):
        return self.run(env, '-l', 'raco', *args, **kw)

    def remove_environment(self, environment, *, required=False):
        directory = environment[2]
        for attempt in range(3):
            try:
                shutil.rmtree(directory)
                return
            except FileNotFoundError:
                return
            except OSError as error:
                if attempt == 2:
                    if required: raise
                    # Cloud-folder helpers can recreate metadata while deleting
                    # an otherwise uninstalled disposable standard dependency tree.
                    self.report.setdefault('cleanup_leftovers', []).append(dict(path=str(directory), error=str(error)))
                    self.save()
                    return
                time.sleep(0.2)


    def install(self, environment, catalog, *, package='skia'):
        self.raco(environment, 'pkg', 'config', '--set', 'catalogs', catalog, self.base_catalog)
        # Every supported platform uses dependency-driven setup, including manuals.
        self.raco(environment, 'pkg', 'install', '--auto', '--batch', '--copy', package, timeout=3600)

    def directory_catalog(self, environment):
        need(self.owned_stage is not None, 'directory-copy qualification requires an owned candidate stage')
        catalog = self.root / 'directory-candidates'
        catalog.mkdir()
        rows = []
        comparisons = []
        staging = read_json(self.owned_stage / 'staging-receipt.json')
        from native_packages import zip_index, bounded_member
        for name, identity in staging['snapshot_candidates'].items():
            archive_path = self.owned_stage / 'snapshot/pkgs' / (name + '.zip')
            need(sha256(archive_path.read_bytes()) == identity['sha256'], 'directory source archive identity differs')
            destination = catalog / 'packages' / name
            destination.mkdir(parents=True)
            with zipfile.ZipFile(archive_path) as archive:
                index = zip_index(archive, max_entries=8192)
                for member, info in index.items():
                    if info.is_dir(): continue
                    data = bounded_member(archive, index, member)
                    path = destination / member
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
                    comparisons.append(dict(package=name, member=member, sha256=sha256(data)))
            rows.append(dict(name=name, archive=str(destination), metadata_directory=str(destination),
                             directory=True, sha1=False))
        need({r['name'] for r in rows} == set(SOURCE_PACKAGES) | set(TARGETS[t]['package'] for t in DISTRIBUTED_TARGETS),
             'directory catalog must map all candidate packages')
        request = catalog / 'request.json'
        request.write_bytes(json_bytes(rows))
        self.run(environment, ROOT / 'tools/write-staging-catalog.rkt', request, catalog / 'catalog')
        self.report['directory_sources'] = comparisons
        self.report['checks']['candidate_directory_sources_match_archives'] = True
        return catalog / 'catalog'

    def documentation_smoke(self, environment):
        report = json.loads(self.run(environment, '-l', 'skia-doc/tools/catalog-smoke'))
        lock = read_json(ROOT / 'packaging/native-assets.json')
        if self.owned_stage:
            _, fixture = font_roles(lock)
            path = self.owned_stage / 'ci-fixtures' / fixture['filename']
            check_font_input(path, fixture)
            report['ci_cjk'] = json.loads(self.run(environment, ROOT / 'tools/catalog-cjk-smoke.rkt', path))
        verify_shapes(report, lock, require_ci=self.owned_stage is not None)
        return report

    def documentation_navigation(self, environment, label):
        collection = Path(self.run(environment, '-e', '(display (collection-path "skia-doc"))'))
        need(collection.resolve().is_relative_to(environment[2]), 'documentation escaped disposable installation')
        state = json.loads(self.run(environment, '-e',
            "(begin (require json setup/getinfo) (define i (get-info/full (collection-path \"skia-doc\"))) (write-json (hasheq 'manuals (length (i 'scribblings (lambda () null))) 'content_state (format \"~s\" (i 'package-content-state (lambda () #f))))))"))
        if label == 'rebuilt-binary-lib':
            need(state['manuals'] == 0 and state['content_state'].startswith('(binary-lib ')
                 and not (collection / 'doc').exists(), 'unexpected Racket binary-library documentation semantics')
            self.report.setdefault('documentation_navigation', {})[label] = dict(
                status='racket-binary-lib-documentation-omitted', **state,
                fonts_and_editable_assets_checked_separately=True)
            self.save()
            return
        need(state['manuals'] == 25, 'registered manual inventory changed')
        original = collection / 'doc'
        need(original.is_dir(), 'registered documentation was not built')
        site = self.root / ('documentation-site-' + label)
        shutil.copytree(original, site)
        self.run(environment, ROOT / 'tools/render-documentation-landing.rkt', '--output', site / 'index.html')
        for name in ('skia-doc-nav.css', 'skia-doc-nav.js'):
            shutil.copyfile(collection / 'scribblings/support' / name, site / name)
        from reference_support import prepare_site
        prepare_site(site, source_root=original)
        receipt = self.root / ('documentation-navigation-' + label + '.json')
        self.run(environment, ROOT / 'tools/check-documentation-navigation.py', site,
                 '--catalog', collection / 'scribblings/tutorials/support/catalog.json', '--output', receipt, python=True)
        report = read_json(receipt)
        need(report.get('status') == 'passed' and report.get('tutorials') == 22 and report.get('landing_checked') is True,
             'registered manual navigation is incomplete')
        shutil.rmtree(site)
        self.report.setdefault('documentation_navigation', {})[label] = report
        self.save()

    def library_directories(self, environment):
        # A collection lookup can select either package. Inspect both by name.
        directories = {}
        for package in LIBRARY_PACKAGES:
            path = Path(self.run(environment, '-e',
                f'(begin (require pkg/lib) (display (pkg-directory "{package}")))'))
            need(path.is_dir() and path.resolve().is_relative_to(environment[2].resolve()) and not path.is_symlink(),
                 'source package missing or outside disposable installation: ' + package)
            directories[package] = path
        return directories

    def library_only(self, catalog=None):
        environment = self.environment('library-only installation')
        self.prepared_directory_catalog = catalog if catalog is not None else self.directory_catalog(environment)
        self.install(environment, self.prepared_directory_catalog, package='skia-lib')
        absent = "(begin (require pkg/lib) (for ([p (list \"skia\" \"skia-doc\" \"skia-fonts-1\")]) (when (pkg-directory p) (error 'library-only \"unexpected package: ~a\" p))))"
        self.run(environment, '-e', absent)
        reports = self.smoke(environment)
        for package, directory in self.library_directories(environment).items():
            need(not any(p.suffix.lower() in ('.ttf', '.otf', '.ttc') for p in directory.rglob('*')),
                 package + ' contains documentation fonts')
            need(not (directory / 'scribblings').exists() and
                 not (directory / 'private/source-identity.json').exists(),
                 package + ' contains docs/generated identity')
        need(all(r.get('source_identity') is False for r in reports), 'library smoke used generated identity')
        self.raco(environment, 'setup', '--check-pkg-deps', '--pkgs', *LIBRARY_PACKAGES, timeout=3600)
        self.raco(environment, 'test', '--drdr', '--package', 'skia-lib', timeout=600)
        self.report['library_only_smoke'] = reports
        self.report['checks']['library_only_without_documentation_or_fonts'] = True
        # Adding documentation performs ordinary dependency checking and builds all manuals.
        self.install(environment, self.prepared_directory_catalog, package='skia-doc')
        self.raco(environment, 'setup', '--check-pkg-deps', '--pkgs', *LIBRARY_PACKAGES, 'skia-doc', timeout=3600)
        self.report['added_documentation_smoke'] = self.documentation_smoke(environment)
        self.raco(environment, 'test', '--drdr', '--package', 'skia-doc', timeout=600)
        self.raco(environment, 'skia-examples', 'shaping', self.away / 'added documentation shaping')
        self.report['checks']['documentation_added_to_existing_library'] = True
        self.raco(environment, 'pkg', 'remove', '--batch', 'skia-doc', timeout=1800)
        self.run(environment, '-e', absent)
        self.report['after_documentation_removal_smoke'] = self.smoke(environment)
        self.report['checks']['independent_documentation_removal'] = True
        self.raco(environment, 'pkg', 'remove', '--auto', '--batch', 'skia-lib', timeout=1800)
        self.remove_environment(environment, required=True)
        self.save()

    def smoke(self, environment):
        reports = []
        for order in ((), ('--draw-first',)):
            report = json.loads(self.run(environment, '-l', 'skia/tools/catalog-smoke', '--', *order))
            need(report['status'] == 'passed' and report['source_version'] == '0.80', 'incomplete installed smoke')
            collection = Path(report['collection']).resolve()
            need(collection.is_relative_to(environment[2]), 'collection escaped disposable installation')
            lock = read_json(ROOT / 'packaging/native-assets.json')
            target = target_for_subpath(report['target'])
            directories = set()
            for kind in ('skia', 'harfbuzz'):
                library = report[kind]['loader'] if kind == 'skia' else report[kind]
                need(library['origin'] == 'installed', 'override/system/checkout supplied native smoke')
                path = Path(library['absolute_path']).resolve()
                need(path.is_relative_to(environment[2]), 'library escaped isolated runtime/home: ' + str(path))
                need(path.is_file(), 'reported installed library is absent: ' + str(path))
                directories.add(path.parent)
                expected = expected_library(lock, target, kind)
                need(path.name == expected['filename'] and library['installed_sha256'] == expected['sha256'],
                     'installed payload bytes differ from the lock')
            need(len(directories) == 1, 'mixed native pair directories')
            if report['target'].endswith('-linux-natipkg'):
                support = Path(report['skia']['support_library']).resolve()
                need(support.is_relative_to(environment[2]) and support.is_file() and
                     sha256(support.read_bytes()) == report['skia']['support_library_sha256'],
                     'natipkg support escaped the isolated installation or changed bytes')
                configuration = report['skia']['fontconfig']
                need(configuration['origin'] == 'managed-cache', 'natipkg used an external fontconfig override')
                materialized = Path(configuration['materialized_path']).resolve()
                need(materialized.is_relative_to(Path(environment[1]['PLTADDONDIR']) / 'font-cache') and
                     sha256(materialized.read_bytes()) == configuration['materialized_sha256'],
                     'natipkg configuration escaped the derived font cache or changed bytes')
                need(configuration['template_sha256'] == lock['configurations']['linux-fontconfig']['sha256'] and
                     all(Path(p).resolve().is_relative_to(environment[2]) for p in configuration['font_directories']),
                     'natipkg configuration used undeclared host fonts/template')
            reports.append(report)
        return reports

    def negatives(self, environment, report):
        # The loader checks an installed library through the library's own version functions;
        # the package's manifest.json is a provenance record that the loader does not read
        loader = report['skia']['loader']
        skia = Path(loader['absolute_path'])
        checks = []
        def replace_image(path, data):
            # Replacing a loaded/signed dylib by truncating its old inode can
            # hit macOS's cached code-signature state. Package updates create
            # a fresh file, so the test must do the same after each process exits.
            descriptor, temporary = tempfile.mkstemp(prefix='.native-rejection-', dir=path.parent)
            try:
                with os.fdopen(descriptor, 'wb') as stream:
                    stream.write(data)
                os.chmod(temporary, path.stat().st_mode & 0o777)
                os.replace(temporary, path)
            finally:
                if os.path.exists(temporary): os.unlink(temporary)
        def rejected(label, expected, *, program='(begin (require skia) (skia-check!))'):
            message = self.run(environment, '-e', program, failure=True)
            need(expected in message, 'negative check failed for an unrelated reason: ' + label)
            checks.append(label)
        quarantine = self.root / 'quarantined native member'
        if report['target'].endswith('-linux-natipkg'):
            template = Path(self.run(environment, '-e', '(begin (require setup/dirs) (display (find-share-dir)))')) / 'skia-fonts-1.conf.in'
            if not template.exists():
                template = Path(self.run(environment, '-e', '(begin (require setup/dirs) (display (find-user-share-dir)))')) / 'skia-fonts-1.conf.in'
            need(template.resolve().is_relative_to(environment[2]), 'refusing to mutate non-disposable template')
            template.rename(quarantine)
            try:
                rejected('missing-support-configuration', 'skia-fonts-1.conf.in is absent')
            finally:
                quarantine.rename(template)
        # An unloadable installed library must fail at the installed path, with no attempt
        # to try a host Skia library afterwards.
        native = skia.read_bytes()
        try:
            replace_image(skia, b'This is deliberately not a loadable native image.\n')
            rejected('selected-unloadable-image', 'could not load selected installed library')
        finally:
            replace_image(skia, native)
        if self.wrong_abi:
            try:
                invalid = self.wrong_abi.read_bytes()
                architecture = bytearray(invalid)
                if invalid.startswith(b'\x7fELF'):
                    machine = struct.unpack_from('<H', invalid, 18)[0]
                    # AArch64 on Linux x86-64, and x86-64 on Linux AArch64
                    architecture[18:20] = struct.pack('<H', 62 if machine == 183 else 183)
                elif invalid.startswith(b'MZ'):
                    pe = struct.unpack_from('<I', invalid, 0x3c)[0]
                    architecture[pe + 4:pe + 6] = struct.pack('<H', 0x1c4)  # ARMNT, on Windows AMD64 or ARM64
                elif invalid.startswith(b'\xcf\xfa\xed\xfe'):
                    architecture[4:8] = struct.pack('<I', 0x01000012)  # PowerPC64, on both qualified Macs
                else:
                    raise ValueError('wrong-ABI fixture has an unrecognized native architecture header')
                replace_image(skia, architecture)
                rejected('selected-wrong-architecture', 'could not load selected installed library')
                replace_image(skia, invalid)
                rejected('selected-wrong-ABI', 'unsupported native ABI 999.0')
            finally:
                replace_image(skia, native)
        support = report['skia']['support_library']
        if support:
            support = Path(support)
            need(support.resolve().is_relative_to(environment[2]), 'refusing to mutate non-disposable support library')
            support.rename(quarantine)
            try:
                rejected('missing-declared-fontconfig', 'natipkg support library libfontconfig.so.1 is absent')
            finally:
                quarantine.rename(support)
        self.report['negative_checks'] = checks
        self.report['checks']['managed_payload_negative_cases'] = bool(self.wrong_abi)
        self.save()

    def native_lifecycle(self, environment, native, smoke):
        package = Path(self.run(environment, '-e', f'(begin (require pkg/lib) (display (pkg-directory "{native}")))'))
        archive_directory = self.root / 'native lifecycle archives'
        archive_directory.mkdir()
        self.raco(environment, 'pkg', 'create', '--from-install', '--source', '--dest', archive_directory, native)
        original = archive_directory / (native + '.zip')
        with zipfile.ZipFile(original) as archive:
            members = {n:archive.read(n) for n in archive.namelist() if not n.endswith('/')}
        manifest = json.loads(members['manifest.json'])
        original_version = manifest['package_version']
        major, minor = original_version.split('.')
        next_version = f'{major}.{int(minor) + 1}'
        old = f'(define version "{original_version}")'.encode()
        need(members['info.rkt'].count(old) == 1, 'native version disagrees with manifest')
        members['info.rkt'] = members['info.rkt'].replace(old, f'(define version "{next_version}")'.encode())
        manifest['package_version'] = next_version
        members['manifest.json'] = json_bytes(manifest)
        revision = archive_directory / 'revision'
        revision.mkdir()
        update = revision / original.name
        write_zip(update, members)
        def installed_version():
            self.smoke(environment)
            return self.run(environment, '-e', f'(begin (require pkg/lib setup/getinfo) '
                            f'(display ((get-info/full (pkg-directory "{native}")) (quote version))))')
        self.raco(environment, 'pkg', 'update', '--batch', '--name', native, update, timeout=1800)
        need(installed_version() == next_version, 'compatible update was not selected')
        self.raco(environment, 'pkg', 'update', '--batch', '--name', native, original, timeout=1800)
        need(installed_version() == original_version, 'explicit rollback was not selected')
        self.report['checks']['compatible_update_and_explicit_rollback'] = True
        scopes = self.environment('scope lifecycle')
        self.raco(scopes, 'pkg', 'config', '--set', 'catalogs', self.catalog, self.base_catalog)
        self.raco(scopes, 'pkg', 'install', '--installation', '--auto', '--batch', original, timeout=1800)
        install_lib = Path(self.run(scopes, '-e', '(begin (require setup/dirs) (display (find-lib-dir)))'))
        target = next(t for t, info in TARGETS.items() if info['package'] == native)
        libraries = [library_filename(kind, target) for kind in ('skia', 'harfbuzz')]
        need(all((install_lib / f).is_file() for f in libraries), 'installation-scope libraries absent')
        sentinel = install_lib / 'unrelated catalog lifecycle sentinel.txt'
        sentinel.write_text('retain me\n')
        failure = self.raco(scopes, 'pkg', 'install', '--user', '--auto', '--batch', original, failure=True)
        need('installed in a wider scope' in failure, 'same-name scope rejection had an unrelated cause')
        self.raco(scopes, 'pkg', 'remove', '--installation', '--batch', native, timeout=1800)
        need(not any((install_lib / f).exists() for f in libraries) and sentinel.read_text() == 'retain me\n',
             'installation removal ownership failed')
        self.raco(scopes, 'pkg', 'install', '--user', '--auto', '--batch', original, timeout=1800)
        user_lib = Path(self.run(scopes, '-e', '(begin (require setup/dirs) (display (find-user-lib-dir)))'))
        need(user_lib != install_lib and all((user_lib / f).is_file() for f in libraries), 'user scope did not isolate its libraries')
        self.raco(scopes, 'pkg', 'remove', '--user', '--batch', native, timeout=1800)
        need(not any((user_lib / f).exists() for f in libraries) and sentinel.exists(), 'user removal ownership failed')
        self.remove_environment(scopes)
        self.report['checks']['scopes_removal_and_unrelated_sentinel'] = True
        self.save()


    def execute(self):
        if sys.platform.startswith('linux'):
            self.report['execution_uid'] = os.geteuid()
            need(self.report['execution_uid'] > 0,
                 'Linux qualification must run unprivileged so read-only source permissions are enforced')
        self.report['network_denial'] = network_evidence()
        first = self.environment('source installation')
        identity = json.loads(self.run(first, '-e', "(begin (require json) (write-json (hasheq 'version (version) 'target (path->string (system-library-subpath #f)) 'vm (symbol->string (system-type 'vm)) 'bits (system-type 'word) 'compile_target_machine (let ([m (current-compile-target-machine)]) (and m (symbol->string m))))))"))
        qualification_catalog(identity)
        need(identity['vm'] == 'chez-scheme' and identity['bits'] == 64,
             'qualification requires 64-bit Racket CS')
        self.report['identity'] = identity
        self.library_only()
        self.install(first, self.prepared_directory_catalog)
        self.report['checks']['ordinary_setup_with_documentation'] = True
        self.raco(first, 'setup', '--check-pkg-deps', '--pkgs', *SOURCE_PACKAGES, timeout=3600)
        self.report['checks']['package_dependencies_and_registered_manuals'] = True
        self.qualify_installed(first)

    def foreign_data(self, native):
        # install-platform must suppress foreign-library copying/execution on
        # another target, while binary-lib rebuilding retains its inert data.
        environment = self.environment('foreign target data')
        self.raco(environment, 'pkg', 'config', '--set', 'catalogs', self.catalog, self.base_catalog)
        library = Path(self.run(environment, '-e', '(begin (require setup/dirs) (display (find-user-lib-dir)))'))
        records = []
        for target in DISTRIBUTED_TARGETS:
            name = TARGETS[target]['package']
            if name == native: continue
            libraries = [library / library_filename(kind, target) for kind in ('skia', 'harfbuzz')]
            self.raco(environment, 'pkg', 'install', '--auto', '--batch', name, timeout=1800)
            self.raco(environment, 'setup', '--pkgs', name, timeout=1800)
            need(not any(p.exists() for p in libraries), 'foreign-target setup copied its native libraries')
            directory = Path(self.run(environment, '-e', f'(begin (require pkg/lib) (display (pkg-directory "{name}")))'))
            artifacts = self.root / 'foreign rebuilt' / name
            artifacts.mkdir(parents=True)
            self.raco(environment, 'pkg', 'create', '--from-install', '--binary-lib', '--dest', artifacts, name)
            with zipfile.ZipFile(artifacts / (name + '.zip')) as archive:
                members = preserved_package_files(directory)
                for member, digest in members.items():
                    need(sha256(archive.read(member)) == digest,
                         'foreign binary-lib stripped/changed payload or notice: ' + member)
            records.append(dict(package=name, preserved_files=len(members)))
            self.raco(environment, 'pkg', 'remove', '--batch', name, timeout=1800)
            need(not directory.exists() and not any(p.exists() for p in libraries), 'foreign package removal left payload')
        self.report['foreign_target_data'] = records
        self.report['checks']['foreign_target_setup_and_binary_preservation'] = True
        self.remove_environment(environment)
        self.save()

    def check_drdr_child(self, environment):
        script = source_path(self.root, 'drdr-child-profile.rkt')
        receipt = self.root / 'drdr-child-runtime.json'
        script.write_text('''#lang racket/base
(require json)
(module+ test
  (call-with-output-file (getenv "SKIA_CATALOG_CHILD_RECEIPT")
    (lambda (out)
      (write-json
       (hasheq 'version (version)
               'target (path->string (system-library-subpath #f))
               'running_machine (symbol->string (system-type 'target-machine))
               'compile_target_machine
               (let ([m (current-compile-target-machine)]) (and m (symbol->string m)))
               'compiled_roots
               (for/list ([root (current-compiled-file-roots)])
                 (if (path? root) (path->string root) (symbol->string root)))
               'compiled_roots_environment (getenv "PLTCOMPILEDROOTS")
               'executable (path->string (find-system-path 'exec-file)))
       out))))
''', encoding='utf-8')
        self.raco(environment, 'test', '--drdr', script, timeout=120,
                  extra_env={'SKIA_CATALOG_CHILD_RECEIPT': str(receipt)})
        child = read_json(receipt)
        verify_drdr_child(child, runtime_root(environment[0]),
                          version=self.report['identity']['version'], target=self.report['identity']['target'])
        self.report['drdr_child_runtime'] = child
        self.save()

    def qualify_installed(self, first):
        self.report['smoke'] = self.smoke(first)
        self.report['documentation_smoke'] = self.documentation_smoke(first)
        self.documentation_navigation(first, 'source')
        self.report['checks']['registered_manual_navigation'] = True
        self.report['checks']['documentation_multilingual_tests'] = True
        need(all(r.get('source_identity') is False for r in self.report['smoke']), 'generated source identity was installed')
        self.report['checks']['git_layout_without_generated_source_identity'] = True
        directories = self.library_directories(first)
        native = TARGETS[target_for_subpath(self.report['identity']['target'])]['package']
        self.negatives(first, self.report['smoke'][0])
        self.run(first, '-l', 'skia/tools/ci-import-smoke', extra_env={
            'RACKET_SKIA_LIBRARY':str(self.away / 'missing skia'),
            'RACKET_HARFBUZZ_LIBRARY':str(self.away / 'missing harfbuzz')})
        self.report['checks']['lazy_imports_invalid_overrides'] = True
        self.run(first, '-e', '(begin (require skia) (skia-check!))', failure=True,
                 extra_env={'RACKET_SKIA_LIBRARY':str(self.away / 'missing skia')})
        self.report['checks']['invalid_override_exclusive'] = True
        self.raco(first, 'test', directories['skia-lib'] / 'tests/catalog-package-test.rkt')
        self.report['checks']['bounded_cpu_catalog_tests'] = True
        self.native_lifecycle(first, native, self.report['smoke'][0])
        self.foreign_data(native)
        if self.drdr:
            if self.report.get('runtime_profile'):
                self.check_drdr_child(first)
            start = time.monotonic()
            self.raco(first, 'test', '--drdr', '--package', 'skia-lib', 'skia-doc', timeout=600)
            self.report['drdr_seconds'] = round(time.monotonic()-start, 3)
            self.report['checks']['actual_drdr_traversal_under_600_seconds'] = True
        else:
            self.report['checks']['actual_drdr_traversal_under_600_seconds'] = 'unrun'
        # First native use in a new process with installed source read-only.
        saved = [(p, p.stat().st_mode & 0o777) for root in directories.values()
                 for p in (root, *root.rglob('*')) if not p.is_symlink()]
        generated_fontconfig = Path(first[1]['PLTADDONDIR']) / 'font-cache/skia-native-1'
        if generated_fontconfig.exists():
            shutil.rmtree(generated_fontconfig)
        try:
            for path, mode in saved:
                path.chmod(mode & ~0o222)
            self.report['readonly_smoke'] = self.smoke(first)
        finally:
            for path, mode in saved:
                path.chmod(mode)
        self.report['checks']['readonly_source_first_use'] = True
        self.raco(first, 'skia-examples', 'shaping', self.away / 'copied shaping')
        self.report['checks']['advertised_example_copier'] = True
        self.report['installed_packages'] = self.raco(first, 'pkg', 'show', '--all', '--long')
        if self.forms:
            import importlib.util
            spec = importlib.util.spec_from_file_location('catalog_from_archives', ROOT / 'tools/catalog-from-archives.py')
            maker = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(maker)
            catalogs = {}
            expected = {}
            doc_collection = Path(self.run(first, '-e', '(display (collection-path "skia-doc"))'))
            tutorial_catalog = json.loads((doc_collection / 'scribblings/tutorials/support/catalog.json').read_text())
            example_paths = {'scribblings/' + (name if name.startswith('quick/') else 'tutorials/' + name)
                             for tutorial in tutorial_catalog['tutorials'] for name in tutorial['files']}
            need(all(not Path(name).is_absolute() and '..' not in Path(name).parts for name in example_paths),
                 'unsafe advertised tutorial source path')
            example_hashes = {name:sha256((doc_collection / name).read_bytes()) for name in example_paths}
            original_directories = {}
            metadata_checks = []
            for name in ([native] if native else []):
                directory = Path(self.run(first, '-e', f'(begin (require pkg/lib) (display (pkg-directory "{name}")))'))
                original_directories[name] = directory
                # Payload may be moved in binary forms; at this point it is a source install.
                expected[name] = preserved_package_files(directory)
            for form in ('source', 'built', 'binary-lib'):
                artifacts = self.root / 'rebuilt' / form
                artifacts.mkdir(parents=True)
                for package in list(SOURCE_PACKAGES) + ([native] if native else []):
                    self.raco(first, 'pkg', 'create', '--from-install', '--' + form, '--dest', artifacts, package)
                for name, members in expected.items():
                    with zipfile.ZipFile(artifacts / (name + '.zip')) as archive:
                        for member, digest in members.items():
                            need(sha256(archive.read(member)) == digest, form + ' dropped/changed notice or payload: ' + member)
                for runtime in LIBRARY_PACKAGES:
                    with zipfile.ZipFile(artifacts / (runtime + '.zip')) as archive:
                        need(not any(name.lower().endswith(('.dll', '.nupkg', '.so', '.dylib', '.exe'))
                                     for name in archive.namelist()), 'rebuilt Skia package bundled a downloaded native payload')
                        need(not any(name.lower().endswith(('.ttf', '.otf', '.ttc')) for name in archive.namelist()), 'runtime bundled documentation fonts')
                        need('private/source-identity.json' not in archive.namelist(), 'rebuilt runtime requires generated identity')
                with zipfile.ZipFile(artifacts / 'skia-doc.zip') as archive:
                    verify_doc_archive(archive, read_json(ROOT / 'packaging/native-assets.json'))
                    for name, digest in example_hashes.items():
                        need(name in archive.namelist() and sha256(archive.read(name)) == digest,
                             form + ' stripped/changed advertised editable example: ' + name)
                # Raco CHECKSUM files deliberately have no newline; enforce that here too.
                catalogs[form] = maker.create(first[0], artifacts, source_path(self.root, 'catalog-' + form))
                for name, original in original_directories.items():
                    metadata_checks.append(dict(original=str(original),
                                                rebuilt=str(catalogs[form].parent / 'metadata' / name), form=form))
            request = self.root / 'rebuilt-metadata-checks.json'
            request.write_bytes(json_bytes(metadata_checks))
            self.report['rebuilt_metadata'] = json.loads(self.run(first, ROOT / 'tools/check-rebuilt-native-info.rkt', request))
            self.report['checks']['rebuilt_native_metadata_semantics'] = True
            self.report['checks']['advertised_example_sources_preserved'] = True
            self.report['retained_example_source_files'] = len(example_hashes)
            self.raco(first, 'pkg', 'remove', '--batch', *(list(SOURCE_PACKAGES) + ([native] if native else [])), timeout=1800)
            verify_native_removal(self.report['smoke'][0])
            standard = self.root / 'standard-only-catalog'
            self.run(first, ROOT / 'tools/standard-only-catalog.rkt', self.base_catalog, standard)
            self.base_catalog = standard
            self.remove_environment(first, required=True)
            if self.owned_stage:
                shutil.rmtree(self.prepared_directory_catalog.parent)
                removed = []
                for directory in (self.owned_stage / 'artifacts', self.owned_stage / 'snapshot/pkgs'):
                    for path in directory.glob('skia*.zip*'):
                        need(path.is_file() and not path.is_symlink(), 'unsafe original candidate archive')
                        removed.append(str(path))
                        path.unlink()
                inputs = self.owned_stage / 'inputs'
                if inputs.exists():
                    shutil.rmtree(inputs)
                self.report['original_candidate_inputs_removed'] = removed
                self.report['checks']['original_environment_and_candidate_archives_removed'] = True
            for form, catalog in catalogs.items():
                current = self.environment('reinstalled ' + form)
                self.install(current, catalog)
                self.report.setdefault('rebuilt_smoke', {})[form] = self.smoke(current)
                self.report.setdefault('rebuilt_documentation_smoke', {})[form] = self.documentation_smoke(current)
                self.documentation_navigation(current, 'rebuilt-' + form)
                self.raco(current, 'skia-examples', 'shaping', self.away / ('copied ' + form))
                rebuilt = self.library_directories(current)
                self.raco(current, 'pkg', 'remove', '--batch', *(list(SOURCE_PACKAGES) + ([native] if native else [])), timeout=1800)
                smoke = self.report['rebuilt_smoke'][form][0]
                verify_native_removal(smoke)
                need(not any(path.exists() for path in rebuilt.values()), 'rebuilt removal left source payload')
                self.remove_environment(current)
            self.report['checks']['source_built_binary_lib_roundtrips_and_removal'] = True
        self.report.update(status='passed-local-selected-checks', catalog_candidate_validated=False,
                           external_platform_qualification_complete=False)
        self.save()
        shutil.rmtree(self.away)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--runtime', type=Path, required=True)
    p.add_argument('--catalog', type=Path, required=True)
    p.add_argument('--base-catalog', type=Path)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--no-forms', action='store_true', help='partial diagnostic run; never full qualification')
    p.add_argument('--no-drdr', action='store_true', help='partial diagnostic run; never full qualification')
    p.add_argument('--wrong-abi', type=Path, help='locally compiled incompatible scalar ABI fixture, never a distribution input')
    p.add_argument('--owned-stage', type=Path, help='disposable stage owned by this run; remove original candidate archives before rebuilt installs')
    args = p.parse_args()
    validator = Validator(args.runtime, args.catalog, args.work, base_catalog=args.base_catalog,
                          forms=not args.no_forms, drdr=not args.no_drdr, wrong_abi=args.wrong_abi, owned_stage=args.owned_stage)
    try:
        validator.execute()
    except Exception as error:
        validator.report.update(status='failed', error=str(error))
        validator.save()
        raise
