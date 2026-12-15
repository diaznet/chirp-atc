"""
Filename: build_site.py
Description: Generate the GitHub Pages download site from areas.yaml and the
CSVs build_all.py already wrote to a dist directory.

Only datasets whose CSV actually exists in the dist directory are listed, so
the site never links to a file build_all.py skipped for having no
frequencies. Every link points at a release's stable "latest" download URL,
never at a specific AIRAC tag, so the site never needs rebuilding just
because a new cycle was published.

Two page types per language: index.html lists every country and area as
plain HTML, map.html renders them with Leaflet on an OpenStreetMap
background (site/countries.geojson, site/vendor/leaflet/). The map fetches
data.json and countries.geojson at runtime instead of embedding them, so the
heavier files are shared across all three languages rather than tripled.
"""

import argparse
import csv
import html
import json
import shutil
from pathlib import Path
from typing import get_args

import yaml

from build_all import AREA_TYPES, area_suffix
from chirp_model import csv_filename
from openaip_frequencies.openaipfrequencies import OpenAIPFrequencies

SITE_DIR = Path(__file__).resolve().parent / 'site'
LANGUAGES = ('en', 'fr', 'de')
ALL_TYPES = get_args(OpenAIPFrequencies.get_supported_types())
RELEASE_BASE_URL = 'https://github.com/diaznet/chirp-atc/releases/latest/download'
RELEASE_TAG_URL = 'https://github.com/diaznet/chirp-atc/releases/tag'


def load_i18n() -> dict:
    """{lang: strings} for every supported language."""
    return {lang: json.loads((SITE_DIR / 'i18n' / '{}.json'.format(lang)).read_text(encoding='utf-8'))
            for lang in LANGUAGES}


def count_channels(path: Path) -> int:
    """Number of data rows in a CHIRP CSV (every row but the header is one channel)."""
    with open(path, encoding='utf-8', newline='') as file:
        return sum(1 for _ in csv.reader(file)) - 1


def country_datasets(country_code: str, suffix: str, dist_dir: Path) -> list:
    """
    [{'type', 'filename', 'channels'}] for a country or area (suffix '' for
    the country-wide list), limited to files that exist in dist_dir. Areas
    only ever get AREA_TYPES; every other type is country-wide only.
    """
    datasets = []
    for type_ in (ALL_TYPES if not suffix else AREA_TYPES):
        filename = csv_filename(country_code, type_, suffix)
        path = dist_dir / filename
        if path.exists():
            datasets.append({'type': type_, 'filename': filename, 'channels': count_channels(path)})
    return datasets


def build_data(areas_file: Path, dist_dir: Path) -> list:
    """Per-country download data, ready for both the site and data.json."""
    with open(areas_file, encoding='utf-8') as file:
        countries = yaml.safe_load(file)['countries']

    result = []
    for country in sorted(countries, key=lambda c: c['country_code']):
        code = country['country_code']
        areas = []
        for area in sorted(country.get('areas', []), key=lambda a: a['name']):
            datasets = country_datasets(code, area_suffix(area), dist_dir)
            if not datasets:
                continue
            areas.append({
                'name': area['name'],
                'reference_city': area.get('reference_city', area['name']),
                'latitude': float(area['latitude']),
                'longitude': float(area['longitude']),
                'radius_km': float(area['radius']),
                'datasets': datasets,
            })
        result.append({'code': code, 'datasets': country_datasets(code, '', dist_dir), 'areas': areas})
    return result


def channel_label(n: int, i18n: dict) -> str:
    """'1 channel' or 'N channels', in the page's language."""
    word = i18n['channel_singular'] if n == 1 else i18n['channel_plural']
    return '{} {}'.format(n, word)


def dataset_link(dataset: dict, i18n: dict) -> str:
    url = '{}/{}'.format(RELEASE_BASE_URL, dataset['filename'])
    label = i18n[dataset['type']]
    return '<a href="{}">{}</a> <span class="channels">&middot; {}</span>'.format(
        html.escape(url), html.escape(label), channel_label(dataset['channels'], i18n))


def visible_countries(countries: list) -> list:
    """Countries with at least one dataset or area to show (always all of them, in practice)."""
    return [c for c in countries if c['datasets'] or c['areas']]


def render_quick_links(countries: list, i18n: dict) -> str:
    """Jump links to each country's tile by its code, e.g. 'AT | BE | CH'."""
    links = ['<a href="#{0}">{0}</a>'.format(c['code']) for c in visible_countries(countries)]
    return '<nav class="quick-links" aria-label="{}">{}</nav>'.format(
        html.escape(i18n['jump_to_country']), ' | '.join(links))


