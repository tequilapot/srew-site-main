p='scripts/blog/publish.py'
s=open(p).read()
if 'topics-F' not in s:
    s=s.replace("json.dump(TOPICS, open('/workspace/srew-blog-topics/topics.json', 'w')","json.dump([t for t in TOPICS if t['number'] in {r[0] for r in report}], open('/workspace/srew-blog-topics/topics-F.json', 'w')")
if 'svg hero' not in s:
    s=s.replace("    url, alt = img_url(meta['img'])\n","    if meta['img'].startswith('svg:'):\n        url, alt = f\"/images/blog/diagrams/{meta['img'][4:]}.svg\", meta.get('alt', '')\n        if not alt: errs.append('svg hero needs alt')\n    else:\n        url, alt = img_url(meta['img'])\n")
open(p,'w').write(s)
