"""
Filename: get_frequencies.py
Author: Jeremy Diaz
Date: 2025-03-25
Description: CLI to extract ATC frequencies from OpenAIP as JSON or CHIRP CSV
"""

# Import necessary modules
from openaip_frequencies.openaipfrequencies import OpenAIPFrequencies
from chirp_model import csv_filename, write_chirp_csv

import json
import argparse
import sys
from typing import get_args
from loguru import logger
from itertools import zip_longest


def main() -> None:
    """
    Main function to parse command-line arguments, fetch frequency data from OpenAIP,
    and output results in the requested format.
    """

    supported_frequency_types_list = get_args(OpenAIPFrequencies.get_supported_types())
    default_radius = OpenAIPFrequencies.get_default_radius()
    supported_frequency_types_str = ', '.join(repr(value) for value in supported_frequency_types_list)

    parser = argparse.ArgumentParser(description="Get frequencies for a specific country from openAIP.")

    # Add arguments
    parser.add_argument('-c', '--country',
                        required=True,
                        default=[],
                        type=str,
                        help='ISO alpha-2 country codes.',
                        nargs='+'
                        )
    parser.add_argument('-t', '--type',
                        required=False,
                        default=supported_frequency_types_list,
                        type=str,
                        help='Types of frequencies. Supported values are {}. Defaults to all.'.format(supported_frequency_types_str),
                        nargs='+'
                        )
    parser.add_argument('-l', '--location',
                        required=False,
                        default=None,
                        type=float,
                        help='Latitude and longitude of a search center, to narrow down the output to a specific area. Repeat the option to pair one center with each country.',
                        nargs=2,
                        action='append',
                        metavar=('LAT', 'LON')
                        )
    parser.add_argument('-r', '--radius',
                        required=False,
                        type=float,
                        help='Radius in kilometers around the search center, to narrow down the output to a specific area. If a location is specified, default is {}.'.format(default_radius)
                        )
    parser.add_argument('-o', '--output',
                        required=False,
                        default='Console-JSON',
                        type=str,
                        help='Output type. Default is Console-JSON.',
                        choices=['CHIRP-CSV', 'Console-JSON']
                        )
    parser.add_argument('-s', '--suffix',
                        required=False,
                        default='',
                        type=str,
                        help='When writing a file, append the specified string to the filename.',
                        )
    parser.add_argument('-d', '--debug',
                        required=False,
                        default=False,
                        help='Enable debug on STDERR.',
                        action='store_true'
                        )

    # Parse the arguments
    args = parser.parse_args()

    logger.remove()
    if args.debug:
        logger.enable("openaip_frequencies")
        logger.add(sys.stderr, level='DEBUG')
    else:
        logger.add(sys.stderr, level='INFO')

    for country, location in zip_longest(args.country, args.location or [], fillvalue=None):
        freq = OpenAIPFrequencies(country, args.radius, location)
        for type in args.type:
            frequencies = freq.get_frequencies(type)
            if args.output == "Console-JSON":
                print(json.dumps(frequencies, indent=2))
            if args.output == 'CHIRP-CSV':
                write_chirp_csv(csv_filename(country, type, args.suffix), frequencies)


if __name__ == "__main__":
    main()
