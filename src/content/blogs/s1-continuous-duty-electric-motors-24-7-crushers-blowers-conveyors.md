---
{
 "title": "S1 Continuous Duty Motors for 24/7 Crushers and Conveyors",
 "description": "What S1 duty means on a motor nameplate, how it differs from S3 and S6, and how to size, cool and protect motors on crushers, blowers and conveyors running all day.",
 "h1": "Understanding S1 continuous duty electric motors for 24/7 crushers, blowers and conveyors",
 "lead": "A motor nameplate carries a duty code that few buyers read. On a plant that runs all night it is one of the most important lines on the plate.",
 "hero": {
  "src": "/images/blog/diagrams/g-motor-duty.svg",
  "alt": "Diagram comparing S1, S3 and S6 motor duty types with derating, protection and starting advice for 24/7 plants"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "belt conveyor motor",
 "secondaryKeywords": [
  "screw conveyor motor",
  "motor for screw conveyor",
  "vibrating screen motor"
 ],
 "answer": "S1 is the continuous duty type in motor standards: the motor can run at its rated load for as long as needed, until it reaches thermal equilibrium, without overheating. Crushers, blowers, conveyors and screens that run for long shifts should use S1-rated motors sized with margin for ambient heat, altitude, voltage variation and starting duty. Intermittent duty types such as S3 are meant for machines that start and stop in cycles, and they overheat in continuous plant service.",
 "takeaways": [
  "S1 means continuous operation at rated load; check the nameplate, not just the kW.",
  "Derate for hot ambient, high altitude and poor ventilation, which reduce the cooling the motor gets.",
  "Protect with thermal sensors or relays; a motor that trips cleanly is cheaper than a burnt winding.",
  "Match starting method to the load: soft starters or VFDs for heavy, high-inertia machines."
 ],
 "relatedProducts": [
  "silo-storage-systems",
  "belt-conveyor-manufacturer",
  "stone-crusher-plant",
  "crusher-plant-capacity"
 ],
 "relatedProjects": [
  "project-100-tph-stone-crusher",
  "project-200-tph-stone-crusher",
  "project-singareni"
 ],
 "tags": [
  "silo",
  "conveyor"
 ],
 "faqs": [
  {
   "q": "What is the difference between S1 and S3 duty?",
   "a": "S1 runs continuously at rated load. S3 is intermittent periodic duty, with repeated cycles of load and rest, and the rated output is lower for continuous use."
  },
  {
   "q": "How much margin should I add to motor power?",
   "a": "Margin depends on the machine, starting torque and environment. Follow the equipment maker's recommendation and consider a service factor and ambient temperature."
  },
  {
   "q": "Does a VFD change the duty rating?",
   "a": "Yes. At low speed a self-cooled motor gets less airflow, so check cooling or use forced ventilation when running slow under load."
  },
  {
   "q": "Which SREW machines use these motors?",
   "a": "Crushers, vibrating screens, screw conveyors and belt conveyors in SREW plants use standard industrial motors, specified to the duty of each machine."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "partial",
 "topicNo": 155,
 "family": "blower",
 "scopeNote": "SREW Projects fits third-party motors, gearboxes and drives to its crushers, conveyors and screens. This guide explains the motor duty standard in general terms; confirm ratings with the motor's maker and the plant drawings."
}
---

The motor is the quiet part of a plant. It rarely gets attention until it burns, and then the whole line stops. Most burnt motors have a simple cause: they were asked to do a job their duty rating did not allow.

## What the duty codes mean

Motor standards describe duty types by letter and number. The ones you meet most often are:

- **S1, continuous duty.** Constant load for a time long enough for the motor to reach a steady temperature.
- **S2, short-time duty.** Constant load for a limited period, then rest.
- **S3, intermittent periodic duty.** A repeated cycle of operation and rest.
- **S6, continuous operation with intermittent load.** Cycles of load and no-load without rest.

A motor nameplate that says only the kW and the speed assumes S1. If the plate shows another duty type, the stated rating applies only to that duty.

## Why 24/7 plants care

A motor heats up whenever it carries current. The heat leaves through the frame and the cooling fan. At S1 the motor reaches a balance and stays there. Under heavier or hotter conditions the balance moves higher, insulation ages faster and bearing grease dries out.

As a rough rule often quoted in maintenance training, winding insulation life roughly halves for every 10 degrees Celsius above its rated temperature. Treat this as a reason to keep motors cool and clean, not as a precise formula.

## Derating: what takes away capacity

| Condition | Effect | What to do |
|---|---|---|
| Hot ambient (summer, enclosed rooms) | Less heat leaves the frame | Ventilate, use higher-rated motor |
| High altitude | Thinner air cools less | Derate per maker's chart |
| Dust on the frame and fan | Insulates the motor | Clean on schedule |
| Voltage drop or imbalance | More current for same load | Check supply, see [voltage drop fixes](/blogs/solving-rural-voltage-drops-soft-starters-synchronized-dg-load-sharing) |
| Frequent starts | Heavy current each start | Soft starter, fewer starts |

## Machine-by-machine guidance

**Crushers.** A crusher motor starts a heavy flywheel or rotor and then runs at high load. Choose a motor and starter that can accelerate the load without overheating. For jaw and cone crushers, see the [jaw crusher models](/jaw-crusher-manufacturer) and [cone crusher models](/cone-crusher-manufacturer) for motor sizes: SREW lists, for example, 30 kW for the SREW-J2415 jaw crusher and 75 to 90 kW for the SREW-C100 cone crusher.

**Blowers.** Roots blowers run against steady back pressure. Keep filters clean and check oil and belts, since a blocked filter raises load and heat.

**Conveyors.** [Belt and screw conveyors](/belt-conveyor-manufacturer) have steady loads but may start under load after a trip. Gearbox oil and alignment matter as much as the motor.

**Vibrating screens.** Exciter motors work under constant vibration. Check mounting bolts and cable strain relief often.

## Protection that saves motors

1. **Thermal protection.** Use PTC thermistors or RTDs in the windings with trip relays.
2. **Overload relays or electronic protection** set to the rated current.
3. **Phase failure and unbalance relays**, which catch supply faults early.
4. **Space heaters** in damp locations, so winding insulation stays dry during shutdowns.

## Starting method

Direct online starting suits small motors. Star-delta or soft starters reduce starting current for mid-size motors. Variable frequency drives suit conveyors and feeders that need speed control, but check cooling at low speed. Review the [control panel and automation options](/control-panel-automation) available with SREW plants.

## Checklist when specifying a motor

- Is duty S1, and is that written on the plate?
- Is the rating correct at your ambient temperature and altitude?
- Is the enclosure suitable for dust and water, for example IP55?
- Are bearings sealed or re-greasable, and what grease is specified?
- Are thermal sensors fitted and wired to the panel?
- Is there a spare motor for critical machines?

See also [crusher maintenance reduction methods](/blogs/crusher-maintenance-reduction-methods).
