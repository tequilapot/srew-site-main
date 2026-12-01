# Stream D self-made SVG concept diagrams (snake-layout step flows). Output: public/images/blog/diagrams/d-*.svg
import os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'images', 'blog', 'diagrams')
INK, ACC, BLUE, MIST = '#0f1b2d', '#f2b705', '#1f5fae', '#eef2f7'
F = 'font-family="Arial,Helvetica,sans-serif"'
def flow(name, title, steps, note, cols=3):
    W, H = 800, 450
    bw, bh = 210, 76
    gx = (W - 48 - cols * bw) / max(cols - 1, 1)
    rows = (len(steps) + cols - 1) // cols
    gy = 56 if rows > 1 else 0
    y0 = 80 if rows > 2 else (110 if rows == 2 else 190)
    if rows == 3: gy = 50
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f5fae"/></marker></defs>',
         f'<text x="24" y="38" {F} font-size="20" font-weight="700" fill="{INK}">{title}</text>']
    pos = []
    for i, (label, kind) in enumerate(steps):
        r, c = divmod(i, cols)
        if r % 2 == 1: c = cols - 1 - c
        x = 24 + c * (bw + gx); y = y0 + r * (bh + gy)
        pos.append((x, y))
        fill = {'main': INK, 'acc': ACC, 'soft': MIST}[kind]; tc = '#ffffff' if kind == 'main' else INK
        s.append(f'<rect x="{x:.0f}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')
        lines = label.split('|')
        for j, ln in enumerate(lines):
            ty = y + bh / 2 + (j - (len(lines) - 1) / 2) * 17 + 5
            s.append(f'<text x="{x + bw / 2:.0f}" y="{ty}" text-anchor="middle" {F} font-size="14" fill="{tc}">{ln}</text>')
    for i in range(len(steps) - 1):
        (ax, ay), (bx, by) = pos[i], pos[i + 1]
        if ay == by:
            x1 = ax + bw if bx > ax else ax; x2 = bx if bx > ax else bx + bw; y1 = y2 = ay + bh / 2
        else:
            x1 = x2 = ax + bw / 2; y1 = ay + bh; y2 = by
        s.append(f'<line x1="{x1:.0f}" y1="{y1}" x2="{x2:.0f}" y2="{y2}" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#a)"/>')
    s.append(f'<text x="24" y="{H - 18}" {F} font-size="12" fill="#5b6778">{note}</text>')
    s.append('</svg>')
    open(os.path.join(OUT, name + '.svg'), 'w').write('\n'.join(s))
N = 'Diagram: SREW Projects. Simplified concept sketch for planning; confirm details with your equipment maker.'
flow('d-moisture-compensation', 'How moisture compensation corrects every batch', [
 ('Sand in bin|(wet, free moisture)', 'soft'), ('Moisture probe|reads the sand', 'acc'), ('Controller|averages the reading', 'main'),
 ('Water target|reduced by free|water in sand', 'soft'), ('Sand weight|raised to keep|dry sand constant', 'soft'), ('Batch record|stored and printed', 'main')],
 'Diagram: SREW Projects. SREW does not make batching controllers; this shows the logic to ask any supplier about.')
flow('d-moisture-sensor-chain', 'From microwave sensor reading to water correction', [
 ('Microwave signal|passes through sand', 'soft'), ('Delay and loss|measured by sensor', 'acc'), ('Calibration curve|converts to moisture %', 'main'),
 ('Free water =|wet weight x m / (1+m)', 'soft'), ('Mix water reduced|sand weight raised', 'soft'), ('Check against|oven-dry sample weekly', 'acc')],
 'Diagram: SREW Projects. Calibrate for each sand source; the sensor measures, the controller corrects.')
flow('d-crusher-drive-protection', 'Protecting a heavy crusher drive from overload', [
 ('Magnet + metal|detector upstream', 'acc'), ('Motor + starter|overload relay', 'soft'), ('Fluid coupling|or soft starter', 'soft'),
 ('V-belt drive|slips in overload', 'soft'), ('Torque limiter or|shear pin (weak link)', 'acc'), ('Crusher shaft|and flywheel', 'main')],
 'Diagram: SREW Projects. General practice; ask for the exact drive arrangement of your crusher model.')
flow('d-troubleshoot-decision', 'Fix on site or call the engineer?', [
 ('Fault found|stop and lock out', 'main'), ('Danger to people?|yes: stop and call', 'acc'), ('Visible cause you|understand?', 'soft'),
 ('Within your training?|fix, log, test', 'soft'), ('Crack, bearing, hydraulic|or repeat trip?', 'acc'), ('Call OEM with model,|hours, photos, log', 'main')],
 N)
