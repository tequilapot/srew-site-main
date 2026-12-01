# Self-made hero diagrams (1280x548) for articles whose subject has no matching SREW photo.
import os, textwrap, subprocess, sys
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = f'{ROOT}/public/images/blog'
TMP = '/tmp/srew-heroes'; os.makedirs(TMP, exist_ok=True)
INK, ACC, BLUE, MIST, GREY = '#0f1b2d', '#f2b705', '#1f5fae', '#eef2f7', '#5b6778'
W, H = 1280, 548
F = 'font-family="Arial,Helvetica,sans-serif"'
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def head(title, sub):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{MIST}"/><rect width="{W}" height="8" fill="{ACC}"/>',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f5fae"/></marker></defs>',
         f'<text x="64" y="76" {F} font-size="34" font-weight="700" fill="{INK}">{esc(title)}</text>',
         f'<text x="64" y="108" {F} font-size="18" fill="{GREY}">{esc(sub)}</text>']
    return s
def foot(s, note):
    s.append(f'<text x="64" y="{H-24}" {F} font-size="14" fill="{GREY}">{esc(note)}</text></svg>'); return '\n'.join(s)
NOTE = 'Diagram: SREW Projects. Simplified for explanation; confirm details with your equipment supplier.'
def cards(title, sub, items, note=NOTE, cols=None):
    n = len(items); cols = cols or n; rows = -(-n // cols)
    gap = 22; cw = (W - 128 - gap * (cols - 1)) / cols
    def need(h, lines): return 42 + (len(textwrap.wrap(h, int(cw / 11))) - 1) * 24 + 12 + sum(len(textwrap.wrap(l, int(cw / 9.6))) for l in lines) * 26 + 30
    avail = (H - 150 - 70 - gap * (rows - 1)) / rows
    ch = min(avail, max(need(h, l) for h, l in items)); top0 = 140 + (avail * rows + gap * (rows - 1) - (ch * rows + gap * (rows - 1))) / 2
    s = head(title, sub)
    for i, (h, lines) in enumerate(items):
        r, c = divmod(i, cols); x = 64 + c * (cw + gap); y = top0 + r * (ch + gap)
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="#fff" stroke="#cfd8e3"/><rect x="{x}" y="{y}" width="{cw}" height="9" rx="4" fill="{ACC if i % 2 == 0 else BLUE}"/>')
        for k, ln in enumerate(textwrap.wrap(h, int(cw / 11))):
            s.append(f'<text x="{x+18}" y="{y+42+k*24}" {F} font-size="21" font-weight="700" fill="{INK}">{esc(ln)}</text>')
        hy = y + 42 + (len(textwrap.wrap(h, int(cw / 11))) - 1) * 24 + 12
        for ln in lines:
            for k, w in enumerate(textwrap.wrap(ln, int(cw / 9.6))):
                yy = hy + 26; hy += 26
                s.append(f'<text x="{x+18+(0 if k==0 else 12)}" y="{yy}" {F} font-size="18" fill="{INK}">{esc(("• " if k==0 else "") + w)}</text>')
    return foot(s, note)
def flow(title, sub, labels, per_row=None, note=NOTE, edge_labels=None):
    n = len(labels); per_row = per_row or n; rows = -(-n // per_row)
    gap = 48; bw = (W - 128 - gap * (per_row - 1)) / per_row; bh = 110 if rows == 1 else 100
    top = 190 if rows == 1 else 160; vgap = 70
    s = head(title, sub); pos = []
    for i, lab in enumerate(labels):
        r, c = divmod(i, per_row)
        if r % 2 == 1: c = per_row - 1 - c
        x = 64 + c * (bw + gap); y = top + r * (bh + vgap); pos.append((x, y))
        kind = ['main', 'acc', 'soft'][i % 3] if False else ('main' if i % 2 == 0 else 'soft')
        fill = INK if kind == 'main' else '#fff'; tc = '#fff' if kind == 'main' else INK
        s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        s.append(f'<text x="{x+14}" y="{y+22}" {F} font-size="14" font-weight="700" fill="{ACC if kind=="main" else BLUE}">{i+1}</text>')
        ls = textwrap.wrap(lab, int(bw / 10.5)); sy = y + bh / 2 + 12 - (len(ls) - 1) * 10
        for k, ln in enumerate(ls):
            s.append(f'<text x="{x+bw/2}" y="{sy+k*21}" text-anchor="middle" {F} font-size="18" font-weight="600" fill="{tc}">{esc(ln)}</text>')
    for i in range(n - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2:
            if x2 > x1: a, b, ay = x1 + bw, x2, y1 + bh / 2; s.append(f'<line x1="{a}" y1="{ay}" x2="{b-2}" y2="{ay}" stroke="{BLUE}" stroke-width="3" marker-end="url(#a)"/>')
            else: a, b, ay = x1, x2 + bw, y1 + bh / 2; s.append(f'<line x1="{a}" y1="{ay}" x2="{b+2}" y2="{ay}" stroke="{BLUE}" stroke-width="3" marker-end="url(#a)"/>')
            if edge_labels and edge_labels.get(i): s.append(f'<text x="{(a+b)/2}" y="{ay-10}" text-anchor="middle" {F} font-size="13" fill="{GREY}">{esc(edge_labels[i])}</text>')
        else:
            cx = x1 + bw / 2; s.append(f'<line x1="{cx}" y1="{y1+bh}" x2="{cx}" y2="{y2-2}" stroke="{BLUE}" stroke-width="3" marker-end="url(#a)"/>')
    return foot(s, note)
def render(name, svg, alt):
    p = f'{TMP}/{name}.svg'; open(p, 'w').write(svg)
    html = f'{TMP}/{name}.html'; open(html, 'w').write(f'<html><body style="margin:0">{svg}</body></html>')
    png = f'{TMP}/{name}.png'
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', f'--screenshot={png}', f'--window-size={W},{H}', f'file://{html}'], check=True, capture_output=True)
    im = Image.open(png).convert('RGB')
    if im.size != (W, H): im = im.crop((0, 0, W, H))
    im.save(f'{OUT}/hero-{name}.webp', 'WEBP', quality=88, method=6)
    return alt
HEROES = {}
def add(name, alt, svg): HEROES[name] = (alt, svg)
