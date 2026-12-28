# Каталог RAVENOL (research/ravenol/katalog.json, снят ravenol.py) -> research/w3-ravenol.json
# Только то, чего нет в справочнике. Руководство всегда важнее: появилась карточка из руководства – модель вписать в HAVE.
import json, re, collections, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = json.load(open(f'{ROOT}/research/ravenol/katalog.json'))
BR = {'byd':'BYD','chery':'Chery','gac':'GAC','geely':'Geely','changan':'Changan','dongfeng':'Dongfeng','xpeng-':'Xpeng','exeed':'Exeed','leapmotor':'Leapmotor',
 'jac':'JAC','mg':'MG','roewe':'Roewe','baic':'BAIC','wey':'Wey','wuling':'Wuling','lynk--co':'Lynk & Co','voyah':'Voyah','zeekr':'Zeekr','denza':'Denza',
 'forthing':'Forthing','hongqi':'Hongqi','arcfox':'Arcfox','baojun':'Baojun','haval':'Haval','jetour':'Jetour','nio-':'Nio','IM%20Motors':'IM Motors',
 'hozon-':'Neta','livan':'Livan','ora':'Ora','evolute--':'Evolute','xiaomi-':'Xiaomi','luxeed':'Luxeed','smart':'Smart','hiphi-':'HiPhi','jidu-':'Ji Yue',
 'faw':'Bestune','weltmeister':'Weltmeister','polestar':'Polestar','onvo-':'Onvo','saic':'SAIC','Skywell':'Skyworth','lotus':'Lotus','rising':'Rising',
 'venucia-':'Venucia','stelato-':'Stelato','maextro-':'Maextro','moskvich':'Москвич','mengshi':'M-Hero','omoda':'Omoda','jaecoo':'Jaecoo','umo':'UMO','eonyx-':'Eonyx','jmev-':'JMEV',
 'GWM-Tank':'Tank','avatr':'Avatr'}
# уже есть в справочнике (таблица владельца или руководства) – по началу названия без пробелов и знаков
HAVE = {'BYD':['songplus','songmax','e2','yuanup','yuanplus','han','sealion07','songl','qinplus','tangev','seal','dolphin','tangdm','songpro','seagull','fangchengbaoleopard8','fangchengbaoleopard3','yangwangu8','yangwangu9','shark'],
 'Changan':['nevoqiyuana07','nevoqiyuanq07','qiyuanq05','qiyuana06','deepalshenlansl03','deepall07','deepalshenlang318','deepals05','deepalshenlans07','deepalshenlans7','deepalshenlans09','hunterk50','nevoqiyuanhunter'],
 'Denza':['z9'],'Evolute':['ispace','ipro','ijoy','isky'],'Exeed':['sterraetexlantixet','et8'],'Chery':['icar03','icarv23','icarv27','tiggo7pro'],
 'GAC':['aionyplus','trumpchis9','trumpchis7','trumpchigs8','m8trumpchi','trumpchie8','trumpchie9','aionhyperht','trumpchiemkoo'],
 'Geely':['galaxye8','ex5e5','monjaro','galaxym7','geomexingyuan','geometryc','galaxystarship7','jiyue'],'Hongqi':['hs9','eqm5','hs7'],'JAC':['m3'],
 'Leapmotor':['zerorunc11'],'Lynk & Co':['08','900','06','01','z20'],'MG':['4ev'],'SAIC':['mg4'],'Stelato':['s9'],'Tank':[''],'Avatr':['11','12','07','06'],
 'Weltmeister':['ex5','ex5z'],'Xiaomi':['su7','yu7','mx11'],'Zeekr':['001','007','009','x','7x','8x','9x'],'Voyah':[''],'Москвич':['3']}