flow('d-warranty-compare', 'Five points to compare in any machinery warranty', [
 ('1 Start date|dispatch, delivery|or commissioning', 'soft'), ('2 Scope|parts, labour, travel', 'soft'), ('3 Exclusions|wear parts, misuse,|bought-out items', 'acc'),
 ('4 Claim process|who, how fast,|in writing', 'soft'), ('5 Your duties|records, genuine|spares, training', 'soft'), ('Fill one table|per supplier', 'main')],
 N)
flow('d-oem-vs-broker', 'Checking a manufacturer before you pay an advance', [
 ('GST, factory and|ISO addresses match', 'soft'), ('Visit the works|see machines in progress', 'acc'), ('Ask for drawings|and bill of materials', 'soft'),
 ('Technical test|plate, shaft, motor, delivery', 'soft'), ('Call two recent|customers', 'soft'), ('Sign order, stage|payments linked to work', 'main')],
 N)
flow('d-batch-cycle', 'One RMC batch cycle: where the seconds go', [
 ('Weighing|runs in parallel|30 to 60 s', 'soft'), ('Charging mixer|10 to 25 s', 'soft'), ('Mixing|25 to 60 s', 'acc'),
 ('Discharge|10 to 20 s', 'soft'), ('Reset scales|5 to 10 s', 'soft'), ('Truck changeover|3 to 5 min per load', 'main')],
 'Diagram: SREW Projects. Illustrative times; real output is often 50 to 70 percent of nominal.')
flow('d-cement-grinding-handling', 'Powder and lump handling in a cement grinding unit', [
 ('Clinker, gypsum|belt conveyor +|bucket elevator', 'soft'), ('Storage silos|and weigh feeders', 'main'), ('Grinding mill|and separator', 'main'),
 ('Fine cement|air slide or|screw conveyor', 'acc'), ('Cement silo|with aeration pads', 'main'), ('Dispatch|bulk loader / packer', 'soft')],
 'Diagram: SREW Projects. SREW makes silos, screw and belt conveyors; mills and blowers are from other makers.')
flow('d-wc-ratio-factors', 'What moves water-cement ratio in daily RMC work', [
 ('Sand moisture|largest effect', 'acc'), ('Coarse aggregate|moisture and absorption', 'soft'), ('Weather and|concrete temperature', 'soft'),
 ('Drained, covered|stockpile', 'main'), ('Probe + oven-dry|check each shift', 'main'), ('Written rule for|water at the truck', 'main')],
 'Diagram: SREW Projects. Top row: causes of drift. Bottom row: controls.')
flow('d-highway-concrete-chain', 'Supply chain behind a highway concrete plant', [
 ('Crusher plant|jaw + cone + screen', 'main'), ('M-Sand plant|VSI + washing', 'main'), ('Aggregate bins|separate sizes', 'soft'),
 ('Cement silo|and screw conveyor', 'soft'), ('Batching plant|containerised or civil', 'acc'), ('Transit mixers to|work fronts', 'soft')],
 'Diagram: SREW Projects. SREW supplies the crushing, M-Sand, silo and conveyor links; not the batching plant.')
flow('d-training-programme', 'Commissioning training plan, five days', [
 ('Day 1|plant overview, safety,|lockout', 'soft'), ('Day 2|start-up, shutdown,|interlocks', 'soft'), ('Day 3|production control,|quality records', 'soft'),
 ('Day 4|maintenance:|greasing, belts, wear', 'soft'), ('Day 5|fault finding, drills,|competency check', 'acc'), ('Month 3|refresher visit', 'main')],
 N)
flow('d-modular-relocation', 'Relocating a modular bolt-together plant', [
 ('Pour foundations|on standard template', 'acc'), ('Shut down, empty,|label all services', 'soft'), ('Unbolt modules|in reverse order', 'soft'),
 ('Load planned|transport, no ODC', 'soft'), ('Bolt and torque|in sequence', 'soft'), ('Reconnect and|trial batch', 'main')],
 N)
flow('d-precall-flow', 'Six steps before you call the service desk', [
 ('1 Make safe,|lock out', 'main'), ('2 Note model,|serial, hours', 'soft'), ('3 Describe symptom|and when it began', 'soft'),
 ('4 Check power,|interlocks, blockages', 'soft'), ('5 Photos, video,|alarm codes', 'acc'), ('6 Note recent|changes', 'soft')],
 N)
flow('d-own-vs-hire', 'Own or hire the transit mixer fleet?', [
 ('Estimate average|and peak volume', 'soft'), ('Trucks needed =|cycle time / batch time', 'soft'), ('Cost per cu.m owned|at real utilisation', 'acc'),
 ('Compare with|two hire quotes', 'soft'), ('Core fleet owned,|peaks hired', 'main'), ('Review cost per|cu.m every month', 'soft')],
 'Diagram: SREW Projects. Business planning sketch; SREW does not supply vehicles or pumps.')
