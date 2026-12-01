# New keyword-targeted articles (Dec 2026). Prices quoted are SREW's own published prices from the product pages.
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'content', 'blogs')
def write(slug, fm, body):
    fm.setdefault('published', '2026-12-01'); fm.setdefault('updated', '2026-12-01'); fm['isNew'] = True
    with open(os.path.join(OUT, slug + '.md'), 'w') as f:
        f.write('---\n' + json.dumps(fm, ensure_ascii=False, indent=1) + '\n---\n\n' + body.strip() + '\n')

write('stone-crusher-plant-setup-cost', {
 'title': 'Stone Crusher Plant Setup Cost in India (2026 Guide) | SREW Projects',
 'description': 'What a stone crusher plant costs in India: machinery prices by capacity from 30 to 250 TPH, plus land, civil, power, approvals and working capital. Published SREW prices.',
 'h1': 'Stone crusher plant setup cost in India: a complete 2026 breakdown',
 'lead': 'Machinery is only one part of the bill. This guide breaks a crusher plant budget into its real components, using our published ex-works prices for the equipment.',
 'category': 'Commercial Guides',
 'keyword': 'stone crusher plant setup cost',
 'answer': 'At SREW Projects, complete stone crusher plant machinery starts at ₹38,00,000 + GST for a 30 TPH single-stage plant and runs to ₹3,25,00,000 + GST for a 250 TPH three-stage plant (ex-works Hyderabad). Total project cost is higher: add land, civil foundations, power connection or DG set, approvals, transport, erection and working capital.',
 'relatedProducts': ['stone-crusher-plant', 'crusher-plant-capacity', 'jaw-crusher-manufacturer', 'cone-crusher-manufacturer', 'vibrating-screen-manufacturer', 'belt-conveyor-manufacturer'],
 'relatedProjects': ['project-singareni', 'project-100-tph-stone-crusher', 'project-200-tph-stone-crusher'],
 'tags': ['cost', 'plant', 'jaw', 'cone', 'screen'],
 'faqs': [
  {'q': 'What is the cheapest complete stone crusher plant SREW offers?', 'a': 'Our 30 TPH single-stage plant (jaw 24x15, screen and conveyors) is published at ₹38,00,000 + GST, ex-works Hyderabad. For very small outputs, mini mobile plants start at ₹5,20,000 + GST for 2 TPH.'},
  {'q': 'Is GST charged on crusher plant machinery?', 'a': 'Yes. Our published prices are shown + GST, and the incl. GST figure on each product page is calculated at 18%. Confirm the applicable rate on your tax invoice with your accountant.'},
  {'q': 'Does the machinery price include installation?', 'a': 'Published prices are ex-works Hyderabad for the equipment. Transport, foundations, erection, commissioning and electrical cabling are quoted separately for your site.'},
  {'q': 'How much land does a crusher plant need?', 'a': 'It depends on capacity, number of crushing stages and stockpile space. Share your site sketch and target output and we will propose a layout that fits.'},
 ],
}, '''
A stone crusher plant budget has two halves: the **machinery**, which is easy to price, and the **project costs around it**, which are what usually surprise first-time investors. This guide covers both. Every equipment price below is SREW Projects' own published ex-works Hyderabad price; everything else is a cost head you must get quoted for your own site.

## Machinery cost by plant capacity

These are complete plant configurations from our [stone crusher plant](/stone-crusher-plant) range. Prices are + GST, ex-works Hyderabad.

| Capacity | Typical configuration | Published price |
|---|---|---|
| 30 TPH | Jaw 24x15 + screen + conveyors (single stage) | ₹38,00,000 + GST |
| 50 TPH | Jaw 30x18 + HSI + screen | ₹65,00,000 + GST |
| 100 TPH | Jaw 36x24 + cone + screen | ₹1,15,00,000 + GST |
| 150 TPH | Jaw + HSI/cone + VSI + screens | ₹2,00,00,000 + GST |
| 200 TPH | Jaw + cone + VSI + 3-deck screens | ₹3,10,00,000 + GST |
| 250 TPH | Jaw 42x30 + cone + VSI + 2 screens | ₹3,25,00,000 + GST |

Smaller and mobile options are priced separately: [mini stone crusher plants](/mini-stone-crusher-plant) from ₹5,20,000 + GST (2 TPH) and [mobile stone crusher plants](/mobile-stone-crusher-plant) from ₹38,50,000 + GST. For help choosing the size, see [crusher plant capacity and prices](/crusher-plant-capacity).

## What drives the machinery price

- **Number of crushing stages.** A single jaw stage makes rough aggregate. Adding a [cone crusher](/cone-crusher-manufacturer) or [HSI](/hsi-crusher-manufacturer) improves shape and size control; adding a [VSI](/vsi-crusher-m-sand) lets you make M-Sand.
- **Rock hardness and abrasiveness.** Hard granite and basalt need heavier crushers and wear parts than softer limestone.
- **Number of finished sizes.** More products mean more screen decks, more conveyors and more stockpiles.
- **Automation.** A [PLC control panel](/control-panel-automation) adds cost but reduces manpower and protects the crushers from overload.

## Individual machine prices

If you are upgrading an existing plant rather than building new, these are the published starting prices for key machines:

- [Jaw crusher](/jaw-crusher-manufacturer): from ₹7,56,000 + GST
- [Cone crusher](/cone-crusher-manufacturer): from ₹16,50,000 + GST
- [VSI crusher for M-Sand](/vsi-crusher-m-sand): from ₹12,00,000 + GST
- [Vibrating screen](/vibrating-screen-manufacturer): ₹7,00,000 + GST
- [Belt conveyor](/belt-conveyor-manufacturer): ₹28,000 per metre + GST
- [Sand washing machine](/sand-washing-machine): from ₹2,50,000 + GST

## Project costs beyond the machinery

Budget separately for each of these. They vary too much by location to publish a single number, so get written quotes:

1. **Land or lease** close to the quarry or market. Distance to customers decides your freight cost for the life of the plant.
2. **Civil works**: crusher foundations, feeder ramp or retaining wall, screen structure footings, drainage and an office or control room.
3. **Power**: an HT connection and transformer sized to the plant's connected load, or a DG set. Ask us for the connected load of your configuration before applying.
4. **Approvals**: consent from the State Pollution Control Board and any local permissions. If you also quarry the stone, the mining lease and environmental clearance are separate processes. Rules differ by state, so confirm with your state authorities.
5. **Transport, erection and commissioning** from Hyderabad to your site.
6. **Dust control**: water sprinklers, enclosures and covered conveyors are normally a condition of consent.
7. **Mobile equipment**: an excavator and loader to feed the plant and load trucks.
8. **Working capital**: wear parts (jaw plates, liners, screen meshes), diesel, wages and a stock of spares for the first months.

## How to get an accurate quote

Send us four things: the **rock type**, the **feed size**, the **output in TPH** and the **finished sizes** you want to sell. With those, our engineers can fix the flow sheet and give you a firm machinery quote plus the connected load for your power application. Our [100 TPH](/blogs/100-tph-crusher-plant-cost), [120 TPH](/blogs/120-tph-crusher-plant-cost) and [200 TPH](/blogs/200-tph-crusher-plant-cost) guides go deeper into specific sizes, and the [investment guide](/blogs/stone-crusher-plant-investment-guide) covers payback.

To see completed plants, look at our [250 TPH Singareni project](/project-singareni) and the [100 TPH](/project-100-tph-stone-crusher) and [200 TPH](/project-200-tph-stone-crusher) stone crusher projects.
''')

