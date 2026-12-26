# The Rule of 300k

**Read the paper:** [Paper 1, GitHub draft v0.2, on the web](paper/Rule_of_300k_paper1.md) · [PDF](paper/Rule_of_300k_paper1_GitHub_draft_v0.2.pdf) · [short SocArXiv version](paper/Rule_of_300k_paper1_SocArXiv_v1.md) · all versions in [`paper/`](paper/)

Town and city size versus population growth in four countries that are already shrinking: **Japan, South Korea, Italy and Russia**.

**Main finding (preliminary).** In countries whose populations are already falling, towns and cities under ~300,000 people mostly shrink, and the smaller they are, the faster they shrink. In the decade after each country's peak, 76–84% of municipalities in each size class under 100k shrank. Measured against each country's own national rate, median growth climbs like a staircase with size and first turns positive at 300–500k: the **Rule of 300k**. The break-even size is not fixed: it rises as national growth falls (Japan: ~10k in the early 1980s, ~96k in 2005–10, ~400–600k after its 2010 peak; Spearman ρ = −0.79 across 50 country-windows; in recent five-year windows in Italy (from 2015–20) and Korea (from 2018–23) no size class grows). Underneath is a persistent Matthew effect: growth rises with size in all 29 country-windows tested, so Gibrat's law fails everywhere. For a given size, places farther from a 1M+ city grow more slowly in all four countries. Italy is the mildest case, mainly because of its dense mesh of small towns and Italians' low mobility, not because of immigration.

![Figure 3: post-peak growth by size, four countries combined](figures/paper1/fig3_combined_staircase_postpeak.png)
*Figure 3 of the paper: median growth relative to each country's national rate (left) and share of places shrinking (right), by size, in the decade after each country's population peak.*

## Key figures

**Every country, size class by size class (Figure 2).** Median growth by municipality size after each country's population peak, in ~5-year and ~10-year windows, absolute (top) and relative to each country's national rate (bottom). Small places shrink fastest in all four countries.

![Figure 2: growth by size in four countries, post-peak](figures/paper1/fig2_growth_by_size_postpeak.png)

**The break-even size moves (Figure 4).** Left: the town size above which places stop shrinking, over time. Right: the same against the whole country's growth; each point is one country in one window. When the country grows, even small towns can grow; when it shrinks, only big places hold steady.

![Figure 4: break-even size over time and against whole-country growth](figures/paper1/fig4_moving_threshold_4_countries.png)

## Where to go

| If you want to... | Go to |
|---|---|
| Read the paper | [Web version](paper/Rule_of_300k_paper1.md) · [PDF](paper/Rule_of_300k_paper1_GitHub_draft_v0.2.pdf) |
| Read the short version | [SocArXiv preprint v1 (web)](paper/Rule_of_300k_paper1_SocArXiv_v1.md) · [PDF](paper/Rule_of_300k_paper1_SocArXiv_v1.pdf) |
| See every chart with short notes | [`docs/300k_rule_chart_book.pdf`](docs/300k_rule_chart_book.pdf) |
| Get the key numbers and caveats fast | [`docs/FINDINGS.md`](docs/FINDINGS.md) |
| Use the data | [`data/processed/`](data/processed/) (start with `growth_windows_municipal.csv`) |
| Rebuild the figures | [Reproduce the paper 1 figures](#reproduce-the-paper-1-figures) below |
| Check a data source | [`docs/SOURCES.md`](docs/SOURCES.md) |

Status: paper 1 is posted here as a GitHub working-paper draft (v0.2, December 2026), with a shorter SocArXiv version ready to post. This repository is the most complete version: all data, exploratory figures and code. The SocArXiv preprint carries a selection, and any journal version will be shorter still. Numbers may change as the data is cleaned further.

## Contents
| Folder | What's in it |
|---|---|
| `data/processed/` | Analysis-ready tables. `MASTER_population_long.csv.gz` = one row per unit-year, all countries. `growth_windows_municipal.csv` = growth per municipality per window. Threshold, slope, distance and bucket tables behind every figure. |
| `data/raw/` | Original downloads (large ISTAT archives split into parts; see `data/raw/README.md`). GHSL grids not included. |
| `data/clean/` | Parsed per-source tables (Japan census 1980–2020 + 1 km mesh 2000–2020, Italy 1982–2025, Korea 2008–2025, Russia). |
| `figures/paper1/` | Figures 1–6 of paper 1 (Figures 7–9 are `S15`–`S17` in `figures/supplementary/`). |
| `figures/supplementary/` | Supporting figures. |
| `scripts/` | Python code used to parse sources and build every table and figure. `paper1_fig1.py`–`paper1_fig6.py` build the six main figures. |
| `paper/` | The paper: web version (`Rule_of_300k_paper1.md`), PDF, and a version index. |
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
- The EU GHSL global population grid is unsuitable for growth rates by size (single census input, regional back-casting), so it is not used for any growth result. It is used only to count settlements and measure how far apart they are (Figure 9, S17).

## License
Data and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT (see `LICENSE`). Underlying source data remain subject to their providers' terms.

**Exception (share-alike):** the Russian 100k+ city table (`data/clean/russia_100k_cities_census_1897_2025.csv`) and the Russian 100k+ city rows in `MASTER_population_long.csv.gz` (unit_id starting `RU100K:`) are derived from Russian Wikipedia's list of Russian cities with over 100,000 people and are licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), attribution: Wikipedia contributors (underlying figures from Rosstat). Wikidata-derived values are CC0.

## Citation
Culnane, L. F. (2026). *The Rule of 300k: in post-peak countries, only cities above about 300,000 people have a good chance of avoiding long-term population decline.* GitHub working paper, v0.2. https://github.com/lanceculnane/300k. Data and code: see `CITATION.cff`.
