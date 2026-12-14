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


# --------------------------------------------------------------- completeness

@pytest.mark.parametrize("code", REAL_CODES)
def test_every_country_has_a_name_in_every_language(code):
    for lang in build_site.LANGUAGES:
        assert code in I18N[lang]['countries'], "{} missing from site/i18n/{}.json".format(code, lang)


@pytest.mark.parametrize("code", REAL_CODES)
def test_every_country_has_a_flag(code):
    flag = REPO / 'site' / 'flags' / '{}.svg'.format(code.lower())
    assert flag.exists(), "no flag for {}: expected {}".format(code, flag)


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
    for lang in ('fr', 'de'):
        assert (output / lang / 'index.html').exists()
    assert (output / 'data.json').exists()
    assert (output / 'style.css').exists()
    assert (output / 'flags' / 'at.svg').exists()
    assert (output / 'flags' / 'ch.svg').exists()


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