write('what-is-m-sand-vs-river-sand', {
 'title': 'What Is M-Sand? M-Sand vs River Sand Explained | SREW Projects',
 'description': 'M-Sand (manufactured sand) is crushed rock shaped and graded for concrete and plaster. How it differs from river sand, how it is made, and the IS 383 standard that covers it.',
 'h1': 'What is M-Sand, and how does it compare with river sand?',
 'lead': 'Manufactured sand has replaced river sand on most Indian construction sites. Here is what it is, how a plant makes it, and what to check for quality.',
 'category': 'Technical Guides',
 'keyword': 'what is m sand',
 'answer': 'M-Sand (manufactured sand) is fine aggregate made by crushing hard rock, usually in a VSI crusher, then screening and often washing it to the grading needed for concrete or plaster. Unlike river sand it is produced to order, so its grading and supply can be controlled. In India, IS 383:2016 covers manufactured sand as a fine aggregate for concrete.',
 'relatedProducts': ['vsi-crusher-m-sand', 'sand-washing-machine', 'dewatering-screen', 'vibrating-screen-manufacturer', 'fine-sand-recycling-machine'],
 'relatedProjects': ['project-150-tph-crushing-plant'],
 'tags': ['msand', 'vsi', 'washing'],
 'faqs': [
  {'q': 'Is M-Sand allowed in concrete in India?', 'a': 'Yes. IS 383:2016, the Bureau of Indian Standards specification for coarse and fine aggregates for concrete, includes manufactured sand. Always test the sand against your project specification.'},
  {'q': 'Which machine makes M-Sand?', 'a': 'A vertical shaft impactor (VSI) crusher is the usual machine, because its rock-on-rock or rock-on-anvil action produces cubical particles. It is followed by a screen and, where fines must be reduced, a sand washer.'},
  {'q': 'Why is M-Sand washed?', 'a': 'Washing removes excess very fine dust (material finer than 75 microns) and clay, which affect water demand and strength in concrete. A dewatering screen then reduces moisture so the sand can be stockpiled and sold quickly.'},
  {'q': 'What is the difference between M-Sand and P-Sand?', 'a': 'Both are manufactured sand. In the trade, P-Sand usually refers to a finer grade screened for plastering, while M-Sand for concrete is coarser.'},
 ],
}, '''
**M-Sand**, short for manufactured sand, is fine aggregate produced by crushing hard rock such as granite or basalt and then shaping, screening and usually washing it. It is used in place of river sand in concrete, mortar and plaster.

## Why M-Sand replaced river sand

River sand is extracted from riverbeds, and supply depends on mining restrictions, seasons and transport distance. Many states have tightened river sand mining, which pushed builders and ready-mix plants towards manufactured sand. M-Sand is produced in a plant, so a producer can control grading and keep supply steady through the year.

## M-Sand vs river sand at a glance

| Property | M-Sand | River sand |
|---|---|---|
| Source | Crushed hard rock | Natural riverbed deposits |
| Particle shape | Cubical and angular when made with a VSI | Rounded, smooth |
| Grading control | Set by the plant's screens | Depends on the deposit |
| Silt and clay | Controlled by washing | Varies, can contain silt and organic matter |
| Supply | Year-round from a plant | Seasonal and subject to mining rules |

## How an M-Sand plant works

1. **Primary crushing.** A [jaw crusher](/jaw-crusher-manufacturer) reduces quarry rock to a manageable size.
2. **Secondary crushing.** A [cone crusher](/cone-crusher-manufacturer) or impact crusher reduces it further.
3. **Shaping.** A [VSI crusher](/vsi-crusher-m-sand) breaks the rock into cubical sand-sized particles. This is the step that makes good M-Sand.
4. **Screening.** A [vibrating screen](/vibrating-screen-manufacturer) separates sand from oversize, which returns to the VSI.
5. **Washing.** A [sand washing machine](/sand-washing-machine) removes excess fines and clay.
6. **Dewatering and fines recovery.** A [dewatering screen](/dewatering-screen) drains water so the sand can be dispatched sooner, and a [fine sand recycling machine](/fine-sand-recycling-machine) recovers useful fines from wash water.

Our [150 TPH crushing, screening and washing plant](/project-150-tph-crushing-plant) is an example of this flow in operation.

## The Indian standard: IS 383:2016

IS 383:2016 is the Bureau of Indian Standards specification for coarse and fine aggregates for concrete. It covers manufactured sand alongside natural sand, defines grading zones for fine aggregate, and sets limits on deleterious materials and on material finer than 75 microns. If you sell to ready-mix plants or government projects, test your sand against the current edition of the standard and your customer's specification.

## Quality checks before you buy or sell M-Sand

- **Grading**: sieve analysis should fall in the zone your mix design needs.
- **Fines content**: too much very fine dust raises water demand. Washing controls this.
- **Particle shape**: cubical particles give better workability than flaky ones.
- **Moisture**: check moisture at the time of dispatch, especially for washed sand.

## Planning an M-Sand plant

The key decisions are rock type, target sand output, whether you need washed sand, and water availability. Read our [M-Sand plant price guide](/blogs/m-sand-plant-price-guide) and the [VSI vs HSI comparison](/blogs/vsi-vs-hsi-crusher), then [share your requirement](/contact) for a configuration and price.
''')

