---
{
 "noindex": true,
 "title": "Fix RS485 & Ethernet Drops Between PLC and Batching Software",
 "description": "Why batching plant PLCs lose contact with weighing indicators and the batching PC, and how to trace RS485 and Ethernet faults: wiring, earthing, noise.",
 "h1": "Troubleshooting RS485 and Ethernet communication drops between the PLC and batching software",
 "lead": "A batching plant that freezes mid-batch with a communication error loses concrete, time and customer trust. Most of these faults trace back to a short list of wiring and settings problems.",
 "hero": {
  "src": "/images/blog/diagrams/i-batching-network-hero.webp",
  "alt": "Diagram of RS485 and Ethernet links between batching PC, PLC, weighing indicators and moisture probes"
 },
 "category": "Maintenance & Wear Parts",
 "keyword": "rs485 communication",
 "secondaryKeywords": [
  "modbus rs485",
  "rs485 ethernet converter",
  "concrete batching plant software",
  "batching plant"
 ],
 "answer": "Most communication drops between a PLC, weighing indicators and batching software come from physical causes: RS485 cables run beside motor power cables, missing or wrong termination resistors, poor shield earthing, loose connectors, or a damaged converter. The rest come from settings, such as mismatched baud rate or parity, duplicate Modbus addresses, polling too fast, IP address conflicts or a PC going to sleep. Trace the fault by noting when it happens, checking cables and earthing first, then settings, then replacing converters.",
 "takeaways": [
  "Note when drops happen: at mixer start, in rain, at a fixed time, or randomly. The pattern points to the cause.",
  "RS485 needs twisted pair cable, correct termination at both ends, one shield earth point and separation from power cables.",
  "Duplicate addresses, wrong baud rate and too-fast polling cause intermittent errors that look like hardware faults.",
  "On Ethernet links, check IP conflicts, unmanaged switches in hot cabinets and PC power saving settings."
 ],
 "relatedProducts": [
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "vsi-crusher-m-sand",
  "control-panel-automation"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling",
  "project-200-tph-stone-crusher"
 ],
 "tags": [
  "silo",
  "conveyor",
  "automation"
 ],
 "faqs": [
  {
   "q": "Why does the batching software lose the weighing indicator when the mixer starts?",
   "a": "Usually electrical noise. The RS485 cable is close to the mixer motor cable or the shield is earthed badly. Re-route the cable, earth the shield at one end and check that the VFD or starter has proper filtering."
  },
  {
   "q": "What is RS485 termination and do I need it?",
   "a": "A resistor, commonly 120 ohms, across the two data lines at each far end of the bus. Without it, signals reflect on long cables and cause errors. Do not fit terminators at middle devices."
  },
  {
   "q": "Can I run RS485 and power cables in the same tray?",
   "a": "Avoid it. Use a separate tray or a metal partition, and cross power cables at right angles where they must meet."
  },
  {
   "q": "Should I replace the RS485 to USB converter?",
   "a": "Cheap converters are a common weak point, especially without isolation. If errors continue after wiring fixes, try a good quality isolated converter or an RS485 to Ethernet gateway."
  },
  {
   "q": "Does SREW build control panels?",
   "a": "Yes, for crushing, screening, washing and conveying plants. For batching plant software and PLC faults, contact your batching plant supplier."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "outside",
 "topicNo": 232,
 "family": "rmc",
 "scopeNote": "SREW Projects does not manufacture RMC batching plants or batching software. It builds electrical control panels for crushing and processing plants, and this guide shares general industrial communication practice. For your plant, follow the batching plant maker's drawings and involve their service engineer."
}
---

A modern batching plant is a small network. The batching PC holds recipes and prints tickets. The PLC runs the sequence: gates, conveyors, mixer and discharge. Weighing indicators, moisture probes and admixture meters report values. When any link drops, the batch stops or, worse, carries on with stale data.


## Step 1: describe the fault precisely

Before opening any panel, write down:

- Which device drops: one indicator, all RS485 devices, or the whole PLC link?
- When: at mixer start, during rain, at the same time each day, after hours of running?
- What the screen says: timeout, CRC error, device not found.

| Pattern | Most likely cause |
|---|---|
| Drops when the mixer or a big motor starts | Electrical noise, poor shield earthing, cable beside power |
| Drops in rain or after washing | Water in junction boxes or connectors |
| One device only | That device's address, connector or cable |
| All RS485 devices together | Converter, termination, or common cable |
| After hours of running | PC sleep settings, overheating switch or converter |
| At a fixed time | Scheduled updates or backups on the PC |

## Step 2: check the RS485 physical layer

RS485 is robust when installed correctly and fragile when not.

1. **Cable.** Shielded twisted pair, with A and B on the same pair. Not spare cores of a multicore power cable.
2. **Topology.** A daisy chain from device to device. Long branch tails cause reflections.
3. **Termination.** A resistor at each far end of the bus, commonly 120 ohms, and none in the middle.
4. **Shield.** Earthed at one point, usually the panel end. Earthing at both ends can create loops.
5. **Separation.** Away from motor and VFD cables, in a separate tray or behind a partition.
6. **Connectors and junction boxes.** Tight, dry and sealed. Moisture on terminals causes intermittent errors in the monsoon.

## Step 3: check the RS485 settings

- Every device on a bus needs a **unique address**.
- **Baud rate, parity and stop bits** must match on all devices.
- **Polling rate**: if the software asks faster than devices can answer, timeouts appear. Slow it down slightly and watch.
- **Converter**: a cheap, non-isolated USB converter is a frequent culprit. An isolated converter or an RS485 to Ethernet gateway is often more reliable.

## Step 4: check the Ethernet link

- Fixed IP addresses for the PLC and PC, with no conflicts.
- Industrial or at least good quality switches, not a small office switch in a hot, dusty cabinet.
- Shielded cables with proper connectors, away from power cables.
- PC power settings: no sleep, no network adapter power saving, and updates scheduled outside production.

## Step 5: earthing and power quality

A poor earth is behind many communication faults. Check panel earth resistance, bond all panels to the same earth system, and make sure VFDs have filters and correct cable shielding. Fit a UPS for the PC, PLC and network devices so a short dip does not reset them.

## Step 6: keep a fault log

Record date, time, device, error and what was done. After a few weeks the pattern often becomes obvious, and the batching plant maker's engineer can solve it faster.

## Prevention checklist for new plants

1. Separate trays for power and signal cables in the design.
2. Isolated RS485 converters and industrial switches specified in the panel.
3. Termination and addresses marked on the drawings.
4. UPS for PC, PLC and network.
5. Sealed junction boxes for every field device.

## Where SREW fits

SREW Projects builds [control panels](/control-panel-automation) for crushing, washing and conveying plants using these practices, along with [cement silos](/silo-storage-systems) and [screw and belt conveyors](/belt-conveyor-manufacturer) around batching plants. For RMC plant upkeep see the [preventive maintenance checklist](/blogs/rmc-batching-plant-preventive-maintenance-checklist) and [load cells, slump sensors and IoT worth paying for](/blogs/rmc-plant-load-cells-slump-sensors-iot-worth-paying-for). For an example of SREW site delivery, see the [Hyderabad recycling project](/project-hyderabad-recycling).
