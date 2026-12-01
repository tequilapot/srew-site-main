---
{
 "title": "Faster Mix Design Changeovers: More Cubic Meters Dispatched per Day",
 "description": "Where an RMC plant loses minutes at every mix design change, and how recipe storage, bin layout, admixture dosing and wash cycles turn them into extra cubic meters daily.",
 "h1": "How faster mix design changeovers lift daily cubic meter dispatch on RMC plants",
 "lead": "A 60 cu.m/hr plant rarely delivers 60 cu.m in an hour. The lost minutes hide between batches, and mix changeovers are one of the largest leaks.",
 "hero": {
  "src": "/images/blog/diagrams/rmc-plant-flow.svg",
  "alt": "Diagram of an RMC batching plant showing aggregate bins, cement silos, screw conveyor, mixer and transit mixer"
 },
 "category": "Costs & ROI",
 "keyword": "rmc plants",
 "secondaryKeywords": [
  "rmc plant",
  "concrete batching plant",
  "batching plant capacity"
 ],
 "answer": "Faster mix design changeovers raise daily dispatch because each change wastes minutes in recipe entry, bin and silo switching, admixture flushing and mixer washing. Store recipes in the control system, group orders by grade, assign dedicated silos and bins, keep admixture lines primed, and wash the mixer only when the next grade needs it. Even saving five minutes on ten changes a day adds an hour of production.",
 "takeaways": [
  "Plants lose output between batches, and changeovers are a big, controllable share of that loss.",
  "Group orders by grade and by customer to reduce changes, and store every recipe in the controller.",
  "Dedicated silos and bins avoid cleaning and flushing between cement types.",
  "Measure changeover time for a week before changing anything."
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
   "q": "How long should a mix design change take?",
   "a": "It depends on the plant, but an automated plant with stored recipes should switch between common grades within the normal batch cycle, with no stop. Stops are for cement type changes and admixture changes that need flushing."
  },
  {
   "q": "Does changing grade affect quality?",
   "a": "It can if the mixer is not clear of the last grade, or if moisture correction is not updated. Batch records and a moisture sensor protect against these errors."
  },
  {
   "q": "Is it better to dispatch by grade or by customer?",
   "a": "Grouping by grade reduces changeovers, but customer delivery windows decide the final order. A planner who sees both at once can find a balance."
  },
  {
   "q": "Does SREW Projects supply batching plants?",
   "a": "No. SREW supplies silos, conveyors and control panels for the cement side. The batching plant itself is bought from a specialist RMC manufacturer."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "outside",
 "topicNo": 109,
 "family": "rmc",
 "scopeNote": "SREW Projects does not manufacture RMC batching plants. This article is general operating advice. SREW's relevant products are silos, screw conveyors and control panels used alongside a batching plant."
}
---

Rated capacity assumes the mixer is always working. In practice, it waits: for the operator to enter a recipe, for trucks to move into position, for water and admixtures to settle, for the mixer to be washed. Mix design changeovers are one of those waits, and they add up quickly in a plant that serves many customers on one day.

## Where changeover minutes go

| Source of delay | Typical cause | How to shorten it |
|---|---|---|
| Recipe entry | Manual typing or paper | Store recipes in the control system |
| Cement switch | One silo used for several cement types | Dedicate silos to a cement type |
| Admixture change | Single dosing line, flush needed | Separate lines or smaller flushes |
| Moisture correction | Sand moisture unknown after a change | Moisture probe on the sand bin |
| Mixer cleaning | Washing after every grade | Wash only for colour or critical grade changes |
| Truck positioning | Next truck not ready | Dispatcher queue and yard lanes |

## Step 1: measure for a week

Before any change, log the time between the last batch of one grade and the first batch of the next, for every change over a week. Add the reason beside each one. Most plants find three or four causes explain most of the lost time. This stops you spending money on the wrong fix.

## Step 2: store and lock recipes

Typing a recipe takes time and invites errors. A recipe-locked control system holds every mix design, with a name, code and tolerance. The operator chooses a grade and the system loads quantities for each material. Our guide to the [SCADA and automation upgrade](/blogs/industry-4-0-iot-cloud-upgrades-quarry-rmc-owners) explains what to ask for, and the [control panel](/control-panel-automation) is where recipes live.

## Step 3: assign silos and bins deliberately

Switching cement types in a single silo requires emptying it or accepting contamination. Assign dedicated [storage silos](/silo-storage-systems) to OPC, PPC and fly ash or GGBS, and size each silo to its demand. Do the same for aggregate bins: keep 10 mm, 20 mm and sand separate, and avoid a mix of aggregate sources in one bin.

## Step 4: plan admixtures

Admixture lines should be clean, primed and clearly labelled. For plants with many admixture types, use separate dosing pumps instead of one shared line. If a flush is needed, set a small standard flush quantity and discard it into the first batch of a suitable grade.

## Step 5: wash only when needed

Mixer washing eats water and minutes. Define rules in writing:

1. No wash between grades of the same cement type and similar slump.
2. Quick rinse for changes between white or coloured concrete and standard.
3. Full wash at the end of the shift or after a self-compacting grade.

A washout reclaimer or settling arrangement lets you reuse the water. See the [civil and washout guide](/blogs/batching-plant-civil-foundation-ramp-settling-tank-guide).

## Step 6: schedule orders to reduce changes

Dispatchers can cut changeovers with simple rules: batch the same grade for several customers in a row, hold short-run special grades for quiet periods, and book large pours early in the morning. A shared board showing orders by grade helps the plant manager see where changes are avoidable.

## What an extra hour looks like

If a plant runs ten mix changes a day and each costs ten minutes of waiting, that is 100 minutes of lost mixer time. Cutting each to five minutes returns about 50 minutes. At a rated output of 60 cu.m/hr, that is roughly 50 cu.m more potential capacity a day, before you account for truck and site limits.

## Keep the changes safe for quality

Faster is only better if every batch still passes. Keep batch records, calibrate scales, and sample at the start of each new grade. Our [batching plant maintenance checklist](/blogs/rmc-batching-plant-preventive-maintenance-checklist) lists what to check weekly so speed does not come at the cost of accuracy.
