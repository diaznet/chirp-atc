"""
Tests for build_site.py: the completeness checks run against the real
areas.yaml and site/i18n/ (no network, no dist/ needed), the structural
checks run against a small synthetic fixture so they stay fast and
deterministic.
"""
import csv
import json
from pathlib import Path

import pytest
import yaml

import build_site

REPO = Path(__file__).resolve().parent.parent
AREAS = yaml.safe_load((REPO / 'areas.yaml').read_text(encoding='utf-8'))['countries']
I18N = {lang: json.loads((REPO / 'site' / 'i18n' / '{}.json'.format(lang)).read_text(encoding='utf-8'))
        for lang in build_site.LANGUAGES}
REAL_CODES = [c['country_code'] for c in AREAS]
BORDERS = json.loads((REPO / 'site' / 'countries.geojson').read_text(encoding='utf-8'))


# --------------------------------------------------------------- completeness

@pytest.mark.parametrize("code", REAL_CODES)
def test_every_country_has_a_name_in_every_language(code):
    for lang in build_site.LANGUAGES:
        assert code in I18N[lang]['countries'], "{} missing from site/i18n/{}.json".format(code, lang)


@pytest.mark.parametrize("type_", build_site.ALL_TYPES)
def test_every_collection_has_a_label_in_every_language(type_):
    for lang in build_site.LANGUAGES:
        assert type_ in I18N[lang], "{} missing from site/i18n/{}.json".format(type_, lang)


@pytest.mark.parametrize("code", REAL_CODES)
def test_every_country_has_a_flag(code):
    flag = REPO / 'site' / 'flags' / '{}.svg'.format(code.lower())
    assert flag.exists(), "no flag for {}: expected {}".format(code, flag)


@pytest.mark.parametrize("code", REAL_CODES)
def test_every_country_has_a_border_shape(code):
    codes = {f['properties']['code'] for f in BORDERS['features']}
    assert code in codes, "{} missing from site/countries.geojson".format(code)


def test_borders_declare_no_extra_countries():
    """A stray feature would be dead weight; a missing one is caught above."""
    codes = {f['properties']['code'] for f in BORDERS['features']}
    assert codes == set(REAL_CODES), "site/countries.geojson vs areas.yaml: {}".format(codes ^ set(REAL_CODES))


@pytest.mark.parametrize("feature", BORDERS['features'], ids=lambda f: f['properties']['code'])
def test_border_shapes_stay_within_europe_and_macaronesia(feature):
    """Catches an overseas territory (French Guiana, Reunion, ...) slipping back in."""
    geom = feature['geometry']
    polygons = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    for polygon in polygons:
        for ring in polygon:
            for lon, lat in ring:
                assert -33 <= lon <= 41, "{}: longitude {} is outside Europe/Macaronesia".format(
                    feature['properties']['code'], lon)
                assert 26 <= lat <= 73, "{}: latitude {} is outside Europe/Macaronesia".format(
                    feature['properties']['code'], lat)


def test_i18n_files_declare_the_same_countries():
    code_sets = {lang: set(I18N[lang]['countries']) for lang in build_site.LANGUAGES}
    en = code_sets['en']
    for lang, codes in code_sets.items():
        assert codes == en, "{} declares {} vs en's {}".format(lang, codes ^ en, en)


def test_i18n_files_have_the_same_keys():
    en_keys = set(I18N['en']) - {'countries'}
    for lang in build_site.LANGUAGES:
        keys = set(I18N[lang]) - {'countries'}
        assert keys == en_keys, "{} has {} vs en's {}".format(lang, keys ^ en_keys, en_keys)


# --------------------------------------------------------------- unit: counting

