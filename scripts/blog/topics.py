# Builds /workspace/srew-blog-topics/topics.json from topics.txt + Ubersuggest India keyword pool.
import json, re, math, os
SRC = '/workspace/srew-blog-topics'
L = open(f'{SRC}/topics.txt').read().split('\n')
CATS = ['Buyer Guides', 'Costs & ROI', 'Engineering Deep-Dives', 'Maintenance & Wear Parts', 'Industry Applications',
        'Comparisons', 'Regional Guides', 'Case Studies & Worked Examples', 'Site, Safety & Compliance', 'Future Tech & Sustainability']
cats = []; cur = None
for l in L[3:]:
    if l.startswith('Category '): cur = []; cats.append(cur); continue
    if l.startswith('Daily 10-Article'): break
    if cur is not None and l.strip(): cur.append(l.strip())
KW = json.load(open(f'{SRC}/kw/ubersuggest_in.json'))
# family: (regex, fit, products, kw-terms)
FAM = [
 ('rmc', r'\brmc\b|batching|ready[- ]mix|concrete mixer|transit mixer|twin[- ]shaft|planetary|slump|cold joint|concrete|skip hoist|admixture|ice flaker|chiller|precast|cu\.?m/hr', 'outside',
  ['silo-storage-systems', 'belt-conveyor-manufacturer', 'vsi-crusher-m-sand', 'control-panel-automation']),
 ('blower', r'roots blower|blowers?\b|aeration|fluidi[sz]', 'outside', ['silo-storage-systems', 'belt-conveyor-manufacturer']),
 ('logwasher', r'log washer|thickener|filter press|\bzld\b|attrition', 'outside', ['sand-washing-machine', 'fine-sand-recycling-machine', 'dewatering-screen']),
 ('mortar', r'dry[- ]mix|mortar|tile adhesive', 'partial', ['sand-dryer-manufacturer', 'silo-storage-systems', 'belt-conveyor-manufacturer', 'vibrating-screen-manufacturer']),
 ('dryer', r'dryer|drying|moisture', 'core', ['sand-dryer-manufacturer', 'silo-storage-systems', 'belt-conveyor-manufacturer']),
 ('silica', r'silica|foundry|glass[- ]grade', 'partial', ['sand-washing-machine', 'sand-dryer-manufacturer', 'vibrating-screen-manufacturer']),
 ('hydrocyclone', r'hydrocyclone|cyclone|classification|fines recovery|silt|wash water|fines', 'core', ['sand-washing-machine', 'fine-sand-recycling-machine', 'dewatering-screen']),
 ('dewater', r'dewatering', 'core', ['dewatering-screen', 'sand-washing-machine', 'fine-sand-recycling-machine']),
 ('washing', r'sand wash|washer|washing|bucket wheel', 'core', ['sand-washing-machine', 'series-sand-washer', 'dewatering-screen']),
 ('screw', r'screw conveyor', 'core', ['belt-conveyor-manufacturer', 'silo-storage-systems']),
 ('silo', r'\bsilos?\b', 'core', ['silo-storage-systems', 'belt-conveyor-manufacturer']),
 ('vsi', r'\bvsi\b|sand mak|m-sand|msand|manufactured sand', 'core', ['vsi-crusher-m-sand', 'sand-washing-machine', 'stone-crusher-plant']),
 ('cd', r'c&d|demolition|recycl', 'core', ['cd-recycling-plant', 'hsi-crusher-manufacturer', 'vibrating-screen-manufacturer']),
 ('cone', r'\bcone\b|mantle|concave', 'core', ['cone-crusher-manufacturer', 'multi-cylinder-hydraulic-cone-crusher', 'single-cylinder-cone-crusher']),
 ('jaw', r'\bjaw\b|toggle', 'core', ['jaw-crusher-manufacturer', 'grease-jaw-crusher', 'european-type-jaw-crusher']),
 ('hsi', r'\bhsi\b|impact|blow bar', 'core', ['hsi-crusher-manufacturer', 'hydraulic-impact-crusher']),
 ('mobile', r'mobile|track[- ]mounted|skid|portable|wheel', 'core', ['mobile-stone-crusher-plant', 'modular-mobile-crusher', 'tire-mobile-crusher']),
 ('feeder', r'grizzly|feeder|\bvgf\b|hopper', 'core', ['grizzly-feeder-manufacturer', 'loading-hopper-manufacturer']),
 ('screen', r'screen|mesh|polyurethane|deck', 'core', ['vibrating-screen-manufacturer', 'vibrating-screen-3-deck', 'triple-shaft-vibrating-screen']),
 ('conveyor', r'conveyor|idler|belt', 'core', ['belt-conveyor-manufacturer']),
 ('automation', r'plc|scada|automation|iot|sensor|telemetry|vfd|panel|digital|ai\b|remote', 'neutral', ['control-panel-automation', 'stone-crusher-plant']),
 ('pulverizer', r'pulveri|mesh powder|hammer mill', 'core', ['pulverizer-machine', 'hammer-crusher-manufacturer']),
 ('fabrication', r'fabricat|weld|structural steel|shed', 'core', ['ss-fabrication', 'silo-storage-systems']),
 ('plant', r'crush|quarry|aggregate|stone|granite|basalt', 'core', ['stone-crusher-plant', 'crusher-plant-capacity', 'jaw-crusher-manufacturer', 'cone-crusher-manufacturer']),
]
PROJ = {'rmc': ['project-hyderabad-recycling'], 'blower': [], 'logwasher': ['project-150-tph-crushing-plant'], 'mortar': ['project-hyderabad-recycling'],
        'dryer': ['project-hyderabad-recycling', 'project-100-tph-cd-recycling'], 'silica': ['project-150-tph-crushing-plant'],
        'hydrocyclone': ['project-150-tph-crushing-plant'], 'dewater': ['project-150-tph-crushing-plant'], 'washing': ['project-150-tph-crushing-plant'],
        'screw': ['project-hyderabad-recycling'], 'silo': ['project-hyderabad-recycling'], 'vsi': ['project-150-tph-crushing-plant', 'project-singareni'],
        'cd': ['project-100-tph-cd-recycling', 'project-hyderabad-recycling'], 'cone': ['project-200-tph-stone-crusher', 'project-keesara'],
        'jaw': ['project-100-tph-stone-crusher', 'project-singareni'], 'hsi': ['project-singareni', 'project-150-tph-crushing-plant'],
        'mobile': ['project-60-tph-mobile-crusher', 'project-30-tph-mobile-crusher', 'project-odisha-mobile'], 'feeder': ['project-singareni'],
        'screen': ['project-singareni', 'project-150-tph-crushing-plant'], 'conveyor': ['project-100-tph-stone-crusher', 'project-200-tph-stone-crusher'],
        'automation': ['project-200-tph-stone-crusher'], 'pulverizer': ['project-glass-pulverizer', 'project-mirchi-pulverizer'], 'fabrication': ['project-shed-fabrication'],
        'plant': ['project-singareni', 'project-200-tph-stone-crusher', 'project-100-tph-stone-crusher']}
