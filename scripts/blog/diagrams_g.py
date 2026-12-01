# Stream G self-made wide diagrams (SVG, 21:9 hero-friendly). Simple boxes and arrows, SREW colours.
import os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'images', 'blog', 'diagrams')
INK, ACC, BLUE, MIST = '#0f1b2d', '#f2b705', '#1f5fae', '#eef2f7'
W, H = 1050, 450
def svg(name, title, nodes, edges, note=''):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f5fae"/></marker></defs>',
         f'<text x="24" y="38" font-family="Arial,Helvetica,sans-serif" font-size="21" font-weight="700" fill="{INK}">{title}</text>']
    pos = {}
    for k, (x, y, w, h, label, kind) in nodes.items():
        y += 22
        pos[k] = (x, y, w, h)
        fill = {'main': INK, 'acc': ACC, 'soft': MIST}[kind]; tc = '#ffffff' if kind == 'main' else INK
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')
        lines = label.split('|')
        for i, ln in enumerate(lines):
            ty = y + h / 2 + (i - (len(lines) - 1) / 2) * 17 + 5
            wt = '700' if i == 0 and len(lines) > 1 else '400'
            s.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="14" font-weight="{wt}" fill="{tc}">{ln}</text>')
    for a, b, lab in edges:
        ax, ay, aw, ah = pos[a]; bx, by, bw, bh = pos[b]
        acx, acy, bcx, bcy = ax + aw / 2, ay + ah / 2, bx + bw / 2, by + bh / 2
        if abs(bcx - acx) >= abs(bcy - acy) * 1.4:
            x1 = ax + aw if bcx > acx else ax; x2 = bx if bcx > acx else bx + bw; y1, y2 = acy, bcy
        else:
            y1 = ay + ah if bcy > acy else ay; y2 = by if bcy > acy else by + bh; x1, x2 = acx, bcx
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#a)"/>')
        if lab: s.append(f'<text x="{(x1 + x2) / 2 + 4}" y="{(y1 + y2) / 2 - 6}" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#5b6778">{lab}</text>')
    if note: s.append(f'<text x="24" y="{H - 16}" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#5b6778">{note}</text>')
    s.append('</svg>')
    open(os.path.join(OUT, name + '.svg'), 'w').write('\n'.join(s))

def row(items, y, h=76, x0=24, gap=30, w=None, prefix='n'):
    """items: list of (key,label,kind). Returns node dict, evenly spaced across W."""
    n = len(items)
    w = w or int((W - 2 * x0 - gap * (n - 1)) / n)
    d = {}
    for i, (k, lab, kind) in enumerate(items):
        d[k] = (x0 + i * (w + gap), y, w, h, lab, kind)
    return d
def chain(keys): return [(keys[i], keys[i + 1], '') for i in range(len(keys) - 1)]
SRC = 'Diagram: SREW Projects. Simplified illustration; details depend on the plant maker and site.'

