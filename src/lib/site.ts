// Single source of truth for company facts (NAP). Values copied from the live site as of Dec 2026.
export const SITE = {
  url: 'https://www.srewprojects.com',
  name: 'SREW Projects',
  alternateName: 'SREW',
  legalName: 'S.R.Engineering Works',
  // Owner-confirmed founding year (Raj, 30 Dec 2026).
  founded: '2010',
  tagline: 'Crushing, screening and sand processing plants, engineered in Hyderabad.',
  description:
    'ISO 9001:2015 certified manufacturer of crushing, screening and sand processing equipment in Hyderabad, India.',
  phone: '+91-8790759460',
  phoneDisplay: '+91 87907 59460',
  phoneHref: 'tel:+918790759460',
  whatsapp: 'https://wa.me/918790759460',
  email: 'contact@srewprojects.com',
  address: {
    street: 'Sy.No.155/A, Ayyappa Temple Road, Dullapally, Medchal-Malkajgiri',
    locality: 'Hyderabad',
    region: 'Telangana',
    postalCode: '500100',
    country: 'IN',
  },
  addressLine: 'Sy.No.155/A, Ayyappa Temple Road, Dullapally, Medchal-Malkajgiri, Hyderabad, Telangana 500100',
  geo: { lat: 17.5403008, lng: 78.4641043 },
  mapUrl: 'https://maps.app.goo.gl/GwgbQJfisK2ouZcz8',
  // Google Business Profile share link (owner listing).
  gbpUrl: 'https://share.google/hDqCzUIV3UuE8WGLg',
  gst: '36BEIPR4767N1ZL',
  hours: 'Mon to Sat, 9:00 to 18:00 IST',
  // Google Maps embed for the works pin (no API key needed).
  mapEmbed: 'https://maps.google.com/maps?q=17.5403008,78.4641043&z=15&output=embed',
  logo: '/images/logo.png',
  defaultOg: '/images/hero/srew-mobile-crushing-unit-1400.webp',
  // Countries outside India where SREW has delivered (owner-confirmed list; do not extend without confirmation).
  exportCountries: ['Madagascar', 'Kenya', 'Uganda'],
  areaServed: ['Telangana', 'Andhra Pradesh', 'Maharashtra', 'Karnataka', 'Tamil Nadu', 'Odisha', 'West Bengal'],
  sameAs: [
    'https://www.facebook.com/profile.php?id=100070029793724',
    // LinkedIn: linkedin.com/company/thesrew returns 404 (checked 7 Dec 2026). Add the correct company page URL here and in social.linkedin once the owner confirms it.
    'https://www.youtube.com/channel/UCXv5mgy6tQZUApyfT3Komtw',
    'https://www.instagram.com/srewprojects/',
    'https://www.indiamart.com/srengineeringworks-266746886/',
    'https://share.google/hDqCzUIV3UuE8WGLg',
  ],
  social: {
    linkedin: '',
    youtube: 'https://www.youtube.com/channel/UCXv5mgy6tQZUApyfT3Komtw',
    facebook: 'https://www.facebook.com/profile.php?id=100070029793724',
    instagram: 'https://www.instagram.com/srewprojects/',
    indiamart: 'https://www.indiamart.com/srengineeringworks-266746886/',
  },
  // Owner-confirmed company facts (Raj, 28 Dec 2026). Used in Organization JSON-LD, llms.txt and the company FAQ.
  facts: [
    'Established in 2010.',
    '30 years in the crusher industry.',
    'Mini mobile stone crushers of 2 to 20 TPH; stone crusher plants and mobile crushers of 30 to 250 TPH. No plants above 250 TPH.',
    'Every machine is built on demand; SREW Projects does not rent machines.',
    'Installation, erection and commissioning anywhere in India, on a chargeable basis.',
    'Spare parts for all crusher types kept in stock and delivered on time.',
    'Dispatch in 6 to 30 days depending on the project; warranty of 6 to 12 months by product.',
    'Prices are published on the site, ex-works Hyderabad, plus 18% GST.',
  ],
  // Chrome WebMCP origin trial token for www.srewprojects.com. Empty until the owner registers the trial; the meta tag is then added to every page.
  webmcpTrialToken: '',
  gaId: 'G-4EPFCS97B8',
  fbPixel: '953111953422761',
  // Microsoft Clarity project ID (heatmaps and session recordings).
  clarityId: '1017pvs4km6',
};

export const CATEGORIES: Record<string, { label: string; short: string; blurb: string; image: string }> = {
  plants: {
    label: 'Crushing Plants',
    short: 'Plants',
    blurb: 'Turnkey stationary, mobile and modular plants of 30 to 250 TPH, and mini mobile plants of 2 to 20 TPH.',
    image: '/images/cards/stone-crusher-plant.webp',
  },
  crushers: {
    label: 'Crushers',
    short: 'Crushers',
    blurb: 'Jaw, cone, VSI, impact, hammer and roller crushers for primary to tertiary reduction.',
    image: '/images/cards/jaw-crusher-manufacturer.webp',
  },
  screens: {
    label: 'Screening',
    short: 'Screens',
    blurb: 'Vibrating screens for sizing and grading aggregates and sand.',
    image: '/images/cards/vibrating-screen-manufacturer.webp',
  },
  sand: {
    label: 'Sand Processing',
    short: 'Sand',
    blurb: 'Sand washers, dewatering screens, fine sand recovery and sand dryers.',
    image: '/images/cards/sand-washing-machine.webp',
  },
  'material-handling': {
    label: 'Material Handling',
    short: 'Handling',
    blurb: 'Feeders, hoppers, belt conveyors and silo storage.',
    image: '/images/cards/belt-conveyor-manufacturer.webp',
  },
  recycling: {
    label: 'Recycling & Pulverizing',
    short: 'Recycling',
    blurb: 'C&D waste recycling plants, glass crushers and pulverizers.',
    image: '/images/cards/cd-recycling-plant.webp',
  },
  automation: {
    label: 'Automation',
    short: 'Automation',
    blurb: 'Control panels and PLC automation for crushing and screening plants.',
    image: '/images/cards/control-panel-automation.webp',
  },
  fabrication: {
    label: 'SS & Structural Fabrication',
    short: 'Fabrication',
    blurb: 'Stainless steel tanks, kitchen and process equipment, sheds and structures.',
    image: '/images/cards/ss-fabrication.webp',
  },
};
export const CATEGORY_ORDER = ['plants', 'crushers', 'screens', 'sand', 'material-handling', 'recycling', 'automation', 'fabrication'];

export const INDUSTRY_LABEL: Record<string, string> = {
  mining: 'Mining',
  construction: 'Construction & Aggregates',
  recycling: 'Recycling',
  sand: 'Sand & M-Sand',
  fabrication: 'Fabrication',
  'food-spice': 'Food & Spice Processing',
};

export const abs = (p: string) => (p?.startsWith('http') ? p : SITE.url + (p?.startsWith('/') ? p : '/' + (p || '')));
