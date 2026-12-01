---
{
 "title": "Energy Efficiency (kWh per Ton) in Crushing, Washing and Drying",
 "description": "Learn how to measure and compare kWh per ton across crusher, M-Sand washing and sand drying lines, with a worked nameplate example and a metering checklist for buyers.",
 "h1": "How to assess energy efficiency (kWh per ton) across crushing, washing and drying lines",
 "lead": "Two plants with the same rated tonnage can have very different power bills. Here is how to compare them with numbers you can verify, not brochure claims.",
 "hero": {
  "src": "/images/blog/panel1-800.webp",
  "alt": "Crusher plant control panel board built by SREW Projects"
 },
 "category": "Buyer Guides",
 "keyword": "stone crusher plant",
 "secondaryKeywords": [
  "crusher plant",
  "sand dryer machine",
  "sand washing machine"
 ],
 "answer": "Energy efficiency for a processing line is kWh per ton of saleable product, found by dividing metered electrical energy (plus fuel, converted to kWh equivalent for dryers) by tonnes produced over the same period. Compare lines on the same feed and the same product, measure at the main incomer plus sub-meters on the crusher, screen and washer, and treat motor nameplate kW per rated TPH only as a screening tool before purchase.",
 "takeaways": [
  "kWh per ton is energy used divided by saleable tonnes, measured over a full shift or more.",
  "Nameplate kW per rated TPH is an upper bound for comparing quotes, not your real consumption.",
  "Crushing and sand making use the most electricity; drying uses the most total energy because of fuel.",
  "Sub-meters on each section show where the waste is, and idle running is often the largest leak."
 ],
 "relatedProducts": [
  "sand-dryer-manufacturer",
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "sand-washing-machine"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling",
  "project-100-tph-cd-recycling",
  "project-150-tph-crushing-plant"
 ],
 "tags": [
  "dryer",
  "silo"
 ],
 "faqs": [
  {
   "q": "What is a good kWh per ton figure for a crusher plant?",
   "a": "There is no single number, because it depends on rock hardness, feed size and product size. Compare your own plant month to month, and compare quotations on nameplate kW per rated TPH using the same feed assumptions."
  },
  {
   "q": "How do I measure kWh per ton in practice?",
   "a": "Log the energy meter at the start and end of a run, record tonnes from weighbridge or stockpile counts for the same period, and divide. Repeat across shifts and feed conditions to get a stable average."
  },
  {
   "q": "Does a dryer count in the same way?",
   "a": "A dryer burns fuel as well as using electricity for the drum and blower. Convert fuel to energy using its calorific value and report electricity and fuel separately so the comparison stays fair."
  },
  {
   "q": "Can a control panel reduce energy use?",
   "a": "Yes, by interlocking start-up and shutdown so idle machines do not run empty, and by using soft starters or drives on large motors. SREW supplies control panels for its plants and can quote interlock logic with the scope."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-01",
 "isNew": true,
 "fit": "core",
 "topicNo": 29,
 "family": "dryer"
}
---

Energy is usually the second or third largest running cost in an aggregate or M-Sand plant after wear parts and labour. Yet most owners cannot say what a tonne of sand costs them in electricity. That is the first thing to fix.

## Define the number before you measure it

**kWh per ton = energy consumed (kWh) divided by saleable tonnes produced in the same period.** Three rules keep it honest:

- Use **saleable** output. Material sent back to a crusher or lost to a pond is not output.
- Use **the same period** for energy and tonnes: a full shift, a day or a week.
- State the **feed and product**. Hard granite to 20 mm and soft limestone to 20 mm are different jobs.

## A screening tool for buyers: nameplate kW per rated TPH

Before a plant exists you cannot measure it. You can, however, divide the installed motor power by rated capacity from the datasheet. This is an upper bound, because motors rarely run at full nameplate load, but it exposes oversized motors and optimistic capacities.

| SREW machine | Rated capacity | Main motor | Nameplate kW per rated TPH |
|---|---|---|---|
| [Jaw crusher](/jaw-crusher-manufacturer) SREW-J3624 | 80 to 150 TPH | 55 to 60 kW | about 0.4 to 0.75 |
| [VSI crusher](/vsi-crusher-m-sand) SREW-V1000 | 65 to 90 TPH | 75 kW | about 0.8 to 1.15 |
| VSI crusher SREW-V2500 | 180 to 250 TPH | 187 kW | about 0.75 to 1.04 |
| [Bucket wheel washer](/series-sand-washer) | 100 TPH | 30 HP (about 22 kW) | about 0.2 |

These are arithmetic on published datasheets, not measured plant results. They show the pattern: a VSI that shapes sand uses far more power per tonne than a primary jaw, and a bucket wheel washer is cheap to run. Ask every supplier for the same table.

## Where the energy goes in each line

### Crushing
Primary and secondary crushers draw power in proportion to the work of breaking rock. The big avoidable loss is **running empty**: a crusher with no feed still spins its flywheel and motor. Choke feeding with a well-sized feeder and surge hopper keeps the machine loaded without overloading it. See [why crusher output drops](/blogs/reasons-crusher-output-drops) for the feed-side causes.

### Washing
A washer's motor is small, but the **slurry pump** is a hidden consumer because it runs continuously and wears. A worn impeller moves less slurry for the same kW, so kWh per ton climbs silently.

### Drying
A rotary [sand dryer](/sand-dryer-manufacturer) uses fuel for heat and electricity for the drum and blower. Most of the cost is fuel, so report both. Moisture entering the dryer is the biggest lever: every point of moisture removed by good dewatering upstream saves heat. Our guide to the [VFD drum speed and blower airflow](/blogs/vfd-rotary-sand-dryer-drum-speed-blower-airflow) covers the electrical side.

## A simple metering plan

1. Fit a **main incomer meter** with kWh and demand (kVA) logging.
2. Add **sub-meters** on the crushing section, screening and conveyors, washing and pumps, and the dryer.
3. Record **tonnes per shift** from a weighbridge or calibrated belt weigher.
4. Log **idle hours**: time the main motors run with no material.
5. Review weekly, and plot kWh per ton against feed size and rock type.

<figure><img src="/images/blog/diagrams/crushing-circuit.svg" alt="A three stage circuit: each stage can be sub-metered to find where kWh per ton rises." width="800" height="450" loading="lazy" decoding="async" /><figcaption>A three stage circuit: each stage can be sub-metered to find where kWh per ton rises.</figcaption></figure>

## Quick wins that usually pay back

- **Interlocks and sequence start** so downstream machines start first and nothing idles. A [control panel](/control-panel-automation) is the place to build this.
- **Power factor correction** to avoid utility penalties on large inductive loads.
- **Right-size the screen deck** so oversize does not recirculate endlessly through the crusher.
- **Replace worn wear parts on time**, since a worn liner or impeller reduces output at constant power.
- **Fix belt and chute spillage**, which wastes the energy already spent crushing that material.

## What to ask suppliers

- Motor ratings for every machine, in a table.
- Expected output on **your** feed, with the assumptions written down.
- Which drives have soft starters or VFDs.
- Whether the panel supports sub-metering and interlocks.

SREW Projects can supply the complete line, from the [150 TPH crushing and washing plant](/project-150-tph-crushing-plant) to dryers and panels, and quote motor lists on request. Send your feed details for a configured quotation.
