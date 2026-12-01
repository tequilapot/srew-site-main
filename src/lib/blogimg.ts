import type { Blog } from './graph';
// Topic photo for articles without their own hero image (all real SREW photographs).
const BY_TAG: Record<string, { src: string; alt: string }> = {
  msand: { src: '/images/real/sand-washing-machine-srew-projects-800.webp', alt: 'Sand washing machine at an M-Sand plant built by SREW Projects' },
  vsi: { src: '/images/real/sand-washing-machine-srew-projects-800.webp', alt: 'Sand processing equipment by SREW Projects' },
  cd: { src: '/images/projects/cd100/800.webp', alt: '100 TPH C&D recycling plant built by SREW Projects' },
  mobile: { src: '/images/real/mobile-stone-crusher-plant-srew-projects-800.webp', alt: 'Mobile stone crusher plant by SREW Projects' },
  conveyor: { src: '/images/real/belt-conveyors-crusher-plant-srew-projects-800.webp', alt: 'Belt conveyors at a crusher plant built by SREW Projects' },
  screen: { src: '/images/projects/p150b/800.webp', alt: 'Vibrating screen at a 150 TPH crushing plant by SREW Projects' },
  pulverizer: { src: '/images/projects/mirchi/800.webp', alt: 'Mirchi pulverizer built by SREW Projects' },
  glass: { src: '/images/projects/glass-3q/800.webp', alt: 'Glass crusher built by SREW Projects' },
  jaw: { src: '/images/real/jaw-crusher-installation-srew-projects-800.webp', alt: 'Jaw crusher installation by SREW Projects' },
  cone: { src: '/images/real/cone-crusher-at-site-srew-projects-800.webp', alt: 'Cone crusher at site, SREW Projects' },
  hsi: { src: '/images/real/hsi-impact-crusher-srew-projects-800.webp', alt: 'HSI impact crusher by SREW Projects' },
  spares: { src: '/images/real/cone-crusher-plant-srew-projects-800.webp', alt: 'Crusher plant maintained by SREW Projects' },
  cost: { src: '/images/projects/s250a/800.webp', alt: '250 TPH crushing and screening plant built by SREW Projects' },
  plant: { src: '/images/projects/s250a/800.webp', alt: '250 TPH crushing and screening plant built by SREW Projects' },
};
const R = (n: string) => `/images/real/${n}-srew-projects-800.webp`;
const P = (n: string) => `/images/projects/${n}/800.webp`;
// Per-article photo so cards do not repeat. All are real SREW photographs.
const PER_ID: Record<string, [string, string]> = {
  '100-tph-crusher-plant-cost': [P('s100'), '100 TPH stone crusher plant equipment built by SREW Projects'],
  '120-tph-crusher-plant-cost': [P('p150a'), 'Crushing and screening plant built by SREW Projects'],
  '200-tph-crusher-plant-cost': [P('s200'), '200 TPH stone crusher plant equipment built by SREW Projects'],
  '50-tph-crusher-plant-cost': [R('jaw-crusher-installation'), 'Jaw crusher installation by SREW Projects'],
  'conveyor-failures': [R('belt-conveyors-crusher-plant'), 'Belt conveyors at a crusher plant built by SREW Projects'],
  'crusher-maintenance-reduction-methods': [R('cone-crusher-at-site'), 'Cone crusher at a customer site, SREW Projects'],
  'factors-to-compare-before-buying-a-crusher-plant': [P('s250b'), 'Crushing and screening plant built by SREW Projects'],
  'imported-vs-made-in-india-crushing-plants': [R('european-type-jaw-crusher'), 'European type jaw crusher made by SREW Projects in Hyderabad'],
  'jaw-crusher-vs-cone-crusher': [R('hydraulic-cone-crusher'), 'Hydraulic cone crusher by SREW Projects'],
  'm-sand-plant-price-guide': [R('sand-washing-machine'), 'Sand washing machine by SREW Projects'],
  'mobile-crusher-vs-fixed-crusher': [P('m60a'), '60 TPH mobile crusher built by SREW Projects'],
  'reasons-crusher-output-drops': [P('p150c'), 'Crushing plant built by SREW Projects'],
  'stone-crusher-plant-investment-guide': [P('s250a'), '250 TPH crushing and screening plant built by SREW Projects'],
  'vibrating-screen-issues': [R('vibrating-screen-installation'), 'Vibrating screen installation by SREW Projects'],
  'vsi-vs-hsi-crusher': [R('hsi-impact-crusher'), 'HSI impact crusher by SREW Projects'],
  'stone-crusher-plant-setup-cost': [R('cone-crusher-plant'), 'Cone crusher plant built by SREW Projects'],
  'what-is-m-sand-vs-river-sand': [R('spiral-sand-washer'), 'Spiral sand washer by SREW Projects'],
  'pulverizer-machine-guide': [P('gpulv'), 'Pulverizer built by SREW Projects'],
  'jaw-crusher-working-principle': [R('grease-jaw-crusher'), 'Jaw crusher made by SREW Projects'],
  'mobile-crusher-price-india': [R('modular-mobile-crusher'), 'Modular mobile crusher by SREW Projects'],
  'how-to-start-stone-crusher-business-india': [P('p150d'), 'Crushing plant built by SREW Projects'],
  'c-and-d-waste-recycling-plant': [P('cd100'), '100 TPH C&D recycling plant built by SREW Projects'],
};
export function blogHero(b: Blog) {
  if (b.data.hero) return { src: b.data.hero.src, alt: b.data.hero.alt || b.data.h1, srcset: b.data.hero.srcset };
  const m = PER_ID[b.id];
  if (m) return { src: m[0], alt: m[1], srcset: '' };
  for (const t of b.data.tags) if (BY_TAG[t]) return { ...BY_TAG[t], srcset: '' };
  return { ...BY_TAG.plant, srcset: '' };
}
