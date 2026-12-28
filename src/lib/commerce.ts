// Return policy and shipping details for Product offers, built from the published policies
// at /returns-warranty and /shipping-policy. Freight is quoted per order, so no shipping rate is given.
import { SITE, abs } from './site';

// ISO 3166-1 codes for the owner-confirmed export countries in SITE.exportCountries.
const ISO: Record<string, string> = { Madagascar: 'MG', Kenya: 'KE', Uganda: 'UG' };
export const servedCountries = () => ['IN', ...SITE.exportCountries.map((c) => ISO[c]).filter(Boolean)];

export const returnPolicyLd = () => ({
  '@type': 'MerchantReturnPolicy',
  '@id': SITE.url + '/#returnpolicy',
  applicableCountry: servedCountries(),
  returnPolicyCategory: 'https://schema.org/MerchantReturnNotPermitted',
  url: abs('/returns-warranty'),
});

export const shippingDetailsLd = () =>
  servedCountries().map((code) => ({
    '@type': 'OfferShippingDetails',
    shippingDestination: { '@type': 'DefinedRegion', addressCountry: code },
    deliveryTime: {
      '@type': 'ShippingDeliveryTime',
      handlingTime: { '@type': 'QuantitativeValue', minValue: 6, maxValue: 30, unitCode: 'DAY' },
    },
    shippingSettingsLink: abs('/shipping-policy'),
  }));
