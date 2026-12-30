---
{
 "noindex": true,
 "title": "Digital Maintenance Logs to Predict Crusher Liner & Bearing Changes",
 "description": "How to keep a simple digital maintenance log for crushers: what to record, how to estimate liner and bearing life from tonnes and hours.",
 "h1": "How to keep digital maintenance logs that predict crusher liner and bearing replacements",
 "lead": "Wear parts do not fail on a calendar. They fail on tonnes and conditions. A simple log, kept digitally, lets you predict the change date and order parts in time.",
 "hero": {
  "src": "/images/blog/liner2-800.webp",
  "alt": "Wear resistant liner plate for chutes and hoppers, SREW Projects"
 },
 "category": "Maintenance & Wear Parts",
 "keyword": "crusher plant",
 "secondaryKeywords": [
  "stone crusher plant",
  "crusher screening plant",
  "jaw crusher machine"
 ],
 "answer": "Keep one digital log per machine with date, running hours, tonnes processed, wear part fitted, thickness readings, bearing temperatures, vibration and oil results, and the reason for each stoppage. From the thickness readings, calculate wear per thousand tonnes, divide the remaining thickness by that rate and you have the date to order and change the part. A spreadsheet is enough to start; the habit matters more than the software.",
 "takeaways": [
  "Predict from tonnes and measured thickness, not from the calendar.",
  "Record the same fields in the same way every time so trends are clear.",
  "Track bearing temperature, vibration and oil condition to catch failures before they stop the plant.",
  "Order parts when the forecast shows 30 percent life left, so lead time is covered."
 ],
 "relatedProducts": [
  "jaw-crusher-manufacturer",
  "cone-crusher-manufacturer",
  "control-panel-automation",
  "hsi-crusher-manufacturer"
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
   "q": "What should a crusher maintenance log include?",
   "a": "Date, hours run, tonnes processed, wear part and fitted date, thickness at set intervals, bearing temperatures, vibration, oil sample results, repairs and the cause of any stoppage."
  },
  {
   "q": "How do I predict liner life?",
   "a": "Measure thickness at regular tonnage intervals, calculate wear per thousand tonnes, and divide the remaining usable thickness by that rate. The result is the tonnes left, and you divide by daily tonnes for days."
  },
  {
   "q": "Do I need special software?",
   "a": "No. A shared spreadsheet or a simple maintenance app is enough at first. If your plant has a PLC, feed hours and tonnes into the sheet automatically."
  },
  {
   "q": "Does SREW supply wear parts?",
   "a": "Yes. SREW supplies jaw plates, cone liners, blow bars and screen media, and builds control panels that record running hours and alarms."
  }
 ],
 "published": "2026-12-02",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 205,
 "family": "automation"
}
---

Ask a plant manager when the jaw plates will need changing and you often get a shrug, or a guess based on last time. But last time had different rock, a different feed and a different operator. A good log replaces guesses with a number you can defend.

## What to record

Use one record per machine and one entry each time something is measured or changed.

| Field | Why it matters |
|---|---|
| Date and shift | Anchors the data in time |
| Running hours | Basis for bearing and motor life |
| Tonnes processed | Basis for liner and wear part life |
| Material and feed size | Explains why wear differs |
| Part fitted and its supplier | Compares brands and materials |
| Thickness reading | Calculates wear rate |
| Bearing temperature | Early sign of failure |
| Vibration level | Detects imbalance and looseness |
| Oil sample results | Wear metals and contamination |
| Reason for stoppage | Shows repeated causes |

## How to predict a liner change

Take a simple example with illustrative numbers.

1. A new jaw plate is 60 mm thick at its thickest point and must be changed when it reaches 20 mm. Usable wear is 40 mm.
2. After 20,000 tonnes the thickness is 48 mm. Wear is 12 mm for 20,000 tonnes, or 0.6 mm per thousand tonnes.
3. Remaining usable thickness is 48 minus 20, or 28 mm. At 0.6 mm per thousand tonnes that is about 46,700 tonnes left.
4. At 1,200 tonnes per day that is about 39 days.

Order the next plates when the forecast shows around 12 days of life or when the lead time says so, whichever is earlier. Repeat the measurement every few thousand tonnes because wear speeds up as the plate profile changes. Jaw plates are often reversed or rotated to extend life, so record that too. The [jaw plate fitting guide](/blogs/jaw-crusher-eccentric-throw-rpm-nip-angle) explains how setting affects wear.

<figure><img src="/images/blog/manganese-crusher-liner-plates-800.webp" alt="Manganese steel crusher liner plates, SREW Projects" width="800" height="1067" loading="lazy" decoding="async" /><figcaption>Manganese steel crusher liner plates whose thickness is measured and recorded.</figcaption></figure>

## Tracking bearings

Bearing failures give more warning than liners if you watch. Record each shift:

- **Temperature** at the housing. A sudden rise or a steady climb is a warning.
- **Vibration** with a hand held meter weekly. A change of 50 percent or more from the baseline deserves a check.
- **Lubrication** with the grease quantity and date.
- **Oil sample results** from large crushers every few months.

[Cone crushers](/cone-crusher-manufacturer) and [impact crushers](/hsi-crusher-manufacturer) run heavy rotors, so even small shifts in bearing condition matter.

## Where the data comes from

Start by hand with a log sheet at the machine, typed into a shared sheet each day. If a PLC runs the plant, use its hour meters and belt weigher totals, and add alarms. A [control panel](/control-panel-automation) can show running hours and alarm history for each motor, so the hours you log are real rather than estimated. The [automation roadmap](/blogs/digital-plant-roadmap-5-steps-automate-manual-stone-crusher) shows how to add this stage by stage.

## Turning logs into a plan

1. **Create a wear part register** listing every part, expected life and next change date.
2. **Colour code the register**: green for plenty of life, amber for under 30 percent, red for order now.
3. **Link it to purchasing** so an amber item triggers an order, not an emergency call.
4. **Schedule changes** into planned stops, with crew and crane booked.
5. **Review monthly** and compare actual life with forecast.

Over a year the data also tells you which brand or material gives the lowest cost per tonne. The [wear part cost guide](/blogs/crushing-screening-problems-choking-pegging-blinding-fixes) helps you think about that comparison.

## Keep it simple

The best log is the one operators actually fill in. Limit the fields on the daily sheet, give people a reason to use it by sharing the results, and review it in the morning meeting. A short, consistent log kept for six months is worth more than a complex system started and dropped.
