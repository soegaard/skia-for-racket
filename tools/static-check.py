from repository_layout import source_path, library_root, documentation_root
# Optional Python 3 source/installer checks; not a Racket compiler.
from pathlib import Path
import re, subprocess, tempfile, shutil, zipfile, json, platform
import syntax_scan as mod
R=Path(__file__).resolve().parents[1]
# Source checks must not inspect generated/developer trees.  These names mirror
# the repository's ignored output/cache directories; in particular, an
# extracted delivery bundle under downloads/ is not part of the package source.
IGNORED_RACKET_TREES={'.git','compiled','doc','html','output','downloads','__pycache__'}
racket_files=[p for p in R.rglob('*.rkt') if not (set(p.relative_to(R).parts) & IGNORED_RACKET_TREES)]
errors=[mod.scan(p) for p in racket_files]; assert not any(errors), errors
# Small structural reader: sufficient for counting test-suite contents and
# recognizing top-level definitions, NOT a Racket reader or expander.
def sexps(text):
    toks=re.findall(r'#\\[^\s]|;[^\n]*|"(?:\\.|[^"\\])*"|[()\[\]{}]|[^\s()\[\]{}";]+', text)
    root=[]; stack=[root]
    for t in toks:
        if t.startswith(';'):continue
        if t in '([{': a=[];stack[-1].append(a);stack.append(a)
        elif t in ')]}':stack.pop()
        else:stack[-1].append(t)
    assert len(stack)==1
    return root
counts={}
for f,var in [('native-abi-pure-test.rkt','native-abi-pure-tests'),
              ('native-abi-native-test.rkt','native-abi-native-tests'),
              ('pure-test.rkt','pure-tests'),('lifetime-test.rkt','lifetime-tests'),('native-test.rkt','native-tests'),
              ('codec-pure-test.rkt','codec-pure-tests'),('codec-native-test.rkt','codec-native-tests'),
              ('pdf-pure-test.rkt','pdf-pure-tests'),('pdf-native-test.rkt','pdf-native-tests'),
              ('svg-pure-test.rkt','svg-pure-tests'),('svg-native-test.rkt','svg-native-tests'),
              ('output-pure-test.rkt','output-pure-tests'),('output-native-test.rkt','output-native-tests'),
              ('path-matrix-pure-test.rkt','path-matrix-pure-tests'),
              ('path-matrix-native-test.rkt','path-matrix-native-tests'),
              ('filter-graph-pure-test.rkt','filter-graph-pure-tests'),
              ('filter-graph-native-test.rkt','filter-graph-native-tests'),
              ('color-output-pure-test.rkt','color-output-pure-tests'),
              ('color-output-native-test.rkt','color-output-native-tests'),
              ('annotation-pure-test.rkt','annotation-pure-tests'),
              ('annotation-native-test.rkt','annotation-native-tests'),
              ('runtime-pure-test.rkt','runtime-pure-tests'),
              ('runtime-native-test.rkt','runtime-native-tests'),
              ('output-audit-pure-test.rkt','output-audit-pure-tests'),
              ('output-audit-native-test.rkt','output-audit-native-tests'),
              ('canvas-pure-test.rkt','canvas-pure-tests'),
              ('canvas-native-test.rkt','canvas-native-tests'),
              ('geometry-pure-test.rkt','geometry-pure-tests'),
              ('geometry-native-test.rkt','geometry-native-tests'),
              ('projective-pure-test.rkt','projective-pure-tests'),
              ('projective-native-test.rkt','projective-native-tests'),
              ('picture-pure-test.rkt','picture-pure-tests'),
              ('picture-native-test.rkt','picture-native-tests'),
              ('output-group-pure-test.rkt','output-group-pure-tests'),
              ('output-group-native-test.rkt','output-group-native-tests'),
              ('portable-pure-test.rkt','portable-pure-tests'),
              ('portable-native-test.rkt','portable-native-tests'),
              ('color-filter-pure-test.rkt','color-filter-pure-tests'),
              ('color-filter-native-test.rkt','color-filter-native-tests'),
              ('raster-buffer-pure-test.rkt','raster-buffer-pure-tests'),
              ('raster-buffer-native-test.rkt','raster-buffer-native-tests')]:
    ast=sexps((source_path(R, 'tests')/f).read_text())
    defs=[x for x in ast if isinstance(x,list) and len(x)>2 and x[:2]==['define',var]]
    assert len(defs)==1
    body=defs[0][2];assert body[0]=='test-suite'
    cases=body[2:]
    assert all(isinstance(t,list) and t and t[0]=='test-case' for t in cases),(f,cases[-1:])
    count=len(cases);counts[f]=count
    assert count==len(re.findall(r'\(test-case\s', (source_path(R, 'tests')/f).read_text()))