TAGS = {'rmc': ['silo', 'conveyor', 'automation'], 'blower': ['silo', 'conveyor'], 'logwasher': ['washing', 'msand'], 'mortar': ['dryer', 'silo'], 'dryer': ['dryer', 'silo'],
        'silica': ['washing', 'dryer'], 'hydrocyclone': ['washing', 'msand'], 'dewater': ['washing', 'screen', 'msand'], 'washing': ['washing', 'msand'], 'screw': ['conveyor', 'silo'],
        'silo': ['silo', 'conveyor'], 'vsi': ['vsi', 'msand'], 'cd': ['cd', 'hsi', 'screen'], 'cone': ['cone', 'plant'], 'jaw': ['jaw', 'plant'], 'hsi': ['hsi', 'plant'],
        'mobile': ['mobile', 'jaw'], 'feeder': ['feeder', 'jaw', 'plant'], 'screen': ['screen', 'plant'], 'conveyor': ['conveyor', 'plant'], 'automation': ['automation', 'plant'],
        'pulverizer': ['pulverizer', 'hammer'], 'fabrication': ['ss'], 'plant': ['plant', 'cost']}
STOP = set('a an the and or of to for in on at by with your you our we how what why which when is are vs vs. from into across before after every any its it best top guide complete india indian 2026 explained'.split())
def toks(s): return [w for w in re.findall(r'[a-z0-9&]+', s.lower().replace('m-sand', 'msand').replace('m sand', 'msand')) if w not in STOP]
def slugify(t):
    s = t.lower().replace('&', ' and ').replace('m-sand', 'm-sand').replace('cu.m/hr', 'cum-hr').replace('₹', '')
    w = [x for x in re.findall(r'[a-z0-9]+', s) if x not in STOP or x in ('vs',)]
    out = []
    for x in w:
        if len('-'.join(out + [x])) > 70: break
        out.append(x)
    return '-'.join(out)
