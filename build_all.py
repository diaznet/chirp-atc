"""
Filename: build_all.py
Description: Generate every CHIRP CSV defined in areas.yaml (one set per
country, plus one set per area) in a single process.

Each OpenAIP export is downloaded once and shared by all areas of a country.
Areas are located by the 'latitude'/'longitude' they declare in areas.yaml.

An area list that exceeds the radio's memory is a failure, not a warning:
such a file cannot be loaded as-is, so the area needs a smaller radius or a
split. Country-wide lists are exempt, they are expected to be too large.

Areas only ever build AREA_TYPES (airports, airspaces); every other supported
type (military aerodromes, military/civil heliports) is country-wide only,
since all of them fit the radio's memory even for the busiest country.

Exits non-zero if any file could not be generated, so CI never publishes a
partial release.
"""

import argparse
import sys
from pathlib import Path
from typing import get_args

import yaml
from loguru import logger

from chirp_model import csv_filename, write_chirp_csv
from openaip_frequencies.consts import Consts
from openaip_frequencies.openaipfrequencies import OpenAIPFrequencies

AREA_TYPES = ('airports', 'airspaces')


def area_suffix(area: dict) -> str:
    """File name suffix for an area, e.g. '_Geneva-Leman'."""
    return '_{}'.format(area['name'].replace(' ', '_'))


def area_location(area: dict) -> tuple:
    """(latitude, longitude) from areas.yaml; every area must declare both."""
    try:
        return (float(area['latitude']), float(area['longitude']))
    except KeyError as e:
        raise ValueError("area '{}' has no {}".format(area.get('name', '?'), e.args[0])) from None


def load_countries(areas_file: Path, only: list = None) -> list:
    """
    Country definitions from the areas file, optionally narrowed to the given
    ISO alpha-2 codes.

    Raises:
        ValueError: If a requested country is not defined in the file.
    """
    with open(areas_file, encoding='utf-8') as file:
        countries = yaml.safe_load(file)['countries']
    if not only:
        return countries

    wanted = {code.upper() for code in only}
    selected = [c for c in countries if c['country_code'].upper() in wanted]
    missing = wanted - {c['country_code'].upper() for c in selected}
    if missing:
        raise ValueError("not defined in {}: {}".format(areas_file, ', '.join(sorted(missing))))
    return selected


def country_jobs(country: dict) -> list:
    """(suffix, factory) pairs for a country: the country-wide list, then each area."""
    country_code = country['country_code']
    jobs = [('', lambda: OpenAIPFrequencies(country_code))]
    for area in country.get('areas', []):
        jobs.append((area_suffix(area), lambda area=area: OpenAIPFrequencies(
            country_code,
            area.get('radius'),
            area_location(area))))
    return jobs


def build(areas_file: Path, output_dir: Path, types: list, only: list = None) -> tuple:
    """Generate all CSVs. Returns (written file names, failure descriptions)."""
    countries = load_countries(areas_file, only)

    output_dir.mkdir(parents=True, exist_ok=True)
    written, failures = [], []

    for country in countries:
        country_code = country['country_code']
        for suffix, make_source in country_jobs(country):
            label = '{}{}'.format(country_code, suffix)
            try:
                source = make_source()
            except Exception as e:
                logger.error("{}: cannot locate area: {}".format(label, e))
                failures.append('{} (location)'.format(label))
                continue
            job_types = types if not suffix else [t for t in types if t in AREA_TYPES]
            for type_ in job_types:
                filename = csv_filename(country_code, type_, suffix)
                try:
                    frequencies = source.get_frequencies(type_)
                    # An area list that cannot be loaded into the radio is a build
                    # failure; country-wide lists (no suffix) are expected to be large.
                    if suffix and len(frequencies) > Consts.CHIRP_MAX_CHANNELS:
                        logger.error("{}: {} channels, more than the {} a radio can store; "
                                     "reduce the radius or split the area".format(
                                         filename, len(frequencies), Consts.CHIRP_MAX_CHANNELS))
                        failures.append('{} (too large)'.format(filename))
                        continue
                    if write_chirp_csv(output_dir / filename, frequencies, warn_if_too_large=False):
                        written.append(filename)
                    else:
                        logger.info("{}: no frequencies, skipped".format(filename))
                except Exception as e:
                    logger.error("{}: {}".format(filename, e))
                    failures.append(filename)

    return written, failures


