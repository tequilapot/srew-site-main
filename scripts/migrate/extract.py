"""One-off migration: legacy static HTML pages -> Astro content collection files.
Run from repo root: python3 scripts/migrate/extract.py  (reads legacy/*.html)
"""
import json, os, re, sys, glob, shutil
from bs4 import BeautifulSoup, Comment, NavigableString, Tag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LEG = os.path.join(ROOT, 'legacy')
OUT = os.path.join(ROOT, 'src', 'content')
SITE = 'https://www.srewprojects.com'

BLOGS = ['100-tph-crusher-plant-cost','120-tph-crusher-plant-cost','200-tph-crusher-plant-cost','50-tph-crusher-plant-cost',
 'conveyor-failures','crusher-maintenance-reduction-methods','factors-to-compare-before-buying-a-crusher-plant',
 'imported-vs-made-in-india-crushing-plants','jaw-crusher-vs-cone-crusher','m-sand-plant-price-guide',
 'mobile-crusher-vs-fixed-crusher','reasons-crusher-output-drops','stone-crusher-plant-investment-guide',
 'vibrating-screen-issues','vsi-vs-hsi-crusher']
INDUSTRIES = ['industry-construction','industry-mining','industry-recycling','industry-sand']
PAGES = ['about','spare-parts','cookies','privacy-policy','returns-warranty','shipping-policy','terms-and-conditions']
SKIP = set(['index','products','projects','blogs','industries','contact','videos','thankyou','google9e25cf69d05e18e5'])

used_images = set()

def txt(el):
    return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).strip() if el else ''

def fix_url(u):
    if not u: return u
    u = u.strip()
    if u.startswith(SITE): u = u[len(SITE):] or '/'
    if u.startswith('https://srewprojects.com'): u = u[len('https://srewprojects.com'):] or '/'
    if re.match(r'^(https?:|mailto:|tel:|#|data:|//)', u): return u
    if not u.startswith('/'): u = '/' + u
    u = re.sub(r'\.html(?=$|[?#])', '', u)
    if u == '/index': u = '/'
    m = re.match(r'^/(%s)(?=$|[?#])' % '|'.join(map(re.escape, BLOGS)), u)
    if m: u = '/blogs' + u
    u = u.replace('/blog/', '/blogs/')
    return u

def img_src(u):
    u = fix_url(u)
    if u and u.startswith('/images/'):
        used_images.add(u.split('?')[0])
    return u

def fix_srcset(s):
    parts = []
    for p in s.split(','):
        p = p.strip()
        if not p: continue
        bits = p.split()
        bits[0] = img_src(bits[0])
        parts.append(' '.join(bits))
    return ', '.join(parts)

def jsonld(soup):
    out = []
    for s in soup.find_all('script', type='application/ld+json'):
        try:
            d = json.loads(s.string or s.get_text())
        except Exception:
            continue
        stack = [d]
        while stack:
            x = stack.pop()
            if isinstance(x, list): stack.extend(x)
            elif isinstance(x, dict):
                out.append(x)
                for k in ('@graph', 'mainEntity', 'itemListElement'):
                    if k in x and isinstance(x[k], (list, dict)): stack.append(x[k])
    return out

def faqs_from(soup):
    faqs = []
    for d in jsonld(soup):
        if d.get('@type') == 'Question':
            q = d.get('name', '').strip()
            a = d.get('acceptedAnswer', {})
            a = a.get('text', '') if isinstance(a, dict) else ''
            a = BeautifulSoup(a, 'lxml').get_text(' ', strip=True)
            if q and a and q not in [f['q'] for f in faqs]:
                faqs.append({'q': q, 'a': a})
    return faqs

def article_meta(soup):
    for d in jsonld(soup):
        if d.get('@type') in ('Article', 'BlogPosting', 'TechArticle'):
            return d.get('datePublished'), d.get('dateModified')
    return None, None

def best_img(scope):
    best = None; bw = -1
    for im in scope.find_all('img'):
        src = im.get('src', '')
        if '/icons/' in src or 'ytimg' in src or src.endswith('.svg'): continue
        w = int(re.sub(r'\D', '', im.get('width', '') or '0') or 0)
        score = w + (5000 if im.get('fetchpriority') == 'high' else 0) + (3000 if 'real-photo' in (im.get('class') or []) else 0)
        if score > bw: bw = score; best = im
    if not best: return None
    srcset = best.get('srcset')
    pic = best.find_parent('picture')
    if pic and not srcset:
        for so in pic.find_all('source'):
            if 'webp' in (so.get('type') or ''): srcset = so.get('srcset')
    return {'src': img_src(best.get('src')), 'alt': best.get('alt', '').strip(), 'srcset': fix_srcset(srcset) if srcset else ''}

