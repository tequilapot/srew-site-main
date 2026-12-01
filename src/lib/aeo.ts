import { SITE } from './site';
import type { Product } from './graph';
import { priceOf, capacityOf, spec } from './graph';

const list = (a: string[]) => (a.length <= 1 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);
const onRequest = (v?: string) => !v || /request/i.test(v);

/** 40-70 word answer block, built only from published product data. */
export function productAnswer(p: Product): string {
  const d = p.data;
  const cap = capacityOf(p);
  const price = priceOf(p);
  let s = (d.description && d.description !== d.lead ? d.description : d.lead || d.description).trim();
  if (!s.toLowerCase().includes(d.name.toLowerCase().split(' ')[0])) s = `${d.name}: ${s}`;
  if (!/[.!?]$/.test(s)) s += '.';
  s += ` SREW Projects (${SITE.legalName}) manufactures it at its works in Hyderabad, Telangana`;
  if (cap) s += `, in the ${cap} range`;
  s += '.';
  if (!onRequest(price)) s += ` Published price: ${price}, ex-works Hyderabad.`;
  if (d.materials.length) s += ` Typical feed: ${list(d.materials.slice(0, 4)).toLowerCase()}.`;
  return s;
}

/** Product FAQs: existing page FAQs first, then questions answered from the product's own published specs. */
export function productFaqs(p: Product) {
  const d = p.data;
  const out = [...d.faqs];
  const has = (re: RegExp) => out.some((f) => re.test(f.q));
  const price = priceOf(p);
  const cap = capacityOf(p);
  const warranty = spec(p, /warranty/i);
  const dispatch = spec(p, /dispatch|delivery/i);
  if (!has(/price|cost/i) && price) {
    out.push({
      q: `What is the price of the SREW ${d.name.toLowerCase()}?`,
      a: onRequest(price)
        ? `SREW Projects quotes the ${d.name.toLowerCase()} on request, because the price depends on capacity, feed material, motor and scope of supply. Share your requirement on the contact page or call ${SITE.phoneDisplay} for a written quote.`
        : `The published price is ${price}, ex-works Hyderabad. The final figure depends on the model, motor, accessories and transport, so request a written quote for your exact configuration.`,
    });
  }
  if (!has(/capacity|tph/i) && cap) {
    out.push({ q: `What capacity does the ${d.name.toLowerCase()} handle?`, a: `SREW Projects supplies the ${d.name.toLowerCase()} in the ${cap} range. The right model depends on feed size, material hardness and the output sizes you need.` });
  }
  if (!has(/material/i) && d.materials.length) {
    out.push({ q: `Which materials can the ${d.name.toLowerCase()} process?`, a: `It is used for ${list(d.materials).toLowerCase()}. Share a sample description or test report so SREW can confirm the configuration.` });
  }
  if (!has(/used for|application|best/i) && d.bestFor.length) {
    out.push({ q: `What is the ${d.name.toLowerCase()} used for?`, a: `Typical applications are ${list(d.bestFor).toLowerCase()}.` });
  }
  if (!has(/warranty|deliver|dispatch/i) && (warranty || dispatch)) {
    const parts = [] as string[];
    if (warranty) parts.push(`warranty of ${warranty.toLowerCase()}`);
    if (dispatch) parts.push(`dispatch in ${dispatch.toLowerCase()}`);
    out.push({ q: `What warranty and delivery time does SREW offer?`, a: `SREW Projects publishes a ${parts.join(' and ')}. Exact terms are confirmed in the quotation.` });
  }
  if (!has(/where|manufactur|made/i)) {
    out.push({ q: `Where is the ${d.name.toLowerCase()} manufactured?`, a: `At the ${SITE.name} (${SITE.legalName}) works in Dullapally, Hyderabad, Telangana. SREW supplies equipment across India, including ${list(SITE.areaServed.slice(0, 5))}.` });
  }
  return out.slice(0, 8);
}
