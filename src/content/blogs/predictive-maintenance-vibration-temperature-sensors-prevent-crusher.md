---
{
 "noindex": true,
 "title": "Predictive Maintenance: Vibration & Temp Sensors for Crushers",
 "description": "How RTD bearing temperature probes, triaxial vibration sensors, and level switches wired into a crusher PLC panel catch bearing wear weeks before seizure.",
 "h1": "Predictive Maintenance: How Vibration and Temperature Sensors Prevent Crusher Bearing Seizures",
 "lead": "A seized spherical roller bearing on a jaw or cone crusher rarely fails without warning. Weeks before the shaft locks up, vibration harmonics shift and housing temperatures climb - if someone is measuring them.",
 "hero": {
  "src": "/images/insights/bearing-vibration-check-illustration.webp",
  "alt": "Illustration of a technician checking bearing vibration"
 },
 "category": "Future Tech & Sustainability",
 "keyword": "cone crusher level sensor",
 "secondaryKeywords": [
  "crusher plant automation",
  "cone crusher maintenance",
  "stone crusher plant"
 ],
 "answer": "Vibration and temperature sensors prevent catastrophic crusher bearing seizures by catching early mechanical distress days or weeks before metal-to-metal lockup. Mounting PT100 RTD temperature probes on main bearing housings, 4-20 mA RMS vibration transmitters on jaw, cone, VSI, and vibrating screen frames, and ultrasonic/radar level sensors in surge hoppers - all wired into a PLC control panel with two-stage warning and trip thresholds - turns emergency breakdown swaps into planned weekend maintenance.",
 "takeaways": [
  "Bearing temperature typically rises gradually from 45-65 degrees C ambient-adjusted baseline to 75+ degrees C when lubrication starves or races spall.",
  "Vibration sensors detect inner-race pitting, rotor unbalance on VSIs, and loose anchor bolts well before a temperature spike appears.",
  "Combine bearing sensors with a cone crusher level sensor and motor current monitoring so thermal distress caused by tramp-iron or uneven choke feeding is caught early.",
  "Wire sensors into a two-stage PLC alarm (warning at stage 1, controlled feeder stop at stage 2) so operators never ignore a blinking panel light."
 ],
 "relatedProducts": [
  "control-panel-automation",
  "stone-crusher-plant",
  "crusher-plant-capacity",
  "jaw-crusher-manufacturer"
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
   "q": "What is a normal bearing operating temperature for a stone crusher?",
   "a": "Most jaw crusher, cone, and vibrating screen spherical roller bearings run between 45 and 70 degrees C depending on Indian summer ambient temperatures and lubrication type. A sudden jump of 10 to 15 degrees C above that machine's normal baseline, or crossing 80 to 85 degrees C, demands immediate inspection."
  },
  {
   "q": "Why do both vibration and temperature sensors matter on crushers and VSIs?",
   "a": "Temperature sensors catch lubrication starvation, oil cooler failure, and late-stage friction, while vibration sensors spot early spalling, VSI rotor build-up unbalance, broken screen springs, and loose foundation bolts long before bearing heat spikes."
  },
  {
   "q": "How does a cone crusher level sensor support bearing health?",
   "a": "Keeping a cone crusher evenly choke-fed via an ultrasonic or radar level sensor in the feed hopper prevents erratic shock loading, uneven mantle wear, and high-frequency hammer spikes that overload eccentric bushings and thrust bearings."
  },
  {
   "q": "Does SREW Projects supply automated control panels with sensor protection?",
   "a": "Yes. SREW Projects builds PLC-based control panels and automation systems for its stone crusher plants, jaw crushers, cone crushers, and screens, as well as retrofits on existing plants. Scope and pricing are quoted to the plant motor and sensor list."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 504,
 "family": "automation"
}
---

When a main spherical roller bearing seizes on a primary [jaw crusher](/jaw-crusher-manufacturer) or secondary cone during peak crushing season, the cost is never just the price of the bearing. You lose three to five days of production, risk scoring the eccentric shaft journal, burn V-belts, and miss aggregate dispatches. Yet almost every bearing seizure gives clear physical warnings hours or weeks earlier.

Predictive maintenance replaces calendar guesswork with live machine health signals wired directly into your [control panel and automation](/control-panel-automation) system.

## 1. Temperature sensors: catching lubrication and preload faults

On a [stone crusher plant](/stone-crusher-plant), friction shows up as heat. Spring-loaded PT100 RTD probes threaded into bearing housing grease ports or lube oil return manifolds track temperature continuously within +/- 0.5 degrees C.

| Measurement Point | Normal Operating Window (India Ambient) | Stage 1 Warning Alarm | Stage 2 Controlled Shutdown |
|---|---|---|---|
| Jaw crusher main/pitman bearings | 45 to 70 degrees C | 75 degrees C (or +12 C over baseline) | 85 degrees C |
| Cone crusher lube oil return | 40 to 60 degrees C | 65 degrees C | 72 degrees C |
| VSI rotor cartridge bearings | 45 to 68 degrees C | 75 degrees C | 85 degrees C |
| Vibrating screen exciter bearings | 50 to 72 degrees C | 78 degrees C | 88 degrees C |

*Note: Set final alarm points against each machine's OEM manual and seasonal ambient baseline (summer quarry temperatures in Telangana or Rajasthan run 10 to 15 degrees C higher than winter mornings).*

A slow upward creep over two weeks points to drying grease lines, clogged oil coolers, or early race fatigue. A sharp climb within 20 minutes signals a broken grease pipe, contaminated oil, or an over-tightened bearing locknut.

## 2. Vibration transmitters: catching faults before heat spikes

By the time a bearing heats up enough to alarm a temperature probe, metal damage has already started. Industrial 4-20 mA vibration sensors (piezoelectric accelerometers outputting RMS velocity in mm/s) spot mechanical distress much earlier:

- **VSI crushers:** A chipped tungsten-carbide rotor tip or uneven stone build-up inside the rotor throws centrifugal balance off immediately. A vibration switch on the VSI upper frame trips the motor before the shaft whips and destroys both cartridge bearings.
- **Vibrating screens:** Comparing drive-side and non-drive-side RMS velocity catches a cracked side plate, broken coil spring, or mismatched exciter counterweights before the deck frame tears.
- **Cone and jaw drives:** Rising overall vibration paired with motor current ripples warns of worn V-belts, loose flywheel keys, or failing pillow-block bearings.

## 3. Integrating a cone crusher level sensor and motor amps

Bearing protection is not only about sensors bolted onto the bearing housing. Feed conditions drive mechanical stress across the whole machine.

Adding an ultrasonic or non-contact radar **cone crusher level sensor** above the feed cavity (or intermediate surge hopper) lets the PLC vary grizzly/pan feeder speed automatically:

- **Prevents uneven rock impact:** Keeping a stable head of rock over the cone head distributes crushing force evenly around 360 degrees instead of hammering one side of the eccentric bushing.
- **Pairs with motor current transducers:** Watching kW draw alongside cavity level tells operators immediately if hard tramp iron, wet fines packing, or worn liners are overloading the drive.

## 4. Wiring alarms so operators actually act on them

Sensor retrofits fail when plants set one noisy buzzer that operators simply tape over. Configure your PLC with a clear two-tier response:

1. **Tier 1 (Warning):** Logs timestamp in the PLC, flashes amber on the HMI/stack light, and sends a mobile alert to the maintenance supervisor. Production continues while mechanics inspect oil flow, grease pressure, or V-belts at the next pause.
2. **Tier 2 (Interlock Trip):** Stops the upstream feeder first (so rock clears), sounds the cabin horn, and stops the crusher motor safely before a bearing locks solid onto the shaft.

## Retrofitting an existing plant

You do not need to replace a sound mechanical crusher to add predictive protection. On multi-stage operations like SREW's [100 TPH stone crusher plant](/project-100-tph-stone-crusher), [200 TPH stone crusher plant](/project-200-tph-stone-crusher), and [250 TPH Singareni aggregate plant](/project-singareni), armoured shielded cables in sealed flexible conduits are essential so flying stone chips and quarry washdown water never damage sensor leads. Also align sensor alarms with [crusher plant capacity](/crusher-plant-capacity) planning so planned liner and bearing swaps stay inside scheduled Sunday windows.

Contact SREW Projects in Hyderabad with your existing crusher and motor list if you want to specify a PLC panel upgrade with RTD bearing monitoring, VSI vibration trips, and hopper level automation.
