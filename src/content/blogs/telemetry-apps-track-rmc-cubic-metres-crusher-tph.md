---
{
 "title": "How Telemetry Apps Count RMC Cubic Metres and Crusher TPH",
 "description": "The engineering behind daily cu.m and TPH figures on a mobile app: belt scale integration, batch records, data buffering and reconciling the app with weighbridge and invoices.",
 "h1": "How cloud telemetry and mobile apps count daily RMC cubic metres and crusher TPH, and how to trust the numbers",
 "lead": "A dashboard number is the end of a long chain: a sensor, a calculation, a network link and a database. Each link can add error. This guide follows the chain.",
 "hero": {
  "src": "/images/blog/diagrams/i-telemetry-dataflow-hero.webp",
  "alt": "Diagram of plant data flowing from load cells, belt scales and meters through a PLC and gateway to a cloud dashboard and mobile app"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "crusher plant",
 "secondaryKeywords": [
  "rmc plant",
  "concrete batching plant software",
  "rmc batching plant",
  "belt conveyor"
 ],
 "answer": "For a crusher, the app's TPH usually comes from a belt scale that multiplies belt load by belt speed and integrates it over time, while daily tonnes are the totaliser reading. For RMC, cubic metres come from the batching computer's batch records summed by grade and customer. A gateway sends these values to the cloud with timestamps and buffers them during network loss. The figures become trustworthy only when belt scales are calibrated, batch records are reconciled with delivery tickets, and the app total is checked against the weighbridge and invoices every week.",
 "takeaways": [
  "Crusher TPH comes from belt scales: load times speed, integrated into a totaliser. Calibration decides accuracy.",
  "RMC cubic metres come from batch records, not from sensors on the truck.",
  "Gateways must timestamp and buffer data, or network gaps become missing production.",
  "Reconcile the app with weighbridge, delivery tickets and cement stock every week."
 ],
 "relatedProducts": [
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "vsi-crusher-m-sand",
  "control-panel-automation"
 ],
 "relatedProjects": [
  "project-hyderabad-recycling",
  "project-60-tph-mobile-crusher",
  "project-30-tph-mobile-crusher"
 ],
 "tags": [
  "silo",
  "conveyor",
  "automation"
 ],
 "faqs": [
  {
   "q": "How accurate is a conveyor belt scale?",
   "a": "It depends on the scale design, installation and calibration. A well installed, regularly calibrated scale is good enough for production tracking; for sales, most plants rely on the weighbridge."
  },
  {
   "q": "Why does the app show more cubic metres than we invoiced?",
   "a": "Common reasons are returned concrete, trial batches, washout loads and cancelled trucks being counted as production. Tag these in the batching software so the app can separate them."
  },
  {
   "q": "What happens to data when the internet is down?",
   "a": "A good gateway stores readings locally and uploads them when the link returns. Without buffering, the dashboard shows a gap or a low total for that period."
  },
  {
   "q": "Can I track crusher TPH without a belt scale?",
   "a": "Roughly, by counting dumper loads or using motor power as a proxy, but these are estimates. A belt scale on the main product or feed conveyor is the practical way to get a real TPH."
  },
  {
   "q": "Can SREW add monitoring signals to a new crusher plant?",
   "a": "Yes. SREW's control panels can provide running status, motor current and belt scale signals for your chosen monitoring system."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "partial",
 "topicNo": 172,
 "family": "rmc",
 "scopeNote": "SREW Projects manufactures crushing plants, conveyors and control panels and can provide signals for monitoring. It does not manufacture RMC batching plants or sell telemetry software; the RMC part of this guide is independent advice."
}
---

Owners like a single number on the phone: 1,840 tonnes today, or 312 cubic metres. That number is the last step of a chain. Knowing the chain is how you decide whether to believe it.


## The crusher side: from belt to tonnes

### How a belt scale works

A belt scale sits under a short length of a [belt conveyor](/belt-conveyor-manufacturer). Load cells measure the weight of material on that length, and a speed sensor on a pulley measures belt speed. The integrator multiplies load per metre by metres per second to get tonnes per second, then accumulates it:

- **Instant rate** becomes TPH on the app.
- **Totaliser** becomes tonnes per shift or per day.

### Where error creeps in

| Source of error | Effect | Fix |
|---|---|---|
| Scale installed near a transfer point or on a curve | Reading jumps with material impact | Place it on a straight, well supported section |
| Belt tension changes | Zero drifts | Zero check on an empty running belt each shift |
| Build-up on idlers | Adds weight that is not product | Regular cleaning |
| No material test | Unknown real error | Compare with weighed trucks periodically |

### Which conveyor to measure

Choose by the question you want answered. A scale on the primary feed conveyor tells you plant throughput. A scale on each product conveyor tells you what you can sell, which is usually the number owners care about. A three-stage [stone crusher plant](/stone-crusher-plant) may need two or three scales.

## The RMC side: from batches to cubic metres

RMC volume is not measured by a sensor on the truck. It comes from the batching computer. Each batch record has a recipe, a volume, weights and a time. The app sums these by day, grade, customer and truck.

The usual problems are not sensor errors but classification:

- returned concrete re-batched or dumped;
- trial batches and lab samples;
- part loads cancelled at the gate;
- the same batch printed twice after a printer jam.

Tag each of these in the batching software and the app can show production, sales and waste separately. For the plant side, see [load cells, slump sensors and IoT in RMC plants](/blogs/rmc-plant-load-cells-slump-sensors-iot-worth-paying-for).

## The network link: timestamps and buffering

The PLC or batching computer passes values to a gateway, which uploads them over 4G or broadband. Two features decide reliability:

1. **Source timestamps.** Each reading carries the time it was measured, not the time it reached the cloud.
2. **Local buffering.** When the network drops, readings are stored and sent later. Without this, an evening outage looks like an evening breakdown.

Check also that every device uses the same clock. A gateway an hour out shifts production into the wrong day.

## Reconciliation: the weekly habit that builds trust

| Compare | With | What a gap means |
|---|---|---|
| App tonnes per product | Weighbridge out-tickets plus stockpile change | Belt scale drift or unrecorded dispatch |
| App cubic metres | Delivery tickets and invoices | Returns, trials or duplicate batches |
| Cement used per batch records | Cement purchased minus silo stock change | Weighing error or losses |
| Running hours | Energy meter kWh | A machine running idle |

Do it weekly and write down the corrections. After a month, you know how far to trust each number.

## Where SREW fits

SREW's [control panels](/control-panel-automation) for crushing plants can provide running status, motor currents and belt scale signals to your telemetry system, and SREW builds the conveyors the scales sit on. For screens owners use most, see [cloud dashboards for RMC dispatch and crusher TPH](/blogs/cloud-dashboards-monitor-rmc-dispatch-crusher-tph) and [Industry 4.0 upgrades for quarry and RMC owners](/blogs/industry-4-0-iot-cloud-upgrades-quarry-rmc-owners). Our [60 TPH mobile crusher project](/project-60-tph-mobile-crusher) shows a compact plant where a single product belt scale is enough.
