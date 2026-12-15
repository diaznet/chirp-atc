🌐 [English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# chirp-atc
CHIRP files for ATC frequencies

This repository aims to generate CHIRP memory files to be loaded in your Quansheng radio.

<h2 align="center">🆕 New: choose which files to download<br>
<a href="https://diaznet.github.io/chirp-atc/">List</a> | <a href="https://diaznet.github.io/chirp-atc/map.html">Map</a></h2>

<p align="center">
  <img src="img/qs.jpg" />
</p>


# Table of contents

- [Generated CSVs](#generated-csvs)
    - [Countries Table](#countries-table)
    - [Areas Table](#areas-table)
- [Regenerating everything](#regenerating-everything)
- [get_frequencies.py](#get_frequencies.py)
    - [Features](#features)
    - [Installation](#installation)
    - [Usage](#usage)
        - [Command Line Arguments](#command-line-arguments)
    - [Example Usage](#example-usage)
    - [Data Attribution](#data-attribution)
    - [License](#license)

# Generated CSVs

Generated CSVs are available in the release tab of this repository. Releases follow the [AIRAC](https://en.wikipedia.org/wiki/Aeronautical_Information_Publication) cycle: a new release (e.g. `airac-2611`) is published every 28 days, on the cycle's effective date.

The latest version of any file is always available at a stable link, for example:
`https://github.com/diaznet/chirp-atc/releases/latest/download/FR_AIRPORTS_CORSE.CSV`

Note that the data comes from OpenAIP, a community-maintained database that is not itself updated on the AIRAC schedule.

There is a set per country, and a set per specific area (see [below](#areas-table)).

Airports and airspaces are also available per area. Military aerodromes, military heliports and
civil heliports are country-wide only: every country's lists fit a radio's memory without splitting.

For more CSVs, pull-request or open an issue.

## Countries Table

One set of CSVs is generated per country below. A country-wide list usually holds more
channels than a radio can store, so use an area list where one exists, or filter in CHIRP.

| Country                | Code | Area lists        |
|------------------------|------|-------------------|
| Albania                | AL   | country file only |
| Austria                | AT   | country file only |
| Bosnia and Herzegovina | BA   | country file only |
| Belgium                | BE   | country file only |
| Bulgaria               | BG   | country file only |
| Switzerland            | CH   | country file only |
| Cyprus                 | CY   | country file only |
| Czechia                | CZ   | country file only |
| Germany                | DE   | 19                |
| Denmark                | DK   | country file only |
| Estonia                | EE   | country file only |
| Spain                  | ES   | 14                |
| Finland                | FI   | country file only |
| France                 | FR   | 19                |
| Great Britain          | GB   | 14                |
| Greece                 | GR   | country file only |
| Croatia                | HR   | country file only |
| Hungary                | HU   | country file only |
| Ireland                | IE   | country file only |
| Iceland                | IS   | country file only |
| Italy                  | IT   | 11                |
| Lithuania              | LT   | country file only |
| Luxembourg             | LU   | country file only |
| Latvia                 | LV   | country file only |
| Moldova                | MD   | country file only |
| North Macedonia        | MK   | country file only |
| Malta                  | MT   | country file only |
| Netherlands            | NL   | country file only |
| Norway                 | NO   | country file only |
| Poland                 | PL   | country file only |
| Portugal               | PT   | country file only |
| Romania                | RO   | country file only |
| Serbia                 | RS   | country file only |
| Sweden                 | SE   | country file only |
| Slovenia               | SI   | country file only |
| Slovakia               | SK   | country file only |

## Areas Table

Since old Quansheng radios can only handle around 200 frequencies in memory, I have created smaller, area-specific lists.

Every area list is checked at build time and fails the build if it exceeds the radio's 200-channel memory.

The following table represents the currently areas-specific generated CSVs:

| Country       | Area Name                      | Coordinates (lat, lon) | Radius (km) | Reference City      |
|---------------|--------------------------------|------------------------|-------------|---------------------|
| France        | Bordeaux-Aquitaine             | 44.8375, -0.5874       | 150         | Bordeaux            |
| France        | Bourgogne-Franche-Comte        | 47.3229, 5.0375        | 150         | Dijon               |
| France        | Bretagne Ouest                 | 47.997, -4.0911        | 150         | Quimper             |
| France        | Corse                          | 42.3069, 9.1507        | 100         | Corte               |
| France        | Cote-Azur                      | 43.7034, 7.2663        | 130         | Nice                |
| France        | Grand Est Est                  | 48.5977, 7.7858        | 150         | Strasbourg          |
| France        | Grand Est Ouest                | 48.6937, 6.1834        | 165         | Nancy               |
| France        | Hauts-de-France Est            | 50.6302, 3.0763        | 150         | Lille               |
| France        | Hauts-de-France Ouest          | 49.9004, 2.2897        | 150         | Amiens              |
| France        | Ile-de-France                  | 48.8566, 2.3522        | 150         | Paris               |
| France        | Languedoc-Roussillon           | 43.6078, 3.8856        | 150         | Montpellier         |
| France        | Massif-Central                 | 46.3406, 2.6044        | 180         | Montluçon           |
| France        | Midi-Pyrenees                  | 43.6054, 1.44          | 150         | Toulouse            |
| France        | Normandie-Bretagne Est         | 49.1199, -1.0883       | 150         | Saint-Lô            |
| France        | Pays de la Loire               | 47.4918, -0.5445       | 180         | Angers              |
| France        | Poitou-Charentes               | 46.5836, 0.3595        | 150         | Poitiers            |
| France        | Provence-Alpes-Cote-Azur       | 43.3276, 5.3867        | 150         | Marseille           |
| France        | Pyrenees-Atlantiques           | 43.2951, -0.3708       | 100         | Pau                 |
| France        | Rhone-Alpes                    | 45.7578, 4.832         | 180         | Lyon                |
| Germany       | Baden-Wuerttemberg             | 48.7758, 9.1829        | 120         | Stuttgart           |
| Germany       | Bayern-Nord                    | 49.4521, 11.0767       | 120         | Nuremberg           |
| Germany       | Bayern-Sued                    | 48.1351, 11.5820       | 120         | Munich              |
| Germany       | Berlin-Brandenburg             | 52.5200, 13.4050       | 120         | Berlin              |
| Germany       | Bodensee-Allgaeu               | 47.6500, 9.4800        | 110         | Friedrichshafen     |
| Germany       | Hessen                         | 50.1109, 8.6821        | 120         | Frankfurt           |
| Germany       | Mecklenburg-Vorpommern         | 54.0924, 12.0991       | 150         | Rostock             |
| Germany       | Niederbayern                   | 48.8333, 12.9667       | 120         | Deggendorf          |
| Germany       | Niedersachsen                  | 52.3759, 9.7320        | 120         | Hanover             |
| Germany       | Nordfriesland                  | 54.4858, 9.0506        | 90          | Husum               |
| Germany       | Nordhessen                     | 51.3127, 9.4797        | 120         | Kassel              |
| Germany       | Nordrhein-Westfalen            | 51.2277, 6.7735        | 120         | Düsseldorf          |
| Germany       | Rheinland-Pfalz-Saarland       | 49.9929, 8.2473        | 150         | Mainz               |
| Germany       | Sachsen-Ost                    | 51.0504, 13.7373       | 120         | Dresden             |
| Germany       | Sachsen-Thueringen             | 51.3397, 12.3731       | 120         | Leipzig             |
| Germany       | Schleswig-Holstein-Hamburg     | 53.5511, 9.9937        | 120         | Hamburg             |
| Germany       | Suedbaden                      | 47.9990, 7.8421        | 110         | Freiburg            |
| Germany       | Thueringen                     | 50.9848, 11.0299       | 120         | Erfurt              |
| Germany       | Weser-Ems                      | 53.1435, 8.2146        | 120         | Oldenburg           |
| Great Britain | Cornwall                       | 50.2632, -5.0510       | 100         | Truro               |
| Great Britain | East Anglia                    | 52.6309, 1.2974        | 80          | Norwich             |
| Great Britain | London and South East          | 51.5074, -0.1278       | 150         | London              |
| Great Britain | Midlands                       | 52.4949, -1.8518       | 150         | Birmingham          |
| Great Britain | North East England             | 54.9738, -1.6132       | 150         | Newcastle upon Tyne |
| Great Britain | North West England             | 53.4425, -2.2325       | 150         | Manchester          |
| Great Britain | Northern Ireland               | 54.5973, -5.9301       | 120         | Belfast             |
| Great Britain | Scotland Central Belt          | 55.8612, -4.2502       | 150         | Glasgow             |
| Great Britain | Scotland Highlands and Islands | 57.4778, -4.2247       | 210         | Inverness           |
| Great Britain | Scotland North                 | 57.1482, -2.0928       | 150         | Aberdeen            |
| Great Britain | Shetland                       | 60.1552, -1.1465       | 80          | Lerwick             |
| Great Britain | South West England             | 51.4538, -2.5973       | 150         | Bristol             |
| Great Britain | Wales                          | 51.4817, -3.1792       | 150         | Cardiff             |
| Great Britain | Yorkshire and Humber           | 53.7974, -1.5438       | 150         | Leeds               |
| Italy         | Abruzzo-Marche                 | 42.4618, 14.2161       | 150         | Pescara             |
| Italy         | Calabria-Basilicata            | 38.9650, 16.2600       | 150         | Lamezia Terme       |
| Italy         | Campania-Molise                | 40.8518, 14.2681       | 150         | Napoli              |
| Italy         | Centro                         | 43.7696, 11.2558       | 150         | Firenze             |
| Italy         | Nord-Est                       | 45.4408, 12.3155       | 150         | Venezia             |
| Italy         | Nord-Ovest                     | 45.4642, 9.1900        | 150         | Milano              |
| Italy         | Piemonte-Liguria               | 45.0703, 7.6869        | 150         | Torino              |
| Italy         | Puglia                         | 41.1171, 16.8719       | 180         | Bari                |
| Italy         | Roma                           | 41.9028, 12.4964       | 150         | Roma                |
| Italy         | Sardegna                       | 39.9000, 9.1000        | 180         | Oristano            |
| Italy         | Sicilia                        | 37.5667, 14.2667       | 280         | Enna                |
| Spain         | Andalucia Occidental           | 37.3891, -5.9845       | 150         | Sevilla             |
| Spain         | Andalucia Oriental             | 36.7213, -4.4214       | 220         | Málaga              |
| Spain         | Aragon-Navarra                 | 41.6488, -0.8891       | 150         | Zaragoza            |
| Spain         | Asturias-Leon                  | 43.3619, -5.8494       | 150         | Oviedo              |
| Spain         | Baleares                       | 39.5696, 2.6502        | 150         | Palma               |
| Spain         | Canarias                       | 28.3000, -15.9000      | 250         | Las Palmas          |
| Spain         | Castilla y Leon                | 41.6523, -4.7245       | 150         | Valladolid          |
| Spain         | Cataluna                       | 41.3874, 2.1686        | 150         | Barcelona           |
| Spain         | Extremadura                    | 38.9165, -6.3436       | 150         | Mérida              |
| Spain         | Galicia                        | 43.3623, -8.4115       | 150         | A Coruña            |
| Spain         | Levante                        | 39.4699, -0.3763       | 150         | Valencia            |
| Spain         | Madrid-Centro                  | 40.4168, -3.7038       | 200         | Madrid              |
| Spain         | Murcia-Almeria                 | 37.9922, -1.1307       | 150         | Murcia              |
| Spain         | Pais Vasco-Cantabria           | 43.2630, -2.9350       | 150         | Bilbao              |

# Regenerating everything

`build_all.py` rebuilds every CSV declared in `areas.yaml` in one process, downloading each
OpenAIP export once and sharing it across that country's areas. This is what CI runs.

```bash
pip install -r requirements-dev.txt
python -m pytest -q

# Everything: one set per country, one per area
python build_all.py --output-dir dist

# A single country
python build_all.py --country DE --output-dir dist

# What a country's areas hold and which channels none of them covers, writing no files
python build_all.py --country DE --report
```

Every area list has to fit a radio's 200-channel memory, and the build fails if one grows
past it, so a new area needs a radius that keeps it under the limit. Country-wide lists are
exempt: they are too large by nature, so pick an area list or filter them in CHIRP.

# get_frequencies.py

`get_frequencies.py` is a Command Line Interface (CLI) tool designed to extract ATC frequencies from OpenAIP.

## Features

- Extracts ATC frequencies from OpenAIP based on a country or region.
- Allows filtering by frequency type (airports, airspaces, military aerodromes, military heliports, civil heliports).
- Supports specifying a search center as latitude/longitude and a radius for a targeted geographical area.
- Outputs data in either `CHIRP-CSV` or `Console-JSON` format.
- Supports debugging mode for troubleshooting.

## Installation

To use `get_frequencies.py`, ensure you have Python 3.x installed on your system. Then, follow the steps below to set up the project:

1. Clone the repository:

    ```bash
    git clone https://github.com/diaznet/chirp-atc.git
    cd chirp-atc
    git checkout
    ```

2. Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Run the script:

    ```bash
    python get_frequencies.py
    ```

## Usage

You can run the script with the following command:

```bash
python get_frequencies.py -h
```

This will display the available options and usage:

```bash
usage: get_frequencies.py [-h] -c COUNTRY [COUNTRY ...] [-t TYPE [TYPE ...]] [-l LAT LON] [-r RADIUS]
                          [-o {CHIRP-CSV,Console-JSON}] [-s SUFFIX] [-d]

Get frequencies for a specific country from openAIP.

options:
  -h, --help            show this help message and exit
  -c COUNTRY [COUNTRY ...], --country COUNTRY [COUNTRY ...]
                        ISO alpha-2 country codes.
  -t TYPE [TYPE ...], --type TYPE [TYPE ...]
                        Types of frequencies. Supported values are 'airports', 'airspaces', 'military_aerodromes',
                        'military_heliports', 'civil_heliports'. Defaults to all.
  -l LAT LON, --location LAT LON
                        Latitude and longitude of a search center, to narrow down the output to a specific area.
                        Repeat the option to pair one center with each country.
  -r RADIUS, --radius RADIUS
                        Radius in kilometers around the search center, to narrow down the output to a specific area.
                        If a location is specified, default is 50.
  -o {CHIRP-CSV,Console-JSON}, --output {CHIRP-CSV,Console-JSON}
                        Output type. Default is Console-JSON.
  -s SUFFIX, --suffix SUFFIX
                        When writing a file, append the specified string to the filename.
  -d, --debug           Enable debug on STDERR.
```

### Command Line Arguments

- `-c COUNTRY [COUNTRY ...], --country COUNTRY [COUNTRY ...]`: Specify one or more ISO alpha-2 country codes (e.g., `US`, `DE`).
- `-t TYPE [TYPE ...], --type TYPE [TYPE ...]`: Specify the type of frequencies you want to retrieve. Options are:
  - `airports`
  - `airspaces`
  - `military_aerodromes`
  - `military_heliports`
  - `civil_heliports`
  - Default is all.
- `-l LAT LON, --location LAT LON`: Narrow down the results to an area around a point, given as latitude and longitude. Repeat the option to pair one search center with each country.
- `-r RADIUS, --radius RADIUS`: Specify the radius (in kilometers) around the search center to narrow down the results. Default is no radius, or 50 km when a location is given.
- `-o {CHIRP-CSV,Console-JSON}, --output {CHIRP-CSV,Console-JSON}`: Choose the output format. Default is `Console-JSON`.
- `-s SUFFIX, --suffix SUFFIX`: Append a suffix to the output filename when writing to a file.
- `-d, --debug`: Enable debug mode to output debug information to STDERR.

## Example Usage

1. **Get frequencies for the United States (US):**

    ```bash
    python get_frequencies.py -c US
    ```

2. **Get frequencies for airports in Germany (DE) and the United States (US):**

    ```bash
    python get_frequencies.py -c US DE -t airports
    ```

3. **Get frequencies within a 50 km radius of a point (e.g., Berlin in Germany):**

    ```bash
    python get_frequencies.py -c DE -l 52.5200 13.4050 -r 50
    ```

4. **Output frequencies in CSV format:**

    ```bash
    python get_frequencies.py -c US -o CHIRP-CSV
    ```

## 8.33 kHz Channel Spacing

EU airband uses 8.33 kHz channel spacing. The frequencies published in AIPs are **channel designators**, not actual RF frequencies. This tool converts channel designators to actual center frequencies per ICAO Doc 9718.

References:
- [ICAO Doc 9718 Vol II - Frequency/Channel Allotment Table](https://www.icao.int/sites/default/files/FSMP/Doc.9718-Vol-II_Supplement_30June2017.pdf)
- [Ofcom - Understanding 8.33kHz frequencies and their specific channel number](https://www.ofcom.org.uk/siteassets/resources/documents/manage-your-licence/aeronautical/guidance/understanding-8.33khz-frequencies-and-their-specific-channel-number.pdf?v=323879)

## Data Attribution

The data used by `get_frequencies.py` is sourced from OpenAIP. If you find any incorrect information (such as inaccurate frequency data or naming), we encourage you to open an issue or report it directly to OpenAIP:

[OpenAIP RFC](https://www.openaip.net/)

Their work is invaluable, and we appreciate their contributions to the aviation community.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
