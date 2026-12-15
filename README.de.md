🌐 [English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# chirp-atc
CHIRP-Dateien für ATC-Frequenzen

Dieses Repository generiert CHIRP-Speicherdateien zum Laden in Ihr Quansheng-Funkgerät.

<h2 align="center">🆕 Neu: Wählen Sie aus, welche Dateien Sie herunterladen möchten<br>
<a href="https://diaznet.github.io/chirp-atc/de/">Liste</a> | <a href="https://diaznet.github.io/chirp-atc/de/map.html">Karte</a></h2>

<p align="center">
  <img src="img/qs.jpg" />
</p>


# Inhaltsverzeichnis

- [Generierte CSVs](#generierte-csvs)
    - [Länder-Tabelle](#länder-tabelle)
    - [Gebiets-Tabelle](#gebiets-tabelle)
- [Alles neu generieren](#alles-neu-generieren)
- [get_frequencies.py](#get_frequenciespy)
    - [Funktionen](#funktionen)
    - [Installation](#installation)
    - [Verwendung](#verwendung)
        - [Kommandozeilen-Argumente](#kommandozeilen-argumente)
    - [Anwendungsbeispiele](#anwendungsbeispiele)
    - [Datenherkunft](#datenherkunft)
    - [Lizenz](#lizenz)

# Generierte CSVs

Die generierten CSVs sind im „Releases"-Tab dieses Repositories verfügbar. Die Releases folgen dem [AIRAC](https://de.wikipedia.org/wiki/Luftfahrthandbuch)-Zyklus: Alle 28 Tage wird zum Gültigkeitsdatum des Zyklus ein neues Release (z. B. `airac-2611`) veröffentlicht.

Die neueste Version jeder Datei ist immer über einen festen Link erreichbar, zum Beispiel:
`https://github.com/diaznet/chirp-atc/releases/latest/download/FR_AIRPORTS_CORSE.CSV`

Hinweis: Die Daten stammen von OpenAIP, einer von der Community gepflegten Datenbank, die selbst nicht nach dem AIRAC-Zeitplan aktualisiert wird.

Es gibt einen Satz pro Land und einen Satz pro spezifischem Gebiet (siehe [unten](#gebiets-tabelle)).

Flughäfen und Lufträume gibt es auch pro Gebiet. Militärflugplätze, militärische und zivile
Hubschrauberlandeplätze gibt es nur landesweit: Die Listen jedes Landes passen ohne Aufteilung in
den Speicher eines Funkgeräts.

Für weitere CSVs erstellen Sie bitte einen Pull-Request oder eröffnen Sie ein Issue.

## Länder-Tabelle

Für jedes der folgenden Länder wird ein Satz CSVs erzeugt. Eine landesweite Liste enthält
meist mehr Kanäle, als ein Funkgerät speichern kann: Verwenden Sie nach Möglichkeit eine
Gebietsliste oder filtern Sie in CHIRP.

| Land                    | Code | Gebietslisten     |
|-------------------------|------|-------------------|
| Albanien                | AL   | nur Länderdatei   |
| Österreich              | AT   | country file only |
| Bosnien und Herzegowina | BA   | nur Länderdatei   |
| Belgien                 | BE   | nur Länderdatei   |
| Bulgarien               | BG   | nur Länderdatei   |
| Schweiz                 | CH   | nur Länderdatei   |
| Zypern                  | CY   | nur Länderdatei   |
| Tschechien              | CZ   | nur Länderdatei   |
| Deutschland             | DE   | 19                |
| Dänemark                | DK   | nur Länderdatei   |
| Estland                 | EE   | nur Länderdatei   |
| Spanien                 | ES   | 14                |
| Finnland                | FI   | nur Länderdatei   |
| Frankreich              | FR   | 19                |
| Großbritannien          | GB   | 14                |
| Griechenland            | GR   | nur Länderdatei   |
| Kroatien                | HR   | nur Länderdatei   |
| Ungarn                  | HU   | nur Länderdatei   |
| Irland                  | IE   | country file only |
| Island                  | IS   | nur Länderdatei   |
| Italien                 | IT   | 11                |
| Litauen                 | LT   | nur Länderdatei   |
| Luxemburg               | LU   | country file only |
| Lettland                | LV   | nur Länderdatei   |
| Moldau                  | MD   | nur Länderdatei   |
| Nordmazedonien          | MK   | nur Länderdatei   |
| Malta                   | MT   | nur Länderdatei   |
| Niederlande             | NL   | country file only |
| Norwegen                | NO   | nur Länderdatei   |
| Polen                   | PL   | nur Länderdatei   |
| Portugal                | PT   | country file only |
| Rumänien                | RO   | nur Länderdatei   |
| Serbien                 | RS   | nur Länderdatei   |
| Schweden                | SE   | nur Länderdatei   |
| Slowenien               | SI   | nur Länderdatei   |
| Slowakei                | SK   | nur Länderdatei   |

## Gebiets-Tabelle

Da ältere Quansheng-Funkgeräte nur etwa 200 Frequenzen im Speicher verwalten können, habe ich kleinere, gebietsspezifische Listen erstellt.

Jede Gebietsliste wird beim Build geprüft und lässt den Build fehlschlagen, wenn sie die 200 Speicherkanäle des Funkgeräts überschreitet.

Die folgende Tabelle zeigt die aktuell generierten gebietsspezifischen CSVs:

| Land           | Gebietsname                    | Koordinaten (Lat, Lon) | Radius (km) | Referenzstadt       |
|----------------|--------------------------------|------------------------|-------------|---------------------|
| Deutschland    | Baden-Wuerttemberg             | 48.7758, 9.1829        | 120         | Stuttgart           |
| Deutschland    | Bayern-Nord                    | 49.4521, 11.0767       | 120         | Nürnberg            |
| Deutschland    | Bayern-Sued                    | 48.1351, 11.5820       | 120         | München             |
| Deutschland    | Berlin-Brandenburg             | 52.5200, 13.4050       | 120         | Berlin              |
| Deutschland    | Bodensee-Allgaeu               | 47.6500, 9.4800        | 110         | Friedrichshafen     |
| Deutschland    | Hessen                         | 50.1109, 8.6821        | 120         | Frankfurt           |
| Deutschland    | Mecklenburg-Vorpommern         | 54.0924, 12.0991       | 150         | Rostock             |
| Deutschland    | Niederbayern                   | 48.8333, 12.9667       | 120         | Deggendorf          |
| Deutschland    | Niedersachsen                  | 52.3759, 9.7320        | 120         | Hannover            |
| Deutschland    | Nordfriesland                  | 54.4858, 9.0506        | 90          | Husum               |
| Deutschland    | Nordhessen                     | 51.3127, 9.4797        | 120         | Kassel              |
| Deutschland    | Nordrhein-Westfalen            | 51.2277, 6.7735        | 120         | Düsseldorf          |
| Deutschland    | Rheinland-Pfalz-Saarland       | 49.9929, 8.2473        | 150         | Mainz               |
| Deutschland    | Sachsen-Ost                    | 51.0504, 13.7373       | 120         | Dresden             |
| Deutschland    | Sachsen-Thueringen             | 51.3397, 12.3731       | 120         | Leipzig             |
| Deutschland    | Schleswig-Holstein-Hamburg     | 53.5511, 9.9937        | 120         | Hamburg             |
| Deutschland    | Suedbaden                      | 47.9990, 7.8421        | 110         | Freiburg            |
| Deutschland    | Thueringen                     | 50.9848, 11.0299       | 120         | Erfurt              |
| Deutschland    | Weser-Ems                      | 53.1435, 8.2146        | 120         | Oldenburg           |
| Frankreich     | Bordeaux-Aquitaine             | 44.8375, -0.5874       | 150         | Bordeaux            |
| Frankreich     | Bourgogne-Franche-Comte        | 47.3229, 5.0375        | 150         | Dijon               |
| Frankreich     | Bretagne Ouest                 | 47.997, -4.0911        | 150         | Quimper             |
| Frankreich     | Corse                          | 42.3069, 9.1507        | 100         | Corte               |
| Frankreich     | Cote-Azur                      | 43.7034, 7.2663        | 130         | Nizza               |
| Frankreich     | Grand Est Est                  | 48.5977, 7.7858        | 150         | Straßburg           |
| Frankreich     | Grand Est Ouest                | 48.6937, 6.1834        | 165         | Nancy               |
| Frankreich     | Hauts-de-France Est            | 50.6302, 3.0763        | 150         | Lille               |
| Frankreich     | Hauts-de-France Ouest          | 49.9004, 2.2897        | 150         | Amiens              |
| Frankreich     | Ile-de-France                  | 48.8566, 2.3522        | 150         | Paris               |
| Frankreich     | Languedoc-Roussillon           | 43.6078, 3.8856        | 150         | Montpellier         |
| Frankreich     | Massif-Central                 | 46.3406, 2.6044        | 180         | Montluçon           |
| Frankreich     | Midi-Pyrenees                  | 43.6054, 1.44          | 150         | Toulouse            |
| Frankreich     | Normandie-Bretagne Est         | 49.1199, -1.0883       | 150         | Saint-Lô            |
| Frankreich     | Pays de la Loire               | 47.4918, -0.5445       | 180         | Angers              |
| Frankreich     | Poitou-Charentes               | 46.5836, 0.3595        | 150         | Poitiers            |
| Frankreich     | Provence-Alpes-Cote-Azur       | 43.3276, 5.3867        | 150         | Marseille           |
| Frankreich     | Pyrenees-Atlantiques           | 43.2951, -0.3708       | 100         | Pau                 |
| Frankreich     | Rhone-Alpes                    | 45.7578, 4.832         | 180         | Lyon                |
| Großbritannien | Cornwall                       | 50.2632, -5.0510       | 100         | Truro               |
| Großbritannien | East Anglia                    | 52.6309, 1.2974        | 80          | Norwich             |
| Großbritannien | London and South East          | 51.5074, -0.1278       | 150         | London              |
| Großbritannien | Midlands                       | 52.4949, -1.8518       | 150         | Birmingham          |
| Großbritannien | North East England             | 54.9738, -1.6132       | 150         | Newcastle upon Tyne |
| Großbritannien | North West England             | 53.4425, -2.2325       | 150         | Manchester          |
| Großbritannien | Northern Ireland               | 54.5973, -5.9301       | 120         | Belfast             |
| Großbritannien | Scotland Central Belt          | 55.8612, -4.2502       | 150         | Glasgow             |
| Großbritannien | Scotland Highlands and Islands | 57.4778, -4.2247       | 210         | Inverness           |
| Großbritannien | Scotland North                 | 57.1482, -2.0928       | 150         | Aberdeen            |
| Großbritannien | Shetland                       | 60.1552, -1.1465       | 80          | Lerwick             |
| Großbritannien | South West England             | 51.4538, -2.5973       | 150         | Bristol             |
| Großbritannien | Wales                          | 51.4817, -3.1792       | 150         | Cardiff             |
| Großbritannien | Yorkshire and Humber           | 53.7974, -1.5438       | 150         | Leeds               |
| Italien        | Abruzzo-Marche                 | 42.4618, 14.2161       | 150         | Pescara             |
| Italien        | Calabria-Basilicata            | 38.9650, 16.2600       | 150         | Lamezia Terme       |
| Italien        | Campania-Molise                | 40.8518, 14.2681       | 150         | Neapel              |
| Italien        | Centro                         | 43.7696, 11.2558       | 150         | Florenz             |
| Italien        | Nord-Est                       | 45.4408, 12.3155       | 150         | Venedig             |
| Italien        | Nord-Ovest                     | 45.4642, 9.1900        | 150         | Mailand             |
| Italien        | Piemonte-Liguria               | 45.0703, 7.6869        | 150         | Turin               |
| Italien        | Puglia                         | 41.1171, 16.8719       | 180         | Bari                |
| Italien        | Roma                           | 41.9028, 12.4964       | 150         | Rom                 |
| Italien        | Sardegna                       | 39.9000, 9.1000        | 180         | Oristano            |
| Italien        | Sicilia                        | 37.5667, 14.2667       | 280         | Enna                |
| Spanien        | Andalucia Occidental           | 37.3891, -5.9845       | 150         | Sevilla             |
| Spanien        | Andalucia Oriental             | 36.7213, -4.4214       | 220         | Málaga              |
| Spanien        | Aragon-Navarra                 | 41.6488, -0.8891       | 150         | Saragossa           |
| Spanien        | Asturias-Leon                  | 43.3619, -5.8494       | 150         | Oviedo              |
| Spanien        | Baleares                       | 39.5696, 2.6502        | 150         | Palma               |
| Spanien        | Canarias                       | 28.3000, -15.9000      | 250         | Las Palmas          |
| Spanien        | Castilla y Leon                | 41.6523, -4.7245       | 150         | Valladolid          |
| Spanien        | Cataluna                       | 41.3874, 2.1686        | 150         | Barcelona           |
| Spanien        | Extremadura                    | 38.9165, -6.3436       | 150         | Mérida              |
| Spanien        | Galicia                        | 43.3623, -8.4115       | 150         | A Coruña            |
| Spanien        | Levante                        | 39.4699, -0.3763       | 150         | Valencia            |
| Spanien        | Madrid-Centro                  | 40.4168, -3.7038       | 200         | Madrid              |
| Spanien        | Murcia-Almeria                 | 37.9922, -1.1307       | 150         | Murcia              |
| Spanien        | Pais Vasco-Cantabria           | 43.2630, -2.9350       | 150         | Bilbao              |

# Alles neu generieren

`build_all.py` erzeugt alle in `areas.yaml` deklarierten CSVs in einem einzigen Prozess und
lädt jeden OpenAIP-Export nur einmal herunter, gemeinsam genutzt von allen Gebieten eines
Landes. Genau das führt die CI aus.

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

Jede Gebietsliste muss in die 200 Speicherkanäle des Funkgeräts passen; der Build schlägt
fehl, sobald eine darüber liegt, ein neues Gebiet braucht also einen Radius, der es darunter
hält. Landesweite Listen sind ausgenommen: Sie sind von Natur aus zu groß, nehmen Sie daher
eine Gebietsliste oder filtern Sie in CHIRP.

# get_frequencies.py

`get_frequencies.py` ist ein Kommandozeilen-Tool (CLI) zum Extrahieren von ATC-Frequenzen aus OpenAIP.

## Funktionen

- Extrahiert ATC-Frequenzen aus OpenAIP basierend auf Land oder Region.
- Ermöglicht Filterung nach Frequenztyp (Flughäfen, Lufträume, Militärflugplätze, militärische und zivile Hubschrauberlandeplätze).
- Unterstützt die Angabe eines Suchmittelpunkts (Breiten-/Längengrad) und eines Radius für ein gezieltes geografisches Gebiet.
- Gibt Daten im Format `CHIRP-CSV` oder `Console-JSON` aus.
- Unterstützt einen Debug-Modus zur Fehlersuche.

## Installation

Um `get_frequencies.py` zu verwenden, stellen Sie sicher, dass Python 3.x auf Ihrem System installiert ist. Folgen Sie dann den untenstehenden Schritten:

1. Repository klonen:

    ```bash
    git clone https://github.com/diaznet/chirp-atc.git
    cd chirp-atc
    git checkout
    ```

2. Abhängigkeiten installieren:

    ```bash
    pip install -r requirements.txt
    ```

3. Skript ausführen:

    ```bash
    python get_frequencies.py
    ```

## Verwendung

Sie können das Skript mit folgendem Befehl ausführen:

```bash
python get_frequencies.py -h
```

Dies zeigt die verfügbaren Optionen an:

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

### Kommandozeilen-Argumente

- `-c COUNTRY [COUNTRY ...], --country COUNTRY [COUNTRY ...]`: Geben Sie einen oder mehrere ISO-Alpha-2-Ländercodes an (z. B. `CH`, `DE`).
- `-t TYPE [TYPE ...], --type TYPE [TYPE ...]`: Geben Sie den Frequenztyp an. Optionen:
  - `airports`
  - `airspaces`
  - `military_aerodromes`
  - `military_heliports`
  - `civil_heliports`
  - Standard: alle.
- `-l LAT LON, --location LAT LON`: Ergebnisse auf ein Gebiet um einen Punkt eingrenzen, angegeben als Breiten- und Längengrad. Option wiederholen, um je einen Suchmittelpunkt pro Land anzugeben.
- `-r RADIUS, --radius RADIUS`: Radius (in Kilometern) um den Suchmittelpunkt angeben. Standard: kein Radius, bzw. 50 km, wenn eine Position angegeben ist.
- `-o {CHIRP-CSV,Console-JSON}, --output {CHIRP-CSV,Console-JSON}`: Ausgabeformat wählen. Standard: `Console-JSON`.
- `-s SUFFIX, --suffix SUFFIX`: Suffix an den Ausgabedateinamen anhängen.
- `-d, --debug`: Debug-Modus aktivieren (Ausgabe auf STDERR).

## Anwendungsbeispiele

1. **Frequenzen für die Schweiz (CH) abrufen:**

    ```bash
    python get_frequencies.py -c CH
    ```

2. **Flughafen-Frequenzen für Frankreich (FR) und Deutschland (DE) abrufen:**

    ```bash
    python get_frequencies.py -c FR DE -t airports
    ```

3. **Frequenzen im Umkreis von 50 km um einen Punkt abrufen (z. B. Zürich):**

    ```bash
    python get_frequencies.py -c CH -l 47.3726 8.5417 -r 50
    ```

4. **Frequenzen im CSV-Format exportieren:**

    ```bash
    python get_frequencies.py -c CH -o CHIRP-CSV
    ```

## 8,33-kHz-Kanalabstand

Das europäische Flugfunkband verwendet einen Kanalabstand von 8,33 kHz. Die in den AIPs veröffentlichten Frequenzen sind **Kanalbezeichner**, keine tatsächlichen HF-Frequenzen. Dieses Tool konvertiert Kanalbezeichner in tatsächliche Mittenfrequenzen gemäß ICAO Doc 9718.

Referenzen:
- [ICAO Doc 9718 Vol II - Frequenz-/Kanal-Zuweisungstabelle](https://www.icao.int/sites/default/files/FSMP/Doc.9718-Vol-II_Supplement_30June2017.pdf)
- [Ofcom - Understanding 8.33kHz frequencies and their specific channel number](https://www.ofcom.org.uk/siteassets/resources/documents/manage-your-licence/aeronautical/guidance/understanding-8.33khz-frequencies-and-their-specific-channel-number.pdf?v=323879)

## Datenherkunft

Die von `get_frequencies.py` verwendeten Daten stammen von OpenAIP. Wenn Sie fehlerhafte Informationen finden (z. B. ungenaue Frequenzdaten oder Bezeichnungen), bitten wir Sie, ein Issue zu eröffnen oder es direkt an OpenAIP zu melden:

[OpenAIP RFC](https://www.openaip.net/)

Ihre Arbeit ist von unschätzbarem Wert, und wir schätzen ihren Beitrag zur Luftfahrt-Community.

## Lizenz

Dieses Projekt ist unter der MIT-Lizenz lizenziert – siehe die [LICENSE](LICENSE)-Datei für Details.
