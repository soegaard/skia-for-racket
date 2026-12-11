#!/usr/bin/env python3
"""Prepare/check six ordinary public Git sources in disposable Racket scopes.

Default: describe the proposed sources, with no network or installation.
--execute checks the public default branch and actually fetches all six package
subdirectories from the same commit.
This focused source-fetch proof does not replace the full Release candidate gate.
"""
from __future__ import annotations
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
from native_packages import ROOT, need, json_bytes, sha256, read_json
from catalog_execution import racket_command, runtime_child_environment
from repository_layout import SOURCE_PACKAGES, NATIVE_PACKAGES

REPOSITORY = 'https://github.com/soegaard/skia-for-racket.git'
SOURCES = {name: REPOSITORY + '?path=' + name for name in SOURCE_PACKAGES + NATIVE_PACKAGES}


def commit(value):
    need(type(value) is str and re.fullmatch('[0-9a-f]{40}', value), 'expected a resolved 40-digit Git commit')
    return value


def rows(candidate, *, metadata_root=ROOT):
    candidate = commit(candidate)
    return [dict(name=name, source=url, sha1=candidate, metadata_directory=str(metadata_root / name))
            for name, url in SOURCES.items()]


def remote_head(url):
    result = subprocess.run(['git', '-c', 'credential.helper=', 'ls-remote', '--exit-code', url, 'HEAD'],
                            capture_output=True, text=True, timeout=120, check=True,
                            env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GIT_CONFIG_NOSYSTEM': '1',
                                 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_ASKPASS': ''})
    values = result.stdout.splitlines()
    need(len(values) == 1 and values[0].endswith('\tHEAD'), 'ambiguous remote HEAD')
    return commit(values[0].split()[0])


def execute(args):
    work = args.work.resolve()
    need(not work.exists(), 'Git-source evidence directory must be new')
    need(not subprocess.check_output(['git','status','--porcelain'], cwd=ROOT), 'Git-fetch proof requires a clean committed source checkout')
    need(subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip() == args.commit,
         'checkout differs from proposed Git commit')
    head = remote_head(REPOSITORY)
    need(head == args.commit,
         'ordinary default-branch HEAD differs from the reviewed candidate')
    work.mkdir(parents=True)
    request = work / 'catalog-request.json'
    catalog_rows = rows(head, metadata_root=work / 'metadata')
    for row in catalog_rows:
        metadata = Path(row['metadata_directory'])
        metadata.mkdir(parents=True)
        (metadata / 'info.rkt').write_bytes((ROOT / row['name'] / 'info.rkt').read_bytes())
    request.write_bytes(json_bytes(catalog_rows))
    runtime = args.runtime.resolve()
    executable = runtime / ('Racket.exe' if os.name == 'nt' else 'bin/racket')
    subprocess.run([*racket_command(executable), str(ROOT / 'tools/write-staging-catalog.rkt'),
                    str(request), str(work / 'catalog')], check=True,
                   env={**os.environ, **runtime_child_environment(executable)})
    spec = importlib.util.spec_from_file_location('catalog_validator', ROOT / 'tools/validate-catalog-package.py')
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    validator = module.Validator(runtime, work / 'catalog', work / 'execution',
                                 base_catalog=args.base_catalog.resolve())
    validator.report['git_sources'] = read_json(request)
    validator.report['remote_head'] = head
    try:
        validator.library_only(validator.catalog)
        full = validator.environment('source installation')
        identity = json.loads(validator.run(full, '-e', "(begin (require json) (write-json (hasheq 'version (version) 'vm (symbol->string (system-type 'vm)) 'bits (system-type 'word))))"))
        need(identity['version'] in ('8.18','9.3') and identity['vm'] == 'chez-scheme' and identity['bits'] == 64,
             'Git proof requires a released supported Racket CS runtime')
        validator.report['identity'] = identity
        validator.install(full, validator.catalog)
        validator.raco(full, 'setup', '--check-pkg-deps', '--pkgs', *SOURCE_PACKAGES, timeout=3600)
        validator.raco(full, 'test', '--drdr', '--package', 'skia-lib', 'skia-doc', timeout=600)
        smokes = validator.smoke(full)
        need(all(s.get('source_identity') is False for s in smokes), 'Git install required generated identity')
        expected_lock = sha256((ROOT / 'packaging/native-assets.json').read_bytes())
        native_packages = set()
        for smoke in smokes:
            for native in (smoke['skia']['loader'], smoke['harfbuzz']):
                need(native['manifest']['lock_sha256'] == expected_lock, 'Git native payload has a different reviewed lock')
                native_packages.add(native['manifest']['package'])
        need(len(native_packages) == 1 and native_packages.issubset(NATIVE_PACKAGES),
             'Git installation selected inconsistent native packages')
        validator.report['smoke'] = smokes
        validator.report['documentation_smoke'] = validator.documentation_smoke(full)
        installed = json.loads(validator.run(full, '-e', '''(begin
          (require json pkg/lib pkg/path)
          (write-json (for/hasheq ([(name info) (in-hash (installed-pkg-table))])
                        (values (string->symbol name) (pkg-info-checksum info)))))'''))
        git_packages = {name: installed[name] for name in SOURCES if name in installed}
        need(git_packages == dict.fromkeys((*SOURCE_PACKAGES, *native_packages), head),
             'installed Skia packages differ from the qualified Git commit or platform selection')
        validator.report['installed_git_packages'] = git_packages
        validator.raco(full, 'skia-examples', 'shaping', validator.away / 'git shaping')
        validator.raco(full, 'pkg', 'remove', '--auto', '--batch', *SOURCE_PACKAGES, timeout=1800)
        need(not Path(smokes[0]['collection']).exists(), 'Git source removal left collection')
        validator.remove_environment(full, required=True)
        validator.report.update(status='passed-actual-git-fetch-checks', catalog_candidate_validated=False,
                                publication_performed=False, full_release_gate_replaced=False)
    except Exception as error:
        validator.report.update(status='failed', error=str(error))
        raise
    finally:
        validator.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--execute', action='store_true', help='fetch from the published default branch in a disposable install')
    parser.add_argument('--commit', type=commit, help='qualified repository commit for all six packages')
    parser.add_argument('--runtime', type=Path)
    parser.add_argument('--base-catalog', type=Path, help='staged standard dependency catalog for this released Racket/platform')
    parser.add_argument('--work', type=Path)
    args = parser.parse_args()
    if not args.execute:
        print(json_bytes(dict(sources=SOURCES, publication_performed=False, public_git_fetch_executed=False)).decode(), end='')
        return
    if not all((args.commit, args.runtime, args.base_catalog, args.work)):
        parser.error('--execute requires --commit, --runtime, --base-catalog and a new --work directory')
    execute(args)


if __name__ == '__main__': main()
