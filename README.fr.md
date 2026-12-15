🌐 [English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# chirp-atc
Fichiers CHIRP pour les fréquences ATC

Ce dépôt a pour but de générer des fichiers mémoire CHIRP à charger dans votre radio Quansheng.

<h2 align="center">🆕 Nouveau : choisissez les fichiers à télécharger<br>
<a href="https://diaznet.github.io/chirp-atc/fr/">Liste</a> | <a href="https://diaznet.github.io/chirp-atc/fr/map.html">Carte</a></h2>

<p align="center">
  <img src="img/qs.jpg" />
</p>


# Table des matières

- [CSV générés](#csv-générés)
    - [Tableau des pays](#tableau-des-pays)
    - [Tableau des zones](#tableau-des-zones)
- [Tout régénérer](#tout-régénérer)
- [get_frequencies.py](#get_frequenciespy)
    - [Fonctionnalités](#fonctionnalités)
    - [Installation](#installation)
    - [Utilisation](#utilisation)
        - [Arguments en ligne de commande](#arguments-en-ligne-de-commande)
    - [Exemples d'utilisation](#exemples-dutilisation)
    - [Attribution des données](#attribution-des-données)
    - [Licence](#licence)

# CSV générés

Les CSV générés sont disponibles dans l'onglet « Releases » de ce dépôt. Les publications suivent le cycle [AIRAC](https://fr.wikipedia.org/wiki/Publication_d%27information_a%C3%A9ronautique) : une nouvelle release (par ex. `airac-2611`) est publiée tous les 28 jours, à la date d'entrée en vigueur du cycle.

La dernière version de chaque fichier est toujours disponible via un lien stable, par exemple :
`https://github.com/diaznet/chirp-atc/releases/latest/download/FR_AIRPORTS_CORSE.CSV`

À noter : les données proviennent d'OpenAIP, une base de données communautaire qui n'est elle-même pas mise à jour selon le calendrier AIRAC.

Il y a un jeu par pays et un jeu par zone spécifique (voir [ci-dessous](#tableau-des-zones)).

Les aéroports et les espaces aériens sont aussi disponibles par zone. Les aérodromes militaires, les
héliports militaires et les héliports civils sont uniquement disponibles par pays : les listes de
chaque pays tiennent dans la mémoire d'une radio sans avoir besoin d'être découpées.

Pour d'autres CSV, faites une pull-request ou ouvrez une issue.

## Tableau des pays

Un jeu de CSV est généré pour chacun des pays ci-dessous. Une liste couvrant tout un pays
dépasse généralement la mémoire d'une radio : utilisez une liste de zone lorsqu'elle existe,
ou filtrez dans CHIRP.

| Pays               | Code | Listes de zones         |
|--------------------|------|-------------------------|
| Albanie            | AL   | fichier pays uniquement |
| Autriche           | AT   | country file only       |
| Bosnie-Herzégovine | BA   | fichier pays uniquement |
| Belgique           | BE   | fichier pays uniquement |
| Bulgarie           | BG   | fichier pays uniquement |
| Suisse             | CH   | fichier pays uniquement |
| Chypre             | CY   | fichier pays uniquement |
| Tchéquie           | CZ   | fichier pays uniquement |
| Allemagne          | DE   | 19                      |
| Danemark           | DK   | fichier pays uniquement |
| Estonie            | EE   | fichier pays uniquement |
| Espagne            | ES   | 14                      |
| Finlande           | FI   | fichier pays uniquement |
| France             | FR   | 19                      |
| Grande-Bretagne    | GB   | 14                      |
| Grèce              | GR   | fichier pays uniquement |
| Croatie            | HR   | fichier pays uniquement |
| Hongrie            | HU   | fichier pays uniquement |
| Irlande            | IE   | country file only       |
| Islande            | IS   | fichier pays uniquement |
| Italie             | IT   | 11                      |
| Lituanie           | LT   | fichier pays uniquement |
| Luxembourg         | LU   | country file only       |
| Lettonie           | LV   | fichier pays uniquement |
| Moldavie           | MD   | fichier pays uniquement |
| Macédoine du Nord  | MK   | fichier pays uniquement |
| Malte              | MT   | fichier pays uniquement |
| Pays-Bas           | NL   | country file only       |
| Norvège            | NO   | fichier pays uniquement |
| Pologne            | PL   | fichier pays uniquement |
| Portugal           | PT   | country file only       |
| Roumanie           | RO   | fichier pays uniquement |
| Serbie             | RS   | fichier pays uniquement |
| Suède              | SE   | fichier pays uniquement |
| Slovénie           | SI   | fichier pays uniquement |
| Slovaquie          | SK   | fichier pays uniquement |

## Tableau des zones

Étant donné que les anciens Quansheng ne peuvent gérer qu'environ 200 fréquences en mémoire, j'ai créé des listes plus petites, spécifiques à chaque zone.

Chaque liste de zone est vérifiée lors de la génération et fait échouer le build si elle dépasse les 200 canaux de la mémoire de la radio.

Le tableau suivant représente les CSV spécifiques aux zones actuellement générés :

| Pays            | Nom de la zone                 | Coordonnées (lat, lon) | Rayon (km) | Ville de référence  |
|-----------------|--------------------------------|------------------------|------------|---------------------|
| Allemagne       | Baden-Wuerttemberg             | 48.7758, 9.1829        | 120        | Stuttgart           |
| Allemagne       | Bayern-Nord                    | 49.4521, 11.0767       | 120        | Nuremberg           |
| Allemagne       | Bayern-Sued                    | 48.1351, 11.5820       | 120        | Munich              |
| Allemagne       | Berlin-Brandenburg             | 52.5200, 13.4050       | 120        | Berlin              |
| Allemagne       | Bodensee-Allgaeu               | 47.6500, 9.4800        | 110        | Friedrichshafen     |
| Allemagne       | Hessen                         | 50.1109, 8.6821        | 120        | Francfort           |
| Allemagne       | Mecklenburg-Vorpommern         | 54.0924, 12.0991       | 150        | Rostock             |
| Allemagne       | Niederbayern                   | 48.8333, 12.9667       | 120        | Deggendorf          |
| Allemagne       | Niedersachsen                  | 52.3759, 9.7320        | 120        | Hanovre             |
| Allemagne       | Nordfriesland                  | 54.4858, 9.0506        | 90         | Husum               |
| Allemagne       | Nordhessen                     | 51.3127, 9.4797        | 120        | Cassel              |
| Allemagne       | Nordrhein-Westfalen            | 51.2277, 6.7735        | 120        | Düsseldorf          |
| Allemagne       | Rheinland-Pfalz-Saarland       | 49.9929, 8.2473        | 150        | Mayence             |
| Allemagne       | Sachsen-Ost                    | 51.0504, 13.7373       | 120        | Dresde              |
| Allemagne       | Sachsen-Thueringen             | 51.3397, 12.3731       | 120        | Leipzig             |
| Allemagne       | Schleswig-Holstein-Hamburg     | 53.5511, 9.9937        | 120        | Hambourg            |
| Allemagne       | Suedbaden                      | 47.9990, 7.8421        | 110        | Fribourg-en-Brisgau |
| Allemagne       | Thueringen                     | 50.9848, 11.0299       | 120        | Erfurt              |
| Allemagne       | Weser-Ems                      | 53.1435, 8.2146        | 120        | Oldenburg           |
| Espagne         | Andalucia Occidental           | 37.3891, -5.9845       | 150        | Séville             |
| Espagne         | Andalucia Oriental             | 36.7213, -4.4214       | 220        | Málaga              |
| Espagne         | Aragon-Navarra                 | 41.6488, -0.8891       | 150        | Saragosse           |
| Espagne         | Asturias-Leon                  | 43.3619, -5.8494       | 150        | Oviedo              |
| Espagne         | Baleares                       | 39.5696, 2.6502        | 150        | Palma               |
| Espagne         | Canarias                       | 28.3000, -15.9000      | 250        | Las Palmas          |
| Espagne         | Castilla y Leon                | 41.6523, -4.7245       | 150        | Valladolid          |
| Espagne         | Cataluna                       | 41.3874, 2.1686        | 150        | Barcelone           |
| Espagne         | Extremadura                    | 38.9165, -6.3436       | 150        | Mérida              |
| Espagne         | Galicia                        | 43.3623, -8.4115       | 150        | La Corogne          |
| Espagne         | Levante                        | 39.4699, -0.3763       | 150        | Valence             |
| Espagne         | Madrid-Centro                  | 40.4168, -3.7038       | 200        | Madrid              |
| Espagne         | Murcia-Almeria                 | 37.9922, -1.1307       | 150        | Murcie              |
| Espagne         | Pais Vasco-Cantabria           | 43.2630, -2.9350       | 150        | Bilbao              |
| France          | Bordeaux-Aquitaine             | 44.8375, -0.5874       | 150        | Bordeaux            |
| France          | Bourgogne-Franche-Comte        | 47.3229, 5.0375        | 150        | Dijon               |
| France          | Bretagne Ouest                 | 47.997, -4.0911        | 150        | Quimper             |
| France          | Corse                          | 42.3069, 9.1507        | 100        | Corte               |
| France          | Cote-Azur                      | 43.7034, 7.2663        | 130        | Nice                |
| France          | Grand Est Est                  | 48.5977, 7.7858        | 150        | Strasbourg          |
| France          | Grand Est Ouest                | 48.6937, 6.1834        | 165        | Nancy               |
| France          | Hauts-de-France Est            | 50.6302, 3.0763        | 150        | Lille               |
| France          | Hauts-de-France Ouest          | 49.9004, 2.2897        | 150        | Amiens              |
| France          | Ile-de-France                  | 48.8566, 2.3522        | 150        | Paris               |
| France          | Languedoc-Roussillon           | 43.6078, 3.8856        | 150        | Montpellier         |
| France          | Massif-Central                 | 46.3406, 2.6044        | 180        | Montluçon           |
| France          | Midi-Pyrenees                  | 43.6054, 1.44          | 150        | Toulouse            |
| France          | Normandie-Bretagne Est         | 49.1199, -1.0883       | 150        | Saint-Lô            |
| France          | Pays de la Loire               | 47.4918, -0.5445       | 180        | Angers              |
| France          | Poitou-Charentes               | 46.5836, 0.3595        | 150        | Poitiers            |
| France          | Provence-Alpes-Cote-Azur       | 43.3276, 5.3867        | 150        | Marseille           |
| France          | Pyrenees-Atlantiques           | 43.2951, -0.3708       | 100        | Pau                 |
| France          | Rhone-Alpes                    | 45.7578, 4.832         | 180        | Lyon                |
| Grande-Bretagne | Cornwall                       | 50.2632, -5.0510       | 100        | Truro               |
| Grande-Bretagne | East Anglia                    | 52.6309, 1.2974        | 80         | Norwich             |
| Grande-Bretagne | London and South East          | 51.5074, -0.1278       | 150        | Londres             |
| Grande-Bretagne | Midlands                       | 52.4949, -1.8518       | 150        | Birmingham          |
| Grande-Bretagne | North East England             | 54.9738, -1.6132       | 150        | Newcastle upon Tyne |
| Grande-Bretagne | North West England             | 53.4425, -2.2325       | 150        | Manchester          |
| Grande-Bretagne | Northern Ireland               | 54.5973, -5.9301       | 120        | Belfast             |
| Grande-Bretagne | Scotland Central Belt          | 55.8612, -4.2502       | 150        | Glasgow             |
| Grande-Bretagne | Scotland Highlands and Islands | 57.4778, -4.2247       | 210        | Inverness           |
| Grande-Bretagne | Scotland North                 | 57.1482, -2.0928       | 150        | Aberdeen            |
| Grande-Bretagne | Shetland                       | 60.1552, -1.1465       | 80         | Lerwick             |
| Grande-Bretagne | South West England             | 51.4538, -2.5973       | 150        | Bristol             |
| Grande-Bretagne | Wales                          | 51.4817, -3.1792       | 150        | Cardiff             |
| Grande-Bretagne | Yorkshire and Humber           | 53.7974, -1.5438       | 150        | Leeds               |
| Italie          | Abruzzo-Marche                 | 42.4618, 14.2161       | 150        | Pescara             |
| Italie          | Calabria-Basilicata            | 38.9650, 16.2600       | 150        | Lamezia Terme       |
| Italie          | Campania-Molise                | 40.8518, 14.2681       | 150        | Naples              |
| Italie          | Centro                         | 43.7696, 11.2558       | 150        | Florence            |
| Italie          | Nord-Est                       | 45.4408, 12.3155       | 150        | Venise              |
| Italie          | Nord-Ovest                     | 45.4642, 9.1900        | 150        | Milan               |
| Italie          | Piemonte-Liguria               | 45.0703, 7.6869        | 150        | Turin               |
| Italie          | Puglia                         | 41.1171, 16.8719       | 180        | Bari                |
| Italie          | Roma                           | 41.9028, 12.4964       | 150        | Rome                |
| Italie          | Sardegna                       | 39.9000, 9.1000        | 180        | Oristano            |
| Italie          | Sicilia                        | 37.5667, 14.2667       | 280        | Enna                |

# Tout régénérer

`build_all.py` régénère en un seul processus tous les CSV déclarés dans `areas.yaml`, en ne
téléchargeant qu'une fois chaque export OpenAIP, partagé entre les zones d'un même pays.
C'est ce que la CI exécute.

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

Chaque liste de zone doit tenir dans les 200 canaux de la mémoire de la radio ; la
génération échoue si l'une dépasse cette limite, donc une nouvelle zone doit avoir un rayon
qui l'y maintient. Les listes couvrant tout un pays en sont exemptées : elles sont trop
grandes par nature, utilisez donc une liste de zone ou filtrez dans CHIRP.

# get_frequencies.py

`get_frequencies.py` est un outil en ligne de commande (CLI) conçu pour extraire les fréquences ATC depuis OpenAIP.

## Fonctionnalités

- Extrait les fréquences ATC d'OpenAIP en fonction d'un pays ou d'une région.
- Permet le filtrage par type de fréquence (aéroports, espaces aériens, aérodromes militaires, héliports militaires, héliports civils).
- Prend en charge la spécification d'un centre de recherche (latitude/longitude) et d'un rayon pour une zone géographique ciblée.
- Produit les données au format `CHIRP-CSV` ou `Console-JSON`.
- Prend en charge un mode débogage pour le dépannage.

## Installation

Pour utiliser `get_frequencies.py`, assurez-vous d'avoir Python 3.x installé sur votre système. Suivez ensuite les étapes ci-dessous :

1. Clonez le dépôt :

    ```bash
    git clone https://github.com/diaznet/chirp-atc.git
    cd chirp-atc
    git checkout
    ```

2. Installez les dépendances requises :

    ```bash
    pip install -r requirements.txt
    ```

3. Exécutez le script :

    ```bash
    python get_frequencies.py
    ```

## Utilisation

Vous pouvez exécuter le script avec la commande suivante :

```bash
python get_frequencies.py -h
```

Cela affichera les options disponibles :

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

### Arguments en ligne de commande

- `-c COUNTRY [COUNTRY ...], --country COUNTRY [COUNTRY ...]` : Spécifiez un ou plusieurs codes pays ISO alpha-2 (ex. : `CH`, `FR`).
- `-t TYPE [TYPE ...], --type TYPE [TYPE ...]` : Spécifiez le type de fréquences à récupérer. Options :
  - `airports`
  - `airspaces`
  - `military_aerodromes`
  - `military_heliports`
  - `civil_heliports`
  - Par défaut : tous.
- `-l LAT LON, --location LAT LON` : Affinez les résultats autour d'un point, indiqué par sa latitude et sa longitude. Répétez l'option pour associer un centre de recherche à chaque pays.
- `-r RADIUS, --radius RADIUS` : Spécifiez le rayon (en kilomètres) autour du centre de recherche. Par défaut : aucun rayon, ou 50 km lorsqu'une position est indiquée.
- `-o {CHIRP-CSV,Console-JSON}, --output {CHIRP-CSV,Console-JSON}` : Choisissez le format de sortie. Par défaut : `Console-JSON`.
- `-s SUFFIX, --suffix SUFFIX` : Ajoutez un suffixe au nom du fichier de sortie.
- `-d, --debug` : Activez le mode débogage (sortie sur STDERR).

## Exemples d'utilisation

1. **Obtenir les fréquences pour la Suisse (CH) :**

    ```bash
    python get_frequencies.py -c CH
    ```

2. **Obtenir les fréquences des aéroports en France (FR) et en Allemagne (DE) :**

    ```bash
    python get_frequencies.py -c FR DE -t airports
    ```

3. **Obtenir les fréquences dans un rayon de 50 km autour d'un point (ex. : Lyon) :**

    ```bash
    python get_frequencies.py -c FR -l 45.7578 4.8320 -r 50
    ```

4. **Exporter les fréquences au format CSV :**

    ```bash
    python get_frequencies.py -c CH -o CHIRP-CSV
    ```

## Espacement des canaux 8,33 kHz

La bande aéronautique européenne utilise un espacement de canaux de 8,33 kHz. Les fréquences publiées dans les AIP sont des **désignateurs de canaux**, pas des fréquences RF réelles. Cet outil convertit les désignateurs de canaux en fréquences centrales réelles selon le Doc 9718 de l'OACI.

Références :
- [OACI Doc 9718 Vol II - Tableau d'attribution des fréquences/canaux](https://www.icao.int/sites/default/files/FSMP/Doc.9718-Vol-II_Supplement_30June2017.pdf)
- [Ofcom - Understanding 8.33kHz frequencies and their specific channel number](https://www.ofcom.org.uk/siteassets/resources/documents/manage-your-licence/aeronautical/guidance/understanding-8.33khz-frequencies-and-their-specific-channel-number.pdf?v=323879)

## Attribution des données

Les données utilisées par `get_frequencies.py` proviennent d'OpenAIP. Si vous trouvez des informations incorrectes (fréquences ou noms erronés), nous vous encourageons à ouvrir une issue ou à le signaler directement à OpenAIP :

[OpenAIP RFC](https://www.openaip.net/)

Leur travail est inestimable et nous apprécions leurs contributions à la communauté aéronautique.

## Licence

Ce projet est sous licence MIT - consultez le fichier [LICENSE](LICENSE) pour plus de détails.
