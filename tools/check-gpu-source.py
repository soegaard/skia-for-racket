#!/usr/bin/env python3
"""Conservative source-structure checks; NOT Racket expansion or execution."""
from __future__ import annotations
from repository_layout import source_path, library_roots
import argparse
import json
import pathlib
import re

class String(str):
    pass

def read_forms(text: str):
    tokens = []
    i = 0
    while i < len(text):
        c = text[i]
        if c.isspace():
            i += 1; continue
        if text.startswith('#lang ', i):
            n = text.find('\n', i); i = len(text) if n < 0 else n + 1; continue
        if c == ';':
            n = text.find('\n', i); i = len(text) if n < 0 else n + 1; continue
        if text.startswith('#|', i):
            depth = 1; i += 2
            while depth and i < len(text):
                if text.startswith('#|', i): depth += 1; i += 2
                elif text.startswith('|#', i): depth -= 1; i += 2
                else: i += 1
            if depth: raise ValueError('unterminated block comment')
            continue
        if text.startswith('#;', i): tokens.append('#;'); i += 2; continue
        # Racket here strings are reader-level string values. The source
        # checker is intentionally not a complete Racket reader, but GPU
        # examples use #<<TAG for SkSL programs, whose parentheses and
        # semicolons must not be tokenized as Racket syntax.
        if text.startswith('#<<', i):
            opener_end = text.find('\n', i + 3)
            if opener_end < 0: raise ValueError('unterminated here-string opener')
            delimiter = text[i + 3:opener_end]
            if not delimiter: raise ValueError('empty here-string delimiter')
            content_start = opener_end + 1
            line_start = content_start
            while True:
                line_end = text.find('\n', line_start)
                if line_end < 0: line_end = len(text)
                if text[line_start:line_end] == delimiter:
                    tokens.append(String(text[content_start:line_start]))
                    i = line_end + (1 if line_end < len(text) else 0)
                    break
                if line_end == len(text):
                    raise ValueError(f'unterminated here-string {delimiter!r}')
                line_start = line_end + 1
            continue
        if text.startswith('#\\', i):
            start = i; i += 2
            if i == len(text): raise ValueError('unfinished character literal')
            i += 1
            while i < len(text) and not text[i].isspace() and text[i] not in '()[]{}': i += 1
            tokens.append(text[start:i]); continue
        prefix = re.match(r'(?:#(?:px|rx)?#?)?"', text[i:])
        if prefix:
            start = i; i += len(prefix.group())
            while i < len(text):
                if text[i] == '\\': i += 2
                elif text[i] == '"': i += 1; break
                else: i += 1
            else: raise ValueError('unterminated string')
            tokens.append(String(text[start:i])); continue
        if c in '()[]{}': tokens.append(c); i += 1; continue
        if c in "'`": tokens.append(c); i += 1; continue
        if c == ',':
            token = ',@' if text.startswith(',@', i) else ','
            tokens.append(token); i += len(token); continue
        start = i
        while i < len(text) and not text[i].isspace() and text[i] not in '()[]{};"': i += 1
        if start == i: raise ValueError(f'unrecognized reader input at {i}')
        tokens.append(text[start:i])
    index = 0
    def form():
        nonlocal index
        if index >= len(tokens): raise ValueError('unexpected EOF')
        token = tokens[index]; index += 1
        if isinstance(token, String): return token
        if token == '#;':
            form()
            return form() if index < len(tokens) else None
        if token in ("'", '`', ',', ',@'):
            return [{"'": 'quote', '`': 'quasiquote', ',': 'unquote', ',@': 'unquote-splicing'}[token], form()]
        if token in ('(', '[', '{'):
            end = {'(': ')', '[': ']', '{': '}'}[token]
            result = []
            while index < len(tokens) and tokens[index] != end:
                result.append(form())
            if index == len(tokens): raise ValueError(f'unclosed {token}')
            index += 1
            return result
        if token in (')', ']', '}'): raise ValueError(f'unexpected closing delimiter {token} near token {index}')
        return token
    forms = []
    while index < len(tokens): forms.append(form())
    return forms

