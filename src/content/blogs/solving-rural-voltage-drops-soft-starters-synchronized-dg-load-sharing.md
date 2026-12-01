---
{
 "title": "Rural Voltage Drops: Soft Starters and DG Load Sharing",
 "description": "A worked example of fixing voltage dips at a rural crusher site: measuring, soft starters, power factor correction, DG sizing and load sharing, with a clear checklist.",
 "h1": "Solving rural 3-phase voltage drops with soft starters and synchronized DG load sharing",
 "lead": "A crusher in a village at the end of a long line can trip every time the jaw crusher starts. This worked example shows how to diagnose and fix the problem in steps.",
 "hero": {
  "src": "/images/blog/diagrams/g-voltage-dip.svg",
  "alt": "Diagram of the order of fixes for voltage dips at a weak rural supply"
 },
 "category": "Case Studies & Worked Examples",
 "keyword": "stone crusher plant",
 "secondaryKeywords": [
  "crusher plant",
  "stone crusher plant setup cost",
  "jaw crusher"
 ],
 "answer": "At rural sites the grid is weak: long lines and shared transformers make the voltage dip when a large motor starts. Fix it in order: measure the voltage and current at the site, reduce starting current with soft starters or star-delta starters on large motors, correct power factor, stagger motor starts in the control panel, and where the grid is still too weak, use diesel generators sized for starting load and run them in synchronised load sharing or with a proper changeover.",
 "takeaways": [
  "Measure first: voltage at the transformer, at the panel and during a start.",
  "Starting current, not running current, causes the voltage dip.",
  "Soft starters and staggered starts are the cheapest improvements.",
  "Synchronised DG sets share load and improve reliability, but need correct paralleling equipment and a qualified installer."
 ],
 "relatedProducts": [
  "stone-crusher-plant",
  "crusher-plant-capacity",
  "jaw-crusher-manufacturer",
  "cone-crusher-manufacturer"
 ],
 "relatedProjects": [
  "project-singareni",
  "project-200-tph-stone-crusher",
  "project-100-tph-stone-crusher"
 ],
 "tags": [
  "plant",
  "cost"
 ],
 "faqs": [
  {
   "q": "Why does the voltage fall when the crusher starts?",
   "a": "A starting motor draws several times its running current, and the long supply line has resistance, so voltage drops at the site."
  },
  {
   "q": "What is a soft starter?",
   "a": "An electronic starter that raises voltage gradually, reducing starting current and mechanical shock."
  },
  {
   "q": "Can two generators share load?",
   "a": "Yes, if they are fitted with synchronising and load sharing controls. Wrong paralleling can damage equipment, so use qualified engineers."
  },
  {
   "q": "Does SREW design the plant's electrical panel?",
   "a": "SREW builds control panel boards for its plants. Starter type and generator size are confirmed in the quotation."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 443,
 "family": "plant",
 "scopeNote": "This is a worked example for illustration. The figures below are round numbers chosen to show the method, not measurements from a named customer site. Electrical changes should be designed and carried out by a qualified electrical engineer, following your electricity utility's rules."
}
---

Picture a 100 TPH crushing plant at the end of a rural line. The jaw crusher motor starts, the lights dim, other motors drop out and the plant trips. The operator tries again and the same thing happens. This worked example follows how an engineer would solve that.

## The situation (illustrative)

- A plant with a jaw crusher, cone crusher, screens, conveyors and a feeder, all fed from a single transformer on a long rural line.
- A grid supply that reads well when the plant is idle, but dips sharply when the largest motors start.
- Operators who start the biggest motors one after another, with only seconds between them.

## Step 1: measure

Do not guess. Use a power quality meter to record:

1. Voltage at the transformer secondary and at the main panel, idle and under load.
2. Current on the largest motors during start and at steady load.
3. Power factor and harmonics, if the meter supports it.
4. The time the voltage takes to recover after a start.

Compare with the permitted voltage variation in your utility's agreement. Without data, you cannot know whether you are fixing the right problem.

## Step 2: reduce starting current

Direct-on-line starting draws a large inrush. Replace it for the biggest motors.

| Starter type | Effect | Suited to |
|---|---|---|
| Direct on line | Highest inrush | Small motors |
| Star-delta | Lower inrush, one step | Crushers and large screens with light starting load |
| Soft starter | Smooth ramp, adjustable | Conveyors, crushers, pumps |
| VFD | Lowest inrush, speed control | Feeders, conveyors, fans |

For a large crusher motor with a heavy flywheel, a soft starter with a suitable ramp time and current limit is a common choice. The starter and motor must be sized together. See the [S1 duty motor guide](/blogs/s1-continuous-duty-electric-motors-24-7-crushers-blowers-conveyors) for motor selection.

## Step 3: stagger starts and use interlocks

The control panel should start motors in a set order with a delay between them, so the supply recovers before the next large start. A crusher plant normally starts downstream first, for example conveyors, then screens, then crushers, then the feeder. Specify this sequence and the delay timers in the [control panel](/control-panel-automation) of any [stone crusher plant](/stone-crusher-plant), and set the timer values at commissioning.

## Step 4: improve power factor

A low power factor means more current for the same useful power, which increases line loss and voltage drop. Capacitor banks with automatic control raise the power factor. Check harmonic levels before adding capacitors, particularly where VFDs are used, and seek advice if needed.

## Step 5: add or resize generators

If the grid is still too weak, or if outages are frequent, use diesel generators. Rules of thumb:

- Size for the starting current of the largest motor with the others running, not only for the sum of running loads.
- Use soft starters to reduce the generator size needed.
- Fit automatic voltage regulators and governors suitable for motor loads.

### Synchronised load sharing

Two or more generators can be connected in parallel. Synchronising controls match voltage, frequency and phase before closing, and load sharing controls split the load in proportion to rating. Benefits include redundancy, fuel savings at part load and the ability to add a set as the plant grows. Risks include incorrect synchronising and circulating currents, so use qualified installers and approved controls.

## Step 6: protection and records

- Set under-voltage and phase failure relays so motors trip safely.
- Install a surge protector at the main panel.
- Log voltage and power at the incomer for the first weeks and review.

## What changed in the example

After measuring, the engineer found that the largest drop happened when the jaw crusher motor started within seconds of the cone crusher motor. Moving to soft starters on both and adding a delay between starts reduced the dip enough that no further equipment was required. A capacitor bank improved power factor and cut line losses. The generator stayed as standby for outages.

Your site will differ, but the order is the same: measure, reduce starting current, stagger, correct power factor, then add supply.

## Checklist for a rural site

- Data from a power meter at the incomer and at the panel.
- Soft starter or star-delta on every large motor.
- Start sequence in the PLC or timers.
- Power factor correction sized and checked.
- Generator sized for starting load, with a changeover or paralleling panel.
- Written procedures for start-up after a power failure.

For further reading, see [remote crusher power options](/blogs/3-phase-grid-transformer-vs-dedicated-diesel-generator-remote-crushers) and the [pre-installation site checklist](/blogs/pre-installation-site-checklist-crusher-plant-delivery).
