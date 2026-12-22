---
{
 "noindex": true,
 "title": "Multi-Level SCADA Passwords: Stop Unauthorized Plant Changes",
 "description": "How operator, supervisor and engineer password levels, audit logs and lock-outs protect recipes, calibration and set-points in plant automation.",
 "h1": "Preventing unauthorized mix-design or calibration changes with multi-level SCADA passwords",
 "lead": "One changed set-point can ruin a day of production, and nobody remembers who touched it. Access levels turn that mystery into a record.",
 "hero": {
  "src": "/images/blog/electrical-control-panel-front-view-800.webp",
  "alt": "Electrical control panel for a processing plant by SREW Projects"
 },
 "category": "Site, Safety & Compliance",
 "keyword": "control panel",
 "secondaryKeywords": [
  "plant automation",
  "scada control panel"
 ],
 "answer": "Protect a plant's automation with at least three access levels: operators run the plant, supervisors adjust limited set-points and approve recipes, and engineers change calibration and logic. Give each person a personal login, record every change in an audit log, lock critical parameters behind the higher levels, force password changes, and keep a manual procedure and backup of the configuration for emergencies.",
 "takeaways": [
  "Personal logins and an audit log show who changed what and when.",
  "Operators need to run the plant; they do not need to alter calibration or recipes.",
  "Critical parameters, such as weighing calibration, interlock limits and motor settings, belong at engineer level.",
  "Back up the configuration, review the log regularly and remove access when staff leave."
 ],
 "relatedProducts": [
  "control-panel-automation",
  "stone-crusher-plant"
 ],
 "relatedProjects": [
  "project-200-tph-stone-crusher"
 ],
 "tags": [
  "automation",
  "plant"
 ],
 "faqs": [
  {
   "q": "Why do plants need multiple password levels?",
   "a": "Different people need different powers. Limiting who can change recipes, calibration and safety limits reduces accidental errors and deliberate tampering, and makes responsibility clear."
  },
  {
   "q": "What should be recorded in an audit log?",
   "a": "The user, date and time, parameter, old value and new value for every change, plus login and logout events and alarm acknowledgements."
  },
  {
   "q": "Are shared passwords acceptable?",
   "a": "No. A shared password removes accountability. Give each person their own login and disable it when they leave or change role."
  },
  {
   "q": "Does SREW supply plant automation?",
   "a": "SREW builds control panels for its crusher, screening and washing plants; automation scope and price are quoted on request. Ask for access levels and logging in your specification."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-01",
 "isNew": true,
 "fit": "core",
 "topicNo": 480,
 "family": "automation"
}
---

Modern plants run on set-points. Weigh hopper calibration, mix proportions, motor trip limits, belt speeds, interlock timers. Each of these can be changed with a few keystrokes. Without access control, a well-meaning operator can ruin a production day, and a disgruntled one can do worse.

## What goes wrong without access levels

- A **recipe** is altered "just this once" and never changed back.
- **Scale calibration** is adjusted to match a delivery slip, and every batch after is wrong.
- **Interlocks are bypassed** to keep the plant running, then forgotten.
- A **timer** is lengthened to avoid a trip, hiding a real fault.
- Nobody can say who made the change or when.

The cost shows up as rejected output, wasted material and in the worst case, a safety incident.

## A three-level access model

| Level | Typical user | Can do | Cannot do |
|---|---|---|---|
| 1. Operator | Plant operator, helper | Start, stop, select approved recipes, acknowledge alarms | Edit recipes, calibration or limits |
| 2. Supervisor | Shift or plant supervisor | Adjust approved ranges, approve new recipes, reset trips, view reports | Change calibration, interlock logic or motor protection |
| 3. Engineer | Maintenance engineer, supplier technician | Calibrate, edit logic, change protection settings, manage users | Delete the audit log |
| Admin (optional) | Plant manager or owner | Create and remove users, change passwords | Edit process logic unless also an engineer |

Keep the number of engineer accounts very small.

## Rules that make passwords work

1. **One person, one login.** No sharing.
2. **Strong passwords** with regular changes and a lockout after repeated failures.
3. **Automatic logout** after inactivity, so an unattended screen is not an open door.
4. **Role changes** when staff move jobs; **access removal** on the day they leave.
5. **Emergency procedure** for when the system fails, with a sealed envelope or a safe for the master password under owner control.

## The audit log is the real security

Passwords prevent many changes. The log explains the rest. A good audit log records:

- The **user** and the **terminal**.
- The **time and date**.
- The **parameter**, **old value** and **new value**.
- **Login attempts**, successful and failed.
- **Alarm acknowledgements** and interlock bypasses.

Review it weekly. When a quality problem appears, the log shows whether a set-point changed. Our guide on [cloud dashboards for RMC dispatch and crusher TPH](/blogs/cloud-dashboards-monitor-rmc-dispatch-crusher-tph) shows how to monitor key parameters, and the [Industry 4.0 upgrade guide](/blogs/industry-4-0-iot-cloud-upgrades-quarry-rmc-owners) covers connected systems.

## Protect the physical side as well

- **Lock the control room** and the panel doors.
- **Use key switches** for bypass and manual modes.
- **Seal calibration weights** and keep a record of use.
- **Back up the configuration** to a USB or cloud copy that is kept off the plant PC.
- **Label emergency stops** and keep them free of any software override.

## Writing it into your specification

When you buy a plant, ask for these in the technical specification of the [control panel](/control-panel-automation):

1. At least **three user levels** with configurable permissions.
2. An **audit log** that cannot be edited by operators.
3. **Time-out** and lockout settings.
4. A way to **export and back up** recipes and settings.
5. **Interlocks that cannot be bypassed** from the operator level.

SREW Projects builds panels for [stone crusher plants](/stone-crusher-plant) and [sand washing plants](/sand-washing-machine). Scope and price depend on the automation level, so they are quoted on request.

## A simple first step

If your plant has no access control yet, start this week. List everyone who touches the system, assign roles, change passwords, and print the role table. Then check the log or, if there is none, add a daily sign-off sheet that records the set-points at the start of each shift. For related maintenance habits, read our [crusher maintenance guide](/blogs/crusher-maintenance-reduction-methods) and see how a large site manages controls at the [Singareni project](/project-singareni).
