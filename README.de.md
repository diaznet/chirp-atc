🌐 [English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# chirp-atc
CHIRP-Dateien für ATC-Frequenzen

Dieses Repository generiert CHIRP-Speicherdateien zum Laden in Ihr Quansheng-Funkgerät.


<p align="center">
  <img src="img/qs.jpg" />
</p>


# Inhaltsverzeichnis

- [Generierte CSVs](#generierte-csvs)
    - [Länder-Tabelle](#länder-tabelle)
    - [Gebiets-Tabelle](#gebiets-tabelle)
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
`https://github.com/diaznet/chirp-atc/releases/latest/download/CH_AIRPORTS_GENEVA-LEMAN.CSV`

Hinweis: Die Daten stammen von OpenAIP, einer von der Community gepflegten Datenbank, die selbst nicht nach dem AIRAC-Zeitplan aktualisiert wird.

Es gibt einen Satz pro Land und einen Satz pro spezifischem Gebiet (siehe [unten](#gebiets-tabelle)).

Für weitere CSVs erstellen Sie bitte einen Pull-Request oder eröffnen Sie ein Issue.

## Länder-Tabelle

Für jedes der folgenden Länder wird ein Satz CSVs erzeugt. Eine landesweite Liste enthält
meist mehr Kanäle, als ein Funkgerät speichern kann: Verwenden Sie nach Möglichkeit eine
Gebietsliste oder filtern Sie in CHIRP.

| Land           | Code | Gebietslisten     |
|----------------|------|-------------------|
| Großbritannien | GB   | 9                 |
| Schweiz        | CH   | 10                |
| Frankreich     | FR   | 15                |
| Belgien        | BE   | 1                 |
| Österreich     | AT   | country file only |
| Irland         | IE   | country file only |
| Portugal       | PT   | country file only |
| Luxemburg      | LU   | country file only |
| Niederlande    | NL   | country file only |
| Spanien        | ES   | 14                |
| Italien        | IT   | 11                |
| Deutschland    | DE   | 19                |

## Gebiets-Tabelle

Da ältere Quansheng-Funkgeräte nur etwa 200 Frequenzen im Speicher verwalten können, habe ich kleinere, gebietsspezifische Listen erstellt.

Jede Gebietsliste wird beim Build geprüft und lässt den Build fehlschlagen, wenn sie die 200 Speicherkanäle des Funkgeräts überschreitet.

Die folgende Tabelle zeigt die aktuell generierten gebietsspezifischen CSVs:

| Land           | Gebietsname                | Koordinaten (Lat, Lon) | Radius (km) | Referenzstadt       |
|----------------|----------------------------|------------------------|-------------|---------------------|
| Schweiz        | Geneva-Leman               | 46.1868, 6.1283        | 50          | Genf                |
| Schweiz        | Lausanne-Vaud              | 46.5538, 6.6884        | 50          | Lausanne            |
| Schweiz        | Fribourg-Gruyère           | 46.8035, 7.1556        | 50          | Freiburg            |
| Schweiz        | Neuchatel-Jura             | 46.9952, 6.9313        | 50          | Neuenburg           |
| Schweiz        | Bern-Capital               | 46.9458, 7.4461        | 50          | Bern                |
| Schweiz        | Basel-North                | 47.564, 7.5836         | 50          | Basel               |
| Schweiz        | Valais-Mountains           | 46.2303, 7.357         | 50          | Sitten              |
| Schweiz        | Lucerne-Central            | 47.0556, 8.3007        | 50          | Luzern              |
| Schweiz        | Zurich-Metropolis          | 47.3726, 8.5417        | 50          | Zürich              |
| Schweiz        | Ticino-South               | 46.0068, 8.9505        | 50          | Lugano              |
| Frankreich     | Île-de-France              | 47.9112, 1.9113        | 150         | Orléans             |
| Frankreich     | Normandie-Bretagne Est     | 49.1199, -1.0883       | 150         | Saint-Lô            |
| Frankreich     | Bretagne Ouest             | 47.997, -4.0911        | 150         | Quimper             |
| Frankreich     | Pays de la Loire           | 47.4918, -0.5445       | 150         | Angers              |
| Frankreich     | Poitou-Charentes           | 46.5836, 0.3595        | 150         | Poitiers            |
| Frankreich     | Bordeaux-Aquitaine         | 44.8375, -0.5874       | 150         | Bordeaux            |
| Frankreich     | Midi-Pyrénées              | 43.6054, 1.44          | 150         | Toulouse            |
| Frankreich     | Languedoc-Roussillon       | 43.6078, 3.8856        | 150         | Montpellier         |
| Frankreich     | Provence-Alpes-Côte d'Azur | 43.3276, 5.3867        | 150         | Marseille           |
| Frankreich     | Rhône-Alpes                | 45.7578, 4.832         | 150         | Lyon                |
| Frankreich     | Bourgogne-Franche-Comté    | 47.3229, 5.0375        | 150         | Dijon               |
| Frankreich     | Grand Est Ouest            | 48.6937, 6.1834        | 150         | Nancy               |
| Frankreich     | Grand Est Est              | 48.5977, 7.7858        | 150         | Straßburg           |
| Frankreich     | Hauts-de-France Ouest      | 49.9004, 2.2897        | 150         | Amiens              |
| Frankreich     | Hauts-de-France Est        | 50.6302, 3.0763        | 150         | Lille               |
| Großbritannien | London and South East      | 51.5074, -0.1278       | 150         | London              |
| Großbritannien | Midlands                   | 52.4949, -1.8518       | 150         | Birmingham          |
| Großbritannien | North West England         | 53.4425, -2.2325       | 150         | Manchester          |
| Großbritannien | Yorkshire and Humber       | 53.7974, -1.5438       | 150         | Leeds               |
| Großbritannien | North East England         | 54.9738, -1.6132       | 150         | Newcastle upon Tyne |
| Großbritannien | South West England         | 51.4538, -2.5973       | 150         | Bristol             |
| Großbritannien | Wales                      | 51.4817, -3.1792       | 150         | Cardiff             |
| Großbritannien | Scotland Central Belt      | 55.8612, -4.2502       | 150         | Glasgow             |
| Großbritannien | Scotland North             | 57.1482, -2.0928       | 150         | Aberdeen            |
| Belgien        | Belgium                    | 50.8469, 4.3667        | 100         | Brüssel             |
| Spanien        | Madrid-Centro              | 40.4168, -3.7038       | 200         | Madrid              |
| Spanien        | Cataluna                   | 41.3874, 2.1686        | 150         | Barcelona           |
| Spanien        | Levante                    | 39.4699, -0.3763       | 150         | Valencia            |
| Spanien        | Andalucia Occidental       | 37.3891, -5.9845       | 150         | Sevilla             |
| Spanien        | Andalucia Oriental         | 36.7213, -4.4214       | 220         | Málaga              |
| Spanien        | Pais Vasco-Cantabria       | 43.2630, -2.9350       | 150         | Bilbao              |
| Spanien        | Galicia                    | 43.3623, -8.4115       | 150         | A Coruña            |
| Spanien        | Aragon-Navarra             | 41.6488, -0.8891       | 150         | Saragossa           |
| Spanien        | Baleares                   | 39.5696, 2.6502        | 150         | Palma               |
| Spanien        | Murcia-Almeria             | 37.9922, -1.1307       | 150         | Murcia              |
| Spanien        | Castilla y Leon            | 41.6523, -4.7245       | 150         | Valladolid          |
| Spanien        | Asturias-Leon              | 43.3619, -5.8494       | 150         | Oviedo              |
| Spanien        | Extremadura                | 38.9165, -6.3436       | 150         | Mérida              |
| Spanien        | Canarias                   | 28.3000, -15.9000      | 250         | Las Palmas          |
| Italien        | Nord-Ovest                 | 45.4642, 9.1900        | 150         | Mailand             |
| Italien        | Piemonte-Liguria           | 45.0703, 7.6869        | 150         | Turin               |
| Italien        | Nord-Est                   | 45.4408, 12.3155       | 150         | Venedig             |
| Italien        | Centro                     | 43.7696, 11.2558       | 150         | Florenz             |
| Italien        | Roma                       | 41.9028, 12.4964       | 150         | Rom                 |
| Italien        | Abruzzo-Marche             | 42.4618, 14.2161       | 150         | Pescara             |
| Italien        | Campania-Molise            | 40.8518, 14.2681       | 150         | Neapel              |
| Italien        | Puglia                     | 41.1171, 16.8719       | 180         | Bari                |
| Italien        | Calabria-Basilicata        | 38.9650, 16.2600       | 150         | Lamezia Terme       |
| Italien        | Sicilia                    | 37.5667, 14.2667       | 280         | Enna                |
| Italien        | Sardegna                   | 39.9000, 9.1000        | 180         | Oristano            |
| Deutschland    | Schleswig-Holstein-Hamburg | 53.5511, 9.9937        | 120         | Hamburg             |
| Deutschland    | Nordfriesland              | 54.4858, 9.0506        | 90          | Husum               |
| Deutschland    | Mecklenburg-Vorpommern     | 54.0924, 12.0991       | 150         | Rostock             |
| Deutschland    | Berlin-Brandenburg         | 52.5200, 13.4050       | 120         | Berlin              |
| Deutschland    | Niedersachsen              | 52.3759, 9.7320        | 120         | Hannover            |
| Deutschland    | Weser-Ems                  | 53.1435, 8.2146        | 120         | Oldenburg           |
| Deutschland    | Nordrhein-Westfalen        | 51.2277, 6.7735        | 120         | Düsseldorf          |
| Deutschland    | Sachsen-Thueringen         | 51.3397, 12.3731       | 120         | Leipzig             |
| Deutschland    | Sachsen-Ost                | 51.0504, 13.7373       | 120         | Dresden             |
| Deutschland    | Thueringen                 | 50.9848, 11.0299       | 120         | Erfurt              |
| Deutschland    | Nordhessen                 | 51.3127, 9.4797        | 120         | Kassel              |
| Deutschland    | Hessen                     | 50.1109, 8.6821        | 120         | Frankfurt           |
| Deutschland    | Rheinland-Pfalz-Saarland   | 49.9929, 8.2473        | 150         | Mainz               |
| Deutschland    | Baden-Wuerttemberg         | 48.7758, 9.1829        | 120         | Stuttgart           |
| Deutschland    | Bayern-Nord                | 49.4521, 11.0767       | 120         | Nürnberg            |
| Deutschland    | Bayern-Sued                | 48.1351, 11.5820       | 120         | München             |
| Deutschland    | Niederbayern               | 48.8333, 12.9667       | 120         | Deggendorf          |
| Deutschland    | Bodensee-Allgaeu           | 47.6500, 9.4800        | 110         | Friedrichshafen     |
| Deutschland    | Suedbaden                  | 47.9990, 7.8421        | 110         | Freiburg            |

# get_frequencies.py

`get_frequencies.py` ist ein Kommandozeilen-Tool (CLI) zum Extrahieren von ATC-Frequenzen aus OpenAIP.

## Funktionen

- Extrahiert ATC-Frequenzen aus OpenAIP basierend auf Land oder Region.
- Ermöglicht Filterung nach Frequenztyp (Flughäfen, Lufträume).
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
                        Types of frequencies. Supported values are 'airports', 'airspaces'. Defaults to all.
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
