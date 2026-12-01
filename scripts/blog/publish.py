#!/usr/bin/env python3
"""Compile article sources (scripts/blog/articles/*.md) into src/content/blogs/<slug>.md.
Validates: no em/en dashes, word counts, FAQ count, internal links, prices (must be SREW published prices)."""
import json, os, re, sys, glob
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from images import POOL
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TF = os.environ.get('TOPICS_FILE', '/workspace/srew-blog-topics/topics.json'); TOPICS = json.load(open(TF))
BYN = {t['number']: t for t in TOPICS}
KW = json.load(open('/workspace/srew-blog-topics/kw/ubersuggest_in.json'))
FACTS = open('/workspace/srew-blog-topics/facts.txt').read()
PRODUCTS = {os.path.splitext(f)[0] for f in os.listdir(f'{ROOT}/src/content/products')}
PROJECTS = {os.path.splitext(f)[0] for f in os.listdir(f'{ROOT}/src/content/projects')}
STATIC = {'', 'products', 'projects', 'blogs', 'industries', 'contact', 'videos', 'faq', 'about', 'spare-parts', 'industry-construction', 'industry-mining', 'industry-recycling', 'industry-sand', 'returns-warranty', 'shipping-policy'}
BLOGS_DIR = f'{ROOT}/src/content/blogs'
SRC_SLUGS = {}

def parse(path):
    raw = open(path, encoding='utf-8').read()
    _, head, body = raw.split('---\n', 2)
    meta = {'take': [], 'faq': []}
    key = None
    for line in head.split('\n'):
        if not line.strip(): continue
        if line.startswith('- ') and key == 'take': meta['take'].append(line[2:].strip()); continue
        if line.startswith('Q: '): meta['faq'].append({'q': line[3:].strip(), 'a': ''}); key = 'faq'; continue
        if line.startswith('A: '): meta['faq'][-1]['a'] = line[3:].strip(); continue
        m = re.match(r'^([a-z0-9]+):\s?(.*)$', line)
        if m:
            key = m.group(1); v = m.group(2).strip()
            if key not in ('take', 'faq'): meta[key] = v
            continue
        if key == 'faq' and meta['faq']: meta['faq'][-1]['a'] += ' ' + line.strip()
        elif key and key not in ('take', 'faq'): meta[key] += ' ' + line.strip()
    return meta, body.strip()

def img_url(iid):
    src, alt = POOL[iid]
    out = f'/images/blog/{iid}-800.webp'
    dst = f'{ROOT}/public{out}'
    if not os.path.exists(dst):
        im = Image.open(f'{ROOT}/public/{src}').convert('RGB')
        if im.width > 800: im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
        im.save(dst, 'WEBP', quality=78, method=6)
    return out, alt

def figure(iid, cap):
    if iid.startswith('svg:'):
        name = iid[4:]
        return f'<figure><img src="/images/blog/diagrams/{name}.svg" alt="{cap}" width="800" height="450" loading="lazy" decoding="async" /><figcaption>{cap}</figcaption></figure>'
    url, alt = img_url(iid)
    w, h = Image.open(f'{ROOT}/public{url}').size
    return f'<figure><img src="{url}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async" /><figcaption>{cap}</figcaption></figure>'

def words(s): return len(re.findall(r"[A-Za-z0-9₹][\w'%.,₹/+-]*", re.sub(r'<[^>]+>|\]\([^)]*\)', ' ', s)))

def check_prices(text, where, errs):
    for m in re.finditer(r'₹\s?([\d,]+(?:\.\d+)?)(\s?(lakh|crore))?', text):
        amt = '₹' + m.group(1).rstrip(',.')
        if amt not in FACTS: errs.append(f'{where}: price {amt} not in SREW published facts')