# Check that every explicitly exported core name has a definition or a
# struct-generated binding, or is the imported byte-limit parameter.
ast=sexps((source_path(R, 'private/core.rkt')).read_text()); defined={'current-skia-byte-limit'}; exports=[]
for f in ast:
    if not isinstance(f,list) or not f:continue
    if f[0]=='provide':exports+=f[1:]
    elif f[0] in ('define','define-syntax','define-syntax-rule'):
        defined.add(f[1][0] if isinstance(f[1],list) else f[1])
    elif f[0]=='struct':
        n=f[1];defined|={n,n+'?'}
        for field in f[2]:
            k=field[0] if isinstance(field,list) else field
            defined.add(n+'-'+k)
        if '#:constructor-name' in f:defined.add(f[f.index('#:constructor-name')+1])
assert not set(exports)-defined, sorted(set(exports)-defined)
def require_documented(module, names, text, document):
    missing=sorted(set(name for name in names if name not in text))
    assert not missing, f'{document}: missing exports from {module}: {", ".join(missing)}'

api=(R / 'docs/API.md').read_text()
require_documented('private/core.rkt', exports, api, 'docs/API.md')
# The common page layer is a separate public module with local definitions.
output_defined=set();output_exports=[]
for f in sexps((source_path(R, 'output.rkt')).read_text()):
    if not isinstance(f,list) or not f:continue
    if f[0]=='provide':output_exports+=f[1:]
    elif f[0] in ('define','define-syntax','define-syntax-rule'):
        output_defined.add(f[1][0] if isinstance(f[1],list) else f[1])
    elif f[0]=='struct':
        n=f[1];output_defined|={n,n+'?'}
        for field in f[2]:
            k=field[0] if isinstance(field,list) else field
            output_defined.add(n+'-'+k)
        if '#:constructor-name' in f:output_defined.add(f[f.index('#:constructor-name')+1])
assert not set(output_exports)-output_defined, sorted(set(output_exports)-output_defined)
require_documented('output.rkt', output_exports, api, 'docs/API.md')
# Pure matrix values and the private implementation's SAFE public exports.
# No binding from core's path-matrix-internals submodule is exported by main.
for module in ['pictures.rkt', 'projective-matrix.rkt', 'canvas-matrix.rkt', 'matrix.rkt', 'private/path-matrix.rkt', 'private/filter-graph.rkt', 'color-space.rkt', 'annotations.rkt', 'runtime-effects.rkt']:
    local=set(); public=[]
    for form in sexps((source_path(R, module)).read_text()):
        if not isinstance(form,list) or not form: continue
        if form[0]=='provide': public+=form[1:]
        elif form[0] in ('define','define-syntax','define-syntax-rule'):
            local.add(form[1][0] if isinstance(form[1],list) else form[1])
        elif form[0]=='struct':
            name=form[1]; local|={name,name+'?'}
            for field in form[2]:
                local.add(name+'-'+(field[0] if isinstance(field,list) else field))
            if '#:constructor-name' in form: local.add(form[form.index('#:constructor-name')+1])
    assert not set(public)-local, (module, sorted(set(public)-local))
    require_documented(module, public, api, 'docs/API.md')
subprocess.run(['bash','-n',str(R / 'tools/validate-path-matrix.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-filter-graphs.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-color-output.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-document-links.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-runtime-effects.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-output-audit.sh')],check=True)
# Audit modules contain deliberate re-exports and inherited exception structs.
# Check every named public binding against the API text; the Racket compiler
# validates the actual module/re-export bindings in the validation script.
for module in ['output-policy.rkt', 'output-audit.rkt', 'canvas-primitives.rkt', 'geometry-primitives.rkt']:
    for form in sexps((source_path(R, module)).read_text()):
        if isinstance(form,list) and form and form[0]=='provide':
            public=[x for x in form[1:] if isinstance(x,str)]
            require_documented(module, public, api, 'docs/API.md')