def render_tile(country: dict, i18n: dict, base_path: str) -> str:
    code = country['code']
    name = i18n['countries'][code]
    flag_src = '{}/flags/{}.svg'.format(base_path, code.lower())
    lines = [
        '    <section class="tile" id="{}">'.format(code),
        '      <h2><img class="flag" src="{}" alt=""> {} <span class="code">{}</span></h2>'.format(
            html.escape(flag_src), html.escape(name), code),
    ]
    if country['datasets']:
        lines.append('      <ul>')
        lines += ['        <li>{}</li>'.format(dataset_link(ds, i18n)) for ds in country['datasets']]
        lines.append('      </ul>')
    if country['areas']:
        lines.append('      <details>')
        lines.append('        <summary>{}</summary>'.format(html.escape(i18n['areas_heading'])))
        lines.append('        <ul class="areas">')
        for area in country['areas']:
            lines.append('          <li><span class="area-name">{}</span> <span class="ref-city">({})</span>'.format(
                html.escape(area['name']), html.escape(area['reference_city'])))
            lines.append('            <ul>')
            lines += ['              <li>{}</li>'.format(dataset_link(ds, i18n)) for ds in area['datasets']]
            lines.append('            </ul>')
            lines.append('          </li>')
        lines.append('        </ul>')
        lines.append('      </details>')
    lines.append('    </section>')
    return '\n'.join(lines)


def lang_url(lang: str, base_path: str, page: str = '') -> str:
    """URL of a given page ('' for the list page, 'map.html' for the map) in a language."""
    root = base_path + '/' if lang == 'en' else '{}/{}/'.format(base_path, lang)
    return root + page


def render_cycle_badge(i18n: dict, release_tag: str) -> str:
    url = '{}/{}'.format(RELEASE_TAG_URL, release_tag)
    return '<p class="cycle-badge">{} <a href="{}">{}</a></p>'.format(
        html.escape(i18n['cycle_label']), html.escape(url), html.escape(release_tag))


def render_nav(current_lang: str, i18n_by_lang: dict, base_path: str, page: str = '') -> str:
    items = []
    for lang in LANGUAGES:
        label = html.escape(i18n_by_lang[lang]['nav_langs'][lang])
        if lang == current_lang:
            items.append('<strong>{}</strong>'.format(label))
        else:
            items.append('<a href="{}">{}</a>'.format(html.escape(lang_url(lang, base_path, page)), label))
    return ' | '.join(items)


def render_index_html(countries: list, i18n: dict, i18n_by_lang: dict, base_path: str, release_tag: str) -> str:
    tiles = '\n'.join(render_tile(c, i18n, base_path) for c in visible_countries(countries))
    return """<!doctype html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{base_path}/style.css">
</head>
<body>
<header>
  <div class="top-links">
    <nav class="lang-switch">{nav}</nav>
    <a href="https://github.com/diaznet/chirp-atc">{back}</a>
  </div>
  <h1>{heading}</h1>
  {cycle_badge}
  <p class="intro">{intro}</p>
  <p class="page-switch"><a href="{map_url}">{switch_to_map}</a></p>
  {quick_links}
</header>
<main>
  <div class="grid">
{tiles}
  </div>
</main>
<footer>
  <p>{footer}</p>
</footer>
</body>
</html>
""".format(
        html_lang=i18n['html_lang'],
        title=html.escape(i18n['page_title']),
        base_path=base_path,
        nav=render_nav(i18n['lang'], i18n_by_lang, base_path),
        back=html.escape(i18n['back_to_project']),
        heading=html.escape(i18n['heading']),
        quick_links=render_quick_links(countries, i18n),
        cycle_badge=render_cycle_badge(i18n, release_tag),
        intro=html.escape(i18n['intro']),
        map_url=html.escape(lang_url(i18n['lang'], base_path, 'map.html')),
        switch_to_map=html.escape(i18n['switch_to_map']),
        tiles=tiles,
        footer=html.escape(i18n['footer'].format(tag=release_tag)),
    )


