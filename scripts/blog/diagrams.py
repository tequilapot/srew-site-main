# Self-made flow diagrams (SVG) for blog articles. Simple boxes and arrows, SREW colours.
import os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'images', 'blog', 'diagrams')
INK, ACC, BLUE, MIST = '#0f1b2d', '#f2b705', '#1f5fae', '#eef2f7'
def svg(name, title, nodes, edges, note=''):
    W, H = 800, 450
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f5fae"/></marker></defs>',
         f'<text x="24" y="38" font-family="Arial,Helvetica,sans-serif" font-size="20" font-weight="700" fill="{INK}">{title}</text>']
    pos = {}
    for k, (x, y, w, h, label, kind) in nodes.items():
        pos[k] = (x, y, w, h)
        fill = {'main': INK, 'acc': ACC, 'soft': MIST}[kind]; tc = '#ffffff' if kind == 'main' else INK
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')
        lines = label.split('|')
        for i, ln in enumerate(lines):
            ty = y + h / 2 + (i - (len(lines) - 1) / 2) * 17 + 5
            s.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="14" fill="{tc}">{ln}</text>')
    for a, b, lab in edges:
        ax, ay, aw, ah = pos[a]; bx, by, bw, bh = pos[b]
        acx, acy, bcx, bcy = ax + aw / 2, ay + ah / 2, bx + bw / 2, by + bh / 2
        if abs(bcx - acx) >= abs(bcy - acy):
            x1 = ax + aw if bcx > acx else ax; x2 = bx if bcx > acx else bx + bw; y1, y2 = acy, bcy
        else:
            y1 = ay + ah if bcy > acy else ay; y2 = by if bcy > acy else by + bh; x1, x2 = acx, bcx
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#a)"/>')
        if lab: s.append(f'<text x="{(x1 + x2) / 2 + 4}" y="{(y1 + y2) / 2 - 6}" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#5b6778">{lab}</text>')
    if note: s.append(f'<text x="24" y="{H - 18}" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#5b6778">{note}</text>')
    s.append('</svg>')
    open(os.path.join(OUT, name + '.svg'), 'w').write('\n'.join(s))
N = 'Diagram: SREW Projects. Simplified; final flow sheets depend on material tests and site layout.'
svg('crushing-circuit', 'Typical 3-stage crushing and screening circuit', {
 'f': (24, 80, 130, 60, 'Hopper +|grizzly feeder', 'soft'), 'j': (200, 80, 130, 60, 'Jaw crusher|(primary)', 'main'),
 's': (376, 80, 130, 60, 'Surge pile /|hopper', 'soft'), 'c': (552, 80, 130, 60, 'Cone crusher|(secondary)', 'main'),
 'sc': (552, 220, 130, 60, 'Vibrating screen|(3-deck)', 'acc'), 'v': (376, 220, 130, 60, 'VSI crusher|(M-Sand, shape)', 'main'),
 'p': (200, 340, 482, 56, '40 mm | 20 mm | 12 mm | 6 mm | M-Sand stockpiles', 'soft')},
 [('f', 'j', ''), ('j', 's', ''), ('s', 'c', ''), ('c', 'sc', ''), ('sc', 'v', 'oversize / sand feed'), ('v', 'sc', ''), ('sc', 'p', 'sized products')], N)
svg('sand-washing-circuit', 'Typical M-Sand washing and fines recovery circuit', {
 'v': (24, 90, 140, 60, 'VSI crusher|0 to 4.75 mm', 'main'), 'w': (210, 90, 150, 60, 'Sand washer|(bucket / spiral)', 'main'),
 'p': (406, 90, 130, 60, 'Sump + slurry|pump', 'soft'), 'h': (582, 90, 150, 60, 'Hydrocyclone|(fines recovery)', 'acc'),
 'd': (582, 230, 150, 60, 'Dewatering|screen', 'main'), 's': (582, 350, 150, 56, 'Washed M-Sand|stockpile', 'soft'),
 'pond': (210, 250, 230, 60, 'Settling pond / thickener|(water reuse)', 'soft')},
 [('v', 'w', ''), ('w', 'p', ''), ('p', 'h', ''), ('h', 'd', 'underflow'), ('w', 'd', ''), ('d', 's', ''), ('h', 'pond', ''), ('pond', 'w', 'recycled water')], N)
