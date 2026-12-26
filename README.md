# The Rule of 300k

**Read the paper:** [Paper 1, GitHub draft v0.1 (PDF)](paper/Rule_of_300k_paper1_GitHub_draft_v0.1.pdf) · all versions in [`paper/`](paper/)

Town and city size versus population growth in four countries that are already shrinking: **Japan, South Korea, Italy and Russia**.

**Main finding (preliminary).** After each country's population peak, municipalities under ~100k shrink in all four countries, and the median place keeps losing ground relative to its own country up to roughly 300k. Above ~300k, places are on average at break-even or growing. The smaller the place, the faster it shrinks: a stable "Matthew effect" (Gibrat's law fails in every country and period). The break-even size is not fixed. It rises as national growth falls (Japan: ~10k in the early 1980s, ~100k in 2005–10, ~400–600k in 2010–20). The break-even size tracks national growth closely (Spearman ρ = −0.79 across 50 country-windows; in Italy since 2015 and Korea since 2019 no size class grows). For a given size, places farther from a 1M+ city grow more slowly in all four countries.

Status: working data and figures for paper 1 (SocArXiv preprint in preparation). This repository is the most complete version: all data, exploratory figures and code. The SocArXiv preprint carries a selection, and any journal version will be shorter still. Numbers may change as the data is cleaned further.

## Contents
| Folder | What's in it |
|---|---|
| `data/processed/` | Analysis-ready tables. `MASTER_population_long.csv.gz` = one row per unit-year, all countries. `growth_windows_municipal.csv` = growth per municipality per window. Threshold, slope, distance and bucket tables behind every figure. |
| `data/raw/` | Original downloads (large ISTAT archives split into parts; see `data/raw/README.md`). GHSL grids not included. |
| `data/clean/` | Parsed per-source tables (Japan census 1980–2020 + 1 km mesh 2000–2020, Italy 1982–2025, Korea 2008–2025, Russia). |
| `figures/paper1/` | Six main figures for paper 1. |
| `figures/supplementary/` | Supporting figures. |
| `scripts/` | Python code used to parse sources and build every table and figure. `paper1_fig1.py`–`paper1_fig6.py` build the six main figures. |
| `docs/` | `FINDINGS.md` (key numbers and caveats), `SOURCES.md` (raw data links), `300k_rule_chart_book.pdf` (all figures with notes). |

## Reproduce the paper 1 figures
```bash
pip install -r requirements.txt
bash scripts/setup_workdir.sh      # builds work/ with copies of data/ in the layout the scripts expect
cd work
python3 scripts/paper1_fig1.py     # ...through paper1_fig6.py; output in work/figs/
```
Tested on Python 3.13; the rebuilt figures match `figures/paper1/` pixel for pixel.

## Data sources
- **Japan:** Census time series by municipality (e-Stat), 1980–2020; census 1 km mesh 2000–2020 (merger-proof).
- **South Korea:** Ministry of the Interior and Safety resident registration, si/gun/gu, 2008–2025.
- **Italy:** ISTAT reconstructed and current population by comune, 1982–2025; ISTAT boundaries.
- **Russia:** Rosstat census and estimates for all 174 cities over 100k (via Russian Wikipedia's compiled table), plus Wikidata census values for smaller towns.
- Coordinates: Wikidata, ISTAT. Full links in `docs/SOURCES.md`.

Original downloads are in `data/raw/` (~320 MB) except the GHSL grids (~3.3 GB, freely downloadable; see `docs/SOURCES.md`). The scripts expect them in a top-level `raw/` folder.

## Key definitions
- **Growth** = compound annual growth rate between two dates. **Relative growth** = a unit's growth minus its country's population-weighted growth over the same window.
- **Post-peak windows:** Japan 2010–20 (peak 2010), Korea 2019–25 (peak 2019), Italy 2014–25 (peak 2014), Russia 2010–21 (national peak 1993).
- **Units:** municipalities as officially defined. Tokyo's 23 wards, designated-city wards and Korea's metropolitan-city districts are combined into their cities. Japan merger steps (>4%/yr in a 5-year step) are excluded per window.

## Known caveats
- Russian small-town data (Wikidata) is incomplete; Russia 2021–25 compares census with estimates.
- Korean data is resident registration, not census, and starts in 2008.
- Russia's 2021 national total excludes Crimea and Sevastopol so growth is measured on the same territory as 2010.
- The EU GHSL global population grid was tested and found unsuitable for growth-by-size (single census input, regional back-casting).

## License
Data and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT (see `LICENSE`). Underlying source data remain subject to their providers' terms.

**Exception (share-alike):** the Russian 100k+ city table (`data/clean/russia_100k_cities_census_1897_2025.csv`) and the Russian 100k+ city rows in `MASTER_population_long.csv.gz` (unit_id starting `RU100K:`) are derived from Russian Wikipedia's list of Russian cities with over 100,000 people and are licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), attribution: Wikipedia contributors (underlying figures from Rosstat). Wikidata-derived values are CC0.

## Citation
Culnane, L. F. (2026). *The Rule of 300k* (data and code, version 0.1). See `CITATION.cff`.
