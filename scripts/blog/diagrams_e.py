# Stream E self-made diagrams. Writes body SVGs (800x450) and wide hero WebPs (1280x548) from the same layout.
import os, re, io
import cairosvg
from PIL import Image
D = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'images', 'blog')
INK, ACC, BLUE, MIST = '#0f1b2d', '#f2b705', '#1f5fae', '#eef2f7'
F = 'font-family="Arial,Helvetica,sans-serif"'
def inner(title, nodes, edges, note):
    W, H = 800, 450
    s = ['<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f5fae"/></marker></defs>',
         f'<text x="24" y="38" {F} font-size="20" font-weight="700" fill="{INK}">{title}</text>']
    pos = {}
    for k, (x, y, w, h, label, kind) in nodes.items():
        pos[k] = (x, y, w, h)
        fill = {'main': INK, 'acc': ACC, 'soft': MIST}[kind]; tc = '#ffffff' if kind == 'main' else INK
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')
        lines = label.split('|')
        for i, ln in enumerate(lines):
            ty = y + h / 2 + (i - (len(lines) - 1) / 2) * 17 + 5
            s.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" {F} font-size="14" fill="{tc}">{ln}</text>')
    for a, b, lab in edges:
        ax, ay, aw, ah = pos[a]; bx, by, bw, bh = pos[b]
        acx, acy, bcx, bcy = ax + aw / 2, ay + ah / 2, bx + bw / 2, by + bh / 2
        if abs(bcx - acx) >= abs(bcy - acy):
            x1 = ax + aw if bcx > acx else ax; x2 = bx if bcx > acx else bx + bw; y1, y2 = acy, bcy
        else:
            y1 = ay + ah if bcy > acy else ay; y2 = by if bcy > acy else by + bh; x1, x2 = acx, bcx
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#a)"/>')
        if lab: s.append(f'<text x="{(x1 + x2) / 2 + 4}" y="{(y1 + y2) / 2 - 6}" {F} font-size="12" fill="#5b6778">{lab}</text>')
    if note: s.append(f'<text x="24" y="{H - 18}" {F} font-size="12" fill="#5b6778">{note}</text>')
    return '\n'.join(s), title
def make(name, title, nodes, edges, note):
    body, _ = inner(title, nodes, edges, note)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450" role="img" aria-label="{title}">\n<rect width="800" height="450" fill="#ffffff"/>\n{body}\n</svg>'
    open(f'{D}/diagrams/{name}.svg', 'w').write(svg)
    hero = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 548" width="1280" height="548"><rect width="1280" height="548" fill="#ffffff"/><g transform="translate(240,49)">{body}</g></svg>'
    png = cairosvg.svg2png(bytestring=hero.encode(), output_width=1280, output_height=548)
    Image.open(io.BytesIO(png)).convert('RGB').save(f'{D}/hero-{name}.webp', 'WEBP', quality=88, method=6)
N = 'Diagram: SREW Projects. Simplified; confirm details for your own plant and site.'
make('loadcell-calibration', 'Dead weight calibration of a batching hopper', {
 'w': (24, 90, 150, 60, 'Certified test|weights', 'acc'), 'h': (230, 90, 170, 60, 'Weigh hopper|on load cells', 'main'),
 'j': (456, 90, 150, 60, 'Junction box|+ cables', 'soft'), 'i': (640, 90, 136, 60, 'Indicator|/ PLC input', 'soft'),
 'z': (24, 250, 170, 60, '1. Empty, set zero', 'soft'), 's': (230, 250, 170, 60, '2. Add weights in|steps, read each', 'soft'),
 'a': (436, 250, 170, 60, '3. Adjust span,|check hysteresis', 'soft'), 'r': (230, 350, 376, 56, '4. Record date, values, technician, certificate numbers', 'main')},
 [('w', 'h', 'load'), ('h', 'j', 'signal'), ('j', 'i', ''), ('z', 's', ''), ('s', 'a', ''), ('a', 'r', '')], 'Diagram: SREW Projects. General weighing practice; SREW does not manufacture batching plants.')
