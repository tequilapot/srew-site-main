import sys
from xml.sax.saxutils import escape
FONT='font-family="Arial,Helvetica,sans-serif"'
STY={'l':('#eef2f7','#0f1b2d','#0f1b2d'),'d':('#0f1b2d','#0f1b2d','#ffffff'),'a':('#f2b705','#0f1b2d','#0f1b2d'),'b':('#dbe8f7','#1f5fae','#0f1b2d')}
def make(path,title,rows,note=None,W=1280,H=720,label=''):
    flat=[n for r in rows for n in r]; rows=[flat[i:i+4] for i in range(0,len(flat),4)]
    X0=50; CW=1180
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(label or title)}">',
       f'<rect width="{W}" height="{H}" fill="#f6f8fb"/>',
       '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f5fae"/></marker></defs>',
       f'<text x="{X0}" y="62" {FONT} font-size="34" font-weight="700" fill="#0f1b2d">{escape(title)}</text>',
       f'<rect x="{X0}" y="80" width="110" height="5" fill="#f2b705"/>']
    top=130; bottom=H-(70 if note else 30)
    nr=len(rows); rh=(bottom-top)/nr
    pos=[]
    for r,row in enumerate(rows):
        n=len(row); gap=30; bw=(CW-gap*(n-1))/4; bh=min(130,rh-50)
        y=top+r*rh+(rh-bh)/2
        rp=[]
        for i,(lines,st) in enumerate(row):
            slot=(3-i) if r%2 else i; x=X0+slot*(bw+gap); f,sk,tc=STY[st]
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="14" fill="{f}" stroke="{sk}" stroke-width="1.6"/>')
            ls=lines if isinstance(lines,list) else [lines]
            for j,l in enumerate(ls):
                ty=y+bh/2+(j-(len(ls)-1)/2)*24+6
                o.append(f'<text x="{x+bw/2:.0f}" y="{ty:.0f}" text-anchor="middle" {FONT} font-size="20" {"font-weight=\"700\" " if j==0 else ""}fill="{tc}">{escape(l)}</text>')
            rp.append((x,y,bw,bh))
        pos.append(rp)
        for i in range(n-1):
            yy=y+bh/2
            if r%2: x1=rp[i][0]; x2=rp[i+1][0]+rp[i+1][2]; x2=x2+4
            else: x1=rp[i][0]+rp[i][2]; x2=rp[i+1][0]
            o.append(f'<line x1="{x1:.0f}" y1="{yy:.0f}" x2="{x2-2:.0f}" y2="{yy:.0f}" stroke="#1f5fae" stroke-width="3" marker-end="url(#a)"/>')
    for r in range(nr-1):
        a=pos[r][-1]; b=pos[r+1][0]
        x=a[0]+a[2]/2; o.append(f'<line x1="{x:.0f}" y1="{a[1]+a[3]:.0f}" x2="{b[0]+b[2]/2:.0f}" y2="{b[1]-2:.0f}" stroke="#1f5fae" stroke-width="3" marker-end="url(#a)"/>')
    if note: o.append(f'<text x="{X0}" y="{H-30}" {FONT} font-size="21" fill="#4a5568">{escape(note)}</text>')
    o.append('</svg>')
    open(path,'w').write('\n'.join(o))