subprocess.run(['bash','-n',str(R / 'tools/validate-canvas-primitives.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-geometry-primitives.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-projective-matrices.sh')],check=True)
subprocess.run(['bash','-n',str(R / 'tools/validate-persistent-pictures.sh')],check=True)
# Portable drawing re-exports checked immutable plan values from its helper.
portable_api=(R / 'docs/PORTABLE-DRAWING.md').read_text()
for form in sexps((source_path(R, 'portable-drawing.rkt')).read_text()):
    if isinstance(form,list) and form and form[0]=='provide':
        public=[x for x in form[1:] if isinstance(x,str)]
        require_documented('portable-drawing.rkt', public, portable_api, 'docs/PORTABLE-DRAWING.md')
subprocess.run(['bash','-n',str(R / 'tools/validate-portable-drawing.sh')],check=True)
# CPU color-filter additions keep their detailed reference in a separate guide.
color_filter_api=(R / 'docs/CPU-COLOR-FILTERS.md').read_text()
for form in sexps((source_path(R, 'color-filters.rkt')).read_text()):
    if isinstance(form,list) and form and form[0]=='provide':
        public=[x for x in form[1:] if isinstance(x,str)]
        require_documented('color-filters.rkt', public, color_filter_api, 'docs/CPU-COLOR-FILTERS.md')
subprocess.run(['bash','-n',str(R / 'tools/validate-color-filters.sh')],check=True)
# Raster storage keeps its public ownership/borrow contract in its own guide.
raster_buffer_api=(R / 'docs/RASTER-BUFFERS.md').read_text()+(R / 'docs/INTEGER-PIXELS.md').read_text()+(R / 'docs/FLOAT-PIXELS.md').read_text()
for form in sexps((source_path(R, 'raster-buffers.rkt')).read_text()):
    if isinstance(form,list) and form and form[0]=='provide':
        public=[x for x in form[1:] if isinstance(x,str)]
        require_documented('raster-buffers.rkt', public, raster_buffer_api,
                           'docs/RASTER-BUFFERS.md + docs/INTEGER-PIXELS.md + docs/FLOAT-PIXELS.md')
subprocess.run(['bash','-n',str(R / 'tools/validate-raster-buffers.sh')],check=True)
# Check literal local module paths only inside require forms. Quoted .rkt
# strings used as data (for example collection-file-path arguments) are not
# source-relative dependencies, and (lib ...) / (planet ...) paths name
# collections rather than neighboring files.
def local_require_refs(form):
    if not isinstance(form,list) or not form:
        return []
    if form[0]=='require':
        refs=[]
        def walk(spec):
            if isinstance(spec,str):
                if len(spec)>=2 and spec[0]=='"' and spec[-1]=='"':
                    ref=spec[1:-1]
                    if ref.endswith('.rkt') and ' ' not in ref:
                        refs.append(ref)
            elif isinstance(spec,list) and spec:
                if spec[0] in ('lib','planet'):
                    return
                for item in spec[1:]:
                    walk(item)
        for spec in form[1:]:
            walk(spec)
        return refs
    refs=[]
    for item in form:
        if isinstance(item,list):
            refs.extend(local_require_refs(item))
    return refs
for f in racket_files:
    for ref in local_require_refs(sexps(f.read_text())):
        assert (f.parent/ref).exists(),(f,ref)
for shell in ['install-native.sh','install-harfbuzz.sh','audit-symbols.sh','audit-harfbuzz-symbols.sh']:
    subprocess.run(['bash','-n',str(R / 'tools'/shell)],check=True)
