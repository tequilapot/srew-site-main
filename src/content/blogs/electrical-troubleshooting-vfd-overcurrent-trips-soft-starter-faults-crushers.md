---
{
 "title": "Fix VFD Overcurrent Trips & Soft Starter Faults on Crushers",
 "description": "Troubleshooting guide for VFD overcurrent trips and soft starter faults on crusher drives: causes, checks in order, mechanical overload, settings.",
 "h1": "Electrical troubleshooting: fixing VFD overcurrent trips and soft starter faults on crushers",
 "lead": "When a drive trips on overcurrent, the first suspect is usually not the drive. It is whatever the motor is pushing against.",
 "hero": {
  "src": "/images/blog/crusher-plant-control-panel-board-800.webp",
  "alt": "Crusher plant control panel board built by SREW Projects"
 },
 "category": "Maintenance & Wear Parts",
 "keyword": "crusher plant",
 "secondaryKeywords": [
  "control panel",
  "belt conveyor motor",
  "vibrating screen motor"
 ],
 "answer": "Treat overcurrent trips as a mechanical question first: check for choked crushers, blocked chutes, jammed conveyors or bearing failures. Then check motor insulation and cable condition, drive parameters such as ramp times and current limits, cooling and supply voltage. Soft starter faults usually trace to a missing phase, shorted SCR, wrong settings or overheating from too many starts. Isolate and lock out before testing, and record fault codes.",
 "takeaways": [
  "Start with mechanical causes, because most trips follow a real overload.",
  "Read and record the drive's fault code and history before resetting.",
  "Check motor insulation, cables and terminals after repeated trips.",
  "Never bypass protection to keep a plant running."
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
   "q": "Why does a VFD trip on acceleration?",
   "a": "Acceleration needs extra torque. A short ramp time, a heavy load starting from full, or a low current limit can trip the drive. Lengthen the ramp and check the load."
  },
  {
   "q": "What causes soft starter bypass contactor faults?",
   "a": "Welded or worn contactor contacts, loose control wiring, wrong control voltage or a start signal that drops out. Inspect contacts and coil supply."
  },
  {
   "q": "Can moisture cause drive trips?",
   "a": "Yes. Condensation or dust paste on terminals and boards causes earth faults and unstable readings, especially after rain or washdown."
  },
  {
   "q": "Does SREW supply plant control panels?",
   "a": "SREW builds PLC and automation panels for crushing, screening and washing plants. Contact the team with your motor list and fault history for support."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 192,
 "family": "automation"
}
---

A crusher plant puts motors through brutal duty. Starts under load, shock from rock, dust and heat all attack drives and soft starters. When a trip happens at 2 am, a clear order of checks saves hours. Always lock out and verify zero energy before touching anything inside a panel or terminal box.

## Step 1: read the fault

Note the fault code, time, running state and the load at the time. Many drives keep a history of the last several faults with the current and frequency recorded. A pattern, such as always tripping a minute after starting, is evidence.

## Step 2: check the machine, not the drive

| Symptom | Likely mechanical cause |
|---|---|
| Trips immediately on start | Crusher choked with rock, belt jam, seized bearing |
| Trips after minutes under load | Overfeed, tight crusher setting, worn drive belts slipping then gripping |
| Trips during start of conveyor | Belt loaded from stop, high friction, frozen idlers |
| Trips only at some feed rates | Surging feed from the hopper |
| Trips with noise | Bearing or coupling failure |

Turn the shaft by hand when locked out. If it will not turn, there is the cause. Clear the crushing chamber, check the belt and look for tramp metal.

## Step 3: check the motor and cable

- Insulation resistance of motor windings to earth with a megger.
- Winding resistance balance between phases.
- Cable damage, especially where it crosses edges or is crushed.
- Terminal tightness and signs of burning.

Repeated overcurrent can damage windings, and a motor with weakening insulation can trip a drive on earth fault.

## Step 4: check drive settings

1. **Ramp time.** Set long enough for the load's inertia.
2. **Current limit.** Matching the motor rating without choking torque.
3. **Boost or torque settings.** Excessive boost raises starting current.
4. **Motor data.** Nameplate values entered correctly, including auto-tune.
5. **Switching frequency.** Lower it if heat is the issue, within noise limits.

## Step 5: supply and environment

Check incoming voltage on all three phases while loaded. Low voltage raises current for the same power. Check the drive cooling fans, heatsink dust and panel temperature. Dust clogging a heatsink causes thermal derating and nuisance trips. Make sure cable shielding is bonded properly to avoid noise.

## Soft starter faults

| Fault | Check |
|---|---|
| Phase loss | Fuses, contactors, incoming supply |
| Shorted SCR | Resistance test across thyristors, replace the unit if shorted |
| Overload | Start time too long, too many starts per hour |
| Bypass fault | Contactor condition, control supply |
| Overtemperature | Cooling, ambient, dust on heatsink |

Soft starters are rated for a limited number of starts per hour. Several restarts after jams in quick succession can overheat them.

## Prevention

- Use a [control panel with interlocks](/control-panel-automation) so feeders stop when a downstream machine trips.
- Install overload and earth leakage protection.
- Clean and inspect panels on a schedule.
- Keep a log of trip times and loads.
- Train operators to clear jams safely and not to reset repeatedly.

## When to call a specialist

If the same fault returns after you have checked mechanics, motor and settings, bring in the drive vendor or panel builder with fault logs. Never bypass a protection to keep a [stone crusher plant](/stone-crusher-plant) running. SREW's [200 TPH plant](/project-200-tph-stone-crusher) and [Singareni plant](/project-singareni) use panels designed for this duty.

## A short field checklist

Keep this list in the control room. After a trip, note the fault code and time. Check the chamber or belt for jams. Check the supply voltage on the incoming side. Look at the motor terminal box for heat marks. Confirm that cooling fans on the drive are turning and filters are clean. Review the last settings change, since a recent parameter edit is a common cause. Reset once, and if the drive trips again within minutes, stop and investigate instead of resetting repeatedly.

## Record keeping pays back

Write every trip in a log with date, motor, fault code, cause found and fix. After a few months the log shows which motor or conveyor causes most of the stops, and which shift sees the most faults. That is the evidence you need to justify a larger motor, a better starter, an extra cooling fan or operator training.
