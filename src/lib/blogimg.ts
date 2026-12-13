import { existsSync } from 'node:fs';
import { join } from 'node:path';
import type { Blog } from './graph';

const subjects: Record<string, [string, string]> = {
  "auger": ["cement-screw-conveyor-illustration", "Illustration of a cement screw conveyor feeding from a silo"],
  "automation": ["plc-control-panel-illustration", "Illustration of an engineer at a PLC control panel"],
  "batching": ["aggregate-batching-conveyor-illustration", "Illustration of aggregate bins and a batching conveyor"],
  "bearing": ["bearing-vibration-check-illustration", "Illustration of a technician checking bearing vibration"],
  "binder": ["cement-binder-materials-illustration", "Illustration of cementitious materials beside a mixer truck"],
  "blower": ["roots-blower-illustration", "Illustration of a roots blower with its lobes exposed"],
  "calendar": ["project-planning-calendar-illustration", "Illustration of a planning calendar with plant photos"],
  "camera": ["conveyor-camera-monitoring-illustration", "Illustration of a camera monitoring aggregate on a conveyor"],
  "cd-plant-cost": ["cd-plant-cost-estimate-illustration", "Illustration of a C&D plant drawing, a calculator and debris samples"],
  "cd-plant-setup": ["cd-waste-recycling-plant-illustration", "Illustration of a construction and demolition waste recycling plant near a city"],
  "cd-weighbridge": ["cd-debris-weighbridge-illustration", "Illustration of a tipper of demolition debris on a weighbridge"],
  "cone": ["cone-crusher-illustration", "Illustration of a cone crusher at a quarry"],
  "controls": ["plant-control-room-illustration", "Illustration of an operator at plant monitoring screens"],
  "conveyor": ["aggregate-belt-conveyor-illustration", "Illustration of an aggregate belt conveyor"],
  "costs": ["plant-cost-planning-illustration", "Illustration of an engineer working on plant cost estimates"],
  "dewater": ["dewatering-screen-illustration", "Illustration of a dewatering screen discharging sand"],
  "dispatch": ["concrete-mixer-dispatch-illustration", "Illustration of concrete mixers approaching a road junction"],
  "drawings": ["equipment-drawings-review-illustration", "Illustration of an engineer reviewing equipment drawings"],
  "dryer": ["rotary-sand-dryer-illustration", "Illustration of a rotary sand dryer and its burner"],
  "dust": ["dust-suppression-crusher-illustration", "Illustration of dust suppression sprays at a crushing plant"],
  "enclosure": ["enclosed-urban-plant-illustration", "Illustration of an enclosed plant building near apartments"],
  "exports": ["equipment-export-port-illustration", "Illustration of a crane loading equipment at a port"],
  "fabrication": ["ss-tank-fabrication-illustration", "Illustration of a welder fabricating a stainless steel tank"],
  "feeder": ["grizzly-feeder-hopper-illustration", "Illustration of a feed hopper and grizzly feeder"],
  "grading": ["aggregate-sieve-grading-illustration", "Illustration of an engineer sieving aggregate"],
  "green-building": ["green-building-concrete-illustration", "Illustration of a green building under construction with a mixer truck"],
  "hydrocyclone": ["hydrocyclone-cluster-illustration", "Illustration of a hydrocyclone cluster over a sump"],
  "impact": ["hsi-impact-rotor-illustration", "Illustration of a horizontal impact crusher rotor"],
  "jaw": ["jaw-crusher-illustration", "Illustration of a jaw crusher crushing stone"],
  "liners": ["chute-wear-liners-illustration", "Illustration of bolted wear liners in a chute"],
  "logwasher": ["log-washer-illustration", "Illustration of a log washer with paddles"],
  "maintenance": ["gearbox-maintenance-illustration", "Illustration of a technician servicing a gearbox"],
  "mixer": ["twin-shaft-mixer-illustration", "Illustration of the shafts and paddles inside a twin shaft mixer"],
  "mixing": ["concrete-batching-site-illustration", "Illustration of a concrete batching plant on a building site"],
  "mobile-batching": ["mobile-batching-plant-illustration", "Illustration of a mobile concrete batching plant on a trailer"],
  "mobile": ["mobile-crushing-plant-illustration", "Illustration of a mobile crushing plant at a quarry"],
  "modular": ["compact-batching-plant-illustration", "Illustration of a compact concrete batching plant"],
  "mortar": ["dry-mortar-plant-illustration", "Illustration of a dry mortar plant with silos and bagged product"],
  "parts": ["crusher-wear-parts-illustration", "Illustration of crusher wear parts and bearings"],
  "plant": ["quarry-crushing-line-illustration", "Illustration of a quarry crushing and screening line"],
  "power": ["industrial-motor-quarry-illustration", "Illustration of an industrial motor at a quarry"],
  "pulverizer": ["chilli-pulverizer-illustration", "Illustration of a pulverizer grinding red chillies"],
  "pump": ["concrete-boom-pump-illustration", "Illustration of a concrete boom pump on a building site"],
  "recycled-aggregate": ["recycled-aggregate-pavers-illustration", "Illustration of graded concrete, brick fragments and finished paving blocks"],
  "regional": ["concrete-plant-engineer-illustration", "Illustration of an engineer at a concrete plant with silos"],
  "remote": ["motor-inspection-smart-glasses-illustration", "Illustration of a technician inspecting a motor with smart glasses"],
  "rmc": ["concrete-batching-plant-illustration", "Illustration of a concrete batching plant"],
  "roads": ["highway-interchange-illustration", "Illustration of a highway interchange under construction"],
  "screen": ["vibrating-screen-illustration", "Illustration of a vibrating screen grading aggregate"],
  "screw": ["spiral-sand-classifier-illustration", "Illustration of a spiral sand classifier"],
  "silica": ["silica-sand-stockpiles-illustration", "Illustration of silica sand stockpiles at a processing plant"],
  "silo": ["cement-silos-illustration", "Illustration of cement storage silos"],
  "testing": ["concrete-slump-test-illustration", "Illustration of a concrete slump cone and test cubes"],
  "training": ["operator-scada-training-illustration", "Illustration of operators using a plant control screen"],
  "transit": ["transit-mixer-pour-illustration", "Illustration of a transit mixer pouring concrete"],
  "urban": ["aggregate-stockpiles-city-illustration", "Illustration of aggregate stockpiles near a city"],
  "video": ["mobile-crusher-video-illustration", "Illustration of a phone showing a mobile crusher video"],
  "vsi": ["vsi-crusher-rotor-illustration", "Illustration of a VSI crusher rotor making sand"],
  "washing": ["bucket-wheel-sand-washer-illustration", "Illustration of a bucket wheel sand washer"],
  "water": ["clarifier-water-recycling-illustration", "Illustration of a circular clarifier at a sand plant"],
  "wear": ["bolted-wear-plates-illustration", "Illustration of a close view of bolted wear plates"],
  "weighbridge": ["tipper-weighbridge-illustration", "Illustration of a tipper on a weighbridge"],
  "weighing": ["aggregate-weigh-hopper-illustration", "Illustration of an aggregate weigh hopper on load cells"]
};