def write_csv(path: Path, rows: int) -> None:
    with open(path, 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Location', 'Name', 'Frequency'])
        for i in range(rows):
            writer.writerow([i, 'TEST {}'.format(i), '118.000000'])


def test_count_channels(tmp_path):
    path = tmp_path / 'TEST.CSV'
    write_csv(path, 5)
    assert build_site.count_channels(path) == 5


def test_count_channels_header_only(tmp_path):
    path = tmp_path / 'EMPTY.CSV'
    write_csv(path, 0)
    assert build_site.count_channels(path) == 0


def test_country_datasets_skips_missing_files(tmp_path):
    write_csv(tmp_path / 'XX_AIRPORTS.CSV', 3)
    # No XX_AIRSPACES.CSV: build_all.py skips a type with zero frequencies.
    datasets = build_site.country_datasets('XX', '', tmp_path)
    assert [d['type'] for d in datasets] == ['airports']
    assert datasets[0] == {'type': 'airports', 'filename': 'XX_AIRPORTS.CSV', 'channels': 3}


def test_country_datasets_country_wide_includes_every_collection(tmp_path):
    write_csv(tmp_path / 'XX_AIRPORTS.CSV', 1)
    write_csv(tmp_path / 'XX_MILITARY_AERODROMES.CSV', 2)
    write_csv(tmp_path / 'XX_CIVIL_HELIPORTS.CSV', 3)
    datasets = build_site.country_datasets('XX', '', tmp_path)
    assert {d['type'] for d in datasets} == {'airports', 'military_aerodromes', 'civil_heliports'}


def test_country_datasets_area_ignores_non_area_collections(tmp_path):
    """Even if a military-aerodromes file existed for an area, the site must not list it:
    build_all.py never generates one, so the filename it would use doesn't exist anyway,
    but this also guards against country_datasets() widening what it looks for per-area."""
    write_csv(tmp_path / 'XX_AIRPORTS_ZONE.CSV', 1)
    write_csv(tmp_path / 'XX_MILITARY_AERODROMES_ZONE.CSV', 2)
    datasets = build_site.country_datasets('XX', '_Zone', tmp_path)
    assert {d['type'] for d in datasets} == {'airports'}


def test_channel_label_singular_and_plural():
    assert build_site.channel_label(1, I18N['en']) == '1 channel'
    assert build_site.channel_label(2, I18N['en']) == '2 channels'
    assert build_site.channel_label(1, I18N['fr']) == '1 canal'
    assert build_site.channel_label(2, I18N['fr']) == '2 canaux'


# --------------------------------------------------------------- build_data / build_site

@pytest.fixture
def fixture_areas(tmp_path):
    """A 2-country areas.yaml: AT (no areas) and CH (one area with data, one without)."""
    areas_file = tmp_path / 'areas.yaml'
    areas_file.write_text("""---
countries:
  - name: "Austria"
    country_code: "AT"
  - name: "Switzerland"
    country_code: "CH"
    areas:
      - name: "Has-Data"
        reference_city: "Geneva"
        latitude: 46.2
        longitude: 6.1
        radius: 50
      - name: "No-Data"
        reference_city: "Nowhere"
        latitude: 0
        longitude: 0
        radius: 1
""", encoding='utf-8')
    return areas_file


@pytest.fixture
def fixture_dist(tmp_path):
    dist = tmp_path / 'dist'
    dist.mkdir()
    write_csv(dist / 'AT_AIRPORTS.CSV', 71)
    write_csv(dist / 'AT_AIRSPACES.CSV', 10)
    write_csv(dist / 'CH_AIRPORTS.CSV', 101)
    write_csv(dist / 'CH_AIRPORTS_HAS-DATA.CSV', 8)
    write_csv(dist / 'CH_AIRSPACES_HAS-DATA.CSV', 4)
    # CH_AIRSPACES.CSV and both No-Data files are deliberately absent, as
    # build_all.py would leave them when a list has zero frequencies.
    return dist


def test_build_data_only_lists_existing_files(fixture_areas, fixture_dist):
    countries = build_site.build_data(fixture_areas, fixture_dist)
    by_code = {c['code']: c for c in countries}

    assert sorted(by_code) == ['AT', 'CH']
    assert {d['type'] for d in by_code['AT']['datasets']} == {'airports', 'airspaces'}
    assert {d['type'] for d in by_code['CH']['datasets']} == {'airports'}

    ch_areas = {a['name']: a for a in by_code['CH']['areas']}
    assert list(ch_areas) == ['Has-Data'], "No-Data must be omitted: build_all.py never wrote its files"
    assert {d['type'] for d in ch_areas['Has-Data']['datasets']} == {'airports', 'airspaces'}
    assert ch_areas['Has-Data']['latitude'] == 46.2
    assert ch_areas['Has-Data']['radius_km'] == 50.0


def test_build_site_writes_every_language(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, base_path='/chirp-atc', release_tag='airac-9999')

    assert (output / 'index.html').exists()
    assert (output / 'map.html').exists()
    for lang in ('fr', 'de'):
        assert (output / lang / 'index.html').exists()
        assert (output / lang / 'map.html').exists()
    assert (output / 'data.json').exists()
    assert (output / 'style.css').exists()
    assert (output / 'countries.geojson').exists()
    assert (output / 'flags' / 'at.svg').exists()
    assert (output / 'flags' / 'ch.svg').exists()
    assert (output / 'vendor' / 'leaflet' / 'leaflet.js').exists()
    assert (output / 'vendor' / 'leaflet' / 'leaflet.css').exists()
    assert (output / 'vendor' / 'leaflet' / 'images' / 'marker-icon.png').exists()


def test_map_pages_reference_shared_data_not_a_per_language_copy(fixture_areas, fixture_dist, tmp_path):
    """Each page fetches data.json/countries.geojson via one BASE_PATH variable, not a baked-in URL."""
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, base_path='/chirp-atc', release_tag='airac-9999')
    for page in (output / 'map.html', output / 'fr' / 'map.html', output / 'de' / 'map.html'):
        text = page.read_text(encoding='utf-8')
        assert 'var BASE_PATH = "/chirp-atc";' in text
        assert "fetch(BASE_PATH + '/data.json')" in text
        assert "fetch(BASE_PATH + '/countries.geojson')" in text
        assert 'src="/chirp-atc/vendor/leaflet/leaflet.js"' in text