make('plant-traffic-loop', 'One way traffic loop for an aggregate or concrete site', {
 'g': (24, 100, 130, 60, 'Entry gate', 'main'), 'wb': (190, 100, 130, 60, 'Weighbridge', 'acc'), 'q': (24, 230, 130, 60, 'Queue area|(inside fence)', 'soft'),
 'l': (356, 100, 140, 60, 'Loading bay|(drive through)', 'soft'), 'x': (540, 100, 130, 60, 'Exit gate', 'main'),
 'st': (356, 240, 140, 60, 'Stockpile bays', 'soft'), 'ld': (540, 240, 140, 60, 'Loader lane|to hopper', 'acc'), 'p': (190, 340, 360, 56, 'Separate pedestrian walkway, wheel wash, watered haul road', 'soft')},
 [('q', 'g', ''), ('g', 'wb', ''), ('wb', 'l', ''), ('l', 'x', ''), ('st', 'l', 'load'), ('ld', 'st', '')], N)
make('mass-concrete-supply-chain', 'Supply chain behind a 24/7 mass concrete pour', {
 'q': (24, 90, 130, 60, 'Quarry', 'soft'), 'c': (190, 90, 150, 60, 'Crushing +|screening plant', 'main'), 'm': (376, 90, 150, 60, 'M-Sand plant|+ washing', 'main'),
 'sp': (562, 90, 190, 60, 'Graded stockpiles|(buffer of days)', 'soft'), 'ck': (562, 230, 190, 60, 'Aggregate cooling|chilled water / ice', 'acc'),
 'b': (330, 230, 190, 60, 'On-site batching plant|(not made by SREW)', 'soft'), 'si': (24, 230, 190, 60, 'Cement + fly ash|silos', 'main'),
 'pl': (330, 350, 190, 56, 'Conveyors, dumpers, placing', 'soft')},
 [('q', 'c', ''), ('c', 'm', ''), ('m', 'sp', ''), ('sp', 'ck', ''), ('ck', 'b', ''), ('si', 'b', ''), ('b', 'pl', '')], 'Diagram: SREW Projects. SREW makes the aggregate, sand and silo equipment; it does not make batching plants.')
make('stockpile-layering', 'Building and loading a stockpile without segregation', {
 'c': (24, 90, 140, 60, 'Conveyor|(low drop)', 'main'), 'ch': (210, 90, 150, 60, 'Stacking chute /|telescopic spout', 'acc'), 'p': (406, 90, 170, 60, 'Horizontal layers|(not a cone)', 'soft'),
 'bad': (24, 240, 190, 60, 'Cone from a high drop:|coarse rolls to base', 'soft'), 'ld': (260, 240, 190, 60, 'Loader takes from the|face, full height', 'main'),
 't': (496, 240, 150, 60, 'Truck: several|low dumps', 'soft'), 'tst': (260, 350, 316, 56, 'Sample at several points, test grading each shift', 'soft')},
 [('c', 'ch', ''), ('ch', 'p', ''), ('p', 'ld', ''), ('ld', 't', ''), ('bad', 'ld', 'avoid')], N)
make('plant-monitoring-alerts', 'From plant sensors to a phone alert', {
 's1': (24, 70, 160, 50, 'Silo level sensor', 'soft'), 's2': (24, 140, 160, 50, 'Diesel tank probe', 'soft'), 's3': (24, 210, 160, 50, 'Load cells', 'soft'), 's4': (24, 280, 160, 50, 'Motor current', 'soft'),
 'p': (250, 160, 140, 80, 'PLC|(local control|stays here)', 'main'), 'g': (440, 160, 130, 80, 'Gateway|(mobile data)', 'soft'), 'sv': (610, 100, 166, 60, 'Server: rules|and history', 'soft'), 'ph': (610, 240, 166, 60, 'Phone alert|to a named owner', 'acc')},
 [('s1', 'p', ''), ('s2', 'p', ''), ('s3', 'p', ''), ('s4', 'p', ''), ('p', 'g', 'read only'), ('g', 'sv', ''), ('sv', 'ph', '')], 'Diagram: SREW Projects. Monitoring concept; SREW builds PLC panels but not batching plants.')