kwitems = [(k, v, set(toks(k))) for k, v in KW.items() if v['volume'] >= 10]
BAD = re.compile(r'toy|share price|recruitment|login|registration|community hall|property tax|sunset|gallery|lake|meaning in|travellers|municipal|switchgear|ultratech|ultra tech|prism|acc |ajax|calculator|sports|job|salary|vacancy|tender|olx|wikipedia|pdf|images?$|drawing|ppt|project report pdf')
QW = re.compile(r'^(how|what|which|why|is|can|does|do|when|where|who|should)\b|\b(meaning|full form|vs|difference|price|cost)\b')
existing = set(os.path.splitext(f)[0] for f in os.listdir('/workspace/srew-blog-program/src/content/blogs'))
out = []; n = 0; seen = set()
for ci, items in enumerate(cats):
    for t in items:
        n += 1
        tl = t.lower()
        fams = [f for f in FAM if re.search(f[1], tl)]
        fam = fams[0] if fams else FAM[-1]
        fits = [f[2] for f in fams] or ['core']
        real = [x for x in fits if x != 'neutral']
        if not real: fit = 'core'
        elif all(x == 'outside' for x in real): fit = 'outside'
        elif 'outside' in real or 'partial' in real: fit = 'partial'
        else: fit = 'core'
        prods = []
        for f in fams or [fam]:
            for p in f[3]:
                if p not in prods: prods.append(p)
        prods = prods[:4]
        projs = []
        for f in fams or [fam]:
            for p in PROJ[f[0]]:
                if p not in projs: projs.append(p)
        tt = set(toks(t))
        famterms = set(toks(' '.join(re.findall(fam[1], tl)))) if fams else set()
        scored = []
        for k, v, kt in kwitems:
            if BAD.search(k): continue
            ov = len(kt & tt)
            if ov == 0 or not (kt & famterms if famterms else True): continue
            extra = len(kt - tt)
            s = ov * 3 - extra * 1.2 + math.log10(v['volume'] + 1)
            scored.append((s, k, v))
        scored.sort(reverse=True)
        prim = scored[0] if scored else None
        sec = [x for x in scored[1:12] if not QW.match(x[1])][:4]
        qs = [x for x in scored if QW.search(x[1])][:5]
        slug = slugify(t)
        while slug in seen or slug in existing: slug += '-guide'
        seen.add(slug)
        day = None
        out.append({'number': n, 'category_no': ci + 1, 'category': CATS[ci], 'title': t, 'slug': slug,
                    'family': fam[0], 'all_families': [f[0] for f in fams], 'fit': fit,
                    'primary_keyword': prim[1] if prim else None,
                    'primary_volume_in': prim[2]['volume'] if prim else None, 'primary_sd': prim[2]['sd'] if prim else None,
                    'secondary_keywords': [{'kw': x[1], 'volume_in': x[2]['volume'], 'sd': x[2]['sd']} for x in sec],
                    'question_keywords': [{'kw': x[1], 'volume_in': x[2]['volume'], 'sd': x[2]['sd']} for x in qs],
                    'keyword_source': 'Ubersuggest match_keywords, India (locId 2356), pulled 2026-12-01' if prim else 'no matching Ubersuggest data',
                    'related_products': prods, 'related_projects': projs[:3], 'tags': TAGS[fam[0]]})
# publishing day per the doc: day d = d-th item of each category
idx = {}
for t in out:
    idx.setdefault(t['category_no'], []).append(t)
for c, lst in idx.items():
    for i, t in enumerate(lst): t['day'] = i + 1
json.dump(out, open(f'{SRC}/topics.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(t['category'] for t in out)); print(Counter(t['fit'] for t in out)); print(Counter(t['family'] for t in out))
print(sum(1 for t in out if t['primary_keyword']))
