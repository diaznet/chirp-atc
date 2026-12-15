"""
One-off: filter Natural Earth's 50m admin-0 countries (public domain) down to
the countries this project covers, dropping overseas/Arctic exclaves far from
mainland Europe (French Guiana, Mayotte, Reunion, Martinique/Guadeloupe, the
Dutch Caribbean, Svalbard) while keeping the Canaries, Azores, Madeira, the
Balearics, Corsica/Sardinia/Sicily/Shetland and the Greek islands, which all
sit inside this box. Jan Mayen (Norway, ~71N 9W) is borderline and kept: it's
genuinely Norwegian territory, not an unrelated overseas exclave, and its one
small polygon does no harm. Coordinates are rounded to 4 decimals (~11 m),
far finer than this map needs, to shrink the file.
Not part of the normal build: re-run by hand only if the source improves, or
a new country needs adding. Re-download the source first:
  curl -L -o /tmp/ne_50m.geojson \
    https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
then point SOURCE below at it and run from the repo root.
"""
import json

SOURCE = '/tmp/ne_50m.geojson'

CODES = {'AL', 'AT', 'BA', 'BE', 'BG', 'CH', 'CY', 'CZ', 'DE', 'DK', 'EE', 'ES',
         'FI', 'FR', 'GB', 'GR', 'HR', 'HU', 'IE', 'IS', 'IT', 'LT', 'LU', 'LV',
         'MD', 'MK', 'MT', 'NL', 'NO', 'PL', 'PT', 'RO', 'RS', 'SE', 'SI', 'SK'}
LON_MIN, LON_MAX, LAT_MIN, LAT_MAX = -32, 40, 27, 72


def in_box(lon, lat):
    return LON_MIN <= lon <= LON_MAX and LAT_MIN <= lat <= LAT_MAX


def round_ring(ring):
    return [[round(lon, 4), round(lat, 4)] for lon, lat in ring]


def round_polygon(polygon):
    return [round_ring(ring) for ring in polygon]


data = json.load(open(SOURCE, encoding='utf-8'))

features = []
for f in data['features']:
    props = f['properties']
    code = props.get('ISO_A2_EH') or props.get('ISO_A2')
    if code not in CODES:
        continue
    geom = f['geometry']
    polygons = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    kept = [round_polygon(p) for p in polygons if in_box(*p[0][0])]
    assert kept, "{} has no polygon left inside the box".format(code)
    new_geom = {'type': 'Polygon', 'coordinates': kept[0]} if len(kept) == 1 \
        else {'type': 'MultiPolygon', 'coordinates': kept}
    features.append({'type': 'Feature', 'properties': {'code': code}, 'geometry': new_geom})

missing = CODES - {f['properties']['code'] for f in features}
assert not missing, 'not found in source: {}'.format(missing)

out = {'type': 'FeatureCollection', 'features': sorted(features, key=lambda f: f['properties']['code'])}
with open('site/countries.geojson', 'w', encoding='utf-8') as file:
    json.dump(out, file, separators=(',', ':'))

print('wrote site/countries.geojson: {} countries, {} bytes'.format(
    len(features), len(json.dumps(out))))