def render_map_html(i18n: dict, i18n_by_lang: dict, base_path: str, release_tag: str) -> str:
    """
    The map page's static shell. It fetches data.json and countries.geojson at
    runtime (shared, unchanged across languages) and renders markers/popups
    with the small per-language dict embedded below, so no per-language copy
    of the heavier files is needed.
    """
    client_i18n = json.dumps({
        key: i18n[key] for key in (('countries', 'channel_singular', 'channel_plural',
                                    'whole_country', 'toggle_circles', 'toggle_pins') + ALL_TYPES)
    })
    return """<!doctype html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{base_path}/vendor/leaflet/leaflet.css">
<link rel="stylesheet" href="{base_path}/style.css">
</head>
<body>
<header>
  <div class="top-links">
    <nav class="lang-switch">{nav}</nav>
    <a href="https://github.com/diaznet/chirp-atc">{back}</a>
  </div>
  <h1>{heading}</h1>
  {cycle_badge}
  <p class="intro">{intro}</p>
  <p class="page-switch"><a href="{list_url}">{switch_to_list}</a></p>
</header>
<main>
  <div id="map"></div>
</main>
<footer>
  <p>{footer}</p>
</footer>
<script src="{base_path}/vendor/leaflet/leaflet.js"></script>
<script>
(function () {{
  var BASE_PATH = {base_path_json};
  var RELEASE_BASE_URL = {release_base_url_json};
  var I18N = {client_i18n};

  // A plain L.icon(), not L.Icon.Default: the default class tries to detect its
  // own image folder from leaflet.css's computed style, which under a project
  // Pages site resolves to the wrong, doubled-up path.
  var areaIcon = L.icon({{
    iconUrl: BASE_PATH + '/vendor/leaflet/images/marker-icon.png',
    iconRetinaUrl: BASE_PATH + '/vendor/leaflet/images/marker-icon-2x.png',
    shadowUrl: BASE_PATH + '/vendor/leaflet/images/marker-shadow.png',
    iconSize: [25, 41], iconAnchor: [12, 41],
    popupAnchor: [1, -34], tooltipAnchor: [16, -28], shadowSize: [41, 41]
  }});

  function channelLabel(n) {{
    return n + ' ' + (n === 1 ? I18N.channel_singular : I18N.channel_plural);
  }}

  function datasetListHtml(datasets) {{
    return '<ul>' + datasets.map(function (ds) {{
      var label = I18N[ds.type] || ds.type;
      var url = RELEASE_BASE_URL + '/' + ds.filename;
      return '<li><a href="' + url + '">' + label + '</a> &middot; ' + channelLabel(ds.channels) + '</li>';
    }}).join('') + '</ul>';
  }}

  function countryPopupHtml(country) {{
    var name = I18N.countries[country.code] || country.code;
    return '<strong>' + name + '</strong> (' + I18N.whole_country + ')' + datasetListHtml(country.datasets);
  }}

  function areaPopupHtml(area) {{
    return '<strong>' + area.name + '</strong> (' + area.reference_city + ')' + datasetListHtml(area.datasets);
  }}

  var CIRCLE_STYLE = {{ color: '#d6336c', weight: 1, fillOpacity: 0.05 }};
  var CIRCLE_HOVER_STYLE = {{ color: '#d6336c', weight: 3, fillOpacity: 0.3 }};

  var map = L.map('map', {{ minZoom: 3, maxZoom: 19 }}).setView([50, 9], 4);
  L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }}).addTo(map);

  // Both on by default; the toggle control below can hide either independently.
  var circleGroup = L.layerGroup().addTo(map);
  var pinGroup = L.layerGroup().addTo(map);

  function addLayerToggle(div, group, label) {{
    var labelEl = L.DomUtil.create('label', '', div);
    var checkbox = L.DomUtil.create('input', '', labelEl);
    checkbox.type = 'checkbox';
    checkbox.checked = true;
    labelEl.appendChild(document.createTextNode(' ' + label));
    checkbox.addEventListener('change', function () {{
      if (checkbox.checked) {{ map.addLayer(group); }} else {{ map.removeLayer(group); }}
    }});
  }}

  var ToggleLayersControl = L.Control.extend({{
    options: {{ position: 'topright' }},
    onAdd: function () {{
      var div = L.DomUtil.create('div', 'leaflet-bar map-toggle');
      addLayerToggle(div, circleGroup, I18N.toggle_circles);
      addLayerToggle(div, pinGroup, I18N.toggle_pins);
      L.DomEvent.disableClickPropagation(div);
      return div;
    }}
  }});
  map.addControl(new ToggleLayersControl());

  Promise.all([
    fetch(BASE_PATH + '/data.json').then(function (r) {{ return r.json(); }}),
    fetch(BASE_PATH + '/countries.geojson').then(function (r) {{ return r.json(); }})
  ]).then(function (results) {{
    var data = results[0], borders = results[1];
    var countriesByCode = {{}};
    data.countries.forEach(function (c) {{ countriesByCode[c.code] = c; }});

    L.geoJSON(borders, {{
      style: {{ color: '#555', weight: 1, fillColor: '#3388ff', fillOpacity: 0.08 }},
      onEachFeature: function (feature, layer) {{
        var country = countriesByCode[feature.properties.code];
        if (!country) return;
        layer.on('mouseover', function () {{ layer.setStyle({{ fillOpacity: 0.35 }}); }});
        layer.on('mouseout', function () {{ layer.setStyle({{ fillOpacity: 0.08 }}); }});
        layer.on('click', function (e) {{
          L.popup().setLatLng(e.latlng).setContent(countryPopupHtml(country)).openOn(map);
        }});
      }}
    }}).addTo(map);

    data.countries.forEach(function (country) {{
      country.areas.forEach(function (area) {{
        var circle = L.circle([area.latitude, area.longitude], Object.assign(
          {{ radius: area.radius_km * 1000, interactive: false }}, CIRCLE_STYLE));
        circleGroup.addLayer(circle);
        L.marker([area.latitude, area.longitude], {{ icon: areaIcon }})
          .bindTooltip(area.name)
          .bindPopup(areaPopupHtml(area))
          .on('mouseover', function () {{ circle.setStyle(CIRCLE_HOVER_STYLE); circle.bringToFront(); }})
          .on('mouseout', function () {{ circle.setStyle(CIRCLE_STYLE); }})
          .addTo(pinGroup);
      }});
    }});
  }});
}})();
</script>
</body>
</html>
""".format(
        html_lang=i18n['html_lang'],
        title=html.escape(i18n['map_page_title']),
        base_path=base_path,
        nav=render_nav(i18n['lang'], i18n_by_lang, base_path, 'map.html'),
        back=html.escape(i18n['back_to_project']),
        heading=html.escape(i18n['map_heading']),
        cycle_badge=render_cycle_badge(i18n, release_tag),
        intro=html.escape(i18n['map_intro']),
        list_url=html.escape(lang_url(i18n['lang'], base_path)),
        switch_to_list=html.escape(i18n['switch_to_list']),
        footer=html.escape(i18n['footer'].format(tag=release_tag)),
        base_path_json=json.dumps(base_path),
        release_base_url_json=json.dumps(RELEASE_BASE_URL),
        client_i18n=client_i18n,
    )