DROP_CLASS = re.compile(r'(breadcrumb|\bbtn\b|pq-actions|spec-pdf-btn|pd-subnav|accordion|lite-yt|video-lite-card|related-products|rp-card|form-group|cta-|newsletter|share-|hero-bg-overlay|badge|whatsapp|pd-quote-card|flowchart-connector|toc)')

def clean_body(root):
    for c in root.find_all(string=lambda t: isinstance(t, Comment)): c.extract()
    for t in root.find_all(['script', 'style', 'svg', 'form', 'button', 'input', 'select', 'textarea', 'noscript', 'iframe', 'nav', 'label']):
        t.decompose()
    for t in root.find_all('i'):
        if not txt(t): t.decompose()
    for t in root.find_all(True):
        if t.decomposed if hasattr(t,'decomposed') else False: continue
        cls = ' '.join(t.get('class') or [])
        if cls and DROP_CLASS.search(cls):
            t.decompose()
    for im in root.find_all('img'):
        src = im.get('src', '')
        if '/icons/' in src or src.endswith('.svg') or 'ytimg' in src: im.decompose()
    # structured conversions
    for el in root.select('.icon-card, .feature-card, .fc-card'):
        h = el.find(['h3', 'h4', 'h5', 'h6', 'strong']); p = el.find('p')
        li = BeautifulSoup('', 'lxml').new_tag('li')
        if h:
            st = BeautifulSoup('', 'lxml').new_tag('strong'); st.string = txt(h); li.append(st)
            if p: li.append(' ' + txt(p))
        else:
            li.string = txt(el)
        el.replace_with(li)
    for el in root.select('.mat-item'):
        li = BeautifulSoup('', 'lxml').new_tag('li'); li.string = txt(el); el.replace_with(li)
    for el in root.select('.flowchart-step'):
        num = el.select_one('.flowchart-step-num')
        if num: num.decompose()
        h = el.find(['h3', 'h4', 'h5', 'h6']); p = el.find('p')
        li = BeautifulSoup('', 'lxml').new_tag('li')
        if h:
            st = BeautifulSoup('', 'lxml').new_tag('strong'); st.string = txt(h); li.append(st)
            if p: li.append(': ' + txt(p))
        else: li.string = txt(el)
        li['data-step'] = '1'
        el.replace_with(li)
    for el in root.select('.specs-matrix'):
        rows = el.select('.specs-row')
        if rows:
            soup = BeautifulSoup('<table><tbody></tbody></table>', 'lxml'); tb = soup.tbody
            for r in rows:
                tr = soup.new_tag('tr'); th = soup.new_tag('th'); td = soup.new_tag('td')
                th.string = txt(r.select_one('.specs-label')); td.string = txt(r.select_one('.specs-value'))
                tr.append(th); tr.append(td); tb.append(tr)
            el.replace_with(soup.table)
    for pic in root.find_all('picture'):
        im = pic.find('img')
        if im:
            srcset = None
            for so in pic.find_all('source'):
                if 'webp' in (so.get('type') or ''): srcset = so.get('srcset')
            if srcset and not im.get('srcset'): im['srcset'] = srcset
            pic.replace_with(im)
        else: pic.decompose()
    for t in root.find_all('source'): t.decompose()
    for h in root.find_all(['h5', 'h6']): h.name = 'h4'
    for h in root.find_all('h1'): h.name = 'h2'
    for t in root.find_all(['div', 'section', 'span', 'article', 'aside', 'header', 'footer', 'center', 'font', 'main', 'small', 'mark']):
        t.unwrap()
    KEEP = {'a': ['href'], 'img': ['src', 'alt', 'width', 'height', 'srcset', 'sizes'], 'td': ['colspan', 'rowspan'], 'th': ['colspan', 'rowspan', 'scope'], 'li': ['data-step']}
    for t in root.find_all(True):
        allowed = KEEP.get(t.name, [])
        t.attrs = {k: v for k, v in t.attrs.items() if k in allowed}
        if t.name == 'a' and t.get('href'): t['href'] = fix_url(t['href'])
        if t.name == 'img':
            t['src'] = img_src(t.get('src', ''))
            if t.get('srcset'): t['srcset'] = fix_srcset(t['srcset'])
            t['loading'] = 'lazy'; t['decoding'] = 'async'
    # prune empties
    changed = True
    while changed:
        changed = False
        for t in root.find_all(['p', 'li', 'ul', 'ol', 'h2', 'h3', 'h4', 'strong', 'em', 'b', 'a', 'dl', 'dt', 'dd', 'figure', 'figcaption', 'blockquote', 'table', 'tbody', 'thead', 'tr']):
            if not t.get_text(strip=True) and not t.find('img'):
                t.decompose(); changed = True
    # wrap loose top-level text / inline nodes in <p>; group orphan li
    html = root.decode_contents()
    frag = BeautifulSoup('<div id="r">' + html + '</div>', 'lxml').find(id='r')
    BLOCK = {'p', 'ul', 'ol', 'h2', 'h3', 'h4', 'table', 'figure', 'blockquote', 'dl', 'img', 'hr', 'pre'}
    out = []; buf = []; libuf = []
    def flush():
        nonlocal buf
        s = ''.join(str(x) for x in buf).strip()
        if re.sub(r'<[^>]+>', '', s).strip(): out.append('<p>' + s + '</p>')
        buf = []
    def flushli():
        nonlocal libuf
        if libuf:
            steps = all('data-step' in str(x) for x in libuf)
            tag = 'ol' if steps else 'ul'
            out.append('<%s>%s</%s>' % (tag, ''.join(str(x).replace(' data-step="1"', '') for x in libuf), tag)); libuf = []
    for ch in list(frag.children):
        if isinstance(ch, Tag) and ch.name == 'li':
            flush(); libuf.append(ch); continue
        if isinstance(ch, NavigableString) and not ch.strip():
            continue
        flushli()
        if isinstance(ch, Tag) and ch.name in BLOCK:
            flush()
            if ch.name == 'img':
                out.append('<figure>%s%s</figure>' % (str(ch), ('<figcaption>%s</figcaption>' % ch.get('alt')) if ch.get('alt') else ''))
            else:
                out.append(str(ch).replace(' data-step="1"', ''))
        else:
            buf.append(ch)
    flush(); flushli()
    html = '\n'.join(out)
    html = re.sub(r'\s+', ' ', html)
    html = re.sub(r'\s*(<(?:/?(?:p|ul|ol|li|h2|h3|h4|table|thead|tbody|tr|figure|blockquote|dl|dt|dd)\b)[^>]*>)\s*', r'\1', html)
    html = re.sub(r'(</(?:p|ul|ol|h2|h3|h4|table|figure|blockquote|dl)>)', r'\1\n', html)
    html = re.sub(r'(<(?:li|tr)\b)', r'\n\1', html)
    html = re.sub(r'\n{2,}', '\n', html)
    # markdown safety: no leading 4-space indentation
    return '\n'.join(l.strip() for l in html.split('\n'))