make('dryer-air-system', 'Air and gas path in a rotary sand dryer', {
 'fd': (24, 90, 140, 60, 'Forced draft|blower (air)', 'soft'), 'bu': (200, 90, 120, 60, 'Burner', 'acc'), 'dr': (356, 80, 190, 80, 'Rotary drum|(wet sand in)', 'main'),
 'cy': (590, 90, 150, 60, 'Cyclone +|bag filter', 'soft'), 'id': (590, 230, 150, 60, 'Induced draft|fan', 'soft'), 'st': (590, 350, 150, 56, 'Stack', 'soft'),
 'ds': (356, 240, 190, 60, 'Dry sand out|to cooling and silo', 'soft')},
 [('fd', 'bu', 'air'), ('bu', 'dr', 'hot gas'), ('dr', 'cy', 'dusty gas'), ('cy', 'id', ''), ('id', 'st', ''), ('dr', 'ds', '')], 'Diagram: SREW Projects. SREW makes the dryer; blowers and fans are bought-out items.')
make('hydrocyclone-sand-recovery', 'Hydrocyclone and dewatering screen recovering fine sand', {
 'w': (24, 90, 140, 60, 'Washer overflow|slurry', 'soft'), 'p': (200, 90, 140, 60, 'Sump + slurry|pump', 'soft'), 'h': (376, 80, 150, 80, 'Hydrocyclone|(cut about 75 micron)', 'main'),
 'd': (570, 90, 190, 60, 'Dewatering screen|(underflow: sand)', 'acc'), 's': (570, 230, 190, 60, 'Recovered sand|stockpile', 'soft'),
 'o': (376, 230, 150, 60, 'Overflow: silt|and water', 'soft'), 'po': (376, 350, 150, 56, 'Settling pond|water reuse', 'soft')},
 [('w', 'p', ''), ('p', 'h', 'pressure'), ('h', 'd', 'underflow'), ('d', 's', ''), ('h', 'o', 'overflow'), ('o', 'po', '')], N)
make('hydrocyclone-sizing-steps', 'Sizing a hydrocyclone system in four steps', {
 'a': (24, 100, 170, 70, '1. Measure slurry|flow and solids %', 'soft'), 'b': (230, 100, 170, 70, '2. Choose the|cut size', 'soft'),
 'c': (436, 100, 170, 70, '3. Pick diameter and|number of cyclones', 'main'), 'd': (642, 100, 134, 70, '4. Size pump|and piping', 'soft'),
 'e': (230, 260, 280, 60, 'Sieve feed, underflow and overflow', 'acc'), 'f': (230, 350, 280, 56, 'Tune apex, vortex finder, pressure', 'soft')},
 [('a', 'b', ''), ('b', 'c', ''), ('c', 'd', ''), ('d', 'e', 'commission'), ('e', 'f', '')], N)
make('noise-control-path', 'Noise control: source, path and receiver', {
 'so': (24, 90, 170, 70, 'Source: crusher, screen,|chutes, loaders', 'main'), 'sc': (24, 230, 170, 70, 'Rubber liners, covers,|isolators, maintenance', 'soft'),
 'pa': (300, 90, 190, 70, 'Path: distance, earth bunds,|solid barrier, layout', 'acc'), 'pc': (300, 230, 190, 70, 'Barrier breaks the line|of sight, no gaps', 'soft'),
 're': (600, 90, 176, 70, 'Receiver: nearest|houses, school', 'main'), 'rc': (600, 230, 176, 70, 'Operating hours,|monitoring, records', 'soft')},
 [('so', 'pa', ''), ('pa', 're', ''), ('sc', 'so', ''), ('pc', 'pa', ''), ('rc', 're', '')], 'Diagram: SREW Projects. Check noise limits with your state pollution control board.')
