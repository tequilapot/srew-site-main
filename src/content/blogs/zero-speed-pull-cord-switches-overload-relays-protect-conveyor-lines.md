---
{
 "noindex": true,
 "title": "Zero-Speed, Pull-Cord Switches & Overload Relays on Conveyors",
 "description": "How zero-speed switches, pull-cord emergency switches, overload relays and interlocks protect belt conveyors: what each does, where to fit it.",
 "h1": "How zero-speed switches, pull-cord switches and overload relays protect conveyor lines",
 "lead": "Most conveyor damage happens in the minutes after something goes wrong and before anyone notices. Protective devices shorten that gap to seconds.",
 "hero": {
  "src": "/images/blog/inclined-conveyor-tower-stone-crusher-plant-800.webp",
  "alt": "Conveyor tower at a stone crusher plant by SREW Projects"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "belt conveyor pull cord switch",
 "secondaryKeywords": [
  "belt conveyor speed",
  "belt conveyor",
  "belt conveyor motor"
 ],
 "answer": "A zero-speed switch detects that the belt has stopped or slipped while the motor runs and trips the drive. A pull-cord switch runs along the conveyor and lets anyone stop it instantly in an emergency. An overload relay protects the motor from sustained high current. Together with start-up sequencing, belt misalignment switches and blocked chute sensors, they prevent fires, belt damage, spillage and injuries. Test them on a schedule.",
 "takeaways": [
  "Zero-speed switches catch belt slip and jams that overload relays alone miss.",
  "Pull-cord switches along walkways give a safety stop everywhere on the line.",
  "Overload relays protect motors, not belts, so combine them with other devices.",
  "Interlocks stop upstream machines when a downstream belt trips, preventing pile-ups."
 ],
 "relatedProducts": [
  "belt-conveyor-manufacturer"
 ],
 "relatedProjects": [
  "project-100-tph-stone-crusher",
  "project-200-tph-stone-crusher"
 ],
 "tags": [
  "conveyor",
  "plant"
 ],
 "faqs": [
  {
   "q": "Where should a zero-speed switch be fitted?",
   "a": "On a non-driven pulley or tail pulley shaft, where it senses actual belt movement rather than motor rotation."
  },
  {
   "q": "How far apart should pull cords be?",
   "a": "Cords run the whole accessible length of the conveyor and every point along the walkway must reach one. Follow local safety rules and the manufacturer's guidance."
  },
  {
   "q": "Can a pull-cord reset itself?",
   "a": "No. After activation it must be reset manually at the switch, and the line restarted from a safe place after checking the cause."
  },
  {
   "q": "Can SREW wire these protections into a plant?",
   "a": "SREW builds PLC control panels with interlocks, motor protection and conveyor safety devices for crushing and washing plants."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 134,
 "family": "conveyor"
}
---

A conveyor is a long machine with people nearby, moving material at speed, with a lot of stored energy in the belt. Protection systems are not optional extras. They are what keep a small problem from turning into a damaged belt, a fire or an injury.

## The main devices

| Device | What it detects | What it does |
|---|---|---|
| Overload relay | Motor current above set limit for a time | Trips the motor to avoid winding damage |
| Zero-speed switch | Belt speed below a set fraction of normal | Trips the conveyor and upstream feed |
| Pull-cord switch | Someone pulls the rope | Stops the conveyor immediately |
| Belt misalignment switch | Belt moving to the side | Alarm then trip |
| Blocked chute sensor | Material backing up at a transfer point | Stops feed and conveyor before spillage |
| Belt rip detector | Longitudinal cut in belt | Stops the belt to limit damage |
| Emergency stop at the drive | Operator button | Stops and isolates |

## Overload relays

A motor draws more current when the belt is overloaded or jammed. A thermal or electronic overload relay measures that current and trips the starter after a time delay if it stays high. The delay allows for normal starting peaks. Set the relay to the motor's full load current. A relay set too high does not protect, and one set too low causes nuisance trips.

## Zero-speed switches

A common failure is a belt that stops moving while the motor keeps turning because the belt is slipping on the drive pulley. The motor current may not rise enough to trip the overload. A zero-speed switch mounted on the tail pulley or a snub pulley senses rotation. If rotation falls below the set speed after a start-up delay, it trips. This prevents friction heat at the drive pulley, which is a real fire hazard.

## Pull-cord switches

A steel rope runs along the walkway on each side where people can reach, connected to trip switches at each end or at intervals. Anyone who sees a hazard pulls it, and the conveyor stops. Cords must be visible and unobstructed. After a trip, the switch latches until reset by hand, so the line cannot restart without someone checking.

## Interlocks and sequencing

Protection works best in a sequence. On start, the plant starts from the discharge end back to the feed, so each conveyor is running before material arrives. On a trip, upstream equipment stops immediately while downstream equipment keeps running to clear. A [PLC control panel](/control-panel-automation) handles these interlocks and records which device tripped and when.

## Installing and wiring

1. Use devices rated for dust and moisture, normally IP65.
2. Wire safety devices with normally-closed contacts, so a cut cable also trips the line.
3. Keep wiring neat and protected from damage.
4. Label every switch and its function.
5. Include a bypass only for maintenance, with a key and a visible warning.

## Testing

Test pull cords weekly and zero-speed switches monthly by simulating the fault safely. Check overload relay settings against motor nameplates at each service. Record test dates and results. A protection that has never been tested is a hope, not a protection.

## Typical faults and cures

- Nuisance trips from zero-speed switches: delay too short at start-up. Increase the start delay.
- Pull cord trips from dust build-up: clean and adjust the cord tension.
- Overload trips on a loaded start: check belt tension, idler condition and consider a soft starter.
- Misalignment trips: check for loose or sticky idlers and uneven loading.

## Linking to the conveyor design

SREW's [belt conveyors](/belt-conveyor-manufacturer) are supplied with structure, drive, idlers and pulleys, and safety devices can be added to match the plant. A [stone crusher plant](/stone-crusher-plant) normally includes these interlocks. See the [200 TPH plant](/project-200-tph-stone-crusher) for a layout with several conveyors, and share your conveyor list to get a protection scheme quoted.
