"""Сверка собранных строк с источниками: открывается ли src и есть ли там цитата (quote).
Запуск: python scripts/check_sources.py research/w1-a.json …  Нужен pymupdf (для PDF).
Статусы: ОК – цитата найдена; ЧИСЛА – цитаты нет, но все числа объёма на странице есть; НЕТ – не найдено; НЕДОСТУПНО – страница не открылась или пустая (JS)."""
import collections, hashlib, html, json, os, re, tempfile, subprocess, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor

CACHE = os.path.join(tempfile.gettempdir(), 'masla-istochniki')
norm = lambda s: re.sub(r'[^0-9a-zа-яё\u4e00-\u9fff]', '', html.unescape(s).lower())
nums = lambda s: set(re.findall(r'\d+(?:\.\d+)?', (s or '').replace(',', '.')))

def fetch(u):
    try:
        q = urllib.parse.quote(u.split('#')[0], safe=':/?&=%+,;@~()!*\'$')
        if not q.startswith('http'): raise ValueError('не ссылка')
        os.makedirs(CACHE, exist_ok=True)
        c = os.path.join(CACHE, hashlib.md5(q.encode()).hexdigest())
        if os.path.exists(c): b = open(c, 'rb').read()
        else:
            b = b''
            for ua in ('Mozilla/5.0', 'curl/8.7.1', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36'):
                x = subprocess.run(['curl', '-sLf', '--compressed', '--max-time', '50', '--max-filesize', '120000000', '-A', ua, '--', q], capture_output=True)
                if x.returncode == 0 and len(x.stdout) > len(b): b = x.stdout
                if b[:4] == b'%PDF' or len(b) > 30000: break
            if not b: raise ValueError('curl: пусто')
            open(c, 'wb').write(b)
        if b[:4] == b'%PDF':
            import pymupdf
            return ' '.join(p.get_text() for p in pymupdf.open(stream=b, filetype='pdf'))
        m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
        t = b.decode(m[1].decode() if m else 'utf8', 'replace')
        return re.sub(r'<[^>]+>', ' ', t)  # скрипты оставляем: данные бывают в JSON внутри страницы
    except Exception as e:
        return e

def status(row, t):
    if isinstance(t, Exception): return 'НЕДОСТУПНО', type(t).__name__ + ' ' + str(t)[:60]
    if len(norm(t)) < 400: return 'НЕДОСТУПНО', 'пустая страница'
    q = norm(row.get('quote', ''))
    if q and q in norm(t): return 'ОК', ''
    # таблица могла прочитаться в другом порядке: ищем слова и числа цитаты поштучно
    w = {x for x in re.findall(r'\d+(?:\.\d+)?|[a-zа-яё]{3,}|[\u4e00-\u9fff]{2,}', html.unescape(row.get('quote', '')).lower().replace(',', '.'))}
    low = html.unescape(t).lower().replace(',', '.')
    if len(w) >= 3 and sum(x in low for x in w) / len(w) >= .9: return 'ОК', ''
    n = nums(row.get('vol'))
    if n and n <= nums(t): return 'ЧИСЛА', ''
    return 'НЕТ', ''

if __name__ == '__main__':
    rows = [(f, m, r) for f in sys.argv[1:] for m in json.load(open(f)) for r in m['rows']]
    urls = sorted({r['src'] for _, _, r in rows if r.get('src')})
    with ThreadPoolExecutor(8) as ex: text = dict(zip(urls, ex.map(fetch, urls)))
    c = collections.Counter()
    for f, m, r in rows:
        st, why = status(r, text[r['src']]) if r.get('src') else ('НЕТ', 'нет src')
        c[st] += 1
        if st != 'ОК': print(st, '|', m['brand'], m['model'], '|', r['name'], '|', r.get('vol', ''), '|', (r.get('quote') or '')[:90], '|', r.get('src'), why)
    print(dict(c), 'источников', len(urls))
