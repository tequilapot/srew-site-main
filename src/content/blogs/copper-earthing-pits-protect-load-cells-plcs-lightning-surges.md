---
{
 "title": "Earthing Pits That Protect Load Cells and PLCs from Lightning",
 "description": "How a good earthing system with copper electrodes, surge protection and bonding protects plant PLCs, load cells and drives from lightning, with a build and test checklist.",
 "h1": "How proper copper earthing pits protect sensitive load cells and PLCs from lightning surges",
 "lead": "Electronics fail first in a lightning season. Most of the damage is preventable with earthing that is built properly and tested every year.",
 "hero": {
  "src": "/images/blog/diagrams/hero/d-earthing-pit.svg",
  "alt": "Diagram: How an earthing pit protects load cells and PLCs"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "control panel",
 "secondaryKeywords": [
  "control panel automation",
  "crusher plant control panel",
  "plc control panel"
 ],
 "answer": "Lightning and switching surges damage PLCs, load cells and drives by raising the voltage between earth, power and signal lines. A low-resistance earth system, with copper or copper-bonded electrodes in a maintained pit, bonded to the panel, the structure and surge protective devices on power and signal lines, gives surges a short path to the ground and keeps equipment at the same potential. Build separate electrodes bonded together, test earth resistance yearly, keep the pit moist and connections tight, and add surge arresters at the incomer and on load cell and communication cables.",
 "takeaways": [
  "Surges damage electronics through differences in potential; bonding and a low-resistance earth reduce those differences.",
  "Use proper electrodes, bond all electrodes and structure, and keep joints tight and corrosion-free.",
  "Add surge protective devices on power incomers, signal and load cell lines.",
  "Measure earth resistance every year, and before the monsoon."
 ],
 "relatedProducts": [
  "control-panel-automation",
  "stone-crusher-plant"
 ],
 "relatedProjects": [
  "project-200-tph-stone-crusher"
 ],
 "tags": [
  "automation",
  "plant"
 ],
 "faqs": [
  {
   "q": "What earth resistance is needed?",
   "a": "It is set by the standard and the consultant for your installation; many plants aim for a low value of a few ohms or less for electronic systems. Measure and record yearly."
  },
  {
   "q": "Why copper electrodes?",
   "a": "Copper resists corrosion well, conducts well and keeps a stable resistance over many years in typical soils."
  },
  {
   "q": "Does an earth pit alone stop lightning damage?",
   "a": "No. You also need bonding between all metal parts, surge protective devices and correct cable routing. The pit is part of the system."
  },
  {
   "q": "Can SREW Projects supply protected control panels?",
   "a": "SREW Projects builds control panels and automation for its plants and can add surge protective devices and earthing provisions when you specify them."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-01",
 "isNew": true,
 "fit": "core",
 "topicNo": 166,
 "family": "automation",
 "scopeNote": "Earthing and lightning protection design must follow the applicable Indian Standard and be approved by your electrical consultant. This article explains the principles and a checklist; it does not replace a site design."
}
---

Lightning does not have to hit a plant to damage it. A strike hundreds of metres away induces surges on power lines, signal cables and load cell wiring. The first things to fail are the least expensive to protect: power supplies, communication ports, analogue inputs and load cell amplifiers.

## How surges damage plant electronics

| Path | What happens |
|---|---|
| Power line | Surge arrives at the panel incomer |
| Signal and load cell cable | Surge induced in long cables across the plant |
| Earth | Ground potential rise lifts one end of a circuit above another |
| Structure | Current through steel work creates voltage differences |

The common idea is a **potential difference**. If every metal part of the plant rises and falls in voltage together, the electronics survive. If one part is lifted above another, current finds a path through the electronics.

## The elements of a protection system

1. **Air termination and down conductors** for tall structures like silos and towers, where required.
2. **Earth electrodes** to dissipate the current into the ground.
3. **Bonding** of structures, panels, motors and cable trays to the earth system.
4. **Surge protective devices** (SPDs) on power incomers and signal lines.
5. **Cable routing** that keeps power and signal lines apart and avoids loops.
6. **Shielding** and correct shield termination for load cell and communication cables.

## What a good earthing pit looks like

A typical maintenance-friendly pit has:

- A copper or copper-bonded electrode, driven or buried in a pit.
- A surround of charcoal and salt, or a proprietary earthing compound, to keep resistance low.
- A water pipe or fill point for moisture in dry seasons.
- A brass or copper strip clamped with bolts to the electrode.
- A covered inspection chamber with a test link.

Install several electrodes where one pit is not enough, spaced apart and joined with a copper strip. Bond all the electrodes together to avoid separate earths at different potentials.

## Protecting load cells and PLCs

- **Load cell cables.** Use shielded cable, keep it away from power cable, terminate the shield at one end per the manufacturer's instruction, and fit surge arresters at the junction box.
- **PLC and panel power.** An SPD at the incomer and a second stage at the PLC power supply.
- **Communication lines.** Fibre or surge protected links between the cabin and the plant.
- **Panel earth.** A short, thick bond from the panel earth bar to the earth system. A [control panel](/control-panel-automation) from SREW Projects can include provisions for SPDs and earthing bars.
- **Structure.** Bond silos, conveyor frames and the weigh hopper to the earth system. A [cement silo](/silo-storage-systems) is a tall steel structure and a natural target.

## Cable routing to limit surges

1. Keep power and signal cables apart, crossing at right angles where they must cross.
2. Avoid long loops of cable.
3. Run cables inside metal trays that are bonded.
4. Keep underground and overhead cables away from tall structures. See our guide on [cable tray routing and trenching](/blogs/armored-cable-tray-routing-trenching-standards-protect-from-tippers-loaders).

## Test and maintain

| Task | Frequency |
|---|---|
| Measure earth resistance of each pit | Yearly, and before the monsoon |
| Check bolted connections and clean corrosion | Yearly |
| Top up pit water in dry months | As needed |
| Inspect SPD status indicators | Quarterly |
| Check load cell calibration after a storm | After events |

Record every measurement. A rising value tells you the pit needs attention. Our guide on [calibrating load cells](/blogs/load-cell-moisture-probe-calibration-saves-lakhs-excess-cement) explains the check after a surge.

## Common mistakes

- A single pit with a thin wire to a distant panel.
- Separate earths for power and electronics that are not bonded.
- Long shield tails on load cell cable.
- Pits that dry out and are never tested.
- No SPD on the incomer.

## Getting it designed

Ask an electrical consultant to design the lightning protection and earthing for the site, using the applicable Indian Standard. Provide the motor list, layout and the heights of silos and towers. SREW Projects supplies layout drawings and motor lists with its plants to help.