svg('sand-dryer-flow', 'Typical rotary drum sand drying line', {
 'h': (24, 90, 130, 60, 'Wet sand|feed hopper', 'soft'), 'b': (200, 90, 130, 60, 'Belt / screw|feeder', 'soft'),
 'd': (376, 80, 190, 80, 'Rotary drum dryer|+ burner', 'main'), 'c': (612, 90, 160, 60, 'Cyclone +|bag filter', 'acc'),
 's': (376, 240, 190, 60, 'Cooling / screening', 'soft'), 'si': (376, 350, 190, 56, 'Dry sand silo', 'main')},
 [('h', 'b', ''), ('b', 'd', ''), ('d', 'c', 'exhaust air + dust'), ('d', 's', 'dry sand'), ('s', 'si', '')], N)
svg('rmc-plant-flow', 'How a ready mix concrete (RMC) batching plant is fed', {
 'ag': (24, 80, 160, 60, 'Aggregate bins|(sand, 10/20 mm)', 'soft'), 'aw': (24, 200, 160, 60, 'Aggregate weigh|conveyor / skip', 'soft'),
 'si': (300, 70, 150, 70, 'Cement / fly ash|silos', 'main'), 'sc': (300, 200, 150, 60, 'Screw conveyor', 'acc'),
 'cw': (300, 300, 150, 56, 'Cement weigh|hopper', 'soft'), 'm': (560, 200, 180, 70, 'Concrete mixer|(twin-shaft / planetary)', 'main'),
 'wa': (560, 80, 180, 60, 'Water + admixture|dosing', 'soft'), 't': (560, 340, 180, 56, 'Transit mixer', 'soft')},
 [('ag', 'aw', ''), ('aw', 'm', ''), ('si', 'sc', ''), ('sc', 'cw', ''), ('cw', 'm', ''), ('wa', 'm', ''), ('m', 't', '')],
 'Diagram: SREW Projects. SREW makes silos, screw conveyors and aggregate equipment; it does not manufacture batching plants or mixers.')
svg('silo-aeration', 'Cement silo discharge: aeration and screw conveyor', {
 'b': (24, 120, 150, 60, 'Roots blower|(low-pressure air)', 'soft'), 'si': (300, 60, 180, 120, 'Cement silo|(aeration pads|in the cone)', 'main'),
 'f': (300, 230, 180, 50, 'Butterfly valve', 'soft'), 'sc': (300, 330, 180, 56, 'Screw conveyor', 'acc'),
 'w': (590, 330, 180, 56, 'Weigh hopper / mixer', 'soft'), 'df': (590, 80, 180, 60, 'Silo top dust filter|+ safety valve', 'soft')},
 [('b', 'si', 'air to pads'), ('si', 'f', ''), ('f', 'sc', ''), ('sc', 'w', ''), ('si', 'df', 'vent')],
 'Diagram: SREW Projects. SREW fabricates silos and screw conveyors; blowers are bought-out items from specialist makers.')
svg('cd-recycling-flow', 'Typical C&D waste recycling flow', {
 'r': (24, 90, 140, 60, 'Sorting yard|(remove wood, metal)', 'soft'), 'g': (200, 90, 140, 60, 'Grizzly feeder|(soil out)', 'soft'),
 'j': (376, 90, 140, 60, 'Jaw / HSI|crusher', 'main'), 'm': (552, 90, 140, 60, 'Magnet +|hand picking', 'acc'),
 's': (552, 230, 140, 60, 'Vibrating screen', 'main'), 'w': (376, 230, 140, 60, 'Sand washing|(optional)', 'soft'),
 'p': (200, 350, 492, 56, 'Recycled aggregate | recycled sand | fill material', 'soft')},
 [('r', 'g', ''), ('g', 'j', ''), ('j', 'm', ''), ('m', 's', ''), ('s', 'w', 'fines'), ('s', 'p', ''), ('w', 'p', '')], N)
print('ok')
