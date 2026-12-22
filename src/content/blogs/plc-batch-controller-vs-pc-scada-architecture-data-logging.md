---
{
 "noindex": true,
 "title": "PLC Batch Controller vs PC-Based SCADA: Architecture Compared",
 "description": "Compare PLC batch controllers and PC-based SCADA for plants: architecture, reliability, data logging, reporting, cybersecurity, cost and when to combine both.",
 "h1": "PLC batch controller vs PC-based SCADA software: architecture and data logging differences",
 "lead": "The PLC runs the plant. The PC shows and records it. Most disputes between the two come from asking one of them to do the other's job.",
 "hero": {
  "src": "/images/blog/diagrams/g-plc-scada.svg",
  "alt": "Diagram showing sensors, PLC batch controller and outputs, with a SCADA PC, edge buffer and database above it"
 },
 "category": "Engineering Deep-Dives",
 "keyword": "batching plant",
 "secondaryKeywords": [
  "batching plant operator",
  "rmc batching plant",
  "control panel automation"
 ],
 "answer": "A PLC batch controller is an industrial computer that reads sensors and drives outputs in a fixed scan cycle, so it keeps running even if the office PC crashes. PC-based SCADA software sits above it, drawing screens, storing data, producing reports and sending commands. The robust design is a PLC for control and safety, with SCADA for visualisation, recipe management and data logging. PC-only control is cheaper but depends on the operating system staying healthy.",
 "takeaways": [
  "Keep real-time control and interlocks in the PLC, not the PC.",
  "Use SCADA for recipes, trends, alarms, reports and remote access.",
  "Log at the PLC or an edge device when you need complete records without gaps if the PC goes offline.",
  "Plan for backups, user rights and network security from day one."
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
   "q": "Can a plant run with only a PLC?",
   "a": "Yes, with a local panel or small HMI screen. You lose rich reports, trends and easy recipe management but keep reliable control."
  },
  {
   "q": "Can a plant run with only a PC?",
   "a": "It is possible with I/O cards and soft control, but a PC failure stops the plant and operating systems need updates and maintenance. Most industrial plants prefer a PLC."
  },
  {
   "q": "Where is the data stored?",
   "a": "SCADA typically stores records in a database on the PC or server. A PLC can buffer data internally, and edge devices can forward it."
  },
  {
   "q": "Does SREW provide control panels?",
   "a": "SREW builds control panel boards for aggregate and mining plants. Price is on request; see the control panel board page."
  }
 ],
 "published": "2026-12-01",
 "updated": "2026-12-02",
 "isNew": true,
 "fit": "core",
 "topicNo": 158,
 "family": "automation"
}
---

Plant owners ask for "automation" and expect a single product. In practice, there are two layers with different jobs: the controller close to the machines, and the software layer that humans use to watch and record what happens.

## What each layer is for

A **PLC (programmable logic controller)** reads inputs such as limit switches, load cells, proximity sensors and motor feedback. It runs a program in a repeating loop and switches outputs such as contactors, valves and drives. It is designed for dust, heat, vibration and electrical noise, and it keeps running without an operating system that needs updates.

A **SCADA (supervisory control and data acquisition)** system runs on a PC or server. It talks to the PLC over a network, shows the plant on a screen, stores history, raises alarms, and lets an operator change recipes or setpoints.

## Architecture compared

| Aspect | PLC batch controller | PC-based SCADA |
|---|---|---|
| Role | Real-time control and interlocks | Supervision, recording, reporting |
| Failure effect | Plant stops safely, or continues locally | Display and records stop; PLC can continue |
| Environment | Built for the plant floor | Needs a clean cabin and regular care |
| Data | Limited memory, may buffer | Large databases and long history |
| Changes | Program edit by an engineer | Screens, recipes and reports by an operator |
| Security | Smaller attack surface | Needs updates, antivirus, user accounts |

## Data logging: where the weakness lies

A batch record shows what was ordered, what was weighed, when and by whom. If a customer disputes a pour, this record is your evidence.

- **SCADA logging.** Easy to query, print and export. If the PC is off or the network is down, records can go missing unless the PLC buffers them.
- **PLC logging.** Reliable but limited in volume. Often used as a buffer that sends data to SCADA when the link returns.
- **Edge or historian devices.** A small industrial computer between the PLC and the office keeps a copy of all data, protecting against PC faults.

## Recipe management

Store recipes in the SCADA database or the PLC, depending on how often they change. For a plant that makes dozens of grades, SCADA gives the operator an easy table and prevents typing errors. Always write the approved recipe back to the PLC and verify the numbers on a confirmation screen.

## Safety and interlocks

Emergency stops, guard interlocks, motor overload trips and overfill protection should be wired in hardware or in the PLC's safe logic. A SCADA command should never be the only thing that stops a machine. Keep that rule in every plant, whether it makes concrete mix or crushed stone.

## Choosing the right mix

1. **Small, simple plant.** PLC with a local touchscreen, minimal SCADA.
2. **Commercial plant with many grades and customers.** PLC plus SCADA with recipes, dispatch records and reports.
3. **Multi-site operator.** PLC at each site, SCADA or a cloud platform for head-office dashboards. See [cloud dashboards for dispatch and TPH](/blogs/cloud-dashboards-monitor-rmc-dispatch-crusher-tph).
4. **Retrofit.** Keep the existing PLC if it is serviceable and replace the PC layer.

## Crushing plants use the same idea

A crusher line needs start-up sequences, interlocks between conveyors, and trip reporting. A PLC enforces the sequence and a SCADA screen shows the plant flow, motor currents and tons per hour. SREW builds [control panel boards](/control-panel-automation) for aggregate and mining plants, including its [stone crusher plants](/stone-crusher-plant); panel details are confirmed in the quotation. Your quotation should state PLC make, I/O count, HMI size and whether SCADA is included.

## Questions to ask a supplier

- Which PLC brand and model, and is the program unlocked for you?
- Who owns the source code, and where is a backup stored?
- How does data buffer if the SCADA PC is off?
- How many users, and what rights does each have?
- What is the cybersecurity plan, including remote access?
- What spare I/O cards are supplied?

Plan IT basics too: a UPS for the PC and PLC, daily backups, and a simple written procedure for restoring both after a failure.