EXACT = {('Geely','x'),('Zeekr','x'),('BYD','seal'),('BYD','han'),('BYD','dolphin'),('Lynk & Co','01'),('Evolute','ipro')}  # не по началу, а целиком
# бензин с 48 В, фургоны и такси, ошибки каталога
SKIP = re.compile(r'MHEV|BJ60 2\.0|Guoya|Rongguang|Kaicene|MINI CARD|MINI PICKUP|SMALL CARD|LEICHI|Toano|BYD D1 |E30X|V2 EV|Yttrium|KYC|Lantop|Farizon|Little Ant', re.I)
NAME = {'FangChengBao Titanium 7 / Tai 7':'Titanium 7 (Tai 7)','Fangchengbao Leopard Tai 3 / Titanium 3':'Titanium 3 (Tai 3)','Fangchengbao S / S GT':'Fangchengbao S / S GT','FangChengBao 9':'Fangchengbao 9',
 'Destroyer 05 / Quzhujian 05 / Chaser 05 / Chazor 05':'Chazor (Destroyer 05)','Xiaolong / Xiaolong MAX / Fierce Dragon / Fierce Dragon MAX / Ruge / Ruge MAX':'Xiaolong / Xiaolong Max','Raptor / Menglong':'Raptor (Menglong)',
 'F7 II / F7x, II / Shenshou / Divine Beast / Mythical Beast':'F7x (Shenshou)','Dargo / Dargo X / DaGou / Big Dog II / H7':'Dargo / H7','Jolion / Chulian / First Love':'Jolion','Chitu / Rabbit':'Chitu',
 'Shanhai T1 / T2 / Freedom / Freeman / Freedom 7X':'T1 / T2 C-DM (Shanhai)','Traveller C-DM':'T2 C-DM (Traveller)','Atlas II / Atlas Cool / Boyue L / Boyue Cool / Starray, FX11':'Atlas II (Boyue L)',
 'ATLAS / ATLAS L / Azkarra L / Boyue / Boyue Cool / Boyue L / Cityray, G426':'Atlas L / Cityray','Tugella / Xingyue S, FY11':'Tugella (Xingyue S)','Preface / Xingrui, FS11':'Preface','Galaxy Starshine 8 / Galaxy Starlight 8 / Galaxy Xingyao 8':'Galaxy Starshine 8',
 'Galaxy Starshine 6 / Starlight 6 / Galaxy Xingyao 6':'Galaxy Starshine 6','Lanshan / Blue Mountain':'Lanshan (Blue Mountain)','Mocca / Mocha / Coffee 01':'Coffee 01 (Mocca)','80 / Alpine':'80','Gaoshan / High Mountain':'Gaoshan',
 'Tiggo 7 Pro / Tiggo 7 Pro Plug-in Hybrid, T1E':'Tiggo 7 Pro PHEV','Explore 06 / Tansuo 06, TJ1':'Explore 06 (Tansuo 06)','i6 I/ i6 Max I, IP31':'i6 / i6 Max','ET5 / Skyworth ET5 / Elaris Beo / Imperium':'ET5','HT-i / Skyworth HT-i':'HT-i',
 'Alpha T1 / Arcfox T1 / Beta T1':'Alpha T1','M-Hero 917 / Mengshi 917':'M-Hero 917','Box / Nano 01 / Nammi 01':'Nammi 01 (Box)','Nammi 06 / Vigo / i-JOY II':'Nammi 06 (Vigo)','Nammi EX1 / NanoBox EV':'EX1 (Nano Box)',
 'Seal U DM-i':'Seal U DM-i','Tang L / Atto 8':'Tang L (Atto 8)','MX11':'YU7','03 / 03 GT / Funky Cat':'03 (Funky Cat)','RX / Yaoguang':'RX (Yaoguang)','Sterra ES / Exlantix ES':'Exlantix ES (Sterra ES)','LX / Zhuifeng':'LX (Zhuifeng)','VX / Lanyue':'VX (Lanyue)',
 'TRUMPCHI E9':'Trumpchi E9','AION V II':'Aion V II','ICar X25':'iCar X25','QIN L':'Qin L','QQ3, EV':'QQ3 EV','Emgrand GL, FE-5':'Emgrand GL','Geometry A, Pro':'Geometry A Pro','Dashing, X-1':'Dashing','LS6, I / II':'LS6','P7, II':'P7','Beijing BJ40 / BJ40 Plus, B40P':'BJ40 Plus','8 / Ruilan 8':'8','EL8':'EL8 (ES8)','HS3 / E-HS3':'HS3 / E-HS3','Yangwang U8L':'U8L','YangWang U7':'U7','Coffee 02 / Latte':'Coffee 02 (Latte)','Latte':'Coffee 02 (Latte)'}
norm = lambda s: re.sub(r'[^a-zа-я0-9]', '', s.lower())
num = lambda s: s.replace('.', ',')
# Сверка с руководствами 28.12.2026: дробные объёмы каталога близки к заводским (Zeekr 001 0,9 = 0,9; ДВС ±0,2–0,4 л),
# целые у антифриза, редукторов и коробок – заглушки; 2,5 у редукторов BYD – тоже (Seagull 0,55, Seal 1,7–2 по руководству)
def vol(n, stub):
    m = re.search(r'основной\)?: ([\d.,]+) л', n['vol']); f = re.search(r'фильтр\)?: ([\d.,]+) л', n['vol'])
    if m and stub == 'дробные' and not re.search(r'[.,]\d*[1-9]', m[1]): return ''
    if not m or float(m[1].replace(',', '.')) == 0 or m[1] in stub: return ''
    return num(m[1]) + ' л' + (f' + {num(f[1])} л на фильтр' if f and float(f[1].replace(",", ".")) > 0 else '')
