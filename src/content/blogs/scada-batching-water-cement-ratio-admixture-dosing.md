---
{
 "title": "How SCADA Batching Controls Water-Cement Ratio & Admixtures",
 "description": "How SCADA batching systems weigh cement, correct for sand moisture, meter water and dose admixtures to hold the water-cement ratio, with the sensors and checks involved.",
 "h1": "How SCADA batching systems control water-cement ratio and admixture dosing",
 "lead": "The water-cement ratio decides concrete strength more than any other single number. Automated batching exists mainly to hold it steady.",
 "hero": {
  "src": "/images/blog/hero-scada-control-chain.webp",
  "alt": "Control chain of SCADA batching: recipe, load cell weighing, moisture correction, water metering, admixture dosing, mixing and batch log"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "cement batching plant",
 "secondaryKeywords": [
  "batching plant",
  "rmc plant",
  "concrete batching plant"
 ],
 "answer": "A SCADA batching system holds the water-cement ratio by weighing cement and aggregates on load cells, measuring moisture in the sand with a probe, subtracting that water from the mix water target, metering the balance through a flow meter or weigher, and dosing admixture by weight or volume in proportion to cement. The controller stores recipes, logs each batch and raises alarms when tolerances are exceeded.",
 "takeaways": [
  "Water-cement ratio is the main driver of strength, so water must be controlled as accurately as cement.",
  "Sand moisture is the biggest source of error, and a moisture probe corrects it automatically.",
  "Admixtures are dosed in small quantities and need accurate meters and clean lines.",
  "Every batch is logged, which supports quality audits and cost control."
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
   "q": "What is water-cement ratio?",
   "a": "The weight of water divided by the weight of cement in a mix. Lower ratios give higher strength and durability, if the mix stays workable."
  },
  {
   "q": "Why does sand moisture matter?",
   "a": "Wet sand carries water into the mix. If it is not accounted for, the real water-cement ratio is higher than designed and strength drops."
  },
  {
   "q": "How are admixtures dosed?",
   "a": "Usually by weight or flow meter, as a percentage of cement weight, through a dedicated line to the mixer or the water line."
  },
  {
   "q": "Does SREW supply SCADA?",
   "a": "SREW supplies control panels and automation for crusher and conveyor plants. Concrete batching software comes from specialist suppliers."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "outside",
 "topicNo": 127,
 "family": "rmc",
 "scopeNote": "SREW Projects does not manufacture batching plants or SCADA batching software. It supplies control panels, silos, screw conveyors and aggregate equipment used with concrete plants, and this guide explains how the controls work so that buyers can specify them."
}
---

When a concrete cube fails, the first question is often what the water-cement ratio really was. Strength falls fast as the ratio rises, so a few litres of extra water in a batch can cost a grade. In a manual plant, the operator controls water by eye and experience. In a SCADA plant, the system measures, corrects and records every step. Here is how.

## The chain of control

1. **Recipe.** The operator selects a mix design, and the system loads target weights for cement, each aggregate, water and admixture.
2. **Weighing.** Load cells under each hopper measure the weight of every ingredient as it is loaded.
3. **Moisture correction.** A moisture probe measures water in the sand, and the controller adjusts sand and water weights.
4. **Water metering.** Water is delivered by weigher or flow meter to the target.
5. **Admixture dosing.** Admixture is dosed in proportion to cement weight.
6. **Mixing and discharge.** The mixer runs for the programmed time, with sensors confirming motion and gate position.
7. **Logging.** Every batch's actual weights are stored for reports.

<figure><img src="/images/blog/diagrams/rmc-plant-flow.svg" alt="The batching sequence from silos and bins through weighing to the mixer." width="800" height="450" loading="lazy" decoding="async" /><figcaption>The batching sequence from silos and bins through weighing to the mixer.</figcaption></figure>

## Weighing cement accurately

Cement is held in a [silo](/silo-storage-systems) and delivered by [screw conveyor](/belt-conveyor-manufacturer) to a weigh hopper on load cells. The controller stops the conveyor just before the target weight to allow for material in flight (the "fall-in"), and learns the correction from previous batches. Dust, build-up on the hopper and bad conveyor control all reduce accuracy, so cleaning and calibration matter.

## Correcting for sand moisture

Sand is usually damp. A probe in the sand bin or hopper reads moisture continuously, using electrical or microwave sensing. Suppose the design calls for 800 kg of dry sand and the sand carries 5 percent moisture. The system adds extra sand to make 800 kg dry, and removes the same water from the mix water target, so the water-cement ratio stays as designed. Without this correction, wet sand silently raises the ratio, which is a major cause of strength variation in manual plants.

## Water metering

Water goes into the mixer through a weigher or a flow meter. Weighers are generally more accurate for batch plants. Some systems add a trim during mixing, using a power-draw signal from the mixer to decide whether the mix is stiff or wet, and add small water amounts to correct the slump. Rules for trimming are set by the quality engineer.

## Admixture dosing

Admixtures such as plasticisers work at tiny dosages, often a fraction of a percent of cement weight. Dosing is by a small weigher or a flow meter, and lines are flushed to avoid residue. Accuracy matters because overdosing delays setting or causes bleeding, while underdosing loses workability. The system must dose in proportion to cement weight, adjusted for any changes in batch size.

| Item | Typical device | Key check |
|---|---|---|
| Cement | Load cell on weigh hopper | Calibration, dust build-up |
| Aggregates | Load cells on bins or belt | Gate sealing, moisture compensation |
| Water | Weigher or flow meter | Zero drift, valve leakage |
| Admixture | Small weigher or meter | Line flushing, pump condition |
| Sand moisture | Probe | Probe cleaning, correct placement |

## Tolerances and alarms

Standards set limits for the accuracy of weighing each ingredient. The controller compares actual and target for each batch, and alarms or stops the batch if the deviation exceeds tolerance. Reports show how often batches are close to target, which helps both quality control and cost control.

## Records and audit

SCADA stores batch data: time, mix, weights, water, admixture, operator and truck. The record can be printed on the batch ticket, and exported for audits. Link this to cube test results, and you can find whether a weak result matches a batching error.

## Keeping accuracy over time

Load cells drift, sensors foul and valves leak. Calibrate against test weights on a schedule, clean moisture probes, check water valves for drips and inspect dosing lines. Our [preventive maintenance checklist](/blogs/rmc-batching-plant-preventive-maintenance-checklist) lists these tasks. A well-wired [control panel](/control-panel-automation) with protected cables avoids electrical faults that confuse readings.

## What to ask a supplier

1. What accuracy class are the load cells?
2. How is moisture measured, and how often is the probe calibrated?
3. How are admixtures dosed?
4. What data is stored, and how long?
5. Can I export reports?
6. What happens on a power cut or sensor failure?

SREW Projects supplies the silos, screw conveyors, belt conveyors and control panels for the materials side. Tell us your plant layout, and we can help you design the cement handling that supports accurate batching.
