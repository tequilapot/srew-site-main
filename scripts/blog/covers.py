"""Generate one designed cover per blog post: public/images/blog/covers/<slug>.svg

Each cover carries the post's own title and category over a line drawing of its
subject, in the site's navy and amber. Run, then convert to WebP:
  python3 scripts/blog/covers.py            (needs fontTools and the Inter fonts)
  node scripts/blog/covers-webp.mjs         (uses sharp, which Astro already installs)
"""
import glob, html, json, os, re, sys
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, '.covers-svg')
W, H = 1200, 630
INK, INK2, AMBER = '#0b1f3a', '#132c50', '#f5b301'
FONT = os.environ.get('INTER_BOLD', '/usr/share/fonts/opentype/inter/Inter-Bold.otf')

f = TTFont(FONT)
cmap, hmtx, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
def width(s, size):
    return sum(hmtx[cmap.get(ord(c), cmap[ord('n')])][0] for c in s) * size / upm

def wrap(text, size, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if width(t, size) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# Subject detection mirrors src/lib/blogimg.ts (family first, then topic patterns).
src = open(os.path.join(ROOT, 'src/lib/blogimg.ts')).read()
topics = [(re.compile(p), k) for p, k in re.findall(r"\[/(.+?)/, '([a-z-]+)'\]", src)]

S = 'fill="none" stroke="#fff" stroke-opacity=".62" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
A = 'fill="none" stroke="' + AMBER + '" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"'
D = {
 'jaw': f'<g {S}><path d="M40 60h190v170H40z"/><path d="M80 80l30 130M190 80l-40 130"/><circle cx="235" cy="95" r="42"/><circle cx="235" cy="95" r="8"/><path d="M40 230v30M230 230v30M20 260h230"/></g><g {A}><path d="M95 120l40-10 10 30-35 8z"/></g>',
 'cone': f'<g {S}><path d="M70 40h160l-20 40H90z"/><path d="M90 80l-30 90h180l-30-90"/><path d="M150 95l-55 75h110z"/><path d="M60 170h180v40H60zM80 210v40M220 210v40M40 250h220"/></g><g {A}><path d="M150 20v45"/></g>',
 'vsi': f'<g {S}><path d="M90 70h120v150H90z"/><path d="M150 20v60"/><path d="M120 20h60"/><ellipse cx="150" cy="140" rx="45" ry="12"/><path d="M90 220l20 30h80l20-30M60 250h180"/></g><g {A}><path d="M118 140h64M150 128v24"/></g>',
 'impact': f'<g {S}><path d="M50 200V110q0-60 100-60t100 60v90z"/><circle cx="150" cy="140" r="48"/><path d="M50 200h200v40H50zM30 240h240M20 120l30 10"/></g><g {A}><path d="M150 92v20M198 140h-20M150 188v-20M102 140h20"/></g>',
 'screen': f'<g {S}><path d="M30 90l230 70v35L30 125z"/><path d="M30 107l230 70"/><path d="M60 140v60M230 190v40M50 200h20M220 230h20"/><path d="M60 140q-8 10 0 20t0 20M230 195q-8 10 0 20"/></g><g {A}><path d="M40 60h60l-10 20"/></g>',
 'conveyor': f'<g {S}><path d="M30 230L240 80"/><path d="M40 245L250 95"/><circle cx="245" cy="88" r="12"/><path d="M80 215v40M140 172v80M200 130v120M60 255h170"/><path d="M200 255q40-80 80 0z"/></g><g {A}><path d="M90 185l20-14M150 142l20-14"/></g>',
 'silo': f'<g {S}><path d="M100 30h100v150l-35 45h-30l-35-45z"/><path d="M100 60h100M100 120h100"/><path d="M110 180l-20 75M190 180l20 75M80 255h140"/><path d="M165 225l90-30"/></g><g {A}><path d="M150 10v20"/></g>',
 'rmc': f'<g {S}><path d="M20 70h50v90H20zM75 70h50v90H75z"/><path d="M20 160l25 20 25-20M75 160l25 20 25-20"/><path d="M45 200L200 110"/><path d="M190 100h60v60h-60z"/><path d="M265 30h30v120l-15 20-15-20z"/><path d="M195 160v90M245 160v90M180 250h100"/></g><g {A}><path d="M210 130h20"/></g>',
 'truck': f'<g {S}><path d="M30 200V140h50l20 30v30z"/><ellipse cx="180" cy="150" rx="80" ry="45" transform="rotate(-12 180 150)"/><path d="M100 200h170"/><circle cx="70" cy="210" r="18"/><circle cx="190" cy="210" r="18"/><circle cx="240" cy="210" r="18"/></g><g {A}><path d="M140 140l70-15M140 160l70-15"/></g>',
 'dryer': f'<g {S}><path d="M40 120l210-40v60L40 180z"/><path d="M90 110v60M200 90v60"/><circle cx="90" cy="200" r="12"/><circle cx="200" cy="180" r="12"/><path d="M30 230h240M250 90h30v40h-30"/></g><g {A}><path d="M20 150q10-20 20 0t-10 20"/></g>',
 'blower': f'<g {S}><rect x="60" y="70" width="170" height="130" rx="30"/><path d="M110 135a30 22 0 1 0 0.1 0M180 135a30 22 0 1 0 0.1 0" transform="translate(-30 0)"/><path d="M230 120h50M20 120h40M60 200l-10 40M230 200l10 40M30 240h240"/></g><g {A}><path d="M145 90v90"/></g>',
 'washing': f'<g {S}><circle cx="140" cy="130" r="80"/><circle cx="140" cy="130" r="14"/><path d="M140 50v160M60 130h160M83 73l114 114M197 73L83 187"/><path d="M40 170h200l-20 70H60z"/><path d="M30 255h220"/></g><g {A}><path d="M240 190h40v50"/></g>',
 'hydrocyclone': f'<g {S}><path d="M110 40h80v60l-30 120h-20l-30-120z"/><path d="M110 100h80M190 60h60M150 40V15M140 220v30M80 250h140"/></g><g {A}><path d="M130 60v30M170 60v30"/></g>',
 'feeder': f'<g {S}><path d="M30 40h240l-60 110H90z"/><path d="M90 150h120v30H90z"/><path d="M100 160h100"/><path d="M95 180l-15 70M205 180l15 70M60 250h180"/></g><g {A}><path d="M110 165h20M140 165h20M170 165h20"/></g>',
 'mobile': f'<g {S}><path d="M20 190h250v20H20z"/><circle cx="60" cy="230" r="18"/><circle cx="110" cy="230" r="18"/><circle cx="230" cy="230" r="18"/><path d="M40 110h90l-15 40H55z"/><path d="M55 150h70v40H55z"/><path d="M140 180l120-80M150 190l120-80"/></g><g {A}><path d="M80 160l20 20"/></g>',
 'panel': f'<g {S}><rect x="70" y="30" width="160" height="210" rx="6"/><path d="M150 30v210"/><circle cx="110" cy="80" r="18"/><circle cx="190" cy="80" r="18"/><path d="M90 130h40M90 150h40M170 130h40M170 150h40M90 200h120M60 255h180"/></g><g {A}><circle cx="110" cy="180" r="6"/><circle cx="135" cy="180" r="6"/></g>',
 'costs': f'<g {S}><path d="M40 30v220h230"/><path d="M70 250v-60h30v60M120 250v-90h30v90M170 250v-70h30v70M220 250v-130h30v130"/><path d="M40 90h230M40 150h230" stroke-opacity=".25"/></g><g {A}><path d="M70 170l60-50 50 25 70-85"/><path d="M230 60h20v20"/></g>',
 'exports': f'<g {S}><path d="M40 250V40h80M120 40v40M120 80h-20v30h40v-30h-20"/><path d="M40 70l40-30"/><path d="M150 170h120v40H150zM150 210h120v40H150zM30 210h110v40H30z"/><path d="M190 170v40M230 170v40M85 210v40"/></g><g {A}><path d="M120 110v50"/></g>',
 'parts': f'<g {S}><circle cx="120" cy="140" r="60"/><circle cx="120" cy="140" r="22"/><path d="M120 60v20M120 200v20M40 140h20M180 140h20M64 84l14 14M162 182l14 14M64 196l14-14M162 98l14-14"/><circle cx="225" cy="200" r="45"/><circle cx="225" cy="200" r="25"/></g><g {A}><circle cx="225" cy="200" r="35" stroke-dasharray="4 8"/></g>',
 'plant': f'<g {S}><path d="M20 70h70l-15 40H35z"/><path d="M35 110h40v40H35z"/><path d="M75 150l70-60"/><path d="M140 70h70l-10 40h-50z"/><path d="M150 110l-10 60h70l-10-60"/><path d="M210 160l60-40M20 250h260M40 150v100M200 170v80"/><path d="M220 250q30-60 60 0"/></g><g {A}><path d="M145 95h60"/></g>',
}
ALIAS = {
 'auger': 'silo', 'batching': 'rmc', 'mixing': 'rmc', 'mixer': 'rmc', 'modular': 'rmc', 'mobile-batching': 'rmc', 'mortar': 'rmc', 'binder': 'rmc', 'green-building': 'rmc',
 'transit': 'truck', 'dispatch': 'truck', 'pump': 'truck', 'weighbridge': 'truck', 'cd-weighbridge': 'truck',
 'dewater': 'washing', 'logwasher': 'washing', 'screw': 'washing', 'silica': 'washing', 'water': 'washing',
 'automation': 'panel', 'controls': 'panel', 'remote': 'panel', 'training': 'panel', 'camera': 'panel', 'video': 'panel', 'weighing': 'panel',
 'calendar': 'costs', 'drawings': 'costs', 'cd-plant-cost': 'costs',
 'bearing': 'parts', 'maintenance': 'parts', 'wear': 'parts', 'liners': 'parts', 'power': 'parts', 'fabrication': 'parts',
 'pulverizer': 'impact',
}

def subject(slug, family):
    topic = slug.replace('-', ' ')
    key = family or 'plant'
    if key in ('plant', 'rmc'):
        key = next((k for p, k in topics if p.search(topic)), key)
    if family == 'cd': key = 'plant'
    key = ALIAS.get(key, key)
    return key if key in D else 'plant'

def cover(slug, d):
    title = re.sub(r'\s*\|.*$', '', d['title']).strip()
    size, maxw = 52, 590
    lines = wrap(title, size, maxw)
    while len(lines) > 4 and size > 38:
        size -= 4; lines = wrap(title, size, maxw)
    lh = round(size * 1.16)
    top = 330 - (len(lines) * lh) // 2 + size // 2 + 10
    seed = sum(map(ord, slug))
    off = seed % 40
    grid = ''.join(f'<path d="M{x} 0V{H}"/>' for x in range(off, W, 40)) + ''.join(f'<path d="M0 {y}H{W}"/>' for y in range(off, H, 40))
    tspans = ''.join(f'<text x="150" y="{top + i*lh}">{html.escape(l)}</text>' for i, l in enumerate(lines))
    cat = html.escape(d.get('category') or 'Guide')
    art = D[subject(slug, d.get('family'))]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="{INK}"/>
<g stroke="#fff" stroke-opacity=".045" stroke-width="1">{grid}</g>
<rect x="780" y="0" width="420" height="{H}" fill="{INK2}" opacity=".55"/>
<g transform="translate(800 165) scale(0.95)">{art}</g>
<rect x="150" y="118" width="36" height="4" fill="{AMBER}"/>
<text x="200" y="127" font-family="Inter" font-weight="600" font-size="22" fill="{AMBER}">{cat}</text>
<g font-family="Inter" font-weight="700" font-size="{size}" fill="#fff" letter-spacing="-0.5">{tspans}</g>
<text x="150" y="530" font-family="Inter" font-weight="600" font-size="20" fill="#fff" fill-opacity=".7">SREW Projects · Hyderabad</text>
</svg>'''

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for p in sorted(glob.glob(os.path.join(ROOT, 'src/content/blogs/*.md'))):
        slug = os.path.basename(p)[:-3]
        d = json.loads(open(p).read().split('---')[1])
        open(os.path.join(OUT, slug + '.svg'), 'w').write(cover(slug, d)); n += 1
    print(n, 'covers written to', OUT)