make('plant-kpi-loop', 'The weekly loop of a data-driven plant', {
 'c': (24, 100, 170, 70, 'Collect: tonnes, hours,|kWh, wear, stops', 'soft'), 'r': (230, 100, 170, 70, 'One page weekly|report', 'main'),
 'l': (436, 100, 170, 70, 'Pick the top three|losses', 'acc'), 'f': (642, 100, 134, 70, 'Fix with an|owner and date', 'soft'),
 'm': (230, 260, 376, 60, 'Measure again next week: did the number move?', 'soft')},
 [('c', 'r', ''), ('r', 'l', ''), ('l', 'f', ''), ('f', 'm', ''), ('m', 'c', 'repeat')], 'Diagram: SREW Projects. SREW builds PLC panels with production logging.')
make('civil-works-budget', 'Building the civil budget for a new plant', {
 's': (24, 90, 150, 60, 'Soil test report', 'soft'), 'd': (210, 90, 170, 60, 'Foundation and|layout drawings', 'soft'), 'q': (416, 90, 150, 60, 'Quantities by|item', 'main'),
 'p': (600, 90, 176, 60, 'Local rates +|contingency', 'acc'), 'i': (24, 240, 740, 56, 'Foundations, ramps and walls, settling tanks, drains, stockpile pads, roads, control room', 'soft'),
 'ph': (210, 340, 356, 56, 'Phase: foundations first, finishing last', 'soft')},
 [('s', 'd', ''), ('d', 'q', ''), ('q', 'p', ''), ('p', 'i', 'items'), ('i', 'ph', '')], 'Diagram: SREW Projects. SREW prices are ex-works; civil works and erection are additional.')
make('pneumatic-weigher-circuit', 'Air supply to a cement weigher gate', {
 'cp': (24, 90, 130, 60, 'Compressor|+ receiver', 'soft'), 'dr': (190, 90, 130, 60, 'Dryer + filter,|regulator', 'acc'), 'sv': (356, 90, 130, 60, 'Solenoid valve', 'soft'),
 'cy': (522, 90, 120, 60, 'Cylinder', 'main'), 'bv': (668, 90, 108, 60, 'Butterfly|valve', 'main'), 'pl': (356, 240, 130, 60, 'PLC', 'soft'), 'ls': (522, 240, 254, 60, 'Limit switches confirm|open and closed', 'soft'),
 'tip': (24, 350, 460, 56, 'Daily: drain tanks and bowls. Weekly: wipe rods, check leaks.', 'soft')},
 [('cp', 'dr', ''), ('dr', 'sv', ''), ('sv', 'cy', ''), ('cy', 'bv', ''), ('pl', 'sv', 'signal'), ('bv', 'ls', ''), ('ls', 'pl', 'feedback')], 'Diagram: SREW Projects. SREW fabricates silos and screw conveyors; panels and valves are matched to the project.')
make('dust-control-points', 'Dust control at each source in a crusher plant', {
 'c': (24, 90, 190, 60, 'Crusher and screen:|spray + enclosure', 'main'), 't': (250, 90, 190, 60, 'Conveyor transfers:|covers, sealed chutes', 'soft'),
 'b': (476, 90, 190, 60, 'Dry points:|hood + bag filter', 'soft'), 'sp': (24, 230, 190, 60, 'Stockpiles: sprinklers|+ wind walls', 'soft'), 'rd': (250, 230, 190, 60, 'Haul roads: paving,|water, speed limits', 'soft'),
 'gb': (476, 230, 190, 60, 'Green belt|on the boundary', 'soft'), 'm': (24, 350, 642, 56, 'Monitor ambient dust, keep logs: evidence for CTE and CTO consent', 'acc')},
 [('c', 'm', ''), ('t', 'm', ''), ('b', 'm', ''), ('sp', 'm', ''), ('rd', 'm', ''), ('gb', 'm', '')], 'Diagram: SREW Projects. Requirements vary by state; follow the conditions in your consent.')