def oils(n): return list(dict.fromkeys(re.sub(r'\s+', ' ', p['n']).strip() for p in n['products']))
def rows(x):
    out = []
    for n in x['nodes']:
        nm, o, pos = n['name'], oils(n), ''
        low = nm.lower()
        for k, v in (('передн', 'Передний'), ('задн', 'Задний')):
            if k in low: pos = v
        side = ' левый' if 'слева' in low else ' правый' if 'справа' in low else ''
        if not o: continue
        if 'тормоз' in low:
            cls = 'DOT 5.1' if any('5.1' in p for p in o) else 'DOT 4 LV' if any(re.search(r'DOT.?4 LV', p) for p in o) else 'DOT 4'
            r = {'name': 'Тормозная жидкость', 'oil': cls, 'vol': vol(n, ('1',))}
        elif 'охлажд' in low:
            what = 'батареи' if re.search('аккум|батар', low) else 'ДВС' if 'двигатель' in low and 'электро' not in low else 'электропривода' if re.search('электро|инверт|invert', low) else ''
            r = {'name': f'Охлаждающая жидкость {what}'.strip(), 'oil': 'Аналог: ' + o[0], 'vol': vol(n, 'дробные')}
        elif 'двигатель' in low and 'электро' not in low:
            sae = sorted({m for p in o for m in re.findall(r'\d+W-?\d+', p)})
            code = re.sub(r'OEM.*', '', nm[9:]).strip(' ()')
            r = {'name': 'Масло ДВС' + (f' ({code})' if re.search(r'\d', code) and len(code) < 30 else ''), 'oil': 'SAE ' + ' или '.join(sae) if sae else 'Аналог: ' + o[0], 'vol': vol(n, ())}
        elif 'раздат' in low: r = {'name': 'Раздаточная коробка', 'oil': 'Аналог: ' + o[0], 'vol': vol(n, ('1', '2'))}
        elif 'муфта' in low: r = {'name': 'Муфта полного привода', 'oil': 'Аналог: ' + o[0], 'vol': vol(n, ('1',))}
        elif 'коробка' in low and 'задний' not in low or low == 'dht': r = {'name': 'Гибридная коробка' if 'гибрид' in x['fuel'] else 'Передний редуктор', 'oil': 'Аналог: ' + o[0], 'vol': vol(n, ('1', '2'))}
        elif re.search('дифф|электропривод|редуктор|односкорост|мост', low) or not low:
            r = {'name': (f'{pos} редуктор' if pos else 'Редуктор') + side, 'oil': 'Аналог: ' + o[0], 'vol': vol(n, ('1', '2', '1.01', '1.02', '1.03', '1.04', '2.01', '2.02') + (('2.5',) if 'byd' in x['brand'] else ()))}
        else: continue
        r = {k: v for k, v in r.items() if v}; r['src'] = x['url']
        if not any(q['name'] == r['name'] and q['oil'] == r['oil'] and q.get('vol') == r.get('vol') for q in out): out.append(r)
    return out
def year(x):
    y = [int(a) for a in re.findall(r'(?:19|20)\d\d', x['years'])]
    if not y: return None
    return (y[0], y[1] if 'по' in x['years'] and len(y) > 1 else None)
# Карточки из руководств (w1-*, w2-*, w4-*) главнее: та же модель и тот же тип (электро / гибрид) из каталога не берётся
import glob
STEM = lambda s: re.sub(r'(phev|hev|dmi|dmp|cdm|reev|erev|emp|emi|shs|csh|ev|touring|hybrid|hi4t)+$', '', norm(re.sub(r'\(.*?\)', '', s)).replace('sealion', 'sl')) or norm(s)
NUL = lambda k: re.sub(r'(?<=[a-z])0(?=\d)', '', k)  # Seal 06 = Seal 6
RUK = set()
for f in glob.glob(f'{ROOT}/research/w[124]-*.json'):
    for m in json.load(open(f)):
        t = 'Г' if re.search(r'гибрид|PHEV|HEV|EREV|REEV|DM-i', m.get('sub', '') + m['model'], re.I) else 'Э'
        for a in [m['model'], *m['model'].split('/'), *re.findall(r'\(([^)]*)\)', m['model'])]: RUK.add((norm(m['brand']), NUL(STEM(a)), t))
