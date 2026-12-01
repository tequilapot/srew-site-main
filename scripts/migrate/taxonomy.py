"""Adds name/category/tags to migrated content frontmatter (idempotent)."""
import json, os, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
C = os.path.join(ROOT, 'src', 'content')
P = {
 'belt-conveyor-manufacturer': ('Belt Conveyor', 'material-handling', ['conveyor', 'plant']),
 'cd-recycling-plant': ('C&D Recycling Plant', 'recycling', ['cd', 'hsi', 'screen', 'plant']),
 'cone-crusher-manufacturer': ('Cone Crusher', 'crushers', ['cone']),
 'cone-crusher-plant': ('Cone Crusher Plant', 'plants', ['cone', 'plant', 'screen']),
 'control-panel-automation': ('Control Panel & Automation', 'automation', ['automation', 'plant']),
 'crusher-plant-capacity': ('Crusher Plant Capacity & Prices', 'plants', ['plant', 'cost']),
 'damping-vibrating-screen': ('Damping Vibrating Screen', 'screens', ['screen']),
 'dewatering-screen': ('Dewatering Screen', 'sand', ['screen', 'washing', 'msand']),
 'european-type-jaw-crusher': ('European Type Jaw Crusher', 'crushers', ['jaw']),
 'fine-sand-recycling-machine': ('Fine Sand Recycling Machine', 'sand', ['washing', 'msand']),
 'glass-crusher-machine': ('Glass Crusher Machine', 'recycling', ['glass', 'hammer']),
 'grease-jaw-crusher': ('Grease Jaw Crusher', 'crushers', ['jaw']),
 'grizzly-feeder-manufacturer': ('Grizzly Feeder', 'material-handling', ['feeder', 'jaw', 'plant']),
 'hammer-crusher-manufacturer': ('Hammer Crusher', 'crushers', ['hammer', 'glass', 'pulverizer']),
 'hsi-crusher-manufacturer': ('HSI Crusher', 'crushers', ['hsi', 'cd']),
 'hydraulic-impact-crusher': ('Hydraulic Impact Crusher', 'crushers', ['hsi']),
 'jaw-crusher-manufacturer': ('Jaw Crusher', 'crushers', ['jaw']),
 'loading-hopper-manufacturer': ('Loading Hopper', 'material-handling', ['hopper', 'feeder', 'plant']),
 'mini-stone-crusher-plant': ('Mini Stone Crusher Plant', 'plants', ['mobile', 'plant', 'jaw']),
 'mobile-stone-crusher-plant': ('Mobile Stone Crusher Plant', 'plants', ['mobile', 'jaw']),
 'modular-mobile-crusher': ('Modular Mobile Crusher', 'plants', ['mobile']),
 'multi-cylinder-hydraulic-cone-crusher': ('Multi-Cylinder Hydraulic Cone Crusher', 'crushers', ['cone']),
 'pulverizer-machine': ('Pulverizer Machine', 'recycling', ['pulverizer', 'hammer']),
 'roller-crusher-manufacturer': ('Roller Crusher', 'crushers', ['roller']),
 'sand-dryer-manufacturer': ('Sand Dryer', 'sand', ['dryer', 'msand', 'cd']),
 'sand-washing-machine': ('Sand Washing Machine', 'sand', ['washing', 'msand']),
 'series-sand-washer': ('Series Sand Washer', 'sand', ['washing', 'msand']),
 'silo-storage-systems': ('Silo Storage System', 'material-handling', ['silo', 'dryer']),
 'single-cylinder-cone-crusher': ('Single-Cylinder Cone Crusher', 'crushers', ['cone']),
 'ss-fabrication': ('Stainless Steel Fabrication', 'fabrication', ['ss']),
 'stone-crusher-plant': ('Stone Crusher Plant', 'plants', ['plant', 'jaw', 'cone', 'screen', 'cost']),
 'tire-mobile-crusher': ('Tyre Mobile Crusher', 'plants', ['mobile']),
 'triple-shaft-vibrating-screen': ('Triple Shaft Vibrating Screen', 'screens', ['screen']),
 'vibrating-screen-3-deck': ('3-Deck Vibrating Screen', 'screens', ['screen']),
 'vibrating-screen-manufacturer': ('Vibrating Screen', 'screens', ['screen']),
 'vsi-crusher-m-sand': ('VSI Crusher for M-Sand', 'crushers', ['vsi', 'msand']),
}
PR = {
 'project-100-tph-cd-recycling': ('100 TPH C&D Recycling Plant', 'recycling', ['cd', 'plant', 'screen', 'dryer'], '100 TPH'),
 'project-100-tph-stone-crusher': ('100 TPH Stone Crusher Plant', 'construction', ['plant', 'jaw', 'conveyor', 'cost'], '100 TPH'),
 'project-150-tph-crushing-plant': ('150 TPH Crushing, Screening & Washing Plant', 'sand', ['plant', 'washing', 'msand', 'screen', 'hsi'], '150 TPH'),
 'project-2-tph-mobile-crusher': ('2 TPH Mobile Crusher', 'construction', ['mobile', 'jaw'], '2 TPH'),
 'project-200-tph-stone-crusher': ('200 TPH Stone Crusher Plant', 'construction', ['plant', 'jaw', 'cone', 'cost'], '200 TPH'),
 'project-30-tph-mobile-crusher': ('30 TPH Mobile Crushing Plant', 'construction', ['mobile', 'jaw'], '30 TPH'),
 'project-60-tph-mobile-crusher': ('60 TPH Mobile Crusher', 'construction', ['mobile', 'jaw'], '60 TPH'),
 'project-glass-crusher': ('Glass Crusher', 'recycling', ['glass', 'hammer'], ''),
 'project-glass-pulverizer': ('Glass Pulverizer Plant', 'recycling', ['pulverizer', 'glass'], ''),
 'project-hyderabad-recycling': ('C&D Recycling + Sand Dryer, Hyderabad', 'recycling', ['cd', 'dryer', 'jaw'], ''),
 'project-keesara': ('Keesara Project Reference', 'construction', ['plant', 'cone'], ''),
 'project-mirchi-pulverizer': ('Mirchi Pulverizer', 'recycling', ['pulverizer', 'hammer'], ''),
 'project-mobile-crusher-chassis': ('Mobile Crusher Chassis', 'construction', ['mobile'], ''),
 'project-odisha-mobile': ('Odisha Mobile Plant Reference', 'construction', ['mobile'], ''),
 'project-shed-fabrication': ('Shed Fabrication', 'fabrication', ['ss'], ''),
 'project-singareni': ('250 TPH Aggregate Plant, Singareni', 'mining', ['plant', 'jaw', 'hsi', 'screen', 'feeder'], '250 TPH'),
 'project-west-bengal': ('West Bengal Project Reference', 'construction', ['plant'], ''),
}
B = {
 '100-tph-crusher-plant-cost': ['cost', 'plant', 'jaw', 'cone', 'screen'],
 '120-tph-crusher-plant-cost': ['cost', 'plant', 'jaw', 'cone', 'screen'],
 '200-tph-crusher-plant-cost': ['cost', 'plant', 'jaw', 'cone', 'screen'],
 '50-tph-crusher-plant-cost': ['cost', 'plant', 'jaw', 'screen', 'mobile'],
 'conveyor-failures': ['conveyor', 'plant'],
 'crusher-maintenance-reduction-methods': ['spares', 'jaw', 'cone', 'plant'],
 'factors-to-compare-before-buying-a-crusher-plant': ['plant', 'cost'],
 'imported-vs-made-in-india-crushing-plants': ['plant', 'cost'],
 'jaw-crusher-vs-cone-crusher': ['jaw', 'cone'],
 'm-sand-plant-price-guide': ['msand', 'vsi', 'washing', 'cost'],
 'mobile-crusher-vs-fixed-crusher': ['mobile', 'plant'],
 'reasons-crusher-output-drops': ['plant', 'jaw', 'cone', 'screen'],
 'stone-crusher-plant-investment-guide': ['plant', 'cost'],
 'vibrating-screen-issues': ['screen'],
 'vsi-vs-hsi-crusher': ['vsi', 'hsi', 'msand'],
}
I = {
 'industry-mining': ('Mining', 'mining', ['jaw', 'cone', 'feeder', 'screen', 'plant', 'hsi']),
 'industry-construction': ('Construction & Aggregates', 'construction', ['plant', 'msand', 'vsi', 'mobile', 'jaw', 'cone']),
 'industry-recycling': ('Recycling', 'recycling', ['cd', 'glass', 'hsi', 'pulverizer']),
 'industry-sand': ('Sand & M-Sand', 'sand', ['msand', 'washing', 'dryer', 'vsi', 'silo']),
}

def upd(coll, slug, extra):
    f = os.path.join(C, coll, slug + '.md')
    s = open(f).read()
    head, body = s[4:].split('\n---\n', 1)
    fm = json.loads(head); fm.update(extra)
    open(f, 'w').write('---\n' + json.dumps(fm, ensure_ascii=False, indent=1) + '\n---\n' + body)

for k, (n, c, t) in P.items(): upd('products', k, {'name': n, 'category': c, 'tags': t})
for k, (n, ind, t, cap) in PR.items():
    e = {'name': n, 'industry': ind, 'tags': t}
    if cap: e['capacity'] = cap
    upd('projects', k, e)
for k, t in B.items(): upd('blogs', k, {'tags': t})
for k, (n, key, t) in I.items(): upd('industries', k, {'name': n, 'key': key, 'tags': t})
print('ok')
