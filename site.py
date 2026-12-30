"""İnternet sitesini üretir:  python site.py  ->  site/  (GitHub Pages'e olduğu gibi konur)
Sunucu gerekmez. Bütün adresler görelidir, alt klasörde de çalışır."""
import json, pathlib, shutil
K = pathlib.Path(__file__).parent
S = K / 'site'
shutil.rmtree(S, ignore_errors=True)
(S / 'icerik').mkdir(parents=True)
h = (K / 'web/index.html').read_text(encoding='utf-8')
for a, b in (('<html lang="tr">', '<html lang="tr" data-site>'), ('<title>', '<meta name="robots" content="noindex"><link rel="icon" href="data:,"><title>')):
    assert h.count(a) == 1
    h = h.replace(a, b)
(S / 'index.html').write_text(h, encoding='utf-8')
for ad in ('konular', 'testler'):
    v = json.loads((K / f'icerik/{ad}.json').read_text(encoding='utf-8'))
    (S / f'icerik/{ad}.json').write_text(json.dumps(v, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
(S / '.nojekyll').write_text('')
