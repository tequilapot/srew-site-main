import type { Blog } from './graph';

const subjects: Record<string, string> = {
  "remote": "Illustration of a technician inspecting a motor with smart glasses",
  "exports": "Illustration of a crane loading equipment at a port",
  "bearing": "Illustration of a technician checking bearing vibration",
  "mixing": "Illustration of a batching tower feeding a mixer truck",
  "training": "Illustration of operators using a plant control screen",
  "roads": "Illustration of a highway interchange under construction",
  "weighbridge": "Illustration of a tipper on a weighbridge",
  "power": "Illustration of an industrial motor at a quarry",
  "recycled-aggregate": "Illustration of graded concrete, brick fragments and finished paving blocks",
  "drawings": "Illustration of an engineer reviewing equipment drawings",
  "modular": "Illustration of a compact concrete batching plant",
  "binder": "Illustration of cementitious materials beside a mixer truck",
  "water": "Illustration of a circular clarifier at a sand plant",
  "wear": "Illustration of a close view of bolted wear plates",
  "dispatch": "Illustration of concrete mixers approaching a road junction",
  "jaw": "Jaw crusher",
  "cone": "Cone crusher",
  "vsi": "Vertical shaft impact rotor",
  "screen": "Vibrating aggregate screen",
  "mobile": "Mobile crushing plant",
  "conveyor": "Aggregate belt conveyor",
  "feeder": "Feed hopper and grizzly feeder",
  "plant": "Quarry crushing line",
  "parts": "Crusher wear parts",
  "dryer": "Rotary sand dryer",
  "blower": "Roots blower",
  "hydrocyclone": "Hydrocyclone assembly",
  "washing": "Bucket wheel sand washer",
  "screw": "Spiral sand classifier",
  "dewater": "Dewatering screen",
  "logwasher": "Log washer",
  "silica": "Silica sand",
  "mortar": "Dry mortar plant",
  "rmc": "Concrete batching plant",
  "mixer": "Twin shaft concrete mixer",
  "silo": "Cement storage silos",
  "transit": "Concrete transit mixer",
  "testing": "Concrete quality testing",
  "costs": "Plant cost planning",
  "maintenance": "Equipment maintenance",
  "automation": "Electrical control cabinet",
  "grading": "Aggregate grading sieves",
  "fabrication": "Stainless steel fabrication",
  "pulverizer": "Spice pulverizer",
  "glass": "Crushed glass",
  "impact": "Horizontal impact rotor",
  "dust": "Dust suppression",
  "pump": "Concrete pump",
  "auger": "Cement screw conveyor",
  "weighing": "Batch weighing equipment",
  "mobile-batching": "Mobile concrete batching plant"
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
    return { src: '/images/insights/cd-plant-setup.webp', alt: 'Construction and demolition waste recycling plant', srcset: '' };
  const topic = b.id.replace(/-/g, ' ');
  let key = family || 'plant';
  if (key === 'plant' || key === 'rmc')
    key = topics.find(([pattern]) => pattern.test(topic))?.[1] || key;
  if (!subjects[key]) key = 'plant';
  return { src: '/images/insights/' + key + '.webp', alt: subjects[key], srcset: '' };
}
