"""Каталог подбора RAVENOL → research/ravenol/katalog.json: только китайские марки, только электро и гибриды.
Это НЕ руководства завода: на Deepal S07 каталог разошёлся с руководством (редуктор 2 л против 1 л).
Запуск: python3 scripts/ravenol.py <папка кэша страниц>"""
import hashlib, html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
CACHE = sys.argv[1]; os.makedirs(CACHE, exist_ok=True)
B = 'https://podbor.ravenol.ru/1-cars'
BRANDS = '''135-dongfeng 787-forthing 791-mengshi 164-faw 58-besturn 189-geely 236-hongqi 270-jac 370-mg 440-roewe 47-baojun 579-wuling
735-haval 736-gac 739-omoda 781-jaecoo 744-jetour 747-weltmeister 748-livan 750-li 753-lynk--co 754-polestar 755-wey 760-seres 763-zeekr 770-rising 772-denza
776-GWM-Tank 777-huawei 785-avatr 789-leapmotor 794-PolarStone-Jishi-RoxStone-ExtremeStone 876-polestones-- 846-rox-motor 801-luxeed 803-nio- 807-venucia- 814-xpeng- 815-onvo-
818-hiphi- 825-IM%20Motors 832-hozon- 834-saic 840-evolute-- 847-stelato- 848-maextro- 857-ora 858-belgee- 860-Skywell 867-arcfox 871-jidu- 873-umo 881-eonyx- 885-esteo-
82-byd 94-changan 97-chery 484-smart 335-lotus 729-baic 734-exeed 609-foton 379-moskvich 820-jmev- 745-voyah 806-xiaomi-'''.split()
def get(u):
    p = os.path.join(CACHE, hashlib.md5(u.encode()).hexdigest())
    if os.path.exists(p): return open(p, encoding='utf8').read()
    for i in range(3):
        r = subprocess.run(['curl', '-sLf', '--compressed', '--max-time', '30', '-A', 'Mozilla/5.0', '--', u], capture_output=True)
        if r.returncode == 0 and r.stdout:
            t = r.stdout.decode('utf8', 'replace'); open(p, 'w', encoding='utf8').write(t); return t
        time.sleep(2 * (i + 1))
    print('НЕ ОТКРЫЛОСЬ', u, flush=True); return ''
tx = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def links(t, base): return sorted(set(re.findall(r'href="(' + re.escape(base) + r'/[^"/#?]+)"', t)))
def variant(a):
    u, brand = a; t = get(u)
    if not t: return None
    head = tx(t[t.find('<body'):t.find('aggregate_node_wrapp')])
    m = re.search(r'Модель (.+?) \((.*?)\), чтобы', head)
    fuel = re.search(r'Топливо:\s*(.+?)\s*(?:Привод|Узлы|Мощность|Объ|$)', head)
    title = re.search(r'<title>(.*?)</title>', t, re.S)
    e = {'url': u, 'brand': brand, 'title': tx(title[1]) if title else '', 'model': m[2] if m else '', 'fuel': fuel[1][:60] if fuel else '',
         'drive': (re.search(r'Привод:\s*(.+?)\s*Узлы', head) or [0, ''])[1][:60], 'years': (re.search(r'\bс (\d{4})(?: (?:по|до) (\d{4}))?', tx(title[1]) if title else '') or [''])[0], 'nodes': []}
    for b in t.split('<div class="aggregate_node_wrapp">')[1:]:
        n = re.search(r'aggregate_node_title">(.*?)</h4>', b, re.S)
        desc = re.search(r'aggregate_node_description_text">(.*?)</div>', b, re.S)
        prods = []
        for x in b.split('<div class="node_product_item ')[1:]:
            pn = re.search(r'<h4>(.*?)</h4>', x, re.S); pre = re.search(r'node_product_item_preview_text">(.*?)node_product_item_title_actions', x, re.S)
            prods.append({'n': tx(pn[1]) if pn else '', 'd': tx(pre[1])[:900] if pre else ''})
        e['nodes'].append({'name': tx(n[1]) if n else '', 'vol': tx(desc[1]) if desc else '', 'products': prods})
    return e
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex:
        bp = list(ex.map(lambda b: get(f'{B}/{b}'), BRANDS))
        models = [(l, b) for b, t in zip(BRANDS, bp) for l in links(t, f'{B}/{b}')]
        print('моделей', len(models), flush=True)
        mp = list(ex.map(lambda a: get(a[0]), models))
        var = [(l, b) for (u, b), t in zip(models, mp) for l in links(t, u)]
        print('версий', len(var), flush=True)
        out = [x for x in ex.map(variant, var) if x]
    import collections
    print(collections.Counter(x['fuel'] for x in out).most_common(20))
    keep = [x for x in out if re.search('лектр|ибрид', x['fuel'])]
    json.dump(keep, open(os.path.join(os.path.dirname(__file__), '../research/ravenol/katalog.json'), 'w'), ensure_ascii=False, indent=0)
    print('ГОТОВО: электро и гибриды', len(keep))
