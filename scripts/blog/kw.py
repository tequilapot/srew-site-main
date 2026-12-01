import json,sys,re
KW=json.load(open('/workspace/srew-blog-topics/kw/ubersuggest_in.json'))
for term in sys.argv[1:]:
    r=[(v['volume'],v['sd'],k) for k,v in KW.items() if all(t in k for t in term.split('+'))]
    r.sort(reverse=True); print('##',term, ' ; '.join(f'{k} {v}/{s}' for v,s,k in r[:14]))
