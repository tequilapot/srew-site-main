---
{
 "noindex": true,
 "title": "Worked Example: VFDs on Crusher Plant Conveyors and Feeders",
 "description": "A labelled worked example of how variable frequency drives on feeders and conveyors can reduce crusher plant energy use, with the arithmetic.",
 "h1": "Worked example: how VFDs on conveyors and feeders can cut crushing plant power use",
 "lead": "A variable frequency drive does not make a crusher more powerful. It stops motors running flat out when the plant does not need it.",
 "hero": {
  "src": "/images/blog/crusher-plant-control-panel-board-800.webp",
  "alt": "Crusher plant control panel board built by SREW Projects"
 },
 "category": "Case Studies & Worked Examples",
 "keyword": "belt conveyor motor",
 "secondaryKeywords": [
  "vibrating screen motor",
  "belt conveyor",
  "crusher plant"
 ],
 "answer": "VFDs save power where a motor often runs below full load, mainly on feeders, conveyors with varying loads and fans or pumps. A crushing plant does not usually put a VFD on the crusher itself, which runs at fixed speed. In the example below, drives on the feeder and several conveyors cut the energy of those motors by about a quarter. The actual saving comes from measuring load before and after, so audit first.",
 "takeaways": [
  "VFDs help most on feeders, pumps and variable-load conveyors, not on a crusher running near full load.",
  "Energy saved depends on how far below rated load the motors really run.",
  "A VFD also reduces starting current, belt shock and mechanical wear.",
  "Measure kWh per tonne before and after to prove the saving."
 ],
 "relatedProducts": [
  "belt-conveyor-manufacturer",
  "control-panel-automation",
  "stone-crusher-plant",
  "crusher-plant-capacity"
 ],
 "relatedProjects": [
  "project-100-tph-stone-crusher",
  "project-200-tph-stone-crusher",
  "project-singareni"
 ],
 "tags": [
  "conveyor",
  "plant"
 ],
 "faqs": [
  {
   "q": "Can a VFD be fitted on a jaw or cone crusher?",
   "a": "Crushers normally run at a fixed speed because performance depends on it. Drives are used on the feeder to control feed rate, and sometimes for soft starting large motors."
  },
  {
   "q": "How much power can VFDs save on conveyors?",
   "a": "It depends on load. Conveyors that run under full load all the time save little, while those with variable or light loads save much more."
  },
  {
   "q": "What are the hidden costs of VFDs?",
   "a": "Panels, cooling, harmonic filters if needed, cable shielding and operator training. Include them in the payback calculation."
  },
  {
   "q": "Can SREW supply VFD panels?",
   "a": "SREW builds PLC and automation panels for crushing and washing plants, including drive control. Share your motor list for a quotation."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 416,
 "family": "conveyor",
 "scopeNote": "This is a worked example with illustrative numbers, not a measured result from a named SREW customer. The percentage saving depends entirely on your load pattern, motors and tariff."
}
---

This is a worked example, labelled as such. The numbers below are illustrative and chosen to make the arithmetic clear. They show how the saving is calculated so you can repeat the method with readings from your own plant.

## The setup

Consider a 150 TPH crushing and screening plant. Its main electrical loads include the primary crusher, secondary crusher, screens, a grizzly feeder and a set of conveyors. The crushers and screens run at a fixed speed. The feeder and several conveyors are fed by fixed-speed motors and the operator controls feed rate by stopping and starting or by adjusting a gate.

## What actually wastes energy

A motor draws less power when lightly loaded, but its efficiency and power factor fall. Starting and stopping a feeder repeatedly adds peaks. Meanwhile belts run at full speed even when the burden is half a load. A VFD lets the feeder run continuously at the speed that matches crusher capacity, and lets a conveyor slow when the load is light.

## The arithmetic

| Item | Before | After |
|---|---|---|
| Feeder motor | 15 kW motor, cycling | Same motor on VFD, steady speed |
| Conveyor motors (4 x 11 kW) | Fixed speed | VFD with speed matched to load |
| Average electrical load of these motors | 36 kW | 27 kW |
| Running hours per year | 3,000 | 3,000 |
| Energy used | 108,000 kWh | 81,000 kWh |
| Saving | | 27,000 kWh, 25 percent |

Multiply the saved kWh by your tariff to find the rupee saving. Subtract the cost of drives, panel changes and commissioning to find payback. A 25 percent reduction on 36 kW is 9 kW. That is a real but modest saving, and the plant total is dominated by the crushers, which do not change. Treat any claim that VFDs cut a whole plant's power by a quarter with suspicion unless it shows measurements.

## Other benefits that are easy to miss

- Soft starting reduces belt tension peaks and extends splices and idlers.
- A steady feed to the crusher improves choke feeding and product shape.
- Lower starting current can allow a smaller generator or reduce demand charges.
- Speed can be trimmed to match different products on the same belt.

## Where VFDs do not help

If a motor already runs close to full load, a drive adds losses of its own. If power factor is poor for other reasons, a VFD does not fix it. Pulling a crusher through a drive rarely makes sense because its speed is part of its design.

## How to run the audit

1. Log kW or amps of every major motor for a week at normal production.
2. Calculate average load as a share of rated load.
3. List motors under about seventy percent average load.
4. Estimate the saving using the loading curves in the drive vendor's data.
5. Compare with panel and drive cost to calculate payback.
6. After installation, repeat the log and compute kWh per tonne.

## Protection and panels

Good drive panels include input protection, a line reactor or filter where needed, cooling and clear fault displays. A [control panel and automation system](/control-panel-automation) can combine drive control with interlocks so the feeder stops when a downstream belt trips. For belts that run long distances, see SREW's [belt conveyors](/belt-conveyor-manufacturer), which are designed with drive and idler selection in mind.

## Tie it to plant sizing

The best energy saving is avoiding oversized motors and circulating loads in the first place. Sizing the [stone crusher plant](/stone-crusher-plant) correctly for your tonnage, then adding drives where load varies, gives a lower kWh per tonne than adding drives to a badly matched plant. Compare your kWh per tonne against the [100 TPH plant](/project-100-tph-stone-crusher) and [200 TPH plant](/project-200-tph-stone-crusher) references when you design your own.