def test_map_page_does_not_rely_on_leaflets_icon_path_autodetection(fixture_areas, fixture_dist, tmp_path):
    """
    L.Icon.Default auto-detects its image folder from leaflet.css's computed
    style, which resolves against leaflet.css's own URL and breaks once
    marker-icon.png is also referenced with an explicit base path (observed:
    a doubled .../images//vendor/leaflet/images/marker-icon.png 404). A plain
    L.icon() with an explicit iconUrl sidesteps the auto-detection entirely.
    """
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, base_path='/chirp-atc', release_tag='airac-9999')
    text = (output / 'map.html').read_text(encoding='utf-8')
    assert 'L.Icon.Default.mergeOptions' not in text
    assert "L.icon({" in text
    assert "icon: areaIcon" in text


def test_quick_links_jump_to_each_tile(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, release_tag='airac-9999')
    for page in (output / 'index.html', output / 'fr' / 'index.html', output / 'de' / 'index.html'):
        text = page.read_text(encoding='utf-8')
        for code in ('AT', 'CH'):
            assert 'href="#{}"'.format(code) in text, '{}: no quick link to {}'.format(page, code)
            assert 'id="{}"'.format(code) in text, '{}: quick link to {} has no matching tile'.format(page, code)
    # map.html has no tiles, so it must not carry this nav.
    assert 'quick-links' not in (output / 'map.html').read_text(encoding='utf-8')


def test_map_has_circle_and_pin_toggles_on_by_default(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, release_tag='airac-9999')
    text = (output / 'map.html').read_text(encoding='utf-8')
    assert 'ToggleLayersControl' in text
    assert 'checkbox.checked = true' in text
    assert 'circleGroup' in text
    assert 'pinGroup' in text
    assert 'I18N.toggle_circles' in text
    assert 'I18N.toggle_pins' in text


def test_pin_hover_highlights_its_own_circle_not_the_default_style(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, release_tag='airac-9999')
    text = (output / 'map.html').read_text(encoding='utf-8')
    assert "on('mouseover', function () { circle.setStyle(CIRCLE_HOVER_STYLE)" in text
    assert "on('mouseout', function () { circle.setStyle(CIRCLE_STYLE)" in text
    # Toggling circles off must not remove pins: markers go to their own pinGroup, not circleGroup.
    assert 'circleGroup.addLayer(circle)' in text
    assert 'circleGroup.addLayer(' not in text.replace('circleGroup.addLayer(circle)', '')
    assert '.addTo(pinGroup)' in text


def test_cycle_badge_links_to_the_release(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, release_tag='airac-9999')
    for page in (output / 'index.html', output / 'map.html'):
        text = page.read_text(encoding='utf-8')
        assert build_site.RELEASE_TAG_URL + '/airac-9999' in text
        assert 'airac-9999' in text


def test_pages_link_to_each_other(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, base_path='/chirp-atc', release_tag='airac-9999')
    assert 'href="/chirp-atc/map.html"' in (output / 'index.html').read_text(encoding='utf-8')
    assert 'href="/chirp-atc/"' in (output / 'map.html').read_text(encoding='utf-8')
    # And each language's switch targets that same language, not English.
    assert 'href="/chirp-atc/fr/"' in (output / 'fr' / 'map.html').read_text(encoding='utf-8')


def test_data_json_matches_build_data(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, release_tag='airac-9999')
    data = json.loads((output / 'data.json').read_text(encoding='utf-8'))
    assert data['release_tag'] == 'airac-9999'
    assert [c['code'] for c in data['countries']] == ['AT', 'CH']


def test_generated_pages_link_only_to_real_filenames(fixture_areas, fixture_dist, tmp_path):
    """Every CSV filename printed on a page must be a file build_all.py actually wrote."""
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, base_path='/chirp-atc', release_tag='airac-9999')
    existing = {p.name for p in fixture_dist.glob('*.CSV')}

    for lang_dir in (output, output / 'fr', output / 'de'):
        html_text = (lang_dir / 'index.html').read_text(encoding='utf-8')
        assert 'No-Data' not in html_text, "an area with no generated CSV must not appear on the page"
        for filename in existing:
            assert build_site.RELEASE_BASE_URL + '/' + filename in html_text

    # And nothing links to a filename that isn't one of the real ones.
    import re
    linked = set(re.findall(re.escape(build_site.RELEASE_BASE_URL) + r'/([A-Z0-9_.\-]+\.CSV)',
                            (output / 'index.html').read_text(encoding='utf-8')))
    assert linked == existing


def test_lang_switch_targets_exist_as_directories(fixture_areas, fixture_dist, tmp_path):
    output = tmp_path / '_site'
    build_site.build_site(fixture_areas, fixture_dist, output, base_path='', release_tag='airac-9999')
    assert (output / 'index.html').exists()       # en, target '/'
    assert (output / 'fr' / 'index.html').exists()  # target '/fr/'
    assert (output / 'de' / 'index.html').exists()  # target '/de/'
