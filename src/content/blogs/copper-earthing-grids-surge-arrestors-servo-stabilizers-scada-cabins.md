---
{
 "title": "Earthing, Surge Arrestors and Stabilizers for SCADA Cabins",
 "description": "How copper earthing grids, surge arrestors and servo stabilizers protect SCADA and PLC control cabins at crusher and batching plants: design basics, testing and common faults.",
 "h1": "Copper earthing, surge protection and voltage stabilisation for SCADA control cabins",
 "lead": "Lightning and unstable supply destroy more control electronics than any mechanical failure. Protection is cheap compared with a burnt PLC and a week of downtime.",
 "hero": {
  "src": "/images/blog/hero-power-protection-chain.webp",
  "alt": "Diagram of power protection for a control cabin: earthing grid, surge arrestor, servo stabilizer, UPS and panel"
 },
 "category": "Site, Safety & Compliance",
 "keyword": "control panel",
 "secondaryKeywords": [
  "batching plant",
  "crusher plant",
  "concrete batching plant"
 ],
 "answer": "Protect a control cabin with a low-resistance earthing system, often a copper earth grid or earth pits tied to a common earth bus; surge protection devices at the incoming supply and on signal and communication lines; a servo stabilizer or voltage regulator where supply voltage swings; a UPS for PLC and computers; and good wiring practice such as separate power and signal cables and bonded shields. Test earth resistance periodically and after the monsoon.",
 "takeaways": [
  "Good earthing is the base: surge protectors and shields only work if there is a low-resistance path to earth.",
  "Install surge protection on supply and on long signal cables.",
  "Stabilizers and UPS protect against voltage swings and short cuts in supply.",
  "Test earth resistance on a schedule and keep a record."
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
   "q": "What earth resistance should I aim for?",
   "a": "Follow the applicable Indian standard and the equipment maker's advice. Many control systems ask for a low value measured with an earth tester. Your electrical engineer will specify the target."
  },
  {
   "q": "Why does a servo stabilizer help?",
   "a": "It corrects supply voltage swings so drives, PLCs and power supplies run within their rated range, which reduces failures and nuisance trips."
  },
  {
   "q": "Do I need surge protection if I have a stabilizer?",
   "a": "Yes. A stabilizer corrects slow voltage changes, but it does not stop fast surges from lightning or switching. Surge protectors do that."
  },
  {
   "q": "Does SREW fit these protections in its panels?",
   "a": "SREW builds PLC panels with motor and supply protection and can discuss surge and stabilizer arrangements for your site."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "outside",
 "topicNo": 466,
 "family": "rmc",
 "scopeNote": "SREW Projects builds PLC control panels for crushing, screening and washing plants. It does not manufacture RMC batching plants or SCADA batching cabins. This article gives general electrical protection guidance; have a qualified electrical engineer design and test your installation to Indian standards."
}
---

The control cabin is the brain of a plant. It holds the PLC, the touchscreen, drives, communication gear and often a computer. Those parts are sensitive. A lightning strike hundreds of metres away, a switching surge on the grid or a low-voltage spell in the evening can damage them. Protection is a chain of simple measures.

## The protection chain

| Layer | Role |
|---|---|
| Earthing system | Gives surges and faults a safe path to ground |
| Lightning protection | Intercepts direct strikes on buildings and structures |
| Surge protection devices (SPDs) | Divert surges on supply and signal lines |
| Servo stabilizer or regulator | Corrects voltage swings |
| UPS | Keeps PLC and computer alive through short outages |
| Wiring practice | Reduces noise and induced surges |

## Earthing

A copper earthing grid or a set of earth electrodes in low-resistance soil, connected by copper strip to a main earth bus in the cabin, is the foundation. All panels, frames, cable trays, shields and surge protectors connect to that bus. Soil conditions in Telangana vary with moisture, so pits may need chemical treatment or additional electrodes. Measure earth resistance with a proper tester, in dry and wet seasons, and keep records.

## Surge protection

Fit SPDs at the incoming supply, at distribution boards and on long signal and communication cables, especially those running outdoors between the cabin and field instruments. Choose types and ratings with your electrical engineer. SPDs wear with use and some have indicators; replace those that show failure.

## Servo stabilizers

Where supply voltage swings widely, a servo stabilizer holds output near the rated value. Size it for the connected load with margin, and choose one with a bypass for maintenance. Stabilizers do not remove spikes, so combine them with SPDs. VFDs and soft starters have their own limits, so check their allowable voltage range.

## UPS

A UPS keeps the PLC, touchscreen and communications running through short interruptions and gives time for a controlled shutdown. Size it for control equipment, not for motors.

## Wiring practice

- Separate power and signal cables, crossing at right angles.
- Use shielded cables for analog signals, with shields bonded at one end as specified.
- Keep cable runs short and tidy.
- Use proper glands and dust-tight enclosures.
- Label everything.

## Testing and maintenance

1. Measure earth resistance at least yearly and after the monsoon.
2. Check connections for tightness and corrosion.
3. Inspect SPD indicators.
4. Test the UPS battery.
5. Record voltage and look for patterns.

## Why this matters for plant uptime

A failed PLC can stop a plant for days while a replacement is found and programmed. A burnt drive can cost far more than the protection that would have saved it. Related guidance: [IP55 and IP65 protection against dust](/blogs/ip55-ip65-motor-panel-protection-high-dust-crushing-rmc-zones) and [VFD fault troubleshooting](/blogs/electrical-troubleshooting-vfd-overcurrent-trips-soft-starter-faults-crushers).

## Panels and plants

SREW's [control panels and automation](/control-panel-automation) are built for crushing and washing plants, and the [stone crusher plant](/stone-crusher-plant) range includes electrical systems sized for the site. See the [200 TPH project](/project-200-tph-stone-crusher) for an installation. Share your site's earth and supply conditions with SREW to plan protection.

## Common faults and their causes

A PLC that resets randomly in the evening often points to low voltage or a poor earth. A drive that trips after a thunderstorm may have taken a surge on its input. Analog readings that jump when a large motor starts suggest unshielded cables or shields bonded at the wrong points. A blown power supply after lightning shows missing surge protection. Keep a log of each event with the date, weather and what failed, so the pattern shows which layer of protection is weak.

## Specifying the job

When you ask an electrical contractor to quote for protection, give them the plant layout, the cabin location, the soil conditions, the connected load, the supply voltage range and any history of failures. Ask for a drawing of the earth grid, a list of surge protectors by type and rating, and a test plan with expected readings. Check the work against the drawing when it is finished, and keep the test results with your commissioning records.