BOILER = [
    (r'<h4>\s*Customizable Solutions\s*</h4>.*$', ''),
    (r'<h[234]>\s*Need Help Choosing the Right Machine\?\s*</h[234]>\s*<p>.*?</p>', ''),
    (r'<h[234]>\s*Need Premium Crushing Machinery\?\s*</h[234]>\s*<p>.*?</p>', ''),
    (r'<h[234]>\s*(Frequently Asked Questions|FAQs?)\s*</h[234]>', ''),
    (r'<p>\s*\|\s*</p>', ''),
]
def strip_boilerplate(html):
    for pat, rep in BOILER:
        html = re.sub(pat, rep, html, flags=re.S | re.I)
    return html.strip()

def yaml_dump(d):
    return json.dumps(d, ensure_ascii=False, indent=1)

def write(coll, slug, fm, body):
    os.makedirs(os.path.join(OUT, coll), exist_ok=True)
    # JSON frontmatter is valid YAML
    with open(os.path.join(OUT, coll, slug + '.md'), 'w') as f:
        f.write('---\n' + yaml_dump(fm) + '\n---\n\n' + body.strip() + '\n')

def head_meta(soup):
    t = soup.title.get_text(strip=True) if soup.title else ''
    d = soup.find('meta', attrs={'name': 'description'})
    og = soup.find('meta', attrs={'property': 'og:image'})
    return t, (d.get('content', '').strip() if d else ''), (fix_url(og.get('content')) if og else '')

