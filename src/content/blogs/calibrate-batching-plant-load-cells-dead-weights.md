---
{
 "title": "How to Calibrate Batching Plant Load Cells with Dead Weights",
 "description": "Step by step load cell calibration with certified dead weights for aggregate, cement, water and admixture hoppers: preparation, test points, tolerances and record keeping.",
 "h1": "How to calibrate batching plant load cells with dead weights: aggregate, cement, water and admixture",
 "lead": "A batching hopper is only as accurate as its load cells. Dead weight calibration is the simplest way to prove they still read true.",
 "hero": {
  "src": "/images/blog/hero-loadcell-calibration.webp",
  "alt": "Diagram of dead weight calibration of a batching hopper: test weights, load cells, junction box and indicator"
 },
 "category": "Maintenance & Wear Parts",
 "keyword": "batching plant",
 "secondaryKeywords": [
  "concrete batching plant",
  "rmc batching plant",
  "control panel"
 ],
 "answer": "Calibrate load cells by emptying and cleaning the hopper, recording the zero reading, adding certified test weights in steps up to at least the working capacity, noting the indicator reading at each step, comparing with true values, adjusting span in the weight controller and repeating on the way down to check hysteresis. Do this for each hopper, record results and repeat at fixed intervals or after any mechanical repair.",
 "takeaways": [
  "Use certified test weights, not guessed loads such as bags of cement.",
  "Check zero, span, linearity and repeatability for every hopper.",
  "Inspect mechanical causes first: bind, loose bolts, cable ties, build up on the hopper.",
  "Keep a dated calibration record, since audits and customer disputes depend on it."
 ],
 "relatedProducts": [
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "vsi-crusher-m-sand",
  "control-panel-automation"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling",
  "project-singareni",
  "project-200-tph-stone-crusher"
 ],
 "tags": [
  "silo",
  "conveyor",
  "automation"
 ],
 "faqs": [
  {
   "q": "How often should load cells be calibrated?",
   "a": "Many producers verify monthly and fully calibrate every three to six months, and always after repairs, lightning events or replacement of a load cell. Your quality system or customer may set the interval."
  },
  {
   "q": "Can I calibrate with water or cement bags?",
   "a": "Only as a rough check. Certified test weights have a traceable value. Water and bags vary and cannot give a legal or reliable calibration."
  },
  {
   "q": "What is the typical error limit for a batching hopper?",
   "a": "Tolerances come from your quality plan or the standard you follow, commonly about one percent for cement and water and somewhat wider for aggregates. Check the applicable specification."
  },
  {
   "q": "Why do readings drift between calibrations?",
   "a": "Mechanical binding, build up, temperature, damaged cables, moisture in junction boxes and vibration are common causes. Fix them before adjusting software."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "partial",
 "topicNo": 191,
 "family": "rmc",
 "scopeNote": "SREW Projects does not manufacture RMC batching plants. It builds silos, screw and belt conveyors and PLC control panels used in material handling and processing plants. This is a general weighing practice guide that applies to any batching installation."
}
---

A weigh hopper converts a mass into a tiny electrical signal. The signal passes through a junction box and cable to an indicator or PLC input. Anything in that chain can drift. Dead weight calibration compares the indicator with known masses and is the most trusted way to check the whole system together, mechanics and electronics.

## Before you start

1. **Plan the shutdown.** Calibration takes one to two hours per hopper with a small team.
2. **Gather certified weights.** Use calibrated test masses with a certificate. Cast iron weights of twenty or twenty five kilograms are easy to handle. Carry enough to reach about the working capacity, or at least a large fraction of it, using a weight pan or hanger if the hopper has no access.
3. **Clean the hopper.** Remove build up of cement, aggregate and admixture. Dried residue changes the zero.
4. **Inspect the mechanics.** Check that the hopper hangs freely, that linkages and check rods are not binding, that no hose or cable pulls on the hopper and that mounting bolts are tight.
5. **Inspect the electrics.** Look at junction box seals and cable condition. Moisture in a junction box is a frequent hidden cause of drift.

## The calibration sequence

| Step | Action | Record |
|---|---|---|
| 1 | Empty hopper, wait for the reading to settle | Zero reading |
| 2 | Set zero in the controller | Confirm zero is stable |
| 3 | Add first test weight | Reading |
| 4 | Add further weights in equal steps | Reading at each step |
| 5 | Reach maximum test load | Reading at max |
| 6 | Adjust span so the indicator matches the true load | Final span value |
| 7 | Remove weights in the same steps | Readings on the way down |
| 8 | Compare up and down readings | Hysteresis |

## Reading the results

Plot true weight against indicator reading. A good system gives a straight line through zero. A curved line suggests binding or a faulty cell. A big gap between up and down readings suggests friction. Differences between hoppers of the same type point to one bad cell or one bad cable.

## Each hopper has its own habits

- **Aggregate hoppers** are large, so use a weight hanger or a known quantity of calibrated weights in several positions to test corner loads.
- **Cement hoppers** are sensitive to dust and moisture around cells and flexible connections. Keep the discharge connection loose.
- **Water and admixture scales** are small, so use small test weights and look for fine resolution. Check pipework connections do not carry load into the scale.

## Corner and shift tests

A hopper hanging on three or four load cells should read the same wherever the load sits. Place the test weight over each cell in turn and compare the readings. Differences larger than your tolerance mean one cell is out of balance or the hopper is touching something.

## After calibration

- Print or write the final values, date and technician name.
- Label the controller and keep the test weight certificates with the record.
- Run a trial batch with the plant and weigh the discharged material if possible.

## Where the hardware matters

A [PLC control panel](/control-panel-automation) takes the weight signal, runs the batch sequence and logs results. Good panels hold calibration values in protected memory and log every change so that a customer dispute can be settled with data. Material feed devices matter too: the [belt conveyor](/belt-conveyor-manufacturer) or screw feeder that fills a hopper decides how finely the batch is cut off, which affects accuracy as much as the cell.

## A short monthly routine

Weekly, check zeros and clean hoppers. Monthly, add a known weight to each hopper as a quick check. Quarterly or after repairs, perform the full calibration. Keep spare cells, junction box seals and a spare indicator on the shelf. A batching plant that is checked this way rarely produces rejects caused by weighing.

See the [Hyderabad recycling plant](/project-hyderabad-recycling) and the [Singareni plant](/project-singareni) for installations where accurate weighing and controlled feed are part of plant control.
