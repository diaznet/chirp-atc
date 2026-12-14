# chirp-atc

Generates CHIRP memory CSVs of EU airband ATC frequencies for Quansheng radios, from
OpenAIP's public exports. `areas.yaml` declares what gets built; `build_all.py` builds it
all; GitHub Actions publishes one release per AIRAC cycle.

Run `python -m pytest -q` and `python build_all.py --country <CC> --report` before
proposing a change to areas or frequency handling. The report reads the same exports as
the build, so it costs one download and answers what the build will do.

## Adding or changing a country

1. Add it to `areas.yaml`: `name`, `country_code`, and `areas` only when the country-wide
   lists exceed the radio's memory. A country that fits needs no areas.
2. Size the areas with `python build_all.py --country <CC> --report`, which prints each
   area's channel count and names every channel no area covers. Iterate until nothing is
   uncovered and every area is under the limit. Expect several passes; the uncovered list
   names the airfield, so widen the nearest area or add one.
3. Hand-pick each area's `latitude`/`longitude` and verify it is the intended city. There
   is no geocoding anywhere in this project, by design: areas carry fixed coordinates so
   CI never depends on a geocoding service.
4. Update the Countries and Areas tables in all three READMEs, and this file's country
   count if you state one. Add the country's name to `site/i18n/{en,fr,de}.json` and a
   `site/flags/{cc}.svg` (see "Download site" below).
5. `python -m pytest -q`, then `python build_all.py --country <CC>` must exit 0.

## Rules that bite

**An area CSV over `Consts.CHIRP_MAX_CHANNELS` (200) fails the build.** Country-wide CSVs
are exempt, since they are expected to be too large to load as-is. A failing area needs a
smaller radius or a split, not a raised limit: 200 is the radio's memory.

**Area names must be ASCII and apostrophe-free**, because the name becomes a release asset
filename. GitHub rewrites asset names it cannot store verbatim (accents stripped,
apostrophe to `.`), the uploaded name then stops matching the local file, and the
workflow's cleanup step deletes it as "no longer generated". That silently dropped 12 CSVs
from `airac-2612`. `tests/test_areas.py` enforces this. Spaces are safe: `area_suffix()`
turns them into underscores, which GitHub keeps. Reference cities are display-only and
keep their accents.

**OpenAIP publishes channel designators, not RF frequencies.** `channel_to_frequency()`
converts them per ICAO Doc 9718 and emits 6-decimal MHz so the result lands on CHIRP's
8.33 kHz grid; coarser rounding leaves CHIRP unable to find a valid tuning step. The
function's docstring holds the mapping, the READMEs link the ICAO and Ofcom source
documents, and `.trail/learnings/` records the two incidents behind the current behaviour.
`TStep` stays `8.33` for EU airband.

**`geopy` is here for `geodesic()` distances only.** Its geocoders were removed with the
postal codes; adding one back reintroduces a CI dependency on Nominatim's 1 req/s policy,
which blocks CI IPs.

**Not every collection is an OpenAIP export.** `military_aerodromes`, `military_heliports`
and `civil_heliports` are airport-type subsets, sharing the `apt` file already downloaded
for `airports` (see `Consts.OEAIP_TYPES_MAPPING`); adding one costs no extra download, but
its OpenAIP type codes (`Consts.OEAIP_ENABLED_AIRPORT_TYPES`) must not overlap another
collection on the same export, or a channel appears in two CSVs
(`test_collections_sharing_an_export_never_overlap_type_codes` catches this). All five
collections fit every country's whole list under 200 channels, so areas only ever build
`build_all.AREA_TYPES` (airports, airspaces); a new collection is country-wide only unless
a future country makes one of these too large to load as-is.

## Conventions

- Constructor parameters are underscore-prefixed (`_country_code`, `_location`); plain
  names elsewhere.
- Constants live in the `Consts` class in `openaip_frequencies/consts.py`, with inline
  comments explaining each magic number (OpenAIP type codes especially).
- Module docstrings carry `Filename:` / `Description:` headers; methods use Google-style
  `Args:` / `Returns:` / `Raises:`.
- `ValueError` signals bad input (country code, location). Export downloads retry, then
  fail loudly.
- `loguru` for logging, disabled at package level and enabled by the consumer. Debug logs
  state inclusion and exclusion decisions.
- Lines run long here (the editor config used `--max-line-length=255`); match the file
  rather than reflowing it.

## The three READMEs

`README.md`, `README.fr.md` and `README.de.md` are kept in step. Change one, change all
three: translate prose and headings, and keep area names, country codes, coordinates,
radii, CLI output blocks and file paths identical across them. Paste the CLI usage block
from real `--help` output rather than editing it by hand.

Tables are ordered by ISO country code, so the three languages and `areas.yaml` agree
regardless of how each language spells a country.

## Releases

`airac.py` computes the current cycle; releases are tagged `airac-YYNN` and published on
the cycle's effective date. The workflow runs daily and no-ops when the current cycle
already has a release.