def report(areas_file: Path, types: list, only: list = None, max_listed: int = 25) -> None:
    """
    Print per-area channel counts and the channels no area of a country covers.

    Reads the same exports as build() (cached per process), writes no files.
    Use it to size a new country's areas: every area must stay under the
    radio's memory, and anything important should fall inside one of them.
    """
    for country in load_countries(areas_file, only):
        country_code = country['country_code']
        areas = country.get('areas', [])
        print("\n{} ({}) - {} area(s)".format(country.get('name', country_code), country_code, len(areas)))

        for type_ in types:
            whole_country = OpenAIPFrequencies(country_code).get_frequencies(type_)
            print("  {}: {} channels country-wide (limit per area: {})".format(
                type_, len(whole_country), Consts.CHIRP_MAX_CHANNELS))

            # Areas never build anything but AREA_TYPES, so coverage is meaningless here.
            if type_ not in AREA_TYPES:
                continue

            covered = set()
            for area in areas:
                source = OpenAIPFrequencies(country_code, area.get('radius'), area_location(area))
                frequencies = source.get_frequencies(type_)
                covered |= {(f['frequency'], f['name']) for f in frequencies}
                flag = '  <-- OVER LIMIT' if len(frequencies) > Consts.CHIRP_MAX_CHANNELS else ''
                print("    {:30s} r={:<5} {:>4} channels{}".format(
                    area['name'], area.get('radius', '-'), len(frequencies), flag))

            if not areas:
                continue
            uncovered = sorted({(f['frequency'], f['name']) for f in whole_country} - covered,
                               key=lambda item: item[1])
            print("    uncovered by any area: {} of {} channels".format(len(uncovered), len(whole_country)))
            for frequency, name in uncovered[:max_listed]:
                print("      {}  {}".format(frequency, name))
            if len(uncovered) > max_listed:
                print("      ... and {} more".format(len(uncovered) - max_listed))


def main() -> None:
    supported_types = list(get_args(OpenAIPFrequencies.get_supported_types()))
    parser = argparse.ArgumentParser(description="Generate all CHIRP CSVs defined in an areas file.")
    parser.add_argument('--areas', type=Path, default=Path('areas.yaml'), help='Areas definition file.')
    parser.add_argument('--output-dir', type=Path, default=Path('dist'), help='Directory for generated CSVs.')
    parser.add_argument('--type', nargs='+', default=supported_types, choices=supported_types,
                        help='Types of frequencies. Defaults to all.')
    parser.add_argument('-c', '--country', nargs='+', metavar='CC',
                        help='ISO alpha-2 country codes to build. Defaults to every country in the areas file.')
    parser.add_argument('--report', action='store_true',
                        help='Print per-area channel counts and uncovered channels instead of writing CSVs.')
    parser.add_argument('-d', '--debug', action='store_true', help='Enable debug on STDERR.')
    args = parser.parse_args()

    logger.remove()
    logger.add(sys.stderr, level='DEBUG' if args.debug else 'INFO')

    if args.report:
        try:
            report(args.areas, args.type, args.country)
        except ValueError as e:
            logger.error("{}".format(e))
            sys.exit(1)
        return

    try:
        written, failures = build(args.areas, args.output_dir, args.type, args.country)
    except ValueError as e:
        logger.error("{}".format(e))
        sys.exit(1)
    logger.info("Generated {} files in {}".format(len(written), args.output_dir))
    if failures:
        logger.error("{} failure(s): {}".format(len(failures), ', '.join(failures)))
        sys.exit(1)
    if not written:
        logger.error("No files generated")
        sys.exit(1)


if __name__ == "__main__":
    main()