# 1 RMC attachments
n = {}
n.update(row([('a', 'Moisture probe|corrects added water', 'soft'), ('b', 'Admixture scale|doses by weight', 'soft'), ('c', 'Ice flaker or chilled water|only for hot-weather limits', 'soft'), ('d', 'Cement and fly ash|silo + screw conveyor', 'acc')], 70))
n['m'] = (380, 220, 290, 70, 'Mixer|(bought-out plant item)', 'main')
n['q'] = (380, 330, 290, 60, 'Slump and temperature check at dispatch', 'acc')
svg('g-rmc-attachments', 'RMC plant add-ons: what feeds the mixer', n, [('a', 'm', ''), ('b', 'm', ''), ('c', 'm', ''), ('d', 'm', ''), ('m', 'q', '')], 'Diagram: SREW Projects. SREW makes the silo and screw conveyor; batching plants and add-ons come from specialist makers.')
# 2 urban noise and dust
n = row([('g', 'Gate|paved road + wheel wash', 'soft'), ('c', 'Enclosed crusher|with dust extraction', 'main'), ('s', 'Covered screen|rubber or PU decks', 'main'), ('b', 'Covered belt|hoods + skirts', 'soft'), ('p', 'Stockpile|mist sprays + wind barrier', 'soft')], 80, h=84)
n.update(row([('x', 'Noise barrier|earth bund on the home side', 'acc'), ('l', 'Chute liners|cut impact noise', 'acc'), ('f', 'Closed silo|roof filter + safety valve', 'acc')], 250, h=70, w=300, gap=60, x0=60))
svg('g-urban-noise-dust', 'Low-noise, low-dust crushing plant: where each measure goes', n, chain(['g', 'c', 's', 'b', 'p']) + [('x', 'c', ''), ('l', 's', ''), ('f', 'p', '')], 'Diagram: SREW Projects. Check your consent conditions and contract for the actual limits.')
# 3 blower noise
n = row([('i', 'Inlet filter|+ silencer', 'soft'), ('h', 'Roots blower|in sealed, ventilated hood', 'main'), ('o', 'Outlet silencer', 'soft'), ('j', 'Flexible joint|+ lagged pipe', 'soft'), ('t', 'To silo aeration|and screw conveyor', 'acc')], 80, h=84)
n.update(row([('v', 'Anti-vibration mounts|stop floor-borne noise', 'acc'), ('m', 'Measure dB(A)|at 1 m, rated load', 'acc')], 250, h=70, w=300, gap=60, x0=170))
svg('g-blower-noise', 'Roots blower noise control: the air path and the add-ons', n, chain(['i', 'h', 'o', 'j', 't']) + [('v', 'h', ''), ('m', 'h', '')], 'Diagram: SREW Projects. SREW makes silos and screw conveyors; blowers are bought-out items.')
# 4 PLC vs SCADA
n = row([('s', 'Sensors|load cells, proximity, limits', 'soft'), ('p', 'PLC batch controller|real-time control + interlocks', 'main'), ('d', 'Outputs|contactors, valves, drives', 'soft')], 70, h=84)
n['c'] = (394, 230, 310, 80, 'SCADA PC|screens, recipes, alarms, reports', 'soft')
n['e'] = (60, 330, 300, 60, 'Edge buffer|keeps records if PC is off', 'acc')
n['r'] = (690, 330, 300, 60, 'Database and printed batch records', 'acc')
svg('g-plc-scada', 'PLC runs the plant, SCADA supervises and records', n, chain(['s', 'p', 'd']) + [('p', 'c', 'data up, recipes down'), ('c', 'r', ''), ('c', 'e', '')], 'Diagram: SREW Projects. Keep interlocks in the PLC, never only in the PC.')
# 5 baghouse
n = row([('i', 'Dusty air in|from crusher or silo', 'soft'), ('b', 'Filter bags|dust cake builds up', 'main'), ('f', 'Clean air|fan + stack', 'soft')], 70, h=84)
n['g'] = (340, 320, 370, 56, 'Differential pressure gauge across the bags', 'acc')
n['p'] = (24, 200, 300, 70, 'Pulse valves + dry|compressed air clean the bags', 'soft')
n['h'] = (726, 200, 300, 70, 'Hopper + rotary valve|dust discharge', 'soft')
svg('g-baghouse', 'Baghouse: air path and where to read the pressure drop', n, chain(['i', 'b', 'f']) + [('g', 'b', ''), ('p', 'b', ''), ('b', 'h', '')], 'Diagram: SREW Projects. Use the DP range in the maker manual.')
# 6 gearbox
ent = [('e1', 'Breather|draws in damp, dusty air'), ('e2', 'Shaft seal|worn lips let dust in'), ('e3', 'Washdown|water forced past seals'), ('e4', 'Dirty top-up|funnel, drum, plug')]
fix = [('f1', 'Desiccant breather'), ('f2', 'V-ring or labyrinth guard'), ('f3', 'Cover seals when washing'), ('f4', 'Sealed drums, clean funnels')]
n = {}
for i, ((k, l), (k2, l2)) in enumerate(zip(ent, fix)):
    y = 62 + i * 88
    n[k] = (24, y, 330, 66, l.replace('|', '|'), 'soft'); n[k2] = (400, y, 300, 66, l2, 'acc')
