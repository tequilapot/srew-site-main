// Calculator logic. Every price comes from src/data/price-list.json, which tests/glossary-calculator.test.js
// checks against the published product pages. Nothing here estimates, interpolates or invents a price.
export type PriceItem = {
  id: string; group: string; name: string; capacity?: string; tph?: [number, number]; price: number;
  unit?: 'each' | 'per metre'; from?: boolean; config?: string; source: string;
};
export type PlantKind = 'plant-stationary' | 'plant-mobile' | 'plant-mini';

// Indian digit grouping, e.g. 11500000 -> 1,15,00,000
export const inr = (n: number) => {
  const s = String(Math.round(n));
  return s.length <= 3 ? s : s.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + s.slice(-3);
};
export const rupees = (n: number) => '\u20B9' + inr(n);
// Crore or lakh wording only when it is exact to two decimals, so rounding never changes a published figure.
export const words = (n: number) => {
  const f = (d: number, u: string) => { const v = n / d, r = Math.round(v * 100) / 100; return Math.abs(v - r) < 1e-9 ? r + ' ' + u : ''; };
  return n >= 1e7 ? f(1e7, 'crore') : n >= 1e5 ? f(1e5, 'lakh') : '';
};

export type PlantResult =
  | { status: 'match'; low: number; high: number; items: PriceItem[]; note: string }
  | { status: 'bracket'; low: number; high: number; items: PriceItem[]; note: string }
  | { status: 'quote'; items: PriceItem[]; note: string };

const tphText = (i: PriceItem) => (i.tph![0] === i.tph![1] ? i.tph![0] + ' TPH' : i.tph![0] + ' to ' + i.tph![1] + ' TPH');

// Published plants of one kind that cover the target TPH. If none cover it, the two published plants either side
// are shown as a bracket (their prices are the range). Outside the published sizes the answer is a quote request.
export function plantRange(all: PriceItem[], kind: PlantKind, target: number): PlantResult {
  const list = all.filter((i) => i.group === kind && i.tph);
  const covers = list.filter((i) => i.tph![0] <= target && target <= i.tph![1]);
  if (covers.length) {
    const p = covers.map((i) => i.price);
    return { status: 'match', low: Math.min(...p), high: Math.max(...p), items: covers, note: (covers.length > 1 ? 'Published plants cover ' : 'A published plant covers ') + target + ' TPH.' };
  }
  const below = list.filter((i) => i.tph![1] < target).sort((a, b) => b.tph![1] - a.tph![1])[0];
  const above = list.filter((i) => i.tph![0] > target).sort((a, b) => a.tph![0] - b.tph![0])[0];
  if (below && above) {
    return { status: 'bracket', low: Math.min(below.price, above.price), high: Math.max(below.price, above.price), items: [below, above], note: 'No plant is published at ' + target + ' TPH. The range spans the published ' + tphText(below) + ' and ' + tphText(above) + ' plants either side.' };
  }
  const near = (below || above) ? [below || above] as PriceItem[] : [];
  return { status: 'quote', items: near, note: target + ' TPH is outside the published sizes for this plant type, so it is quoted per project.' };
}