# Exercise installer in a separate temporary project with synthetic data.
# No fake shared library is created in the deliverable.
with tempfile.TemporaryDirectory(prefix='skia-installer-check-') as temp:
    t=Path(temp); project=t/'project with spaces'; (project/'tools').mkdir(parents=True)
    target=project/'tools/install-native.sh';shutil.copy2(R / 'tools/install-native.sh',target)
    (project/'private').mkdir()
    for name in ('native-default-version.txt', 'native-linux-arm64-version.txt'):
        shutil.copy2(source_path(R, 'private/'+name), project/'private'/name)
    if platform.system() == 'Darwin':
        pkg='SkiaSharp.NativeAssets.macOS'; rid='osx'; lib='libSkiaSharp.dylib'
    elif platform.system() == 'Linux' and platform.machine() in ('x86_64','aarch64','arm64'):
        pkg='SkiaSharp.NativeAssets.Linux'
        rid='linux-x64' if platform.machine() == 'x86_64' else 'linux-arm64'
        lib='libSkiaSharp.so'
    else:
        raise SystemExit('Installer smoke checks need macOS or supported Linux.')
    version = '3.119.4' if rid == 'linux-arm64' else '3.119.1'
    def archive(name,version=version,member=True,package=pkg):
        f=t/name
        with zipfile.ZipFile(f,'w') as z:
            z.writestr('native.nuspec',f'<package><metadata><id>{package}</id><version>{version}</version></metadata></package>')
            if member:z.writestr(f'runtimes/{rid}/native/{lib}',b'SYNTHETIC-INSTALLER-TEST-NOT-A-LIBRARY')
        return f
    def run(f):return subprocess.run(['bash',str(target),'--archive',str(f)],capture_output=True,text=True)
    good=run(archive('good package.nupkg'));assert good.returncode==0,good.stderr
    dest=project/'native'/rid/lib;original=dest.read_bytes()
    installed={'valid offline archive':good.returncode}
    for key,kwargs in [('wrong-version',{'version':'4.0.0'}),('wrong-package',{'package':'Different.Package'}),('missing-member',{'member':False})]:
        r=run(archive(key+'.nupkg',**kwargs));assert r.returncode!=0;assert dest.read_bytes()==original
        installed[key]='rejected; previous library preserved'
    assert not list((project/'native').glob('.install.*'))
    help=subprocess.run(['bash',str(target),'--help'],capture_output=True,text=True);assert help.returncode==0
    installed['help']='success'
# Exercise the HarfBuzz installer with the same create-only synthetic archive strategy.
with tempfile.TemporaryDirectory(prefix='harfbuzz-installer-check-') as temp:
    t=Path(temp); project=t/'project with spaces'; (project/'tools').mkdir(parents=True)
    target=project/'tools/install-harfbuzz.sh';shutil.copy2(R / 'tools/install-harfbuzz.sh',target)
    (project/'private').mkdir()
    shutil.copy2(source_path(R, 'private/harfbuzz-default-version.txt'),project/'private/harfbuzz-default-version.txt')
    if platform.system() == 'Darwin':
        hpkg='HarfBuzzSharp.NativeAssets.macOS'; hrid='osx'; hlib='libHarfBuzzSharp.dylib'
    elif platform.system() == 'Linux' and platform.machine() in ('x86_64','aarch64','arm64'):
        hpkg='HarfBuzzSharp.NativeAssets.Linux'
        hrid='linux-x64' if platform.machine() == 'x86_64' else 'linux-arm64'
        hlib='libHarfBuzzSharp.so'
    else:
        raise SystemExit('HarfBuzz installer smoke checks need macOS or supported Linux.')
    def harchive(name,version='8.3.1.2',member=True,package=hpkg):
        f=t/name
        with zipfile.ZipFile(f,'w') as z:
            z.writestr('native.nuspec',f'<package><metadata><id>{package}</id><version>{version}</version></metadata></package>')
            if member:z.writestr(f'runtimes/{hrid}/native/{hlib}',b'SYNTHETIC-HARFBUZZ-INSTALLER-TEST-NOT-A-LIBRARY')
        return f
    def hrun(f):return subprocess.run(['bash',str(target),'--archive',str(f)],capture_output=True,text=True)
    good=hrun(harchive('good package.nupkg'));assert good.returncode==0,good.stderr
    dest=project/'native'/hrid/hlib;original=dest.read_bytes()
    hinstalled={'valid offline archive':good.returncode}
    for key,kwargs in [('wrong-version',{'version':'9.0.0'}),('wrong-package',{'package':'Different.Package'}),('missing-member',{'member':False})]:
        r=hrun(harchive(key+'.nupkg',**kwargs));assert r.returncode!=0;assert dest.read_bytes()==original
        hinstalled[key]='rejected; previous library preserved'
    assert not list((project/'native').glob('.install-hb.*'))
    help=subprocess.run(['bash',str(target),'--help'],capture_output=True,text=True);assert help.returncode==0
    hinstalled['help']='success'

result={'racket_files_scanned':len(racket_files),'source_test_case_counts':counts,'core_exports_accounted_for':len(exports),'output_exports_accounted_for':len(output_exports),'local_module_paths':'exist','shell_syntax':'passed','installer_synthetic_tests':installed,'harfbuzz_installer_synthetic_tests':hinstalled,'racket_execution':'NOT RUN','live_skia_execution':'NOT RUN'}
print(json.dumps(result,indent=2))
