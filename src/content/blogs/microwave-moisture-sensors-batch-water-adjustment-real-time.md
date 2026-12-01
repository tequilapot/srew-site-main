---
{
 "title": "How Microwave Moisture Sensors Adjust Batch Water in Real Time",
 "description": "How microwave moisture sensors measure sand moisture, how the reading becomes a water correction in each batch, and where they work best in concrete, mortar and dryer lines.",
 "h1": "How microwave moisture sensors adjust batch water automatically in real time",
 "lead": "The sensor does not adjust anything on its own. It supplies one number that the batching controller turns into a water correction. Understanding that chain helps you place and trust it.",
 "hero": {
  "src": "/images/blog/diagrams/hero/d-moisture-sensor-chain.svg",
  "alt": "Diagram: From microwave sensor reading to water correction"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "batching plant",
 "secondaryKeywords": [
  "moisture sensor sand",
  "rotary dryer",
  "sand dryer machine"
 ],
 "answer": "A microwave moisture sensor sends a low-power microwave signal through or across the material and measures how much the signal is slowed and absorbed. Water affects the signal far more than dry sand does, so the delay or attenuation maps to moisture percent after calibration. The batching controller subtracts the free water in the sand from the mix design water and increases the sand weight to compensate, batch by batch, in real time.",
 "takeaways": [
  "The sensor reads moisture; the controller turns it into corrected water and sand weights.",
  "Calibrate against oven-dry samples for each sand source.",
  "Sensor position matters: it must see flowing material, not a stale pile.",
  "Drier, steadier sand makes any moisture sensor more accurate."
 ],
 "relatedProducts": [
  "sand-dryer-manufacturer",
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "control-panel-automation"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling",
  "project-100-tph-cd-recycling",
  "project-200-tph-stone-crusher"
 ],
 "tags": [
  "dryer",
  "silo"
 ],
 "faqs": [
  {
   "q": "How accurate is a microwave moisture sensor?",
   "a": "Good installations reach within about 0.3 to 0.5 percent moisture after calibration on one material, but accuracy depends on installation, material consistency and temperature. Ask the vendor for field data."
  },
  {
   "q": "Why use microwave rather than conductivity probes?",
   "a": "Microwave sensors read a larger volume and are less affected by salts and surface contact. Conductivity probes are cheaper but need contact and can drift with salt content."
  },
  {
   "q": "Can a moisture sensor work on dryer output sand?",
   "a": "Yes, at the dryer discharge a sensor can confirm the dried sand is below the target, such as 0.5 percent, and trim burner or feed rate."
  },
  {
   "q": "Does SREW Projects supply moisture sensors?",
   "a": "SREW Projects builds dryer and washing plants and control panels. Moisture sensor selection is usually done with the control system supplier, and SREW can provide mounting points on its equipment."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-01",
 "isNew": true,
 "fit": "partial",
 "topicNo": 162,
 "family": "dryer",
 "scopeNote": "SREW Projects does not make microwave moisture sensors or RMC batching controllers. It builds sand dryers, washing plants, silos and control panels, and sand moisture before and after drying is exactly what these sensors read."
}
---

The phrase "automatic water adjustment" makes the sensor sound like it controls the plant. In practice a microwave sensor is a measuring instrument. The adjustment happens in the controller. Here is how the pieces work together.

## The measurement principle

Water has a very high dielectric constant compared with dry sand. When a microwave signal passes through sand with moisture, it slows down and loses some strength. The sensor measures that delay and attenuation and compares them with a stored calibration curve for that material.

| Property | Dry sand | Water |
|---|---|---|
| Effect on microwave speed | Small | Large |
| Effect on signal strength | Small | Large |
| What the sensor derives | Reference | Moisture percent |

Density matters too, because compact sand holds more material per volume. Many sensors measure two parameters so that they can separate density from moisture.

## From sensor to batch correction

1. **Reading.** The sensor outputs a moisture value every second, usually 4 to 20 mA or a digital signal.
2. **Averaging.** The controller averages the reading while the sand gate is open, so it is the moisture of the material being weighed, not a spike.
3. **Free water calculation.** Free water in sand weight equals wet weight multiplied by moisture divided by one plus moisture.
4. **Water correction.** The controller reduces the mixing water by the free water of sand and aggregates.
5. **Sand weight correction.** The target sand weight is raised, so that dry sand weight still matches the design.
6. **Record.** The actual moisture, corrected water and weights are stored with the batch.

## Where to put the sensor

| Location | Notes |
|---|---|
| In the sand bin discharge gate | Best for batch plants; the sensor sees what is being weighed |
| On a conveyor belt over the material | Works for continuous mixers and dryers, needs a stable bed depth |
| At a dryer discharge | Confirms dryness and lets you trim the burner |
| In the mixer | Final check on total water, less useful for correction |

Position the sensor where the material is flowing and fresh. A probe under a pile of stale sand will report old moisture.

## Calibration steps

1. Take a sample of sand at the sensor and weigh it wet.
2. Dry it in an oven, or with a quick moisture balance, and weigh it again.
3. Calculate the true moisture.
4. Record the sensor reading at the same time.
5. Repeat for at least five different moisture levels.
6. Enter the calibration line into the controller.

Repeat when the sand source changes or when the plant has been stopped for a long time.

## Where moisture sensors help other plants

- **Dry mortar and tile adhesive.** Dried silica sand has to stay below a moisture limit, or the product cakes in the bag. A sensor after a [rotary dryer](/sand-dryer-manufacturer) confirms the dryness.
- **Sand washing plants.** A sensor after the [dewatering screen](/dewatering-screen) shows how well draining is working.
- **Silo storage.** Moisture entering a [silo](/silo-storage-systems) can cause bridging; monitoring helps.

## Limitations

- A sensor sees only what passes it. Segregated or layered sand will give a poor reading.
- Different sands need different calibrations.
- A dirty or coated sensor head will read wrongly.
- It can not fix poor mix design or the wrong admixture dose.

SREW Projects builds [control panels and automation](/control-panel-automation) that interface with sensors for dryers and washing lines; ask for an input list when you choose the sensor.

## Choosing a sensor

Ask the vendor for field results on your sand, for the calibration procedure, for the guaranteed accuracy and for local service. Request a trial before purchase. A sensor you cannot calibrate yourself is a sensor you will end up ignoring.
