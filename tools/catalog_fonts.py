"""Separate shipped documentation fonts from the catalog CI fixture.

The generation-1 native package manifests embed the SHA-256 of the entire
original lock. Its documentation_fonts section remains the provenance source
for all four inputs, independent of which files ship with skia-doc.
"""
from native_packages import need, sha256

DOC_FONTS = ('NotoSans-Regular.ttf', 'NotoSansArabic-Regular.ttf', 'NotoSansHebrew-Regular.ttf')
CI_FONT = 'NotoSansCJKjp-Regular.otf'


def font_roles(lock):
    files = lock['documentation_fonts']['files']
    by_name = {f['filename']: f for f in files}
    need(len(files) == len(by_name) and set(by_name) == {*DOC_FONTS, CI_FONT},
         'unexpected or duplicate font in generation-1 lock')
    return [by_name[name] for name in DOC_FONTS], by_name[CI_FONT]


def verify_doc_archive(archive, lock):
    fonts, _ = font_roles(lock)
    expected = {'fonts/' + f['filename']: f for f in fonts}
    members = [name for name in archive.namelist() if name.lower().endswith(('.ttf', '.otf', '.ttc'))]
    need(sorted(members) == sorted(expected), 'unexpected documentation font inventory')
    for name, record in expected.items():
        need(archive.getinfo(name).file_size == record['size'] and
             sha256(archive.read(name)) == record['sha256'], 'documentation font differs: ' + name)


def verify_shapes(report, lock, *, require_ci):
    fonts, fixture = font_roles(lock)
    expected = {f['filename']: f['sha256'] for f in fonts}
    shapes = report.get('shapes', []) if isinstance(report, dict) else []
    need(len(shapes) == len(expected) and report.get('status') == 'passed' and
         {s.get('font'): s.get('font_sha256') for s in shapes} == expected,
         'documentation font coverage/provenance missing')
    if require_ci:
        extra = report.get('ci_cjk') or {}
        need(extra.get('font_sha256') == fixture['sha256'], 'CI Han/kana font provenance missing')
        shapes = [*shapes, extra]
    need(all(s.get('glyphs') and all(type(g) is int and g > 0 for g in s['glyphs'])
             and s.get('advance', 0) > 0 for s in shapes), 'missing or unpositioned glyphs')
