---
{
 "title": "Moisture Compensation and Batching Software for RMC Labour",
 "description": "Compare moisture compensation and batching software for RMC plants: what to test, which sensors matter, how much labour it really saves and what to ask vendors.",
 "h1": "How to evaluate automated moisture compensation and batching software to cut labour in an RMC plant",
 "lead": "Automation is sold on labour savings, but most of the value is in consistent water-cement ratio. Here is a practical way to judge a system before you pay for it.",
 "hero": {
  "src": "/images/blog/diagrams/hero/d-moisture-compensation.svg",
  "alt": "Diagram: How moisture compensation corrects every batch"
 },
 "category": "Buyer Guides",
 "keyword": "rmc",
 "secondaryKeywords": [
  "rmc plant",
  "concrete batching plant software",
  "batching plant"
 ],
 "answer": "Automated moisture compensation measures the free water in sand and aggregate and subtracts it from the mixing water in every batch. Good software also stores mix designs, weighs each material with correction for fall-off, logs every batch and prints tickets. Evaluate it by the stability of slump from batch to batch, the sensor type and calibration routine, the batch record quality and how many people it removes from the control room and the yard, not by the screen design.",
 "takeaways": [
  "Moisture compensation protects water-cement ratio first and saves labour second.",
  "Ask where the sensor sits: a probe in the aggregate bin is more useful than one at the mixer.",
  "Insist on batch records that cannot be edited by the operator.",
  "Test the system on your own wet sand before signing, in both dry and rainy conditions."
 ],
 "relatedProducts": [
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "vsi-crusher-m-sand",
  "control-panel-automation"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling",
  "project-100-tph-cd-recycling"
 ],
 "tags": [
  "silo",
  "conveyor",
  "automation"
 ],
 "faqs": [
  {
   "q": "What does moisture compensation do in a batching plant?",
   "a": "It measures the water already present in sand and aggregate and reduces the added mixing water by that amount, so the total water in each batch stays on the mix design target even when stockpile moisture changes."
  },
  {
   "q": "How much labour does batching automation save?",
   "a": "It usually removes the manual water adjustment, the weighing clerk and the paper ticket work, which is often one to three people per shift. The saving depends on how manual the plant was and how much supervision the owner still wants."
  },
  {
   "q": "Is a moisture probe enough or do I need a microwave sensor?",
   "a": "A good conductivity or capacitance probe in the sand bin is adequate for many plants if it is calibrated against oven-dry samples. Microwave sensors are less sensitive to salts and density but cost more."
  },
  {
   "q": "Can SREW Projects supply the control system for a batching plant?",
   "a": "No. SREW Projects builds control panels and automation for crushing, screening, washing and drying plants, not RMC batching software. Buy batching software from the plant manufacturer or a specialist integrator."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-01",
 "isNew": true,
 "fit": "partial",
 "topicNo": 41,
 "family": "rmc",
 "scopeNote": "SREW Projects does not manufacture RMC batching plants or batching software. It builds control panels, silos, screw conveyors, belt conveyors, sand dryers and M-Sand equipment used around concrete plants, and this guide is written to help you judge automation from any supplier."
}
---

Most RMC owners first meet automation as a quotation line: "PLC with moisture compensation, batch reporting, 5 inch HMI". The real question is whether it will make your concrete more consistent and your operations cheaper. This guide gives you a checklist you can apply to any vendor.

## What the system actually does in each batch

1. The operator or dispatcher selects a mix design and a quantity.
2. The software reads the weight of cement, sand, aggregate fractions, water and admixtures from load cells.
3. It reads moisture from the sensor and corrects the water and the sand weight.
4. It releases each material in sequence and compensates for the fall-off between the gate closing and the scale settling.
5. After mixing, it records the batch and prints a ticket.

Two corrections matter most. **Water** is reduced by the moisture carried in the sand and aggregates, and **sand weight** is increased so that you still get the dry sand you designed for. If a vendor only does the water correction, the mix drifts on wet days.

## Where moisture is measured

| Sensor location | Strengths | Weak points |
|---|---|---|
| Probe in the sand bin gate | Reads the material that is about to be weighed | Needs good contact and regular cleaning |
| Probe in the mixer | Confirms the final batch | Correction arrives too late for the first batch |
| Microwave sensor on a belt or chute | Less sensitive to salts | Higher cost, needs careful installation |
| Manual oven-dry sample | Cheap, reliable reference | Slow, so only useful for calibration |

Sand is the biggest moisture variable. Washed M-Sand coming off a [dewatering screen](/dewatering-screen) can still carry 10 to 15 percent free moisture, and a stockpile that has drained for two days will behave differently from fresh sand. If your sand moisture swings by several percent in a day, you need a bin probe and a drained stockpile, not only software.

## Seven questions to ask every vendor

1. Which moisture sensor do you use and where does it sit?
2. How is it calibrated, and how often? Can my lab staff do it?
3. How does the system correct sand weight, not only water?
4. Is the batch record write-protected? Who can edit a target or an actual weight?
5. Can I print tickets with actual weights, water and slump notes?
6. What happens when the sensor fails? Is there a clear manual override with an alarm?
7. How are mix designs and passwords stored, and can I back them up?

## Judge the labour claim honestly

A plant with manual water control typically needs an operator, a helper in the yard and someone writing tickets. Automation will often remove the ticket writing and the manual water calculation. It will not remove the loader operator, the quality technician or the supervisor, because the system only works if sand moisture is steady and the bins are loaded properly.

Better stockpiles reduce what the sensor has to correct. A drained, covered sand stockpile, or sand that has been through a [rotary sand dryer](/sand-dryer-manufacturer) where very low moisture is needed, makes moisture compensation far easier. SREW Projects supplies sand dryers for 5 to 20 TPH of washed sand, which is a different job from a mixer plant but part of the same moisture story.

## Run a trial before you commit

1. Ask the vendor for a site visit to a plant that is using the same software.
2. Compare 20 consecutive batch records for water-cement ratio and slump.
3. Test on a wet day. See how the system reacts when moisture rises.
4. Check that the control panel is built to industrial standards, with proper starters and protection. SREW builds [control panels and automation](/control-panel-automation) to the same standard for its own plants.
5. Confirm remote support and spare PLC and touch screen availability in India.

## Hardware matters as much as software

A clever algorithm cannot fix sticky gates, sloppy load cells or an undersized [screw conveyor](/belt-conveyor-manufacturer) feeding cement. Check the load cell class, the mechanical stability of the scale hoppers and how the cement screw is metered. Our [RMC plant size guide](/blogs/rmc-batching-plant-size-guide) also explains why the aggregate supply often limits output before the mixer.

## The decision in one table

| If you want | Choose |
|---|---|
| Consistent slump on variable sand | Bin probe plus drained stockpile |
| Least paperwork | Batch printing with locked records |
| Lowest cost | Basic PLC and manual correction, plus daily lab check |
| Remote visibility | Cloud or GSM reporting, with data ownership agreed up front |

Choose automation for consistency first. The labour saving then arrives as a side effect rather than a promise you have to defend.