// Match specific equipment before broad plant subjects.
const topics: [RegExp, string][] = [
  [/pulveriz|pulveris/, 'pulverizer'],
  [/screw conveyor|cement screw/, 'auger'],
  [/transit mixer|truck mixer/, 'transit'],
  [/concrete pump|pumping/, 'pump'],
  [/slump|cube test|concrete strength|concrete testing/, 'testing'],
  [/load cell|weigh hopper|weigh batching/, 'weighing'],
  [/mobile.*batch|mobile rmc/, 'mobile-batching'],
  [/mixer|mixing blade/, 'mixer'],
  [/cement silo/, 'silo'],
  [/plc|control panel|automation/, 'automation'],
  [/dust suppression|dust control/, 'dust'],
  [/mobile crusher|mobile crushing/, 'mobile'],
  [/jaw crusher/, 'jaw'],
  [/cone crusher/, 'cone'],
  [/hsi|horizontal shaft/, 'impact'],
  [/vsi/, 'vsi'],
  [/vibrating screen/, 'screen'],
  [/conveyor/, 'conveyor'],
  [/sieve|gradation|m sand vs river/, 'grading'],
  [/wear parts|jaw plates/, 'parts'],
  [/maintenance|breakdown|servicing/, 'maintenance'],
  [/dispatch|fleet scheduling/, 'dispatch'],
  [/wear liner/, 'wear'],
  [/water recycling|wastewater|wash water/, 'water'],
  [/fly ash|ggbs|cement replacement/, 'binder'],
  [/modular/, 'modular'],
  [/layout|foundation design/, 'drawings'],
  [/recycled aggregate/, 'recycled-aggregate'],
  [/electricity|power consumption|transformer|diesel generator/, 'power'],
  [/weighbridge/, 'weighbridge'],
  [/road construction|highway/, 'roads'],
  [/operator training|safety training/, 'training'],
  [/mix design|mix ratio/, 'mixing'],
  [/bearing/, 'bearing'],
  [/export/, 'exports'],
  [/remote monitoring|iot/, 'remote'],
  [/cost|price|investment|budget|profit/, 'costs'],
];

export function blogHero(b: Blog) {
  const { hero, family } = b.data;
  if (hero && !hero.src.startsWith('/images/blog/')) return { ...hero, alt: hero.alt || b.data.h1 };
  if (family === 'cd' || b.id === 'c-and-d-waste-recycling-plant')
    return { src: '/images/insights/cd-waste-recycling-plant-illustration.webp', alt: 'Illustration of a construction and demolition waste recycling plant near a city', srcset: '' };
  const topic = b.id.replace(/-/g, ' ');
  let key = family || 'plant';
  if (key === 'plant' || key === 'rmc')
    key = topics.find(([pattern]) => pattern.test(topic))?.[1] || key;
  if (!subjects[key]) key = 'plant';
  return { src: '/images/insights/' + subjects[key][0] + '.webp', alt: subjects[key][1], srcset: '' };
}

// Designed cover per post (scripts/blog/covers.py). The title follows the image, so the cover is decorative.
export function blogCover(b: Blog) {
  const src = `/images/blog/covers/${b.id}.webp`;
  if (existsSync(join(process.cwd(), 'public', src))) return { src, alt: '', srcset: '' };
  return blogHero(b);
}
