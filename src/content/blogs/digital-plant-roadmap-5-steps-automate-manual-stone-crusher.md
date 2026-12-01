---
{
 "title": "Digital Plant Roadmap: 5 Steps to Automate a Manual Stone Crusher",
 "description": "Five practical steps to automate an existing manual stone crusher: instrument, interlock, control, log and then optimise, with costs to plan and mistakes to avoid.",
 "h1": "Digital plant roadmap: five practical steps to automate an existing manual stone crusher",
 "lead": "You do not need a new plant to get the benefits of automation. You need a sensible order of work. This roadmap gives five steps that build on each other.",
 "hero": {
  "src": "/images/blog/panel2-800.webp",
  "alt": "Electrical control panel for a processing plant by SREW Projects"
 },
 "category": "Future Tech & Sustainability",
 "keyword": "stone crusher plant",
 "secondaryKeywords": [
  "crusher plant",
  "control panel",
  "crusher screening plant"
 ],
 "answer": "Automate an existing crusher in five steps: first instrument it with motor current, bearing temperature and level sensors; then add interlocks so the plant starts and stops in sequence and stops on a fault; then add a PLC control panel with feeder control; then log production, hours and alarms; and finally use the data to optimise feed rate, maintenance and power. Each step pays for itself before the next starts.",
 "takeaways": [
  "Start with sensors and sequence interlocks, since they protect equipment and cost the least.",
  "Control the feeder from the crusher motor current so the crusher stays full without choking.",
  "Log hours, tonnes and alarms before you try to optimise; you cannot improve what you cannot see.",
  "Train operators at each step, or the new system gets bypassed."
 ],
 "relatedProducts": [
  "control-panel-automation",
  "stone-crusher-plant",
  "belt-conveyor-manufacturer",
  "vibrating-screen-manufacturer"
 ],
 "relatedProjects": [
  "project-200-tph-stone-crusher",
  "project-singareni",
  "project-100-tph-stone-crusher"
 ],
 "tags": [
  "automation",
  "plant"
 ],
 "faqs": [
  {
   "q": "What is the first thing to automate on a manual crusher?",
   "a": "Start with motor current monitoring and a start and stop sequence. These protect the crusher and conveyors from overload and the wrong start order."
  },
  {
   "q": "Do I need a PLC?",
   "a": "For a sequence, feeder control and logging, a small PLC with a touch panel is the usual choice. It is flexible and can grow."
  },
  {
   "q": "How long does it take?",
   "a": "Step 1 and 2 can be done in days during a planned stop. A PLC panel typically takes a few weeks to design, build and commission. Data analysis builds over months."
  },
  {
   "q": "Can SREW upgrade an existing plant?",
   "a": "SREW builds control panels and conveyors and can plan the electrical upgrade of an existing crushing plant. Share the motor list and single line diagram for a proposal."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 519,
 "family": "automation"
}
---

Many crushers still run with a row of push buttons, an ammeter that nobody reads and an operator who judges feed by sound. It works, until it does not. A sequence of small improvements can change that without replacing a single crusher.

## Step 1: Instrument the plant

Before you automate, you need to see. Start with low cost sensors that show the state of the machines.

| Sensor | What it tells you | Where |
|---|---|---|
| Motor current transmitter | Load on crusher, screen and conveyors | Every main motor |
| Bearing temperature (RTD) | Early warning of failure | Crusher main bearings, screen exciters |
| Level switch | Hopper empty or full | Surge hopper, silos |
| Belt alignment and zero speed switch | Belt drift or stall | Conveyors |
| Pull cord switches | Emergency stop along belts | Conveyors |

Display these on a simple panel or touch screen. Even without automation, an operator who sees current and temperature can prevent many problems.

## Step 2: Add sequence interlocks

A manual plant relies on operators starting machines in the right order. Interlocks make the order automatic.

1. **Start sequence** runs from the discharge end back to the feeder: stockpile conveyors, screen, secondary crusher, conveyors, primary crusher, feeder.
2. **Stop sequence** runs in the other direction, so each machine is empty before it stops.
3. **Fault trip** stops everything upstream of a failed machine, so a conveyor stop does not bury it in material.
4. **Start warning** sounds a horn or beacon for a set time before the plant starts.

These changes can be built into a new panel. The [belt conveyor safety checks](/blogs/monthly-mechanical-electrical-structural-safety-audit-plant) use the same pull cords and zero speed switches.

## Step 3: Install a PLC and feeder control

A programmable logic controller handles the sequence, the alarms and the feeder. The feeder is where the gain is. A [vibrating grizzly feeder](/grizzly-feeder-manufacturer) controlled from crusher motor current keeps the crusher full without choking it. When current rises toward the limit, the feeder slows. When current falls, it speeds up.

<figure><img src="/images/blog/panel2-800.webp" alt="Electrical control panel for a processing plant by SREW Projects" width="800" height="1067" loading="lazy" decoding="async" /><figcaption>Electrical control panel for a processing plant. A PLC panel replaces manual push buttons.</figcaption></figure>

Pair it with a variable frequency drive on the feeder for smooth control. The [VFD guide](/blogs/vfd-drives-blowers-crushers-conveyors-lower-power-bills) explains where drives pay.

## Step 4: Log production, hours and alarms

Add a data log to the PLC. Record:

- Running hours for each machine.
- Motor current trend.
- Tonnes from a belt weigher, if fitted.
- Every alarm and trip with time and cause.
- Downtime reasons, entered by the operator from a short list.

A weekly report of these items replaces guesswork. You will soon see which machine stops most, which shift produces more and where the plant is starved.

## Step 5: Optimise

With a few months of data, start tuning:

- **Feed rate and setting.** Adjust closed side settings and feeder limits to increase tonnes per hour without raising wear.
- **Maintenance.** Plan liner and bearing changes from hours and current trends.
- **Power.** Move heavy loads off peak tariff hours, and cut idle running.
- **Product quality.** Check product gradation against screen settings and adjust.

The [digital maintenance log guide](/blogs/digital-maintenance-logs-predict-crusher-liner-bearing-replacements) shows how to turn the data into maintenance plans.

## Mistakes to avoid

- Buying a complex system before the basics are working.
- Removing manual override completely, which leaves you helpless in a fault.
- Forgetting training. A bypassed interlock is worse than none.
- Ignoring dust and heat in the panel room. See the [panel sealing guide](/blogs/cement-dust-mcc-panels-positive-pressure-air-sealing).

## Where to start

Walk the plant with an electrician and list the motors, their ratings and the present starting method. Draw the sequence you want. SREW builds [control panels](/control-panel-automation) and fits them into existing [stone crusher plants](/stone-crusher-plant). A first stage with sensors and interlocks can be done within a planned shutdown, and the PLC stage follows when the basics are proven.