make('rmc-concrete-supply', 'Where aggregate, sand and cement meet in a concrete plant', {
 'ag': (24, 80, 160, 60, 'Aggregate bins|(sand, 10/20 mm)', 'soft'), 'aw': (24, 200, 160, 60, 'Aggregate weigh|conveyor / skip', 'soft'),
 'si': (300, 70, 150, 70, 'Cement / fly ash|silos', 'main'), 'sc': (300, 200, 150, 60, 'Screw conveyor', 'acc'),
 'cw': (300, 300, 150, 56, 'Cement weigh|hopper', 'soft'), 'm': (560, 200, 180, 70, 'Concrete mixer|(bought-in item)', 'main'),
 'wa': (560, 80, 180, 60, 'Water + admixture|dosing', 'soft'), 't': (560, 340, 180, 56, 'Transit mixer', 'soft')},
 [('ag', 'aw', ''), ('aw', 'm', ''), ('si', 'sc', ''), ('sc', 'cw', ''), ('cw', 'm', ''), ('wa', 'm', ''), ('m', 't', '')],
 'Diagram: SREW Projects. SREW makes silos, screw conveyors and aggregate equipment; it does not manufacture batching plants or mixers.')

make('roots-blower-lobes', 'Twin-lobe and tri-lobe roots blowers compared', {
 'a': (24, 80, 340, 60, 'Twin-lobe: 2 lobes per rotor, 4 pulses per turn', 'main'), 'b': (436, 80, 340, 60, 'Tri-lobe: 3 lobes per rotor, 6 pulses per turn', 'main'),
 'a1': (24, 190, 340, 56, 'Simpler, lower price, more pulsation and noise', 'soft'), 'b1': (436, 190, 340, 56, 'Smoother flow, quieter, often better efficiency', 'soft'),
 'a2': (24, 280, 340, 56, 'General duty, silo aeration, short lines', 'acc'), 'b2': (436, 280, 340, 56, 'Noise-sensitive sites, long lines, steady flow', 'acc'),
 'c': (200, 365, 400, 50, 'Both: silencer, filter, relief valve, check the duty point', 'soft')},
 [('a', 'a1', ''), ('b', 'b1', ''), ('a1', 'a2', ''), ('b1', 'b2', '')], 'Diagram: SREW Projects. SREW does not manufacture roots blowers; they are bought-out items.')
make('silica-sand-line', 'Silica sand line: wash, dry, screen and prove it', {
 'r': (24, 90, 130, 60, 'Raw sand|feed', 'soft'), 'w': (190, 90, 140, 60, 'Washer +|attrition', 'main'), 'h': (366, 90, 140, 60, 'Hydrocyclone|(silt out)', 'soft'),
 'd': (542, 90, 140, 60, 'Dewatering|screen', 'soft'), 'dr': (542, 220, 140, 60, 'Rotary dryer', 'main'), 'sc': (366, 220, 140, 60, 'Screen to|grading window', 'soft'),
 'si': (190, 220, 140, 60, 'Covered bin|or silo', 'soft'), 'q': (24, 340, 658, 56, 'Sampling plan, calibrated tests, batch records, traceable deliveries', 'acc')},
 [('r', 'w', ''), ('w', 'h', ''), ('h', 'd', ''), ('d', 'dr', ''), ('dr', 'sc', ''), ('sc', 'si', ''), ('si', 'q', '')], 'Diagram: SREW Projects. Illustrative flow; real limits come from the buyer specification.')
make('shift-handover', 'The shift handover loop', {
 'a': (24, 100, 170, 70, '1. Walk the plant|together', 'main'), 'b': (230, 100, 170, 70, '2. Write status, faults,|stock, safety', 'soft'),
 'c': (436, 100, 170, 70, '3. Brief the next|shift', 'soft'), 'd': (642, 100, 134, 70, '4. Both sign', 'acc'),
 'e': (230, 260, 376, 60, '5. Supervisor reviews sheets weekly, fixes repeats', 'soft')},
 [('a', 'b', ''), ('b', 'c', ''), ('c', 'd', ''), ('d', 'e', ''), ('e', 'a', 'next day')], N)
