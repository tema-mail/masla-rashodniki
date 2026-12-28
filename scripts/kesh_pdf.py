"""Докачка тяжёлых источников в кэш check_sources.py (руководства по 50–200 МБ). python3 scripts/kesh_pdf.py файлы.json"""
import hashlib, json, os, subprocess, sys, tempfile, urllib.parse
from concurrent.futures import ThreadPoolExecutor
C = os.path.join(tempfile.gettempdir(), 'masla-istochniki'); os.makedirs(C, exist_ok=True)
us = sorted({r['src'].split('#')[0] for f in sys.argv[1:] for m in json.load(open(f)) for r in m['rows'] if r.get('src')})
def go(u):
    q = urllib.parse.quote(u, safe=':/?&=%+,;@~()!*\'$'); p = os.path.join(C, hashlib.md5(q.encode()).hexdigest())
    if os.path.exists(p): return
    for ua in ('Mozilla/5.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36'):
        r = subprocess.run(['curl', '-sLf', '--max-time', '900', '--speed-limit', '1000', '--speed-time', '60', '-A', ua, '-o', p + '.t', '-w', '%{http_code} %{size_download} %{time_total}', '--', q], capture_output=True, text=True)
        if r.returncode == 0 and os.path.getsize(p + '.t') > 5000: os.rename(p + '.t', p); break
    print(r.returncode, r.stdout, u[:110], flush=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(go, us))
print('готово')