flow('d-cable-trench', 'Trench cross-section for plant power cable', [
 ('Surface marker|and warning tape', 'soft'), ('Backfill and compact', 'soft'), ('Cover tiles or bricks', 'acc'),
 ('75 mm sand over cable', 'soft'), ('Armored cable|(0.5 to 0.75 m deep)', 'main'), ('75 mm sand bed|on compacted base', 'soft')],
 'Diagram: SREW Projects. Layers from the surface down, following the arrows; confirm depths with your electrical consultant.')
print('ok')
flow('d-dryer-dust-collection', 'Dust control on a rotary sand dryer: baghouse or wet scrubber', [
 ('Rotary drum dryer|hot, humid exhaust gas', 'main'), ('Cyclone first|removes coarse dust', 'soft'), ('Option A: baghouse|keep gas above dew point', 'acc'),
 ('Option B: wet venturi|scrubber, needs water', 'acc'), ('Induced draft fan|and stack', 'soft'), ('Dry dust or sludge|collected and handled', 'main')],
 'Diagram: SREW Projects. Check the pollution control board limit before choosing.')
flow('d-energy-audit-steps', 'Energy audit of a crushing and screening circuit', [
 ('1 Log kWh at incomer|and key motors', 'soft'), ('2 Tonnes of product|per hour from weigher', 'soft'), ('3 Calculate kWh|per tonne by section', 'acc'),
 ('4 Fix idle running,|starved crushers, carry-over', 'main'), ('5 Power factor, soft|starters, IE3 motors', 'soft'), ('6 Re-audit every|quarter', 'soft')],
 N)
flow('d-rural-road-concrete', 'Concrete for scattered rural road sites', [
 ('Quarry or mobile|crusher: aggregate', 'main'), ('M-Sand plant:|washed sand', 'main'), ('Covered bays,|separate sizes', 'soft'),
 ('Cement silo or|bagged cement store', 'soft'), ('Towable or skid|batching plant', 'acc'), ('Trolley or small mixer|to culvert or CC road', 'soft')],
 'Diagram: SREW Projects. SREW supplies the crusher, M-Sand and silo links; not the batching plant.')
flow('d-rmc-growth-plan', 'Growing an RMC plant from 45 to 75 cu.m/hr', [
 ('Year 1: install|45 cu.m/hr plant', 'soft'), ('Foundations, power,|layout sized for 75', 'acc'), ('Panel with spare|starters and I/O', 'soft'),
 ('Year 2: add second|silo and screw', 'main'), ('Extend bins and|belt conveyor', 'main'), ('Larger or second|mixer and trucks', 'main')],
 'Diagram: SREW Projects. Illustrative growth path; SREW does not make the batching plant or mixer.')
flow('d-fines-recovery-line', 'From washing slurry to saleable fines', [
 ('Crusher dust or|washing slurry', 'soft'), ('Hydrocyclone cuts|about 40 to 100 micron', 'acc'), ('Sand to dewatering|screen', 'main'),
 ('Fines to thickener|or settling tank', 'soft'), ('Filter press,|dryer and classifier', 'soft'), ('Tested filler|bagged or in silo', 'main')],
 'Diagram: SREW Projects. Ultra-fine filler lines need lab tests and a buyer specification first.')
flow('d-export-electrical', 'Specifying a plant for an export buyer', [
 ('Buyer country:|voltage and frequency|50 or 60 Hz', 'acc'), ('Motors wound for|that supply, check|speed and kW', 'soft'), ('Tropical insulation,|IP55 or better,|high ambient rating', 'soft'),
 ('Panel, cables and|starters to local code', 'soft'), ('Factory test run on|the buyer supply', 'main'), ('Nameplates and|documents in English', 'soft')],
 'Diagram: SREW Projects. Planning sketch; confirm every item in the written specification.')
flow('d-ce-marking-path', 'The route to CE marking for machinery', [
 ('Identify the applicable|directives (Machinery)', 'soft'), ('Risk assessment of|the machine', 'acc'), ('Design to harmonised|standards, guards, e-stops', 'soft'),
 ('Technical file and|manual in the language', 'soft'), ('Declaration of|conformity', 'main'), ('CE mark and|nameplate fitted', 'main')],
 'Diagram: SREW Projects. Simplified; consult a notified body or consultant for your machine.')
flow('d-predispatch-qc', 'Quality checks before a plant is dispatched', [
 ('Incoming steel:|grade and thickness', 'soft'), ('Weld inspection:|visual and NDT where specified', 'acc'), ('Dimensional check|against drawing', 'soft'),
 ('Balancing and|trial run of rotors', 'acc'), ('Paint thickness|and packing check', 'soft'), ('Signed release|with photos', 'main')],
 'Diagram: SREW Projects. Typical sequence for fabricated equipment, not a statement of any specific test equipment.')
