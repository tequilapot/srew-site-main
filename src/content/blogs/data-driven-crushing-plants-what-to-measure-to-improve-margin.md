---
{
 "title": "Data-Driven Crushing Plants: What to Measure for Better Margin",
 "description": "Which numbers a crushing or concrete plant should track to raise net margin: tonnes per hour, utilisation, kWh per tonne, wear life, product yield, downtime reasons and costs.",
 "h1": "Data-driven crushing plants: what to measure to improve net margin",
 "lead": "Plants that measure only tonnage miss most of their profit. The margin lives in the ratios: energy per tonne, wear per tonne, yield per product.",
 "hero": {
  "src": "/images/blog/hero-plant-kpi-loop.webp",
  "alt": "Diagram of the weekly data loop of a crushing plant: collect, report, pick losses, fix, measure"
 },
 "category": "Future Tech & Sustainability",
 "keyword": "crusher plant",
 "secondaryKeywords": [
  "stone crusher plant cost",
  "control panel",
  "belt conveyor motor"
 ],
 "answer": "To improve net margin, a plant should track production per hour, utilisation and availability, energy per tonne, wear parts life per tonne, product split by size, downtime by cause, and cost per tonne. Collect the data automatically where possible through the PLC and sensors, review it weekly, and act on the three biggest losses. No plant gains a fixed percentage; the improvement comes from removing specific waste you can see in the numbers.",
 "takeaways": [
  "Margin comes from ratios such as kWh per tonne and rupees per tonne, not total tonnage alone.",
  "Downtime reasons logged by cause tell you where to spend maintenance effort.",
  "Product split matters because sand and graded aggregate earn different prices.",
  "Review the data weekly with operators and managers, then act on a short list."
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
   "q": "What is the most important single number?",
   "a": "Cost per tonne of saleable product, because it combines energy, wear, labour and downtime, and compares directly with selling price."
  },
  {
   "q": "How do I measure availability?",
   "a": "Divide hours the plant was able to run by scheduled hours. Record every stoppage with a reason code and duration."
  },
  {
   "q": "Do I need expensive software?",
   "a": "Not at the start. A PLC that counts tonnes, run hours and trips, plus a spreadsheet, is enough. Add dashboards later."
  },
  {
   "q": "Can SREW add logging to its panels?",
   "a": "SREW builds PLC panels with interlocks and can include production counters and logging. Share the signals you want recorded."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "partial",
 "topicNo": 508,
 "family": "rmc",
 "scopeNote": "SREW Projects builds PLC control panels and automation for crushing, screening and washing plants. It does not manufacture RMC batching plants. This article describes a measurement approach and does not promise any specific improvement in margin."
}
---

Walk into a plant office and ask the manager how the plant is doing. The answer is often a tonnage figure for the day. Ask what the plant earned on each tonne, and the answer takes longer. Data-driven plants turn that second question into a routine report. The result is not magic. It is the discipline of seeing waste clearly.

## The measures that matter

| Measure | Why it matters | How to get it |
|---|---|---|
| Tonnes per running hour | Real rate against rated capacity | Weighbridge or belt scale plus run hours |
| Utilisation | Share of scheduled time actually running | Run hour counter versus shift time |
| Availability | Share of time the plant was able to run | Stoppage log |
| kWh per tonne | Largest running cost for electric plants | Energy meter divided by tonnes |
| Diesel per tonne | Largest running cost for diesel plants | Tank level and flow data |
| Wear life | Cost of liners, bars, screens per tonne | Parts log with tonnes between changes |
| Product split | Revenue mix of sand and sizes | Stockpile or belt records |
| Downtime by cause | Where the next improvement lies | Reason codes at every stop |
| Cost per tonne | Margin per tonne | Combine all the above |

## Start with the basics

If you do nothing else, start a stoppage log. Every time the plant stops for more than five minutes, record the time, the cause code and the duration. Typical codes are crusher choked, screen blinded, belt tripped, no feed, no power, planned maintenance and operator absent. After a month, plot the total time by cause. The top two or three bars show where hours are lost.

## Energy per tonne

Install an energy meter on the main incomer and, if possible, on the crusher and screen feeders. Divide energy by tonnes daily. A rising trend with constant rock suggests worn liners or an oversized motor running partly loaded. A [PLC control panel](/control-panel-automation) can log energy against tonnage automatically.

## Wear per tonne

Record when each wear part is changed and the tonnes crushed since the previous change. A jaw plate that lasted 120,000 tonnes last time and 80,000 this time points to a change in rock, feed practice or material quality. Comparing suppliers of liners on a rupees per tonne basis is far more useful than comparing purchase prices.

## Product split

A plant that produces too much unsaleable dust or oversize loses money. Track the proportion of each product and compare it to sales. If 6 mm is piling up while 20 mm sells out, adjust the screens or the crusher setting. [Sand washing](/sand-washing-machine) and screening decisions come from this data.

## Making review a habit

1. Print or display a one page weekly report.
2. Hold a 20 minute meeting with operators, a fitter and a supervisor.
3. Pick the three biggest losses.
4. Assign an owner and a date to each fix.
5. Next week, check whether the number moved.

## Pitfalls

- Collecting data nobody reads.
- Trusting manual numbers that are rounded or guessed.
- Comparing days with different rock or product mixes without noting the change.
- Setting targets that tempt operators to hide stoppages.

## Where hardware helps

PLC counters, energy meters, belt scales and level sensors cut manual work. [Belt conveyors](/belt-conveyor-manufacturer) designed with weighing points make tonnage tracking easier. See SREW's [200 TPH plant](/project-200-tph-stone-crusher) and [Singareni plant](/project-singareni) for plants where control and monitoring are part of operation. Share the data you want, and SREW can propose panel options that capture it.

## A short example of a weekly report

A useful weekly sheet has one row per day and about ten columns: tonnes produced, run hours, tonnes per run hour, kWh per tonne, diesel used, stoppage hours, top stoppage cause, product split and cost per tonne. Add a note column where the supervisor writes what changed, such as a new rock face, a liner change or a screen panel replacement. After eight weeks, patterns show up that no single day would reveal. The aim is to build a plant that gets a little better every week, which compounds into a real difference in margin.
