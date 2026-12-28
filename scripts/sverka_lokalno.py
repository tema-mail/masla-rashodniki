"""Сверка с уже скачанными PDF, когда сайт тяжёлый: цитата и числа должны найтись на ОДНОЙ странице одного из файлов.
python3 scripts/sverka_lokalno.py <папка с PDF> research/w4-g.json …"""
import glob, html, json, re, sys
from concurrent.futures import ProcessPoolExecutor
N = lambda s: set(re.findall(r'\d+(?:\.\d+)?', s.replace(',', '.')))
def pages(p):
    try:
        import pymupdf
        return p, [html.unescape(x.get_text()).lower().replace(',', '.') for x in pymupdf.open(p)]
    except Exception: return p, []
if __name__ == '__main__':
    fs = [p for p in glob.glob(sys.argv[1] + '/**/*.pdf', recursive=True)]
    with ProcessPoolExecutor(4) as ex: P = [(f, i + 1, t, N(t)) for f, ts in ex.map(pages, fs) for i, t in enumerate(ts) if re.search(r'\d', t)]
    print('файлов', len(fs), 'страниц', len(P)); ok = bad = 0
    for f in sys.argv[2:]:
        for m in json.load(open(f)):
            for r in m['rows']:
                q = r.get('quote', ''); w = {x for x in re.findall(r'[a-zа-яёàèéíóúñ]{3,}', q.lower())}; n = N(q)
                b = max(((len(n & k) / max(1, len(n)) + sum(x in t for x in w) / max(1, len(w)), fn, i) for fn, i, t, k in P), default=(0, '', 0))
                if b[0] >= 1.8: ok += 1
                else: bad += 1; print('??', m['brand'], m['model'], '|', r['name'], '|', r.get('vol'), '|', q[:90], '|', round(b[0], 2), b[1].split('/')[-1], b[2])
    print('подтверждено', ok, 'не найдено', bad)