make('plant-interlock-sequence', 'Interlocked start and stop of a crushing plant', {
 'h': (24, 80, 150, 60, 'Start horn and|delay timer', 'acc'), 's': (210, 80, 160, 60, 'Start from discharge|end back to feed', 'main'), 'r': (406, 80, 160, 60, 'Plant running with|safety devices live', 'soft'),
 't': (602, 80, 174, 60, 'Trip: pull cord, overload,|zero speed, E-stop', 'soft'),
 'u': (406, 220, 160, 60, 'Upstream machines|stop at once', 'main'), 'dn': (602, 220, 174, 60, 'Downstream runs on|to clear', 'soft'),
 'l': (210, 220, 160, 60, 'Lock out at the|motor isolator', 'soft'), 'z': (210, 340, 356, 56, 'Test devices on a schedule and record it', 'acc')},
 [('h', 's', ''), ('s', 'r', ''), ('r', 't', ''), ('t', 'u', ''), ('t', 'dn', ''), ('u', 'l', 'before work'), ('l', 'z', '')], 'Diagram: SREW Projects. General logic; follow Indian safety rules and your own risk assessment.')
make('buy-lease-loan', 'Three ways to pay for a new plant', {
 'a': (24, 90, 220, 60, 'Outright purchase', 'main'), 'b': (290, 90, 220, 60, 'Equipment loan', 'main'), 'c': (556, 90, 220, 60, 'Lease', 'main'),
 'a1': (24, 190, 220, 56, 'Most cash out, lowest total cost', 'soft'), 'b1': (290, 190, 220, 56, 'Margin money, interest, collateral', 'soft'), 'c1': (556, 190, 220, 56, 'Low cash out, rent, may not own', 'soft'),
 't': (130, 300, 540, 60, 'Test each against a month with 30 percent less volume', 'acc')},
 [('a', 'a1', ''), ('b', 'b1', ''), ('c', 'c1', ''), ('a1', 't', ''), ('b1', 't', ''), ('c1', 't', '')], 'Diagram: SREW Projects. General information, not financial advice.')
make('dryer-airflow-modes', 'Concurrent and counter-current flow in a rotary dryer', {
 'c': (24, 80, 340, 50, 'Concurrent: gas and sand enter together', 'main'), 'c1': (24, 160, 340, 60, 'Hottest gas meets wettest sand.|Gentler on sand, less dust, higher final moisture', 'soft'),
 'k': (436, 80, 340, 50, 'Counter-current: gas enters at the discharge end', 'main'), 'k1': (436, 160, 340, 60, 'Hottest gas meets driest sand.|More efficient, drier, hotter and dustier', 'soft'),
 'u': (130, 290, 540, 60, 'Choose by target moisture, fines share and heat limit of the sand', 'acc')},
 [('c', 'c1', ''), ('k', 'k1', ''), ('c1', 'u', ''), ('k1', 'u', '')], 'Diagram: SREW Projects. SREW makes a single drum rotary sand dryer, 5 to 20 TPH.')
make('precast-batching-flow', 'Batching flow of a precast pipe and culvert plant', {
 'ag': (24, 90, 150, 60, 'Aggregate bins|+ weigh conveyor', 'soft'), 'ci': (24, 210, 150, 60, 'Cement silo|+ screw conveyor', 'main'), 'wa': (24, 330, 150, 56, 'Water + admixture', 'soft'),
 'm': (260, 190, 170, 80, 'PLC recipe|+ stiff-mix mixer', 'acc'), 'mo': (500, 90, 160, 60, 'Moulds, spinning|or vibrating', 'soft'), 'cu': (500, 210, 160, 60, 'Curing: steam,|spray, covers', 'soft'), 'y': (500, 330, 160, 56, 'Yard and dispatch', 'soft')},
 [('ag', 'm', ''), ('ci', 'm', ''), ('wa', 'm', ''), ('m', 'mo', ''), ('mo', 'cu', ''), ('cu', 'y', '')], 'Diagram: SREW Projects. SREW makes the aggregate and silo side; it does not manufacture batching plants or precast machines.')
