---
{
 "noindex": true,
 "title": "Manual Batching to SCADA RMC: Cement Saving Worked Example",
 "description": "A worked example of estimating cement savings after moving from manual to SCADA batching: inputs, formula and checks, using round illustrative numbers only.",
 "h1": "From manual batching to SCADA at an RMC plant: how cement savings are worked out",
 "lead": "Automation vendors promise big cement savings. Here is how to work out what you would actually save at your own plant.",
 "hero": {
  "src": "/images/blog/hero-scada-saving-method.webp",
  "alt": "Four steps for estimating cement savings after moving from manual to SCADA batching: baseline, install, re-measure, calculate"
 },
 "category": "Case Studies & Worked Examples",
 "keyword": "rmc",
 "secondaryKeywords": [
  "cement batching plant",
  "rmc plant",
  "batching plant"
 ],
 "answer": "To estimate cement savings from SCADA batching, compare actual cement used with the cement your mix designs require, before and after automation. Savings come from tighter weighing accuracy, moisture compensation and less over-dosing to cover variability. Measure cement per cubic metre over a few months before the change, then after, and multiply the difference by yearly volume and cement price.",
 "takeaways": [
  "The saving is the drop in cement per cubic metre multiplied by volume and cement price.",
  "Over-dosing is a hidden cost: manual plants add margin to avoid failed cubes.",
  "Moisture compensation and accurate weighing allow tighter targets.",
  "Measure before and after on the same mix designs, or the comparison is not fair."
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
   "q": "How much cement can automation save?",
   "a": "It depends on how much margin you carry today. Measure your own variation before the change and compare with the same measurement after."
  },
  {
   "q": "Is SCADA the same as automation?",
   "a": "SCADA is the supervisory system that records, displays and controls the batching process. It is part of an automated plant that includes load cells, moisture sensors and controllers."
  },
  {
   "q": "Does SREW supply SCADA systems?",
   "a": "SREW supplies control panels and automation for crusher and conveyor plants and can discuss control requirements. Concrete batching software is from specialist suppliers."
  },
  {
   "q": "What should I record?",
   "a": "Cement per cubic metre by grade, cube strengths, batch weights, water dosed and any rejected loads."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "outside",
 "topicNo": 411,
 "family": "rmc",
 "scopeNote": "This is an illustrative worked example using round numbers to show the method. It is not a report of results from a specific plant or customer. SREW Projects does not manufacture batching plants; it supplies silos, conveyors and control panels for plant equipment. Replace the inputs with your own measurements."
}
---

A plant manager has two plants of identical output. One is batched by a manual operator working from a chart, and the other is controlled by SCADA, with load cells and moisture probes. Both make M25 concrete. Which one uses less cement? The answer is usually the automated one, but by how much depends on how the manual plant is run today. This worked example shows the method, with round numbers for illustration only.

## Why manual plants over-dose

Manual batching relies on an operator reading scales, setting water by experience and adjusting for sand moisture by eye. Because the result varies from batch to batch, supervisors add a margin of cement to make sure cube strengths do not fall below the target. If a plant needs a characteristic strength of 25 MPa, the target mean strength is higher, and the more variable the process, the higher the target mean must be. Every extra bit of strength costs cement.

## What SCADA changes

SCADA batching controls three things more tightly:

1. **Weighing accuracy.** Load cells and software correct for drift and record every weighing.
2. **Moisture compensation.** A probe measures sand moisture and the controller adjusts water and sand weights.
3. **Repeatability.** Each batch follows the stored recipe, and any deviation is flagged.

A tighter process lets you lower the safety margin in the mix design, which is where cement savings come from. The change to mix design must be made with the plant's quality engineer, based on test data. Our guide on [how SCADA batching controls water-cement ratio](/blogs/scada-batching-water-cement-ratio-admixture-dosing) goes deeper.

## The method in four steps

**Step 1: Baseline.** Record cement per cubic metre and cube strengths for a given grade over at least a few weeks. Calculate the average cement use and the variation in strength.

**Step 2: Change.** Install the automated system, calibrate it and confirm accuracy.

**Step 3: Re-measure.** Record the same data over a similar period on the same mix designs.

**Step 4: Calculate.** Saving per cubic metre = old cement use minus new cement use. Multiply by yearly volume and cement price.

## A round-number illustration

Imagine, for the example only, a plant that sells 60,000 cu.m a year and uses an average of 320 kg of cement per cubic metre of a typical grade. Suppose better control lets the quality engineer reduce the average by 6 kg per cubic metre while keeping strength within limits. Cement saved is 6 kg multiplied by 60,000, or 360 tonnes a year. At your own cement price per tonne, that is the saving. The number is small per cubic metre but adds up over a year. Different plants will see much bigger or smaller changes, and some will see no change if they were already well controlled.

| Input | Where to get it |
|---|---|
| Cement per cubic metre before | Batch records and stock reconciliation |
| Cement per cubic metre after | Same method, after commissioning |
| Yearly volume | Dispatch records |
| Cement price | Your latest invoices |
| Strength results | Cube test register |

## Other savings and costs

Automation may also cut admixture waste, reduce rejected loads and save operator time. It adds costs too: software, sensors, training and maintenance. Include both sides. Do not count the cement saving twice if you also tighten the mix design for other reasons.

## Cautions

- Never reduce cement to chase savings without strength test evidence.
- Calibrate load cells regularly, since drift erases the benefit.
- Moisture probes need cleaning and checking.
- Keep a manual override and train operators on it.

## What feeds the batching system

Even the best SCADA cannot fix poor material handling. A well-built [silo](/silo-storage-systems) and [screw conveyor](/belt-conveyor-manufacturer) deliver cement smoothly, and a good [control panel](/control-panel-automation) protects motors and interlocks. Stable aggregates matter too, so [make cubical aggregate](/cone-crusher-manufacturer) with controlled grading. SREW Projects supplies this equipment, and can help you plan control and material handling around your batching system.
