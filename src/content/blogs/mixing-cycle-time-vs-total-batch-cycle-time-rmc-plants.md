---
{
 "noindex": true,
 "title": "Mixing Cycle Time vs Total Batch Cycle Time in RMC Plants",
 "description": "Why a 30 second mixing time does not mean 120 batches an hour: how weighing, charging, discharge and truck changeover set real RMC batch cycle time and.",
 "h1": "Mixing cycle time (30 seconds) vs total batch cycle time in RMC plants",
 "lead": "Brochures quote output from the mixer. Real output comes from the whole batch cycle, and the mixing seconds are only part of it.",
 "hero": {
  "src": "/images/blog/diagrams/hero/d-batch-cycle.svg",
  "alt": "Diagram: One RMC batch cycle: where the seconds go"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "rmc plants",
 "secondaryKeywords": [
  "rmc plant capacity",
  "batching plant",
  "concrete batching plant"
 ],
 "answer": "Mixing cycle time is only the time the mixer turns after all materials are in, for example 30 to 60 seconds. Total batch cycle time adds weighing, charging, discharge, door closing and the wait for the next material, and it is usually 90 to 150 seconds for a cycle, and longer with truck changeover. Real hourly output equals batch volume multiplied by batches per hour, with allowance for truck positioning, grade changes and breaks, so output is often 50 to 70 percent of the nominal figure.",
 "takeaways": [
  "Mixing time is a small slice of the total batch cycle.",
  "Weighing and charging in parallel with mixing is what makes a plant fast.",
  "Truck changeover and dispatch decide real daily output more than the mixer.",
  "Compare plants on realistic cu.m per hour, not on seconds of mixing."
 ],
 "relatedProducts": [
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "vsi-crusher-m-sand",
  "control-panel-automation"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling"
 ],
 "tags": [
  "silo",
  "conveyor",
  "automation"
 ],
 "faqs": [
  {
   "q": "What is the difference between mixing time and cycle time?",
   "a": "Mixing time is the period the mixer runs after charging. Cycle time includes weighing, charging, mixing, discharge and resetting for the next batch."
  },
  {
   "q": "How many batches per hour can a 1 cu.m mixer make?",
   "a": "A well-run plant might achieve about 24 to 30 batches per hour at a 120 to 150 second cycle, which is about 24 to 30 cu.m/hr nominally. Real output is lower after changeover and breaks."
  },
  {
   "q": "Does a faster mixing time give better concrete?",
   "a": "Not always. Mixing must be long enough for uniformity, which depends on mixer type, mix design and admixtures. Check by tests."
  },
  {
   "q": "Does SREW Projects supply the mixer?",
   "a": "No. SREW Projects supplies silos, conveyors, M-Sand equipment and control panels. The mixer should come from a specialist RMC maker."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-01",
 "isNew": true,
 "fit": "outside",
 "topicNo": 163,
 "family": "rmc",
 "scopeNote": "SREW Projects does not manufacture RMC batching plants or mixers. It supplies silos, conveyors, M-Sand and aggregate equipment and control panels around concrete plants. This article explains the cycle arithmetic so you can question any maker's capacity claim."
}
---

A common sales line for batching plants is "30 second mixing, 60 cu.m/hr". The first part may be true, and the second part may follow on paper. But a plant does not produce concrete for 30 seconds in every 30. Understanding the full cycle shows what a plant can really deliver.

## The parts of a batch cycle

| Stage | What happens | Typical time |
|---|---|---|
| Weighing | Aggregates, cement, water and admixtures are weighed | Runs in parallel, 30 to 60 s |
| Charging | Materials are discharged into the mixer | 10 to 25 s |
| Mixing | Mixer turns to blend | 25 to 60 s |
| Discharge | Mixer door opens and empties | 10 to 20 s |
| Reset | Door closes, scales zero | 5 to 10 s |

If the stages run one after another, the cycle is the sum. In a well-designed plant, weighing of the next batch happens while the current one is mixing, which shortens the effective cycle to charging plus mixing plus discharge plus reset.

## Arithmetic with example numbers

Suppose a 1 cu.m mixer has these stage times:

- Charging 15 s, mixing 30 s, discharge 15 s, reset 5 s: 65 s.
- If weighing is parallel, the cycle is 65 s.
- Batches per hour: 3,600 divided by 65 is about 55, so about 55 cu.m/hr on paper.

If weighing is not parallel and takes 45 s:

- Cycle is 110 s, batches per hour about 33, output about 33 cu.m/hr.

If you add truck changeover:

- One truck takes 6 cu.m, so after every sixth batch a truck leaves and another arrives, which may take 3 to 5 minutes.
- Over an hour, you lose roughly 10 to 15 minutes if the plant waits for trucks.

The nominal 55 becomes 35 to 40 in practice.

## Factors that stretch the cycle

1. **Weighing sequence.** Sequential weighing of three aggregates is slow. Cumulative weighing is faster.
2. **Cement feed rate.** A slow [screw conveyor](/belt-conveyor-manufacturer) delays cement weighing.
3. **Aggregate bin discharge.** Sticky or wet sand slows gate flow.
4. **Water and admixture dosing.** Pumps must match the pace.
5. **Mixer type.** Twin-shaft and planetary mixers differ in mixing time.
6. **Control system.** Interlocks and operator pauses add seconds. A well-set [control panel](/control-panel-automation) removes avoidable waits.
7. **Truck changeover.** Parking, positioning and hose washing.

## Typical output losses

| Loss | Typical impact |
|---|---|
| Grade changes and cleaning | 5 to 10 percent |
| Truck waiting | 10 to 20 percent |
| Operator breaks and shift changes | 5 percent |
| Material supply interruptions | Variable |
| Equipment faults | Variable |

Together, these usually bring real output to 50 to 70 percent of the nominal figure. Our [RMC plant size guide](/blogs/rmc-batching-plant-size-guide) uses the same range when converting daily demand into plant size.

## Ask the maker these questions

- What is the cycle time from start of charging to end of discharge, with weighing in parallel?
- How is cement metered, and what is the rate?
- How many aggregate bins and what size?
- What is the practical output on a 6 cu.m truck load, including changeover?
- Can you show a plant working at this output?

## What helps at the supply end

Faster cement feed needs a well sized [silo](/silo-storage-systems) and a conveyor that can deliver the quantity in the weighing time. Aggregates need bins with good gate flow and a feed that does not run empty. Drier sand improves gate flow. These support systems are the part of a plant where SREW Projects supplies equipment.

## A short rule of thumb

Nominal capacity is the best the plant can do in perfect conditions. Plan on about 60 percent of that for daily dispatch, then size the plant, the silos and the fleet on that number.