def common(f):
    slug = os.path.basename(f)[:-5]
    soup = BeautifulSoup(open(f, encoding='utf-8').read(), 'lxml')
    title, desc, og = head_meta(soup)
    faqs = faqs_from(soup)
    pub, mod = article_meta(soup)
    main = soup.find('main') or soup.body
    h1 = main.find('h1')
    hero = h1.find_parent('section') if h1 else None
    if hero is None and h1 is not None: hero = h1.parent
    lead = ''
    if h1:
        nxt = h1.find_next(['p'])
        if nxt and hero and hero in nxt.parents:
            lead = txt(nxt)
            nxt.decompose()
    heroimg = best_img(hero) if hero else None
    bullets = []
    if hero:
        ul = hero.select_one('ul.hero-bullets')
        if ul:
            bullets = [txt(li) for li in ul.find_all('li') if txt(li)]; ul.decompose()
        if heroimg:
            for im in hero.find_all('img'):
                if img_src(im.get('src', '')) == heroimg['src']:
                    wrap = im.find_parent(class_=re.compile('hero-image-wrapper')) or im.find_parent('picture') or im
                    wrap.decompose(); break
    badge = ''
    if hero:
        b = hero.find(class_=re.compile(r'\bbadge\b'))
        if b: badge = txt(b)
        for sp in hero.find_all('span'):
            if sp.decomposed: continue
            if 'Published' in sp.get_text():
                (sp.parent if sp.parent is not hero else sp).decompose()
    h1t = txt(h1)
    if h1: h1.decompose()
    # downloads
    downloads = []
    for a in main.find_all('a', href=True):
        h = fix_url(a['href'])
        if h.startswith('/downloads/') or h.startswith('/brochures/'):
            name = txt(a.select_one('.dl-name')) or txt(a) or 'Specification sheet'
            if name.lower().startswith('download specification'): name = 'Specification sheet'
            meta = txt(a.select_one('.dl-meta'))
            if not meta:
                m = re.search(r'\((PDF[^)]*)\)', a.get('aria-label', ''))
                meta = m.group(1) if m else 'PDF'
            if h not in [d['href'] for d in downloads]:
                downloads.append({'name': name, 'href': h, 'meta': meta})
    dl = main.select_one('.pd-section-dl') or main.select_one('#downloads')
    if dl: dl.decompose()
    # videos
    videos = []
    for v in main.select('.lite-yt[data-id]'):
        card = v.find_parent(class_='video-lite-card')
        p = card.find('p') if card else None
        dur = txt(v.select_one('.lite-yt-dur'))
        videos.append({'id': v['data-id'], 'title': v.get('data-title', ''), 'desc': txt(p), 'duration': dur})
    for ifr in main.find_all('iframe'):
        m = re.search(r'youtube(?:-nocookie)?\.com/embed/([\w-]{6,})', ifr.get('src', '') or ifr.get('data-src', ''))
        if m and m.group(1) not in [x['id'] for x in videos]:
            videos.append({'id': m.group(1), 'title': ifr.get('title', '') or 'SREW Projects video', 'desc': '', 'duration': ''})
    vs = main.select_one('#videos')
    if vs: vs.decompose()
    # related product cards
    related = []
    for a in main.select('a.rp-card[href]'):
        related.append(fix_url(a['href']).strip('/'))
    rel = main.select_one('#related')
    if rel: rel.decompose()
    # key specs
    keyspecs = []
    for li in main.select('.ks-list li'):
        l = txt(li.select_one('.ks-label')); v = txt(li.select_one('.ks-value'))
        if l and v: keyspecs.append({'label': l, 'value': v})
    ks = main.select_one('.pd-keyspecs')
    if ks: ks.decompose()
    # gallery
    gallery = []
    g = main.select_one('#gallery')
    if g:
        for im in g.find_all('img'):
            src = img_src(im.get('src', ''))
            if src and src not in [x['src'] for x in gallery]:
                gallery.append({'src': src, 'alt': im.get('alt', '').strip(), 'srcset': fix_srcset(im['srcset']) if im.get('srcset') else ''})
        g.decompose()
    # sidebars with forms (blog lead capture)
    for frm in main.find_all('form'):
        node = frm
        ftxt = len(txt(frm))
        while node.parent is not None and node.parent.name not in ('main', 'body') and len(txt(node.parent)) - ftxt < 260 and not node.parent.find('img'):
            node = node.parent
        node.decompose()
    # "Related pages" boxes on project pages -> links
    links = []
    for a in main.find_all('a', href=True):
        h = fix_url(a['href'])
        if h.startswith('/') and not h.startswith(('/images', '/downloads', '/brochures', '/contact')) and h != '/':
            links.append(h.split('#')[0].split('?')[0].strip('/'))
    for h2 in main.find_all(['h2', 'h3']):
        if txt(h2).lower() in ('related pages',):
            box = h2.parent; box.decompose()
    bestfor = []; materials = []
    for card in main.select('.sidebar-card'):
        h = txt(card.find(['h4', 'h5', 'h6'])).lower()
        items = [txt(x) for x in card.select('li, .mat-item') if txt(x)]
        if 'best' in h: bestfor = items; card.decompose()
        elif 'material' in h: materials = items; card.decompose()
    body = clean_body(main)
    body = strip_boilerplate(body)
    if not heroimg:
        m = re.search(r'<figure><img[^>]*?src="([^"]+)"[^>]*?></figure>|<figure><img[^>]*?src="([^"]+)"[^>]*>(?:<figcaption>.*?</figcaption>)?</figure>', body)
        m2 = re.search(r'<img([^>]*)>', body)
        if m2:
            a = m2.group(1)
            src = re.search(r'src="([^"]+)"', a); alt = re.search(r'alt="([^"]*)"', a); ss = re.search(r'srcset="([^"]*)"', a)
            if src and not src.group(1).endswith('.svg'):
                heroimg = {'src': src.group(1), 'alt': alt.group(1) if alt else '', 'srcset': ss.group(1) if ss else ''}
                body = re.sub(r'<figure>\s*<img' + re.escape(a) + r'>(?:<figcaption>.*?</figcaption>)?\s*</figure>|<img' + re.escape(a) + r'>', '', body, count=1)
    return dict(bestfor=bestfor, materials=materials, slug=slug, soup=soup, title=title, description=desc, og=og, faqs=faqs, published=pub, modified=mod,
                h1=h1t, lead=lead, hero=heroimg, bullets=bullets, badge=badge, downloads=downloads, videos=videos,
                related=related, keyspecs=keyspecs, gallery=gallery, links=sorted(set(links)), body=body)

