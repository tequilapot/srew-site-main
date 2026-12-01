---
{
 "title": "How to Measure & Improve OEE on Crushing and RMC Lines",
 "description": "Step-by-step guide to calculating Availability, Performance, and Quality OEE on stone crusher, M-Sand, and RMC batching lines, with practical fixes for hidden losses.",
 "h1": "How to Measure and Improve OEE (Overall Equipment Effectiveness) on Crushing and RMC Lines",
 "lead": "Most crusher and RMC owners track total tonnes or cubic metres per day, which hides why a 200 TPH line only averages 125 TPH over a month. OEE splits that gap into three numbers you can actually fix.",
 "hero": {
  "src": "/images/blog/plant6-800.webp",
  "alt": "200 TPH stone crusher plant equipment by SREW Projects"
 },
 "category": "Site, Safety & Compliance",
 "keyword": "rmc",
 "secondaryKeywords": [
  "rmc plant",
  "rmc plants",
  "build rmc"
 ],
 "answer": "Overall Equipment Effectiveness (OEE) equals Availability multiplied by Performance multiplied by Quality. On a crushing or RMC line, Availability tracks actual running time versus planned shift hours, Performance tracks actual TPH or cu.m/hr against nameplate capacity, and Quality tracks specification-compliant tonnes or concrete loads versus total produced. Fixing OEE starts with automatic run-hour and tonnage logging on the PLC panel, choke-feeding secondary crushers, and eliminating waiting for trucks or cement.",
 "takeaways": [
  "Calculate OEE as Availability x Performance x Quality using real planned shift hours, not ideal brochure hours.",
  "Crushing plants usually lose most OEE to Performance (under-fed cones/VSIs and boulder jams), while RMC plants lose most to Availability (waiting on transit mixers and material delays).",
  "Automated belt scales, current transducers, and PLC stoppage logs remove guesswork from OEE tracking.",
  "Raising OEE from 55 percent to 75 percent delivers more extra output than buying another machine, with lower kWh per tonne."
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
   "q": "What is a realistic OEE target for a stone crusher or M-Sand plant in India?",
   "a": "Well-managed Indian aggregate and M-Sand plants typically achieve 65 to 80 percent OEE over a full month. Plants below 55 percent usually suffer from frequent boulder bridging at the jaw, under-fed secondary crushers, unscheduled belt repairs, or poor surge capacity."
  },
  {
   "q": "How is OEE calculated on an RMC batching plant?",
   "a": "Multiply Availability (actual batching minutes divided by scheduled shift minutes) by Performance (actual cu.m/hr batched during run time divided by rated plant cu.m/hr) by Quality (accepted concrete loads divided by total batched loads). Transit mixer queuing is the biggest Availability drag on most urban RMC sites."
  },
  {
   "q": "Why can Performance exceed 100 percent in bad data, and how do you avoid it?",
   "a": "If an operator uses an artificially low rated capacity as the denominator or forgets recirculating load on a closed-circuit screen, Performance looks above 100 percent. Always measure net finished product leaving the final product conveyors or discharged into transit mixers against the true rated plant output."
  },
  {
   "q": "How do SREW equipment and control panels support higher OEE?",
   "a": "SREW Projects supplies interlocked PLC control panels, heavy-duty feeders, crushers, VSI M-Sand lines, storage silos, and belt/screw conveyors that log run hours, prevent cascading choke-ups, and keep secondary stages choke-fed for steady hourly output."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "partial",
 "topicNo": 485,
 "family": "rmc",
 "scopeNote": "SREW Projects manufactures crushing, screening, sand washing, storage silos, belt conveyors, screw conveyors and PLC control panels. It does not manufacture RMC batching plants or transit mixers; this guide covers OEE measurement across both crushing and concrete lines."
}
---

If a 200 TPH crushing line runs a 10-hour shift and produces 1,250 tonnes instead of 2,000, where did the missing 750 tonnes go? Without a structured metric, supervisors blame rock hardness, operators blame tippers, and maintenance blames liner quality. Overall Equipment Effectiveness (OEE) turns those arguments into three clear percentages: Availability, Performance, and Quality.

## The OEE formula adapted for quarry and RMC sites

**OEE = Availability x Performance x Quality**

Each component isolates a different category of loss:

| OEE Pillar | Crushing & M-Sand Definition | RMC Batching Line Definition | Typical Hidden Losses |
|---|---|---|---|
| **Availability** | Actual crushing time / Planned shift time | Actual batching time / Planned dispatch window | Boulder jams, belt trips, mixer cleanout, waiting for trucks |
| **Performance** | Actual TPH while running / Rated TPH | Actual cu.m/hr while batching / Rated cu.m/hr | Empty surge hoppers, slow cement screws, sticky aggregate gates |
| **Quality** | Spec-compliant tonnes / Total tonnes crushed | Accepted concrete cu.m / Total batched cu.m | Flaky 20 mm, excess silt in M-Sand, rejected slump loads |

### A quick worked example on a 200 TPH crusher plant

Suppose a [200 TPH stone crusher plant](/project-200-tph-stone-crusher) has a 10-hour (600-minute) planned shift:

- **Availability:** 60 minutes are lost to boulder bridging at the jaw and a conveyor trip, leaving 540 running minutes. Availability = 540 / 600 = **90%**.
- **Performance:** While running for 9 hours, the plant produces 1,440 tonnes (160 TPH average instead of 200 TPH) because the excavator feeds unevenly and the surge hopper runs half empty. Performance = 160 / 200 = **80%**.
- **Quality:** 40 tonnes of initial start-up material or off-spec fines must be re-screened or downgraded to quarry fill, leaving 1,400 prime tonnes. Quality = 1,400 / 1,440 = **97.2%**.
- **OEE:** 0.90 x 0.80 x 0.972 = **70.0%**.

Notice that every number looked acceptable on its own (90%, 80%, 97%), yet 30 percent of potential capacity vanished.

## How to measure OEE without paperwork overload

Manual clipboards fail because operators round stoppage times to the nearest half hour and rarely record micro-stops (five-minute feeder pauses that add up to an hour a day). Measure the three pillars automatically wherever possible:

1. **Availability via the PLC panel:** A PLC-based [control panel and automation](/control-panel-automation) system logs exact run hours on the primary feeder and main product conveyor, prompting the operator to tap a reason code (rock jam, screen choke, bin full, power dip, planned maintenance) whenever the line stops for more than two minutes.
2. **Performance via belt scales or batch logs:** On a crushing line, one belt scale on the main product conveyor (or weighbridge reconciliation at shift end) divided by actual run hours gives true TPH. On an RMC plant, batch computer logs already record cycle time per cubic metre.
3. **Quality via lab and rejection records:** Track daily sieve analysis passes, flakiness index checks, washed M-Sand silt percentage, and rejected RMC loads.

## Fixing the biggest OEE losses on crushing lines

- **Stop starving secondary crushers:** A cone or [VSI crusher for M-Sand](/vsi-crusher-m-sand) produces maximum cubical output and minimum power per tonne only when fed steadily from a well-sized surge hopper. Add a level sensor and variable-speed feeder control so the secondary crusher stays choke-fed without overflowing.
- **Prevent boulder bridging at the primary jaw:** Match excavator bucket size and blasting fragmentation to the jaw feed opening, and install a rock breaker at the dump hopper so a 15-second clear does not become a 25-minute crane job.
- **Eliminate cascading choke-ups:** Proper PLC start-stop sequencing and zero-speed switches on [belt conveyors](/belt-conveyor-manufacturer) stop upstream machines the instant a downstream screen or belt trips, saving 30 minutes of manual shovelling.

## Fixing the biggest OEE losses on RMC lines

Even though SREW does not build the batching mixer itself, material-handling reliability around the mixer drives RMC Availability and Performance:

- **Speed up cement and fly-ash weighing:** Undersized or poorly maintained screw conveyors stretch every batch cycle by 10 to 15 seconds. Match screw diameter and pitch to your batch size, and keep aeration active inside [storage silos](/silo-storage-systems) so powder flows freely.
- **Stabilize aggregate moisture and grading:** Washed, dewatered M-Sand with consistent 75-micron control eliminates repeated manual water adjustments and rejected slump tests at site.
- **Separate fleet dispatch delays from plant faults:** Log "waiting for transit mixer" separately from "plant breakdown" so you know whether you have a maintenance problem or a logistics scheduling problem.

## First 30 days: an OEE action plan

Look at large multi-stage operations like the [250 TPH Singareni aggregate plant](/project-singareni): high daily yields come from uptime discipline, not lucky shifts. Start by tracking Availability, Performance, and Quality on one spreadsheet for 30 days, list the top three stoppage minutes each week, and fix the root cause on the biggest single bottleneck before moving to the next.

If you want to retrofit PLC stoppage logging, surge level automation, or higher-reliability silos and conveyors onto your site, contact SREW Projects in Hyderabad with your plant layout and rated capacity.
