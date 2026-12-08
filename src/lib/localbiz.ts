// One LocalBusiness node for the Dullapally works, reused on the home, contact and local pages.
import { SITE, CATEGORIES, CATEGORY_ORDER, abs } from './site';

export const postalAddress = () => ({ '@type': 'PostalAddress', streetAddress: SITE.address.street, addressLocality: SITE.address.locality, addressRegion: SITE.address.region, postalCode: SITE.address.postalCode, addressCountry: SITE.address.country });

export function localBusinessLd() {
  return {
    '@type': 'LocalBusiness',
    '@id': SITE.url + '/#localbusiness',
    name: SITE.name,
    alternateName: SITE.legalName,
    legalName: SITE.legalName,
    description: SITE.description,
    image: abs(SITE.defaultOg),
    logo: abs(SITE.logo),
    url: SITE.url,
    telephone: [SITE.phone, SITE.phone2],
    email: SITE.email,
    taxID: SITE.gst,
    priceRange: '₹₹₹',
    address: postalAddress(),
    geo: { '@type': 'GeoCoordinates', latitude: SITE.geo.lat, longitude: SITE.geo.lng },
    hasMap: SITE.gbpUrl,
    openingHoursSpecification: [{ '@type': 'OpeningHoursSpecification', dayOfWeek: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], opens: '09:00', closes: '18:00' }],
    contactPoint: [
      { '@type': 'ContactPoint', telephone: SITE.phone, contactType: 'sales' },
      { '@type': 'ContactPoint', telephone: SITE.phone2, contactType: 'customer service' },
    ],
    areaServed: [
      ...SITE.areaServed.map((a) => ({ '@type': 'State', name: a })),
      { '@type': 'Country', name: 'India' },
      ...SITE.exportCountries.map((c) => ({ '@type': 'Country', name: c })),
    ],
    knowsAbout: CATEGORY_ORDER.map((k) => CATEGORIES[k].label),
    parentOrganization: { '@id': SITE.url + '/#organization' },
    sameAs: SITE.sameAs,
    hasOfferCatalog: { '@type': 'OfferCatalog', name: 'Crushing, screening and sand processing equipment', itemListElement: CATEGORY_ORDER.map((k) => ({ '@type': 'OfferCatalog', name: CATEGORIES[k].label, url: abs(`/products#${k}`) })) },
  };
}