write('pulverizer-machine-guide', {
 'title': 'Pulverizer Machine: Types, Uses & Price in India | SREW Projects',
 'description': 'How a pulverizer machine works, where it is used (spices, minerals, glass), what to check before buying, and SREW Projects published price for a 1–5 TPH pulverizing plant.',
 'h1': 'Pulverizer machine guide: how it works, uses and price',
 'lead': 'A pulverizer turns coarse material into fine powder. This guide explains the main parts, the common applications and how to size one for your output.',
 'category': 'Technical Guides',
 'keyword': 'pulverizer machine',
 'answer': 'A pulverizer machine grinds material into fine powder, typically using a high-speed hammer mill, with a cyclone and bag filter to collect the product and control dust. SREW Projects builds MS pulverizing plants for 1–5 TPH at 100–325 mesh, published from ₹7,50,000 + GST ex-works Hyderabad.',
 'relatedProducts': ['pulverizer-machine', 'glass-crusher-machine', 'hammer-crusher-manufacturer'],
 'relatedProjects': ['project-mirchi-pulverizer', 'project-glass-pulverizer', 'project-glass-crusher'],
 'tags': ['pulverizer', 'glass'],
 'faqs': [
  {'q': 'What is the price of a pulverizer machine?', 'a': 'Our MS pulverizing plant for 1–5 TPH is published starting from ₹7,50,000 + GST (₹8,85,000 incl. 18% GST), ex-works Hyderabad. The final price depends on capacity, mesh size and the material.'},
  {'q': 'What fineness can a pulverizer achieve?', 'a': 'Our published pulverizing plant configuration covers 100 to 325 mesh. The achievable fineness depends on the material and the mill and classifier setup.'},
  {'q': 'Can one pulverizer grind both spices and minerals?', 'a': 'It is not recommended. Food products need hygienic construction and dedicated lines, while minerals and glass are abrasive and need wear-resistant parts.'},
  {'q': 'Why is a bag filter needed?', 'a': 'Fine powder becomes airborne. A cyclone separates most of the product and a bag filter captures the remaining fine dust, which protects workers and reduces product loss.'},
 ],
}, '''
A **pulverizer machine** reduces dry, friable or brittle material to a fine powder. Industries use pulverizers for spices such as chilli, for minerals and for recycled glass.

## How a pulverizer works

Most industrial pulverizers are built around a **hammer mill**:

1. **Feeding.** Material enters a grinding chamber at a controlled rate.
2. **Grinding.** Hammers on a high-speed rotor strike the material against liners until it is fine enough to pass.
3. **Air conveying.** A fan carries the powder out of the mill.
4. **Collection.** A **cyclone** separates most of the powder, and a **bag filter** captures the finest dust before air is released.

Our [mirchi pulverizer](/project-mirchi-pulverizer) project shows this layout: a hammer mill with a cyclone and a bag filter piped together on a fabricated frame. The [dual-line glass pulverizer plant](/project-glass-pulverizer) uses the same principle with cyclones and filter housings for each line.

## Common applications

- **Spices and food products** such as chilli, where dedicated, easy-to-clean lines are needed.
- **Minerals** that are ground to a specified mesh for industrial use.
- **Glass recycling**, where a [glass crusher](/glass-crusher-machine) first breaks bottles and cullet and a pulverizer then grinds it to powder.

## Specifications to decide before buying

| Decision | Why it matters |
|---|---|
| Output (TPH) | Sets mill size and motor power |
| Target mesh | Finer powder lowers output for the same mill |
| Material | Abrasive material needs harder wear parts; food needs hygienic design |
| Moisture | Wet feed can clog the mill; drying may be needed first |
| Dust control | Cyclone and bag filter sizing |

## SREW pulverizing plant

Our [pulverizer machine](/pulverizer-machine) range is published as an MS pulverizing plant for **1–5 TPH** at **100–325 mesh**, with a 30–60 HP mill, cyclone and bag filter, **starting from ₹7,50,000 + GST** ex-works Hyderabad. Tell us the material and mesh you need and we will confirm the configuration.

## Related machines

For coarse size reduction before pulverizing, see the [hammer crusher](/hammer-crusher-manufacturer). For glass recycling lines, see the [glass crusher machine](/glass-crusher-machine) and the [glass crusher project](/project-glass-crusher).
''')
print('ok')
