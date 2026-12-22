# 300K Rule: handoff summary (12 Dec 2026)
Countries: Japan, Korea, Italy, Russia. Unit = municipality (Japan census; Korea MOIS si/gun; ISTAT comuni; Russia: Rosstat 100k+ cities + Wikidata census values for towns). Japan also on merger-proof 1 km census grid.

Post-peak windows (peaks: Japan 2010, Italy 2014, Korea 2019, Russia 1993):
- Below 100k every country shrinks; 77-83% of places <100k shrank (avg of countries).
- 100-200k: -0.29%/yr vs national; 200-300k: -0.20; 300-500k: +0.20 (48% shrinking); 500k-1M: -0.09 (64%). => "300K rule".
- Absolute break-even (bootstrap): Japan ~450k [334k-670k] (2010-20; relative to national ~240k), Russia ~224k [149k-317k] (2010-21); Korea 300k-1M grows (Seoul satellites), Korea >1M shrinks; Italy: no size class grows post-2014.
- Moving threshold: Japan ~10k (1980-85) -> ~95k (2005-10) -> ~390k (2010-15) -> ~580k (2015-20) (curve flat near zero 300k-1M, crossing sensitive). Korea ~105k (2008-15) -> ~420k (2018-23). Italy ~2k (1980s) -> ~300 (2003-08) -> none (2015+). Russia ~330 (1970s) -> all shrink (1989-2002) -> ~240k (2002-21).
- Gibrat/Matthew slope (growth per 10x size): Japan ~+1%/yr flat 1980-2020; Korea 0.6-1.1; Italy 0.3-0.6; Russia 0.2-0.3.
- Distance (all 4 countries, post-peak): within ~30 km of a 1M+ city places do better at every size; remote places approach zero only at ~300k-1M. Distance coef significant (negative) in Japan, Italy, Russia; not Korea (n=159). Size coef strongly positive everywhere. See master/geo_distance_all_countries.csv, master/postpeak_growth_with_distance.csv, reports/distance_regressions.csv.
- Italy: size alone R2 0.15; + remoteness, 65+ share, region R2 0.53.
- Japan 1 km cells: 8,370 of 180,219 inhabited cells emptied 2010-2020 (Fukushima zone 394).
- Half-life of Japan 1k-30k municipalities ~37-51 yrs.
Caveats: GHSL grid unusable for growth-by-size (single census + regional back-casting). Russia small-town data via Wikidata is patchy; Russia 2021-25 compares census vs estimates. Korea data starts 2008 (registration, not census).
Key files: master/MASTER_population_long.csv; master/growth_windows_municipal.csv; master/headline_bucket_table_postpeak_nomin.csv; master/combined_postpeak_buckets.csv; master/*moving_threshold.csv; master/gibrat_slopes.csv; reports/300K_rule_chart_book.pdf.

Data fixes (12 Dec, midday): Tokyo now counted as ONE unit (code 13100, 23 wards combined), consistent with designated cities and Seoul; earlier versions double-counted Tokyo (aggregate + 23 wards), which inflated Japan's 100k-1M growth. Russian unit IDs fixed in growth windows.
