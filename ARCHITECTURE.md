# SREW Projects | website architecture and audit
**Status:** Proposed, 6 December 2026. Documentation review only. No application code, crawler rules, URLs, dependencies or production deployment are changed by this proposal.

## 1. What the read-only scan found

Sample: live Home, Catalog, Projects, Contact, Videos, European Type Jaw Crusher, Capacity & Prices, robots, sitemap, and an unknown path. Compared live HTML/HTTP headers with the Astro repo. This is a sampled audit, not a claim about all routes or a real-iPhone visual/field-performance test. No lead was submitted.

| Priority | Finding | Planned correction and verification |
|---|---|---|
| High | [Home](https://www.srewprojects.com/) has an internal note in the 60 TPH card's alt text and the note identifies the photograph as a 30 TPH plant. | Prefer a verified 60 TPH photo; otherwise explicitly label the real photo as representative in visible copy. Describe what the image depicts, not the target machine. Audit claims against their source, including capacity, price and scope. |
| High | [Projects](https://www.srewprojects.com/projects) and Home surface the Mirchi Pulverizer under Recycling. | Classify the case study as food/spice processing, with a distinct filter/tag; keep existing project and catalog URLs and all eight current primary equipment entry points. Map other pulverizers by application rather than guessing from machine type. |
| High | Site leads already have basic validation, origin checking and rate limiting in the source. Durable, cross-instance rate limiting and abuse/error behavior still require verification before expanding intake. | Add schema and bounded validation, privacy-safe handling, explicit failure modes and mocked delivery tests. Confirm write paths before any integration change. |
| Medium | Both Primary and Mobile menus exist in rendered HTML; Quick contact, Breadcrumbs and On this page are distinct navigation purposes, not duplicates. | One primary list, responsive disclosure/drawer; verify collapsed controls are not reachable by keyboard and links stay usable without JS. Consolidate repetitive footer lists only after measuring usefulness and checking link coverage. |
| Medium | [Capacity & Prices](https://www.srewprojects.com/crusher-plant-capacity) has 10 image elements without both HTML dimensions. | Reserve dimensions/aspect ratio after checking the actual boxes; attribute absence is not proof of observed CLS. |
| Medium | Project metadata is uneven and the footer exposes a secondary operational Gmail. | Standardize project labels without inventing missing values. Prefer the domain email in public display/schema/LLM references; retain operational routing. Verify phone and badges by rendered UI and keyboard readout; crawler text concatenation alone is not a visual defect. Verify the registered name and owner-approved public stats separately. |
| Medium | Existing security headers include HSTS, nosniff and strict-origin-when-cross-origin; sampled responses did not expose CSP or X-Frame-Options. | Stage headers with preview/reporting and check current media, analytics, bot protection and form integrations before enforcement. |
| Verify, not a confirmed bug | No insecure web asset URLs in sampled static HTML. The Website field is already off-screen, aria-hidden on its wrapper and excluded from normal tab order. | Trace runtime requests, CSS URLs and redirects in DevTools before calling it mixed content; run keyboard/autofill form checks. Keep the honeypot unless a test shows it is faulty. |
| Preserve | HTML sampled with a single H1 per page. Sitemap, robots, VideoObject markup, /llms.txt and a true 404 already exist. /llms-full.txt returned 404. | Improve existing generators and shared helpers instead of adding parallel systems. Validate JSON-LD against page content rather than duplicating types across templates. |

## 2. Baseline and exact target paths

Astro 5 static output + TypeScript, ordinary CSS, existing Vercel function at `api/leads.js`. Keep this stack and canonical `https://www.srewprojects.com`. Keep current slug and redirect manifests. Use route-level commits rather than a full rebuild. A plus sign below is a proposed new path, not a file in this documentation change.

```text
CLAUDE.md                            repository rules
ARCHITECTURE.md                      this approval plan
astro.config.mjs                     keep static deployment and site origin
vercel.json                          existing host/redirect config; staged headers
api/
  leads.js                           existing adapter and response contract
  _lib/lead-schema.js             +  server-only validation; Zod if approved
  _lib/lead-rate-limit.js         +  approved persistence adapter if required
src/
  content.config.ts                  Astro collection validation
  content/{products,projects,industries,pages,blogs}/
  data/
    types.ts                      +  public data contracts
    company.ts                    +  canonical facts/NAP, credentials and permissions
    equipment.ts                  +  typed access to validated equipment records
    projects.ts                   +  typed access to validated project records
    navigation.ts                 +  one ordered menu model, linked from catalogs
    estimator.ts                  +  reviewed engineering recommendation rules
    company-faqs.json                migrate shape in place and validate
    hero-video.json, home-images.json, videos.json  existing media records
  lib/{site,graph,aeo,cats}.ts        retain as facades while migrating call sites
  lib/public-content.ts           +  common ordering/eligibility for feeds and schema
  layouts/Base.astro                 canonical, metadata, shared graph, layout shell
  components/
    Header.astro, Footer.astro, Icon.astro, QuoteForm.astro
    HeroVideo.astro, HomeImg.astro, Videos.astro, VideoModal.astro
    ProductCard.astro, ProjectCard.astro, Faq.astro, Answer.astro
    Navigation.astro             +   one primary tree; desktop and touch disclosures
    PlantEstimator.astro         +   progressive form with no heavy client library
    SpecsTable.astro             +   native semantic and keyboard-scrollable tables
  scripts/site.ts                    existing interactive behaviors; scoped edits
  styles/global.css                  existing tokens, shared responsive behavior
  views/{ProductView,ProjectView,IndustryView,PageView}.astro
  pages/
    index.astro, products.astro, projects.astro, industries.astro
    contact.astro, videos.astro, faq.astro, 404.astro, thankyou.astro, [slug].astro
    blogs/                           existing entry points; no route changes
    robots.txt.ts, sitemap.xml.ts, llms.txt.ts
    llms-full.txt.ts              +  static Astro build output, not a second hand edit
public/
  images/                            existing assets; preserve old URLs
  brochures/                         existing assets; not exported wholesale to AI files
  spec-sheets/                    +  only engineering-approved public PDFs
tests/{leads,site}.test.js            extend read-only/mocked tests
scripts/qa/{links,menu,segs,shots,wide}.mjs   extend existing QA; use installed tools
```

Expose `/llms.txt` and `/llms-full.txt` at the public root through Astro static routes. Do not create conflicting same-name files in `public/`. If a later distribution needs literal `public/llms*.txt` files, switch the generator output in one approved migration, never two sources of truth. Keep existing Markdown frontmatter authoritative for product and project records; the TypeScript files define and project them into view models, with no duplicate entries.

## 3. TypeScript contracts (documentation only)

The types below specify fields, not app code. Branded types/enums and Astro validation will reject duplicate slugs, invalid range ordering, invalid dates and unapproved asset schemes. Normalise units at ingestion; retain approved source units on display. Validate exact slug references and derive links from the same route registry.

```ts
type Slug = string;
type SitePath = `/${string}`;
type DiscoveryState = "draft" | "verified" | "retired";
type Sector = "aggregates" | "mining" | "m-sand" | "cd-recycling" |
              "glass-recycling" | "food-spice" | "fabrication" | "other";
type Fact<T> = { value: T; status: DiscoveryState; lastVerified?: string };
type Range = { min: number; max: number; unit: "TPH" | "mm" | "kW" | "HP" | "days" | "months" };
type Image = { src: SitePath | `https://${string}`; width: number; height: number;
               alt: string; caption?: string; representative?: boolean };
type Price = { currency: "INR"; amountInr: number; kind: "from" | "fixed";
               gst: "extra" | "included"; scope: string; asOf: string };
interface Equipment {
  slug: Slug; name: string; sku?: string; category: Slug; sectors: Sector[];
  summary: string; capacity?: Range; feedSize?: Range; motorPower?: Range;
  warranty?: Range; startingPrice?: Fact<Price>; priceOnRequest?: boolean;
  specs: Array<{label: string; value: string; unit?: string}>;
  images: Image[]; videoIds: string[]; faqIds: string[]; specSheet?: SitePath;
  relatedProjectSlugs: Slug[]; seo: {title: string; description: string};
}
interface Project {
  slug: Slug; title: string; sector: Sector; summary: string;
  location: {city?: string; region?: string; country: string} | null;
  commissioningYear: number | null; capacityTph: number | null;
  equipmentSlugs: Slug[]; images: Image[]; videoIds: string[];
  clientName?: Fact<string>; clientLogo?: Image; publishClientIdentity: boolean;
}
interface Company {
  publicName: string; legalName: string; canonicalOrigin: string;
  address: {street: string; locality: string; region: string; postalCode: string; countryCode: "IN"};
  geo?: {latitude: number; longitude: number}; // verified site, never user location
  phones: Array<{e164: string; display: string; kind: "primary" | "secondary"}>;
  publicEmail: string; sameAs: string[]; logo: Image;
  credentials: Array<Fact<{label: string; validThrough?: string; publicProof?: SitePath}>>;
  metrics: Array<Fact<{label: string; value: Range | number; conditions?: string}>>;
  exportCountries: Array<Fact<{country: string; publicProject?: Slug}>>;
}
interface Faq { id: string; question: string; directAnswer: string; expandedAnswer?: string }
interface Video { id: string; name: string; description: string; thumbnail: Image;
  uploadDate?: string; durationIso?: string; watchPath?: SitePath;
  embedUrl?: string; contentUrl?: string }
interface EstimatorInput { material: string; maxFeedMm: number; targetTph: number;
  desiredOutput?: "aggregate" | "m-sand" | "not-sure" }
interface EstimatorResult { kind: "indicative" | "engineering-review";
  stages: Array<"jaw" | "cone" | "vsi" | "screen">; reasons: string[];
  assumptions: string[]; approvedRuleId?: string }
```

No price is represented as zero when unknown. Required price fields include GST treatment and scope; optional estimate dimensions stay nullable. Confirm company counts, export countries, client permissions, ISO validity and public claims before feeding them to metadata/AI indexes. Use SREW Projects as brand and S.R.Engineering Works for legal identity. Treat the four homepage metrics as current marketing claims, conditional on scope and owner validation.

## 4. Responsive layout and features

- **360–767 CSS px:** One-column content, one primary nav as an accessible drawer/disclosure, no inactive menu items tabbing. Keep existing mobile static hero, stats positioned below it, and white 2×2 stats grid where four columns crowd. Keep Call/WhatsApp/Get a quote flush to the bottom with safe-area padding, reserve page content space, and maintain fixed positioning through routes and keyboard. Hide/inert the bar when a modal traps focus. Pair primary/secondary CTAs with the same styling; wrap layout only when necessary, no horizontal page scroll. Inspect especially 375 px with iOS toolbar expanded/collapsed.
- **768–1023:** Same nav tree in compact drawer until measured available width fits desktop menu. Keep utility-strip items legible; wrap intentionally instead of clipping. Keep tablet video and gradient/contrast overlays already approved; do not re-crop or change hero sources. Four metrics only when labels fit.
- **1024+ candidate desktop menu threshold:** Verify fit at 1024/1280 and raise threshold if navigation labels overlap. Same links become click/keyboard disclosures, hover optional. Keep transparent branded header over homepage hero and white/colored-logo state only after hero; other pages retain white header. Restore focus on Escape and after drawer closure; reset disclosure on route change.
- **Home order:** Hero/metrics and direct contact, Equipment by category, Featured equipment with verified TPH and indicative starting price, compact estimator, projects, approved client/export proof, video facades, FAQs, enquiry form. Keep eight top-level equipment routes; separate spice equipment with an application tag, not a misleading C&D classification. Move components without changing indexed HTML contracts unnecessarily.
- **Catalog/product:** HTML-first catalog with accessible filters, bookmarkable category state and stable URLs. Tables use caption and scope headings; constrain only the table wrapper and provide keyboard focus/hint when scrolled. Product pages explain feed, output, throughput, warranty and price qualifiers. Link verified PDFs and projects; don't let filter URLs inflate the sitemap.
- **Estimator:** Form stays optional and usable without JS through a contact fallback. Use deterministic reviewed rules for feed material, maximum feed size and TPH; ask desired output before suggesting VSI. Only suggest Jaw/Cone/VSI and screening stages within reviewed envelopes. Out-of-range, ambiguous or atypical material goes to engineering review. Never size a motor, promise yield/throughput or display a quote from preliminary rules. Pass inputs and rule ID into the quote form only after explicit apply; no PII in URL or analytics. Validate with known plant examples and reject boundary values before launch.
- **States:** No-JS alternatives, meaningful loading placeholders for async media, accessible pending/error/success messages, retained form values on recoverable errors, and HTTP 404 with browse/contact links. Use local fallback handling for Astro client scripts; add a React error boundary only if a separately approved React island exists. No skeleton for content already rendered server-side.

## 5. Search and machine-readable discovery

- Keep self-canonical clean URLs and existing redirects (accept tested permanent 301/308); preserve approved OG/Twitter images, headings and crawlable navigation. Compare complete before/after sitemap and redirects, canonical and indexability. Keep thank-you/API/preview pages out. Published noncanonical or unavailable pages must not enter the sitemap.
- Build graph through `src/lib/graph.ts` with stable `/#organization`, `/#website`, `/#manufacturing-works`, and canonical page IDs. Link LocalBusiness to Organization, only where connected to verified public location details, and only add geo after verification. Add structured certifications/photos/profiles only if they are approved and visible. Use breadcrumbs only where the page has a hierarchy.
- Use Product for a real model, not a capacity comparison hub; use CollectionPage/ItemList where appropriate. Use Offer for real visible purchasable offers and AggregateOffer only if actual low/high/count data are verified. A bare “from” or quote-only claim is not necessarily an Offer; omit price schema when the page cannot substantiate it. No fake review/rating/availability. Make VideoObject match indexed watch page, thumbnail, title and real upload date; missing required metadata stays out of eligible markup. Preserve Videos page and test a genuine watch experience before changing embed loading. Only emit FAQPage for visible, matching FAQs if useful; Google does not currently show FAQ rich results. Validate on rendered HTML and relevant rich-result checks.
- Add answer-first FAQs (40–55 words when detail warrants), accurate specifications, understandable project evidence and price comparisons incl. inclusions/exclusions. No ranking claims. Canonical public contact, location and identity must match verified external listings; do not update third-party listings in this project.
- `/llms.txt`: H1 brand, short verified summary, Markdown link groups for Company, Equipment, Capacity & pricing, Projects/videos, Spec sheets, FAQ/contact. Use absolute canonical HTTPS links, concise factual descriptions, and clearly qualify price, TPH and warranty. `/llms-full.txt`: generated expanded Markdown sections with verified claims, checked publication date, source URLs, ranges/units, exclusions and only approved public facts. Omit hidden records, unapproved company evidence, credentials and contact submissions. Do not copy hundreds of near-duplicate pages into the compact index; split out long content only if useful. Google explicitly does not use llms.txt for Search, including AI features.
- Robots: keep Googlebot and Bingbot plus discovery crawlers OAI-SearchBot, Claude-SearchBot and PerplexityBot eligible for public canonical content, if owner-approved. Preserve intended exclusions in any agent-specific groups. Treat ClaudeBot, GPTBot and other training/usage tokens separately; propose a decision without changing current permissions in planning. Robots directives are not authentication; genuinely private assets require access controls.

## 6. Lead intake and response headers

- Maintain the current request shape, referral attribution, consent and downstream integrations until the approved cutover. Define strict allowlisted fields, types and sizes; validate name/contact, optional selection/ranges, product and estimator metadata. Reject unknown or oversized values. Sanitize at the relevant sinks (HTML/email/header/spreadsheet cells), protect against formula parsing, use opaque request IDs, deduplicate retries and redact PII from logs. Check method, JSON MIME, trusted same-origin/Fetch Metadata for browser writes, then limits and payload. Preserve public anonymous forms without inventing a login or promising an ineffective CSRF token. If cookies later grant authority, add a per-session CSRF token and appropriate SameSite.
- Use platform-provided trusted client identity and an approved durable limit across instances, with bounded counters and no raw IP logging. Agree quotas and outage policy on preview; do not blanket-block shared customer networks or fire duplicate leads. Preserve honeypot response privacy and provide an accessible alternate contact on failure. Test rate thresholds and mail/Sheets semantics only against mocks or a non-production sink.
- **Keep** HSTS (observed max-age 63072000), X-Content-Type-Options: nosniff, and Referrer-Policy: strict-origin-when-cross-origin. Consider includeSubDomains only after subdomain inventory; no preload change in this project by default.
- **Add on preview first:** CSP Report-Only with default-src and base-uri restricted to self, object-src none, form-action self, frame-ancestors none; enumerate vetted hosts/directives for current fonts, analytics, lead intake, video frames/media and consent. Astro currently inlines styles; account for generated inline styles and JSON-LD/scripts with compatible hashes/policies before enforcement. A static build cannot mint a secure per-request nonce without a changed architecture. Avoid blanket unsafe-inline on script-src. Add X-Frame-Options: DENY when embedding compatibility is confirmed. Incoming restrictions do not block an allowed outgoing video iframe.
- Verify required third-party requests, asset delivery, dev/preview allowances, canonical and asset responses, and user journeys before enforcing. Scope headers and review rollback of Vercel config. Scan tracked source and built assets for credentials defensively; classify public analytics IDs separately; suppress secret values and advise rotation privately if a real leak is found. No active testing against production write endpoints.

## 7. Approval gates, milestones and release evidence

1. **Approve only this plan first.** Confirm phase ordering, public contacts/client proof and engineering owner. Approving the plan does not authorize package installation, accepting additional training crawlers, replacing URLs or immediate production release.
2. **Freeze the baseline.** Snapshot live routes and redirects, canonicals, sitemap, current response headers, lead form states and submissions contract, and public metadata. Capture diagnostics at 360, 375, 390, 768, 820, 1024, 1280 and 1440 px; iPhone Safari/Chrome, plus desktop keyboard and constrained network. Log expected browser extensions separately; do not confuse them with site code.
3. **First implementation slice: buyer-visible corrections.** Fix the photo/alt, Mirchi grouping, project label rendering, spec asset dimensions and confirmed contact spacing. Keep existing data storage and URLs. Verify impact by representative full-page screenshots and rendered accessible names.
4. **Second slice: shared shell and content contracts.** Establish typed facades and one responsive navigation. Preserve fixed CTA, stats position, logo and hero behavior. Validate canonical/redirect diffs, focus flow, long labels, 200% zoom and navigation through product to contact. Test from actual routes, not only component renders.
5. **Third slice: lead durability and security headers.** Approve Zod and the rate-limit backing service before changing dependencies or infrastructure. Mock integrations; smoke the failure states on a safe preview. Review CSP violations with no secrets/PII and enable enforcement only after the integrations pass.
6. **Fourth slice: estimator, richer project/SEO data, video/AI exports.** Owner and engineering validation of sizing assumptions and claims before release. Validate schemas, generated files and watch-page behavior; review crawl discovery/training policy as a separate owner decision.
7. **Final release gate:** Run existing npm test, npm run build and npm run qa:links; run npm run check when the check toolchain is available without installing unapproved packages. Diff schema, redirect/canonical and sitemap snapshots; check no mixed content, legacy asset regressions, accessibility tab order, 404, and mobile CTA across route changes and the footer. Measure repeated comparable lab runs plus available field p75 (do not call a lab TBT number INP). Targets are LCP <2.0 s and INP <100 ms in applicable field data, no targeted layout shift and no regression to baseline. Verify lead-event counts without sending a production test request. Record live/preview rollback reference and get explicit release approval. Post-release, compare Search Console coverage/Video indexing and real quote success or error rates without exposing lead data.

### Primary reference material

- [Google Search Central: AI optimization](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) and [latest Search documentation changes](https://developers.google.com/search/updates).
- [Google Search Central: Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals).
- [OpenAI crawler controls](https://developers.openai.com/api/docs/bots) and the [llms.txt proposal](https://llmstxt.org/).