def iz_rukovodstva(B, model, gibrid):
    m = re.sub(r',\s*[A-Z0-9]{2,6}$|\bII?I?$', '', model)
    return any((norm(B), NUL(STEM(a)), 'Г' if gibrid else 'Э') in RUK for a in [m, NAME.get(model, m), *m.split('/')])
G = collections.OrderedDict(); why = collections.Counter(); zam = set()
for x in D:
    b = x['brand'].split('-', 1)[1]
    if b not in BR: why['марка уже есть или не берём: ' + b] += 1; continue
    B, y, t = BR[b], year(x), x['title'][10:].split(' Моторное')[0]
    if not y or (y[1] or 9999) < 2023 or y[0] < 2020: why['старые'] += 1; continue
    if SKIP.search(t): why['48 В, фургоны'] += 1; continue
    k = norm(x['model'])
    if any((k == h if (B, h) in EXACT or len(h) == 1 and h else k.startswith(h)) for h in HAVE.get(B, [])): why['уже есть'] += 1; continue
    if iz_rukovodstva(B, x['model'], 'гибрид' in x['fuel']): why['есть из руководства'] += 1; zam.add(f"{B} {x['model']}"); continue
    rr = rows(x)
    if not any(re.search('ДВС|редуктор|коробка', r['name']) and 'Охл' not in r['name'] for r in rr): why['нет узлов'] += 1; continue
    kind = 'Гибрид' if 'гибрид' in x['fuel'] else 'Электро'
    if kind == 'Гибрид': kind += ' ' + next((v for p, v in (('E?REV|REEV', 'EREV'), ('PHEV|DM|EM-[iP]|Plug', 'PHEV'), ('HEV', 'HEV')) if re.search(p, t)), '')
    drive = 'полный привод' if re.search(r'AWD|4WD', t) and '2WD' not in t else 'передний привод' if 'FWD' in t else 'задний привод' if 'RWD' in t else ''
    name = NAME.get(x['model']) or re.sub(r',\s*[A-Z0-9]{2,6}$', '', re.sub(r'^(?:Kaicene|FangChengBao|Fangchengbao|Yangwang|YangWang|Zero Run) ', '', x['model'])).strip()
    name = re.sub(rf'^(?:{re.escape(B)}) (?=\S)', '', name)  # «Neta Neta X» -> «X»
    bb = 'Yangwang' if re.match('yangwang', x['model'], re.I) else 'Leopard' if re.match('fangchengbao', x['model'], re.I) else B
    sig = json.dumps([[r['name'], r['oil'], r.get('vol', '')] for r in sorted(rr, key=lambda r: r['name'])], ensure_ascii=False)
    G.setdefault((bb, name, kind.strip(), sig), []).append((x, y, drive, rr, t))
out, pusto = [], set()
for (b, name, kind, _), v in G.items():
    y0, ends = min(a[1][0] for a in v), [a[1][1] for a in v]
    dr = sorted({a[2] for a in v if a[2]})
    kwh = sorted({num(k) for a in v for k in re.findall(r'(\d+(?:\.\d+)?)\s*(?:кВч|kWh|кВт·ч)', a[4])}, key=lambda s: float(s.replace(',', '.')))
    sub = ', '.join(p for p in (kind, dr[0] if len(dr) == 1 else '', (' / '.join(kwh) + ' кВт·ч') if kwh and len(kwh) < 6 else '', f"{y0}–{'' if None in ends else max(ends)}") if p)
    if not any(r.get('vol') for r in v[0][3]): why['ни одной цифры'] += 1; pusto.add(f'{b} {name}'); continue
    out.append({'brand': b, 'model': name, 'sub': sub, 'note': 'Источник – каталог подбора RAVENOL, не руководство завода. Прочерк в объёме: в каталоге стоит круглая заглушка, лить по уровню.', 'rows': v[0][3]})
json.dump(out, open(f'{ROOT}/research/w3-ravenol.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sorted(pusto), open(f'{ROOT}/research/ravenol/bez-tsifr.json', 'w'), ensure_ascii=False, indent=0)
print('карточек', len(out), 'моделей', len({(m['brand'], m['model']) for m in out}), 'строк', sum(len(m['rows']) for m in out)); print(dict(why))
print('уступили руководствам:', '; '.join(sorted(zam)))
