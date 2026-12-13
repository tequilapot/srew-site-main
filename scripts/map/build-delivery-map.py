"""Build the dot-matrix map behind the International deliveries section.

Usage: python3 -I scripts/map/build-delivery-map.py COUNTRIES.geojson src/data/deliveries.json public/images/map/srew-delivery-map.svg
COUNTRIES.geojson is Natural Earth 1:50m admin 0 countries (public domain), e.g.
https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
The map window and highlighted countries come from deliveries.json, so the map and the
markers drawn over it in Exports.astro always share one projection.
"""
import json, sys

geo, data, out = sys.argv[1:4]
cfg = json.load(open(data))
m = cfg['map']
LON0, LON1, LAT0, LAT1, W, H = m['lon0'], m['lon1'], m['lat0'], m['lat1'], m['width'], m['height']
STEP = 1.35
SERVED = {c['a3'] for c in cfg['countries']}
HUB = cfg['hub']['a3']


def xy(lon, lat):
    return (lon - LON0) / (LON1 - LON0) * W, (LAT1 - lat) / (LAT1 - LAT0) * H


feats = []
for f in json.load(open(geo))['features']:
    g = f['geometry']
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    rings = []
    for poly in polys:
        for i, ring in enumerate(poly):
            xs = [c[0] for c in ring]; ys = [c[1] for c in ring]
            rings.append((i > 0, ring, min(xs), max(xs), min(ys), max(ys)))
    feats.append((f['properties']['ADM0_A3'], rings))


def inside(ring, x, y):
    c, j = False, len(ring) - 1
    for i in range(len(ring)):
        (xi, yi), (xj, yj) = ring[i][:2], ring[j][:2]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def country(lon, lat):
    for a3, rings in feats:
        hit = False
        for hole, ring, x0, x1, y0, y1 in rings:
            if x0 <= lon <= x1 and y0 <= lat <= y1 and inside(ring, lon, lat):
                hit = False if hole else True
        if hit:
            return a3
    return None


dots = {'land': [], 'served': [], 'hub': []}
lat = LAT1 - STEP / 2
while lat > LAT0:
    lon = LON0 + STEP / 2
    while lon < LON1:
        a3 = country(lon, lat)
        if a3:
            k = 'hub' if a3 == HUB else 'served' if a3 in SERVED else 'land'
            x, y = xy(lon, lat)
            dots[k].append(f'M{x:.1f} {y:.1f}h0')
        lon += STEP
    lat -= STEP

sw = round(W / ((LON1 - LON0) / STEP) * 0.56, 2)
paths = ''.join(f'<path stroke="{col}" d="{"".join(dots[k])}"/>' for k, col in
                (('land', '#c5cfdc'), ('served', '#f5b301'), ('hub', '#f5b301')))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       f'<g fill="none" stroke-linecap="round" stroke-width="{sw}">{paths}</g></svg>\n')
open(out, 'w').write(svg)
print({k: len(v) for k, v in dots.items()})