n['g'] = (760, 100, 266, 240, 'Gearbox|clean oil, cool, dry|long bearing and gear life|sample oil on schedule', 'main')
svg('g-gearbox-contamination', 'How water and dust enter a gearbox, and the fix for each', n, [(f'e{i}', f'f{i}', '') for i in range(1, 5)] + [(f'f{i}', 'g', '') for i in range(1, 5)], 'Diagram: SREW Projects. Follow the gearbox maker for oil grade and change interval.')
# 7 sensor fault finding (snake)
a = row([('1', '1 Isolate|lock out and tag', 'main'), ('2', '2 Look|gap, dirt, bent target', 'soft'), ('3', '3 LED test|move the target by hand', 'soft')], 80, h=84)
b = row([('6', '6 Swap|known good sensor', 'acc'), ('5', '5 Supply and earth|24 V ripple, shield', 'soft'), ('4', '4 Cable and terminals|wiggle test, corrosion', 'soft')], 230, h=84)
n = {**a, **b}
svg('g-sensor-faultfind', 'Proximity sensor false alarm: fault-finding order', n, [('1', '2', ''), ('2', '3', ''), ('3', '4', ''), ('4', '5', ''), ('5', '6', '')], 'Diagram: SREW Projects. Never bridge an interlock to keep running.')
# 8 emergency protocol
a = row([('1', '1 Stop and isolate|lock out, tag', 'main'), ('2', '2 Inform|hold trucks, note batch time', 'soft'), ('3', '3 Time window|mix, heat, admixture', 'soft')], 70, h=84)
b = row([('6', '6 Log the cause|and fix', 'acc'), ('5', '5 Wash out|inspect liners and doors', 'soft'), ('4', '4 Empty the mixer|power, alternate power, manual', 'main')], 230, h=84)
n = {**a, **b}
svg('g-mixer-emergency', 'Plant stops with concrete in the mixer: sequence', n, [('1', '2', ''), ('2', '3', ''), ('3', '4', ''), ('4', '5', ''), ('5', '6', '')], 'Diagram: SREW Projects. Follow the plant maker manual and site safety rules.')
# 9 winter plant
n = row([('b', 'Boiler or heater|hot water', 'soft'), ('t', 'Buffer tank|steady temperature', 'soft'), ('v', 'Blending valve|hits target water temp', 'soft'), ('m', 'Mixer|water on aggregate first', 'main')], 70, h=84)
n.update(row([('a', 'Covered aggregate|no ice or snow', 'acc'), ('l', 'Lagged, drained lines|admixture above freezing', 'acc'), ('o', 'Winter-grade oil|batteries charged', 'acc'), ('c', 'Record temperature|of every load', 'acc')], 250, h=70))
svg('g-winter-plant', 'Cold-weather plant care: heat the water, protect the lines', n, chain(['b', 't', 'v', 'm']), 'Diagram: SREW Projects. Follow the project specification for minimum concrete temperature.')
# 10 dust plan
n = row([('g', 'Gate|wheel wash + paved road', 'soft'), ('c', 'Crusher and screen|enclosure + extraction', 'soft'), ('b', 'Conveyors|hoods, skirts, short drops', 'soft')], 62, h=70)
n['m'] = (250, 175, 550, 70, 'Written dust management plan|logs, photos, calibration records', 'main')
n.update(row([('s', 'Silos|closed, roof filter', 'soft'), ('p', 'Stockpiles|mist + wind barrier', 'soft'), ('r', 'PM monitor|readings kept for audits', 'acc')], 290, h=70))
svg('g-dust-plan', 'Urban plant dust control: six points, one plan', n, [('g', 'm', ''), ('c', 'm', ''), ('b', 'm', ''), ('m', 's', ''), ('m', 'p', ''), ('m', 'r', '')], 'Diagram: SREW Projects. Check the State Pollution Control Board and contract conditions.')
# 11 power options
n = {'u': (24, 70, 230, 70, 'Utility line|11 kV connection', 'soft'), 't': (300, 70, 230, 70, 'Dedicated transformer|to 415 V', 'soft'),
     'd': (24, 250, 230, 70, 'Diesel generator set|sized for motor starts', 'soft'), 'x': (300, 250, 230, 70, 'Changeover or|paralleling panel', 'soft'),
     'p': (590, 140, 190, 120, 'Main control panel|soft starters, protection', 'main'),
     'l1': (830, 70, 196, 64, 'Crusher motors', 'acc'), 'l2': (830, 168, 196, 64, 'Screens and feeders', 'acc'), 'l3': (830, 266, 196, 64, 'Conveyors', 'acc')}