def crumbs(soup):
    b = soup.select_one('.breadcrumb-premium')
    if not b: return []
    parts = [p.strip() for p in b.get_text('|', strip=True).replace('›', '|').split('|') if p.strip()]
    return parts

def main():
    files = sorted(glob.glob(os.path.join(LEG, '*.html')))
    counts = {}
    qcount = {}
    for f in files:
        for q in faqs_from(BeautifulSoup(open(f, encoding='utf-8').read(), 'lxml')):
            qcount[q['q']] = qcount.get(q['q'], 0) + 1
    generic = []
    for f in files:
        slug = os.path.basename(f)[:-5]
        if slug in SKIP: continue
        c = common(f)
        base = {k: c[k] for k in ('title', 'description', 'h1', 'lead') if c[k]}
        if c['hero']: base['hero'] = c['hero']
        if c['og']: base['ogImage'] = c['og']
        own = [x for x in c['faqs'] if qcount.get(x['q'], 0) < 3]
        for x in c['faqs']:
            if qcount.get(x['q'], 0) >= 3 and x['q'] not in [g['q'] for g in generic]: generic.append(x)
        if own: base['faqs'] = own
        if c['videos']: base['videos'] = c['videos']
        if c['downloads']: base['downloads'] = c['downloads']
        if c['gallery']: base['gallery'] = c['gallery']
        base['legacyLinks'] = c['links']
        if slug in BLOGS:
            coll = 'blogs'
            base['category'] = c['badge'] or 'Guides'
            if c['published']: base['published'] = c['published']
            if c['modified']: base['updated'] = c['modified']
        elif slug.startswith('project-'):
            coll = 'projects'
            if 'Request confirmed project details' in c['body'] or 'Project documentation' in c['lead']:
                base['placeholder'] = True
        elif slug in INDUSTRIES:
            coll = 'industries'
        elif slug in PAGES:
            coll = 'pages'
        else:
            coll = 'products'
            cr = crumbs(c['soup'])
            if len(cr) >= 3 and cr[1] == 'Products': base['crumbCategory'] = cr[2] if len(cr) >= 4 else ''
            if c['bullets']: base['bullets'] = c['bullets']
            if c['keyspecs']: base['keySpecs'] = c['keyspecs']
            if c['related']: base['related'] = c['related']
            if c['bestfor']: base['bestFor'] = c['bestfor']
            if c['materials']: base['materials'] = c['materials']
        write(coll, slug, base, c['body'])
        counts[coll] = counts.get(coll, 0) + 1
    json.dump(generic, open(os.path.join(ROOT, 'src', 'data', 'company-faqs.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(used_images), open(os.path.join(ROOT, 'scripts', 'migrate', 'used-images.json'), 'w'), indent=0)
    print(counts, len(used_images))

if __name__ == '__main__':
    main()