- Push to `main`: regenerates everything and updates the current release's assets in
  place, so merging changes what users download immediately.
- Push to any other branch: builds and keeps the CSVs as a workflow artifact, publishing
  nothing. Use this to check a country before merging.

The release carries one set per country plus one per area. Assets that are no longer
generated get deleted on each update, which is why asset names must match local filenames
exactly.

## Download site (GitHub Pages)

`build_site.py` turns `areas.yaml` plus whatever `build_all.py` wrote to `dist/` into the
static site at <https://diaznet.github.io/chirp-atc/>, in English (root), French (`/fr/`)
and German (`/de/`). It never reads the network itself: a dataset is only listed when its
CSV exists in `dist/`, so the site can't link to a file `build_all.py` skipped for having
no frequencies, and the two builds can't drift apart. Pages deploys only when the workflow
publishes a release (push to `main`, or a new AIRAC cycle), from the same `dist/` the
release itself was built from; other branches get `_site` as a workflow artifact only.
There is no separate workflow step per page type: `build_site.py` writes both the list and
the map in one call, so adding a page type there needs no workflow change.

Two page types per language, both showing the current AIRAC cycle linked to its release,
and a link to the other page type:
- `index.html`: one tile per country, Airports/Airspaces/area links, no JavaScript needed.
- `map.html`: the same data on a Leaflet map over OpenStreetMap tiles
  (`site/vendor/leaflet/`, BSD-2-Clause, vendored rather than CDN-loaded) and
  `site/countries.geojson` (filtered from Natural Earth's public-domain 50m admin-0
  countries, see `site/filter_borders.py`). Clicking a country's area shows that country's
  files; clicking a pin shows just that area's. A circle shows an area's search radius but
  is deliberately non-interactive (`interactive: false`), so a click anywhere inside it
  still reaches the country underneath — only the pin itself is a distinct target. Use a
  plain `L.icon()` for markers, not `L.Icon.Default`: the default class auto-detects its
  image folder from `leaflet.css`'s computed style, which breaks under a project Pages
  site's base path (observed: a doubled `.../images//vendor/leaflet/images/...` 404).
  `map.html` fetches `data.json` and `countries.geojson` at runtime instead of embedding
  them, so those heavier files are shared across all three languages rather than tripled.

Source lives in `site/`: `i18n/{en,fr,de}.json` for every page string and country name,
`flags/*.svg` (flag-icons, MIT, see `site/flags/LICENSE`), `countries.geojson` (see its
`.LICENSE` file), `style.css`. Adding a country needs an entry in all three `i18n/*.json`
files, a `site/flags/{cc}.svg`, and a border in `site/countries.geojson`; `tests/test_site.py`
fails fast on any of the three, parametrized over the real `areas.yaml`.

Site links are absolute (`/chirp-atc/...`), matching how GitHub Pages serves a project
site, not a user/org one. That means `file://` won't load them correctly; preview with
`python -m http.server` from inside the output directory instead.

<!-- trail:start -->
## Trail — repo context graph

This repo is indexed in `.trail/cache/`: small linked markdown nodes that explain each
system and carry exact file:line spans, kept in sync with the code through git.

For ANY task here — understanding how something works, finding where code lives,
or scoping a change — get context from the graph before grepping or opening
source files. Re-ask freely (it's cheap) and reuse literal identifiers you
already have (symbol, error string, file name) as the query. New to this repo?
Run `trail map` first — a token-budgeted orientation (dir clusters, hubs,
hotspots), no LLM, no key.

- Run `trail ask "<your question>" --source` → ranked nodes with the relevant
  code spans inlined (each hit's ≤8-line crux by default; `--full` for whole
  definitions when the crux isn't enough). Match the tool to the task shape:
  for understanding or editing, the top node IS the answer — cite its
  `covers:` file:line spans and edit straight from `--source`. For
  exhaustive tasks ("every occurrence / every caller of this pattern"), ranked
  results are top-N, not complete — run `trail grep "<literal>"` instead
  (exhaustive over indexed files, grouped by enclosing symbol), falling back
  to raw `grep -rn` only for unindexed files.
- `trail skeleton <file>` → every definition's signature + span, ~10× cheaper
  than reading the file; use it to skim an API surface.
- `trail callers <symbol>` gives precomputed, exact edges — who calls this.
  Add `--direction out` for what it calls, or `--depth N` to walk
  transitively for the full blast radius. For structural questions, skip
  ranking and use this directly.
- Or browse: `.trail/cache/INDEX.md` lists every node; follow the links.
- Monorepos and folders of multiple repos rank fairly across sub-projects —
  hits carry `[scope/]` labels naming which one they're from. Narrow with
  `trail ask "<task>" --in <scope>/` once you know where you're working.

If a returned span is truncated ("+N more lines"), open the file at that exact
range before finalizing. Only open source files when a node genuinely lacks a
needed detail, and then at the exact file:line the node points to — never
re-read whole files.

After big code changes, refresh the graph with `trail build` (deterministic,
no API key, $0).
<!-- trail:end -->