svg('g-power-options', 'Powering a remote crusher: grid transformer and diesel standby', n, [('u', 't', ''), ('t', 'p', ''), ('d', 'x', ''), ('x', 'p', ''), ('p', 'l1', ''), ('p', 'l2', ''), ('p', 'l3', '')], 'Diagram: SREW Projects. Size supply for the largest motor start, not only running load.')
# 12 modular stages
n = row([('1', 'Stage 1|jaw crusher + screen', 'soft'), ('2', 'Stage 2|add cone crusher, second screen', 'soft'), ('3', 'Stage 3|add VSI and washing for M-Sand', 'soft'), ('4', 'Stage 4|parallel line or larger units', 'soft')], 70, h=90)
n['r'] = (160, 250, 730, 80, 'Reserve from day one|space, foundations, transformer capacity, conveyor routes, spare PLC inputs', 'acc')
svg('g-modular-stages', 'Expandable crushing line: staged growth plan', n, chain(['1', '2', '3', '4']) + [('r', '2', ''), ('r', '3', '')], 'Diagram: SREW Projects. Staging suits uncertain demand; a fixed plant suits a clear market.')
# 13 voltage dip
n = row([('1', 'Measure|voltage at transformer|and panel during starts', 'soft'), ('2', 'Soft starters|on the largest|motors', 'main'), ('3', 'Stagger starts|conveyors, screens,|crushers, then feeder', 'soft'), ('4', 'Power factor|capacitor bank|with auto control', 'soft'), ('5', 'Generator|sized for the|starting load', 'acc')], 120, h=110, gap=24)
svg('g-voltage-dip', 'Fixing voltage dips at a weak rural supply, in order', n, chain(['1', '2', '3', '4', '5']), 'Diagram: SREW Projects. Illustrative order of work; have a qualified electrical engineer design the changes.')
# 14 block plant
n = row([('b', 'Aggregate bins|screen over each bin', 'soft'), ('w', 'Weigh conveyor|or weigh hopper', 'soft'), ('m', 'Pan or planetary mixer|stiff mix', 'main'), ('c', 'Belt conveyor|to the machine', 'soft'), ('k', 'Block or paver machine|then curing', 'acc')], 70, h=84)
n['s'] = (24, 250, 260, 70, 'Cement and fly ash silos|filter on the roof', 'soft'); n['sc'] = (350, 250, 230, 70, 'Screw conveyor|to weigh hopper', 'soft'); n['wa'] = (640, 250, 250, 70, 'Water meter + admixture|dosed by weight or volume', 'soft')
svg('g-block-plant', 'Block, brick and paver plant: aggregate and cement handling', n, chain(['b', 'w', 'm', 'c', 'k']) + [('s', 'sc', ''), ('sc', 'w', ''), ('wa', 'm', '')], 'Diagram: SREW Projects. SREW makes silos, screw conveyors, screens and belt conveyors; block machines come from other makers.')
# 15 24/7 plant
n = {'bl': (24, 70, 220, 76, 'Roots blower|plus standby unit', 'soft'), 'si': (290, 70, 220, 76, 'Cement silo|aeration + roof filter', 'soft'), 'sc': (556, 70, 220, 76, 'Screw conveyor|S1 motor, spare drive', 'soft'), 'mx': (822, 70, 204, 76, 'Mixer|replaceable liners', 'main'),
     'k': (24, 250, 300, 70, 'Weekly planned stop|filters, grease, fasteners', 'acc'), 'sp': (375, 250, 300, 70, 'Spares on the shelf|belts, idlers, liners, seals', 'acc'), 'nc': (726, 250, 300, 70, 'Night crew sheet|stop steps and call list', 'acc')}
svg('g-247-plant', 'Round-the-clock plant: duty-rated drives plus a maintenance plan', n, [('bl', 'si', ''), ('si', 'sc', ''), ('sc', 'mx', ''), ('k', 'si', ''), ('sp', 'sc', ''), ('nc', 'mx', '')], 'Diagram: SREW Projects. SREW makes the silo and conveyors; blowers and mixers are bought-out items.')
# 16 motor duty
n = row([('s1', 'S1 continuous|rated load for as long as needed|crushers, blowers, conveyors', 'main'), ('s3', 'S3 intermittent|repeated load and rest cycles|hoists, some feeders', 'soft'), ('s6', 'S6 continuous with|intermittent load|cycled drives', 'soft')], 62, h=110)
n.update(row([('d', 'Derate for|hot room, altitude, dust on frame', 'acc'), ('p', 'Protect with|thermistors, overload, phase-fail relay', 'acc'), ('t', 'Start smart|soft starter or VFD for heavy loads', 'acc')], 260, h=84))
svg('g-motor-duty', 'Motor duty types and what a 24/7 plant should check', n, [], 'Diagram: SREW Projects. Read the duty code on the nameplate, not only the kW.')
print('ok')