def check(root: pathlib.Path, *, require_integration=False):
    libraries = library_roots(root)
    patterns = ('gpu*.rkt', 'private/gpu*.rkt', 'private/native-platform.rkt',
                'private/output-executor.rkt', 'output-groups.rkt', 'private/audit-trace.rkt',
                'private/lifetime.rkt', 'tests/gpu*.rkt', 'tools/gpu*.rkt', 'examples/gpu*.rkt')
    files = sorted({path for library in libraries for pattern in patterns for path in library.glob(pattern)} |
                   set((root / 'tools').glob('gpu*.rkt')))
    if not all(source_path(root, name).is_file() for name in ('gpu.rkt', 'private/gpu-native.rkt')):
        raise ValueError('GPU source collection root is missing')
    results = {}
    for file in files:
        try:
            forms = read_forms(file.read_text())
        except ValueError as exc:
            raise ValueError(f'{file.relative_to(root)}: {exc}') from exc
        def arities(form):
            if not isinstance(form, list) or not form:
                return
            if form[0] in ('quote', 'quasiquote'):
                return
            if form[0] in ('if', 'set!') and len(form) != {'if':4, 'set!':3}[form[0]]:
                raise ValueError(f'{file}: malformed {form[0]} form')
            if form[0] == 'define' and len(form) > 1 and isinstance(form[1], str) and len(form) != 3:
                raise ValueError(f'{file}: malformed value definition {form[1]}')
            for child in form:
                arities(child)
        for form in forms:
            arities(form)
        results[file.relative_to(root).as_posix()] = len(forms)
    def suite_cases(path, name, *, factory=False):
        source = (source_path(root, path)).read_text()
        forms = read_forms(source)
        definitions = [f for f in forms if isinstance(f,list) and len(f)>=3 and f[0]=='define'
                       and ((isinstance(f[1],list) and f[1] and f[1][0]==name) if factory else f[1]==name)]
        if len(definitions)!=1: raise ValueError(f'{path}: missing or duplicate suite definition')
        definition = definitions[0]
        suites = [f for f in definition[2:] if isinstance(f,list) and f and f[0]=='test-suite']
        if len(suites)!=1 or definition[-1] is not suites[0]:
            raise ValueError(f'{path}: suite must be the final returned value')
        if not factory and len(definition)!=3: raise ValueError(f'{path}: extra suite expressions')
        cases = suites[0][2:]
        if not all(isinstance(c,list) and c and c[0]=='test-case' for c in cases):
            raise ValueError(f'{path}: non-test-case at suite level')
        if len(re.findall(r'\(test-case\b',source))!=len(cases):
            raise ValueError(f'{path}: test case escaped its executable suite')
        return len(cases)
    counts = {
        'foundation_pure':suite_cases('tests/gpu-pure-test.rkt','gpu-pure-tests'),
        'surface_pure':suite_cases('tests/gpu-surface-pure-test.rkt','gpu-surface-pure-tests'),
        'surface_live':suite_cases('tests/gpu-surface-native-test.rkt','make-gpu-surface-native-tests',factory=True),
        'image_pure':suite_cases('tests/gpu-image-pure-test.rkt','gpu-image-pure-tests'),
        'image_live':suite_cases('tests/gpu-image-native-test.rkt','make-gpu-image-native-tests',factory=True),
        'metal_pure':suite_cases('tests/gpu-metal-pure-test.rkt','gpu-metal-pure-tests'),
        'metal_live':suite_cases('tests/gpu-metal-native-test.rkt','make-gpu-metal-native-tests',factory=True),
        'cross_backend_live':suite_cases('tests/gpu-cross-backend-native-test.rkt','make-gpu-cross-backend-native-tests',factory=True),
        'presenter_pure':suite_cases('tests/gpu-presenter-pure-test.rkt','gpu-presenter-pure-tests'),
        'presenter_live':suite_cases('tests/gpu-presenter-native-test.rkt','make-gpu-presenter-native-tests',factory=True),
        'egl_pure':suite_cases('tests/gpu-egl-pure-test.rkt','gpu-egl-pure-tests'),
        'egl_live':suite_cases('tests/gpu-egl-native-test.rkt','make-gpu-egl-native-tests',factory=True),
        'interop_live':suite_cases('tests/gpu-gl-interop-native-test.rkt','make-gpu-gl-interop-native-tests',factory=True),
        'output_pure':suite_cases('tests/gpu-output-pure-test.rkt','gpu-output-pure-tests'),
        'output_live':suite_cases('tests/gpu-output-native-test.rkt','make-gpu-output-native-tests',factory=True),
        'cache_pure':suite_cases('tests/gpu-cache-pure-test.rkt','gpu-cache-pure-tests'),
        'performance_pure':suite_cases('tests/gpu-performance-pure-test.rkt','gpu-performance-pure-tests'),
        'cache_live':suite_cases('tests/gpu-cache-native-test.rkt','make-gpu-cache-native-tests',factory=True)}
    count = counts['cache_live']
    if f'(define gpu-cache-native-test-count {count})' not in (source_path(root, 'tests/gpu-cache-native-test.rkt')).read_text():
        raise ValueError('Cache native coverage mismatch')
    if f'NATIVE_CACHE_CASES = {count}' not in (root / 'tools/inspect-gpu-performance.py').read_text():
        raise ValueError('Performance inspector native coverage mismatch')
    count = counts['output_live']
    if f'(define gpu-output-native-test-count {count})' not in (source_path(root, 'tests/gpu-output-native-test.rkt')).read_text():
        raise ValueError('GPU output doctor coverage mismatch')
    if f'NATIVE_TEST_CASES = {count}' not in (root / 'tools/inspect-gpu-output.py').read_text():
        raise ValueError('GPU output inspector coverage mismatch')
    for key, name, constant in [('egl_live','egl','EGL_NATIVE_CASES'),
                                ('interop_live','gl-interop','INTEROP_NATIVE_CASES')]:
        n = counts[key]
        if f'(define gpu-{name}-native-test-count {n})' not in (source_path(root, f'tests/gpu-{name}-native-test.rkt')).read_text():
            raise ValueError(f'{name}: wrong advertised native suite coverage')
        if f'{constant} = {n}' not in (root / 'tools/inspect-gpu-headless.py').read_text():
            raise ValueError(f'{name}: inspector coverage mismatch')
    for key, name, constant in [('metal_live','metal','METAL_NATIVE_CASES'),
                                ('cross_backend_live','cross-backend','CROSS_NATIVE_CASES')]:
        n = counts[key]
        if f'(define gpu-{name}-native-test-count {n})' not in (source_path(root, f'tests/gpu-{name}-native-test.rkt')).read_text():
            raise ValueError(f'{name}: source suite coverage disagrees with doctor count')
        if f'{constant} = {n}' not in (root / 'tools/inspect-gpu-parity.py').read_text():
            raise ValueError(f'{name}: inspector coverage disagrees with executable source')
    count = counts['image_live']
    if f'(define gpu-image-native-test-count {count})' not in (source_path(root, 'tests/gpu-image-native-test.rkt')).read_text():
        raise ValueError('GPU image native suite count differs from the doctor advertisement')
    if f'NATIVE_TEST_CASES = {count}' not in (root / 'tools/inspect-gpu-images.py').read_text():
        raise ValueError('GPU image inspector expects different suite coverage')
    count = counts['presenter_live']
    if f'(define gpu-presenter-native-test-count {count})' not in (source_path(root, 'tests/gpu-presenter-native-test.rkt')).read_text():
        raise ValueError('Presenter doctor coverage differs from executable source suite')
    if f'NATIVE_TEST_CASES = {count}' not in (root / 'tools/inspect-gpu-presentation.py').read_text():
        raise ValueError('Presenter inspector coverage differs from executable source suite')
    public = (source_path(root, 'gpu.rkt')).read_text()
    if re.search(r'\(require[^)]*racket/gui',public,re.S):
        raise ValueError('GUI dependency leaked into optional GPU module')
    if 'sk_surface_new_render_target' not in (source_path(root, 'private/gpu-smoke.rkt')).read_text():
        raise ValueError('foundation probe lost its real GPU constructor')
    for module, guide in (('private/gpu-surfaces.rkt','GPU-OFFSCREEN.md'),
                          ('private/gpu-images.rkt','GPU-IMAGES.md'),
                          ('private/gpu-presenter.rkt','GPU-PRESENTATION.md'),
                          ('gpu-egl.rkt','GPU-EGL.md'),
                          ('gpu-gl-interop.rkt','GPU-INTEROP.md'),
                          ('gpu-output.rkt','GPU-OUTPUT.md'),
                          ('private/gpu-cache.rkt','GPU-CACHE.md')):
        forms = read_forms((source_path(root, module)).read_text())
        names = [n for f in forms if isinstance(f,list) and f and f[0]=='provide' for n in f[1:] if isinstance(n,str)]
        doc = (root / 'docs'/guide).read_text()
        if any(n not in doc for n in names): raise ValueError(f'{module}: undocumented public binding')
    integration = {}
    for path, required in {
        'private/core.rkt':['struct gpu-surface surface','struct gpu-canvas canvas',
                            'domain-check-lease!','require-cpu-surface',
                            'surface-backend','canvas-execution-backend',
                            "[(gpu-surface? owner) 'gpu]",
                            "module* gpu-image-internals", "call-with-owned-canvas", "owned-clear-recording-affinity!"],
        'private/lifetime.rkt':['domain-resource?','resource-pointer','domain-resource-close!',
                                'new-gpu-owned','lifetime-native-call','setter-slots','getter-slots'],
        'private/native.rkt':['lifetime-native-call'],
        'raster-buffers.rkt':['call-with-pixmap-write-staging','module* image-operation-internals'],
        'run-tests.rkt':['tests/gpu-surface-pure-test.rkt','(run-tests gpu-surface-pure-tests)',
                         'tests/gpu-image-pure-test.rkt','(run-tests gpu-image-pure-tests)',
                         'tests/gpu-metal-pure-test.rkt','(run-tests gpu-metal-pure-tests)',
                         'tests/gpu-presenter-pure-test.rkt','(run-tests gpu-presenter-pure-tests)',
                         'tests/gpu-egl-pure-test.rkt','(run-tests gpu-egl-pure-tests)',
                         'tests/gpu-output-pure-test.rkt','(run-tests gpu-output-pure-tests)',
                         'tests/gpu-cache-pure-test.rkt','(run-tests gpu-cache-pure-tests)',
                         'tests/gpu-performance-pure-test.rkt','(run-tests gpu-performance-pure-tests)'],
        'docs/API.md':['surface-backend','canvas-execution-backend'],
    }.items():
        file = source_path(root, path)
        if not file.exists():
            if require_integration: raise ValueError(f'missing full-repository integration file: {path}')
            integration[path] = 'not present in source-only bundle'
            continue
        text = file.read_text()
        if any(term not in text for term in required): raise ValueError(f'{path}: missing integration guard/export')
        integration[path] = 'source markers present (not Racket expansion)'
    return {'racket_source_structure':results, 'gpu_source_cases':counts,
            'integration_source_checks':integration,
            'racket_expansion_executed':False, 'rackunit_executed':False,
            'native_gpu_executed':False}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    parser.add_argument('--require-integration',action='store_true')
    args = parser.parse_args()
    print(json.dumps(check(args.root,require_integration=args.require_integration),indent=2))