def build(path, all_slugs, date):
    meta, body = parse(path)
    errs = []
    n = int(meta['n']); t = BYN[n]
    slug = meta.get('slug') or t['slug']
    full = json.dumps(meta, ensure_ascii=False) + body
    if '\u2014' in full or '\u2013' in full: errs.append('em/en dash present')
    body = re.sub(r'\[\[fig:([a-z0-9:-]+)\|([^\]]+)\]\]', lambda m: figure(m.group(1), m.group(2)), body)
    for l in re.findall(r'\]\((/[^)#\s]*)', body):
        s = l.strip('/')
        if s.startswith('blogs/'):
            if s[6:] not in all_slugs: errs.append(f'bad blog link {l}')
        elif s not in PRODUCTS and s not in PROJECTS and s not in STATIC: errs.append(f'bad link {l}')
    plinks = {l.strip('/') for l in re.findall(r'\]\((/[a-z0-9-]+)\)', body)} & PRODUCTS
    if len(plinks) < 2: errs.append(f'only {len(plinks)} product links in body')
    bw = words(body); fw = sum(words(f['q'] + ' ' + f['a']) for f in meta['faq'])
    tw = bw + fw + words(meta.get('answer', '') + ' ' + ' '.join(meta['take']))
    if bw < 580: errs.append(f'body only {bw} words')
    if tw < 820: errs.append(f'total only {tw} words')
    if len(meta['faq']) < 4: errs.append('fewer than 4 FAQs')
    if not meta['take'] or len(meta['take']) < 3: errs.append('fewer than 3 takeaways')
    check_prices(body + ' ' + json.dumps(meta, ensure_ascii=False), slug, errs)
    prods = [p.strip() for p in meta['prods'].split(',')] if meta.get('prods') else t['related_products']
    projs = [p.strip() for p in meta['projs'].split(',')] if meta.get('projs') else t['related_projects']
    for p in prods:
        if p not in PRODUCTS: errs.append(f'bad product {p}')
    for p in projs:
        if p not in PROJECTS: errs.append(f'bad project {p}')
    if meta['img'].startswith('hero:'):
        url, alt = f"/images/blog/hero-{meta['img'][5:]}.webp", meta['alt']
        if not os.path.exists(f'{ROOT}/public{url}'): errs.append('missing hero ' + url)
    else: url, alt = img_url(meta['img'])
    kw = meta.get('kw', t['primary_keyword'] or '')
    kw2 = [k.strip() for k in meta.get('kw2', '').split(';') if k.strip()]
    fm = {
        'title': meta['title'], 'description': meta['desc'], 'h1': meta['h1'], 'lead': meta.get('lead', ''),
        'hero': {'src': url, 'alt': meta.get('alt', alt)},
        'category': t['category'], 'keyword': kw, 'secondaryKeywords': kw2, 'answer': meta['answer'],
        'takeaways': meta['take'], 'relatedProducts': prods, 'relatedProjects': projs,
        'tags': [x.strip() for x in meta['tags'].split(',')] if meta.get('tags') else t['tags'],
        'faqs': meta['faq'], 'published': date, 'updated': date, 'isNew': True,
        'fit': meta.get('fit', t['fit']), 'topicNo': n, 'family': t['family'],
    }
    if meta.get('scope'): fm['scopeNote'] = meta['scope']
    if len(fm['title']) > 75: errs.append(f'title too long ({len(fm["title"])})')
    if not (110 <= len(fm["description"]) <= 175): errs.append(f'description length {len(fm["description"])}')
    return slug, fm, body, errs, bw, tw, kw, kw2

def main():
    date = os.environ.get('PUB_DATE', '2026-12-01')
    files = sorted(glob.glob(f'{os.path.dirname(__file__)}/articles/*.md'))
    if len(sys.argv) > 1: files = [f for f in files if any(os.path.basename(f).startswith(a) for a in sys.argv[1:])] if sys.argv[1] != 'all' else files
    all_files = sorted(glob.glob(f'{os.path.dirname(__file__)}/articles/*.md'))
    existing = {os.path.splitext(f)[0] for f in os.listdir(BLOGS_DIR)}
    pre = {}
    for f in all_files:
        m, _ = parse(f); n = int(m['n']); pre[n] = m.get('slug') or BYN[n]['slug']
    all_slugs = existing | set(pre.values())
    bad = 0; report = []
    for f in files:
        slug, fm, body, errs, bw, fw, kw, kw2 = build(f, all_slugs, date)
        if errs:
            bad += 1; print('FAIL', os.path.basename(f), slug, errs); continue
        out = f'{BLOGS_DIR}/{slug}.md'
        if os.path.exists(out):
            old = open(out).read()
            mm = re.search(r'"published": "([\d-]+)"', old)
            if mm: fm['published'] = mm.group(1)
        with open(out, 'w', encoding='utf-8') as fh:
            fh.write('---\n' + json.dumps(fm, ensure_ascii=False, indent=1) + '\n---\n\n' + body + '\n')
        t = BYN[fm['topicNo']]
        t['published_slug'] = slug; t['url'] = f'https://www.srewprojects.com/blogs/{slug}'
        t['h1'] = fm['h1']; t['fit'] = fm['fit']; t['body_words'] = bw; t['total_words'] = fw
        t['primary_keyword'] = kw; v = KW.get(kw.lower())
        t['primary_volume_in'] = v['volume'] if v else None; t['primary_sd'] = v['sd'] if v else None
        t['keyword_source'] = 'Ubersuggest match_keywords, India (locId 2356), 2026-12-01' if v else 'editorial (no Ubersuggest data for this exact phrase)'
        t['secondary_keywords'] = [{'kw': k, 'volume_in': (KW.get(k.lower()) or {}).get('volume'), 'sd': (KW.get(k.lower()) or {}).get('sd')} for k in kw2]
        t['related_products'] = fm['relatedProducts']; t['related_projects'] = fm['relatedProjects']; t['status'] = 'published'
        report.append((fm['topicNo'], slug, bw, fw))
    json.dump(TOPICS, open(TF, 'w'), indent=1, ensure_ascii=False)
    for r in report: print('OK', *r)
    print(f'{len(report)} ok, {bad} failed')
    sys.exit(1 if bad else 0)
main()