def build_site(areas_file: Path, dist_dir: Path, output_dir: Path, base_path: str = '', release_tag: str = 'latest') -> None:
    """Write the full site (one index.html per language, data.json, flags, style.css) to output_dir."""
    i18n_by_lang = load_i18n()
    countries = build_data(areas_file, dist_dir)

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SITE_DIR / 'flags', output_dir / 'flags', dirs_exist_ok=True,
                     ignore=shutil.ignore_patterns('LICENSE'))
    shutil.copy(SITE_DIR / 'flags' / 'LICENSE', output_dir / 'flags' / 'LICENSE')
    shutil.copy(SITE_DIR / 'style.css', output_dir / 'style.css')
    shutil.copy(SITE_DIR / 'countries.geojson', output_dir / 'countries.geojson')
    shutil.copytree(SITE_DIR / 'vendor', output_dir / 'vendor', dirs_exist_ok=True)
    (output_dir / 'data.json').write_text(
        json.dumps({'release_tag': release_tag, 'countries': countries}, indent=2), encoding='utf-8')

    for lang, i18n in i18n_by_lang.items():
        page_dir = output_dir if lang == 'en' else output_dir / lang
        page_dir.mkdir(exist_ok=True)
        (page_dir / 'index.html').write_text(
            render_index_html(countries, i18n, i18n_by_lang, base_path, release_tag), encoding='utf-8')
        (page_dir / 'map.html').write_text(
            render_map_html(i18n, i18n_by_lang, base_path, release_tag), encoding='utf-8')


def main() -> None:
    parser = argparse.ArgumentParser(description='Build the GitHub Pages download site from areas.yaml and a dist directory.')
    parser.add_argument('--areas', type=Path, default=Path('areas.yaml'), help='Areas definition file.')
    parser.add_argument('--dist', type=Path, default=Path('dist'),
                        help='Directory of already-built CSVs, as written by build_all.py.')
    parser.add_argument('--output-dir', type=Path, default=Path('_site'), help='Directory for the generated site.')
    parser.add_argument('--base-path', default='',
                        help="Site root path, e.g. '/chirp-atc' when served from a GitHub Pages project site.")
    parser.add_argument('--release-tag', default='latest', help='AIRAC tag shown in the footer.')
    args = parser.parse_args()

    build_site(args.areas, args.dist, args.output_dir, args.base_path.rstrip('/'), args.release_tag)
    print('Site written to {}'.format(args.output_dir))


if __name__ == '__main__':
    main()
