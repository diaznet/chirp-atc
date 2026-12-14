"""
Offline checks on areas.yaml. These catch a malformed or colliding area
definition before the build spends time downloading exports.
"""
import collections
from pathlib import Path
from typing import get_args

import pycountry
import pytest
import yaml

from build_all import AREA_TYPES, area_location, area_suffix
from chirp_model import csv_filename
from openaip_frequencies.consts import Consts
from openaip_frequencies.openaipfrequencies import OpenAIPFrequencies

AREAS_FILE = Path(__file__).resolve().parent.parent / 'areas.yaml'
CONFIG = yaml.safe_load(AREAS_FILE.read_text(encoding='utf-8'))
COUNTRIES = CONFIG['countries']
# (country, area) pairs; countries without areas only produce a country-wide list.
AREAS = [(country, area) for country in COUNTRIES for area in country.get('areas', [])]


def country_id(country: dict) -> str:
    return country.get('country_code', '?')


def area_id(pair: tuple) -> str:
    country, area = pair
    return '{}/{}'.format(country.get('country_code', '?'), area.get('name', '?'))


def test_countries_are_defined():
    assert isinstance(COUNTRIES, list) and COUNTRIES


@pytest.mark.parametrize("country", COUNTRIES, ids=country_id)
def test_country_has_a_name_and_valid_code(country):
    assert country.get('name'), "country {} has no name".format(country)
    code = country.get('country_code')
    assert isinstance(code, str) and code == code.upper(), "country code must be upper-case: {}".format(code)
    assert pycountry.countries.get(alpha_2=code), "not an ISO alpha-2 country code: {}".format(code)


def test_country_codes_are_unique():
    codes = [country['country_code'] for country in COUNTRIES]
    duplicates = [code for code, n in collections.Counter(codes).items() if n > 1]
    assert not duplicates, "duplicate country codes: {}".format(duplicates)


@pytest.mark.parametrize("pair", AREAS, ids=area_id)
def test_area_has_a_name_coordinates_and_radius(pair):
    _, area = pair
    assert area.get('name'), "area has no name: {}".format(area)
    # Raises ValueError when latitude or longitude is missing.
    location = area_location(area)
    # Same range check the build applies, so a bad pair fails here instead of mid-build.
    OpenAIPFrequencies(_country_code=pair[0]['country_code'], _location=location)
    radius = area.get('radius')
    assert isinstance(radius, (int, float)) and radius > 0, \
        "area '{}' needs a positive radius, got {}".format(area['name'], radius)


@pytest.mark.parametrize("country", COUNTRIES, ids=country_id)
def test_area_names_are_unique_within_a_country(country):
    names = [area['name'] for area in country.get('areas', [])]
    duplicates = [name for name, n in collections.Counter(names).items() if n > 1]
    assert not duplicates, "duplicate area names in {}: {}".format(country['country_code'], duplicates)


@pytest.mark.parametrize("pair", AREAS, ids=area_id)
def test_area_name_survives_github_asset_naming(pair):
    """
    GitHub rewrites release asset names it cannot store verbatim: accents are
    stripped and an apostrophe becomes '.'. The uploaded name then no longer
    matches the local file, and the workflow's cleanup step deletes the asset
    (this silently dropped 12 CSVs from airac-2612). Keep area names to
    characters that survive unchanged.
    """
    name = pair[1]['name']
    assert name.isascii(), "area name must be ASCII to publish as a release asset: {!r}".format(name)
    assert "'" not in name, "apostrophe becomes '.' in a release asset name: {!r}".format(name)


def test_collections_sharing_an_export_never_overlap_type_codes():
    """
    military_aerodromes/military_heliports/civil_heliports share the 'apt'
    export with airports (see Consts.OEAIP_TYPES_MAPPING): a shared OpenAIP
    type code between any two of them would make the same channel appear in
    two different CHIRP CSVs.
    """
    by_export = collections.defaultdict(list)
    for name, export in Consts.OEAIP_TYPES_MAPPING.items():
        by_export[export].append(name)

    for export, names in by_export.items():
        seen = {}
        for name in names:
            for code in Consts.OEAIP_ENABLED_AIRPORT_TYPES[name]:
                assert code not in seen, "{} export: type code {} used by both {!r} and {!r}".format(
                    export, code, seen.get(code), name)
                seen[code] = name


def test_areas_only_ever_build_area_types():
    assert set(AREA_TYPES) <= set(get_args(OpenAIPFrequencies.get_supported_types()))
    assert set(AREA_TYPES) == {'airports', 'airspaces'}, \
        "a new type here must be a deliberate choice: it changes what every area builds"


def test_generated_filenames_are_unique():
    """Two areas whose names differ only by spacing would overwrite each other's CSV."""
    filenames = []
    for country in COUNTRIES:
        suffixes = [''] + [area_suffix(area) for area in country.get('areas', [])]
        for suffix in suffixes:
            for type_ in get_args(OpenAIPFrequencies.get_supported_types()):
                filenames.append(csv_filename(country['country_code'], type_, suffix))
    duplicates = [name for name, n in collections.Counter(filenames).items() if n > 1]
    assert not duplicates, "colliding output filenames: {}".format(duplicates)