make('blower-types-compare', 'Roots and centrifugal blowers: which duty fits', {
 'r': (24, 80, 340, 50, 'Roots: nearly constant volume', 'main'), 'r1': (24, 160, 340, 60, 'Pressure rises with line load.|Powder conveying, silo aeration', 'soft'),
 'c': (436, 80, 340, 50, 'Centrifugal: smooth, large flow', 'main'), 'c1': (436, 160, 340, 60, 'Flow falls as resistance rises.|Burner air, exhaust draft, dust filters', 'soft'),
 'u': (130, 290, 540, 60, 'Give flow, pressure, temperature and dust load; ask for the curve', 'acc')},
 [('r', 'r1', ''), ('c', 'c1', ''), ('r1', 'u', ''), ('c1', 'u', '')], 'Diagram: SREW Projects. SREW does not manufacture blowers.')
make('subsidy-checklist', 'Check support schemes and power tariff before you buy', {
 'a': (24, 90, 160, 60, '1. MSME|registration', 'soft'), 'b': (214, 90, 170, 60, '2. State industrial and|mining policy', 'soft'), 'c': (414, 90, 170, 60, '3. Capital, interest,|power support', 'main'),
 'd': (614, 90, 162, 60, '4. Read the|conditions', 'soft'), 'e': (214, 240, 170, 60, '5. Power tariff:|energy, demand, PF', 'acc'), 'f': (414, 240, 170, 60, '6. Project report,|quotations', 'soft'), 'g': (214, 340, 370, 56, '7. Confirm in writing with the issuing office', 'soft')},
 [('a', 'b', ''), ('b', 'c', ''), ('c', 'd', ''), ('d', 'f', ''), ('e', 'f', ''), ('f', 'g', '')], 'Diagram: SREW Projects. No amounts quoted; schemes and tariffs change by state.')
make('shift-scaling', 'What changes when a plant runs 24/7', {
 'a': (24, 90, 170, 60, 'Automate sequences|and logging', 'main'), 'b': (230, 90, 170, 60, 'Planned weekly|maintenance windows', 'main'), 'c': (436, 90, 170, 60, 'Stock and spares|buffers', 'main'),
 'd': (642, 90, 134, 60, 'Lighting and|safety', 'main'), 'e': (24, 240, 170, 60, 'Structured|shift handover', 'soft'), 'f': (230, 240, 170, 60, 'Fatigue-aware|rosters', 'soft'),
 'g': (436, 240, 170, 60, 'Remote monitoring', 'soft'), 'h': (642, 240, 134, 60, 'Cost per tonne|check', 'acc')},
 [('a', 'e', ''), ('b', 'f', ''), ('c', 'g', ''), ('d', 'h', '')], N)
make('power-protection-chain', 'Protecting a control cabin from surges and swings', {
 's': (24, 100, 130, 60, 'Incoming|supply', 'soft'), 'sp': (190, 100, 140, 60, 'Surge arrestor|(SPD)', 'acc'), 'st': (366, 100, 140, 60, 'Servo|stabilizer', 'main'), 'u': (542, 100, 120, 60, 'UPS', 'soft'), 'p': (690, 100, 86, 60, 'PLC|panel', 'main'),
 'e': (190, 250, 316, 60, 'Copper earth grid and earth bus', 'acc'), 'w': (190, 340, 316, 56, 'Shielded signals, separate power and signal cables', 'soft')},
 [('s', 'sp', ''), ('sp', 'st', ''), ('st', 'u', ''), ('u', 'p', ''), ('e', 'sp', 'ties to'), ('w', 'e', '')], 'Diagram: SREW Projects. General guidance; have an electrical engineer design and test it.')
make('aggregate-demand-chain', 'From town growth to local aggregate and sand supply', {
 'g': (24, 90, 150, 60, 'Town growth:|roads, housing', 'main'), 'c': (210, 90, 150, 60, 'Concrete, plaster,|sub-base', 'soft'), 'd': (396, 90, 150, 60, 'Aggregate and|sand demand', 'main'),
 'h': (582, 90, 194, 60, 'Haulage cost favours|nearby plants', 'acc'), 'p': (210, 240, 150, 60, 'Crusher + M-Sand|plant', 'soft'), 'v': (396, 240, 380, 60, 'Check: real projects, rock, consents, competitors', 'soft')},
 [('g', 'c', ''), ('c', 'd', ''), ('d', 'h', ''), ('h', 'p', ''), ('p', 'v', '')], N)

print('ok')
