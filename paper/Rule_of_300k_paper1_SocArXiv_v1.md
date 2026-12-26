# The Rule of 300k: in post-peak countries, only cities above about 300,000 people have a good chance of avoiding long-term population decline

**L. F. Culnane**

Independent researcher · Correspondence, data and code: https://github.com/lanceculnane/300k

SocArXiv preprint, version 1 · December 2026 · Not peer reviewed · [PDF](Rule_of_300k_paper1_SocArXiv_v1.pdf)

## Abstract

In countries whose populations are already falling, most towns and cities below about 300,000 people are shrinking, and the smaller they are, the faster they shrink. I assemble municipal population panels for Japan (census, 1980–2020), South Korea (resident registration, 2008–2025), Italy (ISTAT, 1982–2025 on fixed boundaries) and Russia (censuses, 1959–2021), covering about 11,000 municipalities, and apply one method to all four. In the decade after each national peak, 76–84% of municipalities in every size class under 100,000 shrank. Relative to national growth, the median place under 1,000 people grew 1.63 percentage points a year more slowly than its country, and the median place of 200,000–300,000 people 0.19 points more slowly, while the median place of 300,000–500,000 grew 0.21 points faster; this is also the first size class in which fewer than half of places shrank. I call this regularity the Rule of 300k. The break-even size is not fixed: across 50 country-windows it rises as national growth falls (Spearman ρ = −0.79). In Japan it moved from about 10,000 people in the early 1980s to roughly 400,000–600,000 after the 2010 peak. Robust regressions of growth on log size are positive in all 29 country-windows tested, rejecting both Gibrat’s law and counterurbanization in favour of a persistent Matthew effect, and distance from a city of 1 million or more lowers growth in all four countries. Data and code are openly available.

**Keywords:** population decline; shrinking cities; city size; Gibrat’s law; Matthew effect; cumulative advantage; Japan; South Korea; Italy; Russia

## 1. Introduction

The United Nations counts 63 countries, home to 28% of the world’s people, whose populations have already peaked (United Nations 2024). Japan, South Korea, Italy and Russia are among the furthest along that path. All four have had below-replacement fertility for decades, and their national populations peaked in about 2010 (Japan), 2014 (Italy), 2019 (South Korea, resident registration) and 1993 (Russia). Because population momentum keeps totals rising for decades after fertility falls (Keyfitz 1971), and because official projections have repeatedly overestimated future births and population (Keilman 1998; National Research Council 2000; Okita 2009), the clearest view of what lies ahead for other low-fertility countries comes from studying the places where decline has already arrived.

This paper asks a simple question of those four countries: how does a place’s growth depend on its size once the nation as a whole is shrinking? Two benchmarks frame the answer. Gibrat’s law holds that growth is independent of size, which generates the near-Zipf distribution of city sizes found in many countries (Gibrat 1931; Zipf 1949; Gabaix 1999; Eeckhout 2004). Theories of counterurbanization and differential urbanization predict the opposite of concentration: population shifting from large cities to smaller places at later stages of development (Berry 1976; Champion 1989; Geyer and Kontuly 1993). A third possibility is cumulative advantage, or the Matthew effect, in which larger units grow faster and small ones fall further behind each year (Merton 1968; Simon 1955; DiPrete and Eirich 2006; Perc 2014). The size–growth relationship is known to change over time and with structural transformation (Desmet and Rappaport 2017; Michaels, Rauch and Redding 2012), so which description fits post-peak countries is an empirical question.

A large literature documents shrinking cities in Europe, North America and Japan (Oswalt and Rieniets 2006; Martinez-Fernandez et al. 2012; Haase et al. 2014; Hartt 2018; Mallach, Haase and Hattori 2017). Depopulation and ageing reinforce each other in Italian municipalities (Reynaud and Miccoli 2018); most Russian cities, especially small and medium-sized ones, are shrinking (Batunova and Gunko 2018); and in Japan and Korea, indices of “local extinction” have classified hundreds of municipalities as at risk (Masuda 2014; Lee 2016). Distance to large urban centres is a recurring correlate of slower growth (Partridge et al. 2008). What is missing is a simple, comparative, size-based description for countries that have already peaked: how fast places of each size are shrinking, at what size the shrinking stops, and whether that size is stable.

The paper makes four contributions. First, it builds harmonised municipal panels for four post-peak countries and publishes all data and code. Second, it shows that in the post-peak regime the median municipality loses ground relative to its own country at every size up to about 300,000, and that the share of places shrinking falls below one half only above that size. Third, it shows that this break-even size rises as national growth falls, so the same process yields a “Rule of 100k” in low-fertility countries that are still growing and a “Rule of 300k” in shrinking ones. Fourth, it measures the Matthew effect directly and shows that a stable size advantage combined with a falling national rate is enough to explain the rising threshold; proximity to a large city lowers the threshold.

A simple number can be misread, and a published threshold could become a self-fulfilling prophecy (Merton 1948; Kondo 2024). The opposite error is also common: planning in shrinking places often ignores or underestimates decline (Batunova and Gunko 2018; Hattori, Kaido and Matsuyuki 2017). The rule is therefore offered as a description of current observations, with its conditions stated, not as a forecast for any individual place.

## 2. Data

The analysis uses the lowest administrative level with consistent population counts in each country, referred to throughout as *municipalities*: Japan’s cities, towns and villages; Korea’s *si/gun/gu* (cities, counties and districts); Italy’s *comuni*; and Russia’s cities and towns. Table 1 summarises the main post-peak panel.

**Table 1.** Data sources and main post-peak panel.

| Country | Source | Years used | Units in main window | Population covered | National peak |
| --- | --- | --- | --- | --- | --- |
| Japan | Population Census (e-Stat); 1 km census grid 2000–2020 | 1980–2020, every 5 years | 1,706 (2010–2020) | 127.8 million | ~2010 |
| South Korea | MOIS resident registration | 2008–2025, annual | 160 (2019–2025) | 51.8 million | 2019 |
| Italy | ISTAT reconstructed series and POSAS, 2021 boundaries | 1982–1991, 2002–2025, annual | 7,878 (2014–2025) | 60.3 million | 2014 |
| Russia | Rosstat censuses (cities ≥100,000); Wikidata census values (smaller towns) | 1959–2021 censuses; 2025 estimates for large cities | 1,255 (2010–2021) | 88.6 million | 1993 |

**Japan.** Census populations for 1980–2020 are used on the boundaries of each census year. Wards of designated cities are combined into their parent cities, and Tokyo’s 23 special wards into one unit. Japan’s Heisei amalgamations cut the number of municipalities from 3,232 in 1999 to 1,727 in 2010, so units are harmonised in four steps: (1) status changes without a change of territory are linked across censuses by prefecture, name stem and a near-identical population; (2) the few mergers of 2010–2020 are folded onto 2020 boundaries, so the post-peak windows use fixed territory; (3) for earlier windows, a municipality whose growth in any five-year step exceeds +4% per year is dropped from windows containing that step (declines are never used as an exclusion rule); and (4) the twelve Fukushima municipalities affected by the 2011 nuclear evacuation are excluded from windows after 2010. As a merger-proof check, settlements were also rebuilt from the official 1 km census grid for 2000–2020 as contiguous cells (8-connected) with at least 300 residents per km².

**South Korea.** Annual resident-registration counts for every si/gun/gu, 2008–2025, come from the Ministry of the Interior and Safety. Metropolitan cities are single units. Renamed provinces and recoded units are harmonised, and the reorganisations of the period (Changwon with Masan and Jinhae; Cheongwon into Cheongju; Gunwi into Daegu; the conversions of Dangjin and Yeoju) are folded onto current boundaries, giving the same 160 units in every year. No unit is excluded for fast growth. Foreign residents are registered separately, so the Korean series counts Korean nationals only.

**Italy.** ISTAT’s inter-census reconstructions (1982–1991, 2002–2018) and the POSAS resident population (2019–2025) are used, all on 2021 boundaries. Two comuni created by splitting existing ones (Baranzate, 2004; Mappano, 2017) are recombined with their parent comuni.

**Russia.** Census populations for the cities of 100,000 or more come from Rosstat figures compiled in the Russian Wikipedia list; census values for smaller towns come from Wikidata (Vrandečić and Krötzsch 2014). The two sources are matched by name and population so that no city is counted twice, and Crimea and Sevastopol are excluded throughout. The sample covers urban places, not rural districts, and is least complete for very small towns.

**Checks.** Japan’s summed municipal populations match the official census totals in every year; no unit appears twice in any country-year; and the Italian series shows no break where the reconstruction meets POSAS (median change 2018–19 −0.56%, against −0.51% to −0.60% in neighbouring years). No minimum-count filter is applied to size classes, so classes with one or two places, such as Italy’s two cities over 1 million, are always shown. Distances use municipal centroids from Wikidata, ISTAT and Natural Earth. The EU’s GHS-POP population grid (Schiavina et al. 2023) was examined as a harmonised alternative but rejected for growth analysis, because its growth rates are partly modelled from built-up area.

## 3. Methods

**Growth.** For municipality *i* between years *t*₀ and *t*₁, growth is the compound annual rate gᵢ = (Pᵢ,ₜ₁ / Pᵢ,ₜ₀)^(1/(t₁ − t₀)) − 1. National growth g_nat is computed the same way from the summed population of the sample, and *relative growth* is gᵢ − g_nat in percentage points per year. Relative growth asks whether a place is gaining or losing ground within its own country and puts the four countries on one scale; absolute growth asks whether it is getting bigger or smaller. Both are reported.

**Post-peak windows.** The analysis concentrates on the years after each national peak: Japan 2010–2020, Korea 2019–2025, Italy 2014–2025 (2015–2025 in Figure 2) and Russia 2010–2021, with shorter windows of about five years (Japan 2015–20, Korea 2020–25, Italy 2020–25, Russia 2021–25) as a check. Long-run averages are avoided because the size–growth relationship changes with the national growth regime (Section 4.1); earlier windows are used explicitly to trace how the threshold moves.

**Size classes.** Municipalities are grouped by population at the start of each window: under 1,000; 1,000–3,000; 3,000–10,000; 10,000–30,000; 30,000–100,000; 100,000–200,000; 200,000–300,000; 300,000–500,000; 500,000–1 million; and over 1 million. Classifying by starting size avoids regression-to-the-mean bias from end-of-window classification. For each country and class I report the median growth and the share of places that shrank. Four-country figures give each country equal weight (the unweighted mean of country medians or shares), so that Italy’s roughly 7,900 comuni do not swamp Korea’s 160 units.

**Break-even size.** Growth is smoothed against log₁₀ starting population by LOWESS (Cleveland 1979) with a span of 30–35%. The *break-even size* is the population at which the smoothed curve last crosses zero from below, applied identically to every country and window. Windows in which no size class grows, or every size class grows, are recorded as such rather than forced into a number. Bootstrap intervals use 100 resamples of municipalities (Efron 1979). The *moving threshold* repeats the calculation for each five-year census interval in Japan (1980–2020), rolling five-year windows in Korea (2008–2025) and Italy (1982–1991, 2002–2025), and each intercensal interval in Russia (1959–2021). Each window’s break-even is compared with official national growth in the same window by Spearman’s rank correlation.

**Matthew effect.** Gibrat’s law is tested with a robust Huber regression (Huber 1964) of annual growth in percent on log₁₀ starting population, for municipalities of 1,000 or more: 100·gᵢ = a + b·log₁₀ Pᵢ,ₜ₀ + εᵢ. The slope *b* is the extra growth, in percentage points per year, of a place ten times larger. Gibrat’s law predicts b = 0, convergence or counterurbanization b < 0, and a Matthew effect b > 0. Intervals are 90%. The fitted line gives an independent estimate of the break-even, P* = 10^(−a/b).

**Distance.** For each municipality I compute the great-circle distance to the nearest city of 1 million or more in the same country. Within each country, post-peak relative growth is regressed on log₁₀ size and log₁₀(distance + 10 km) by OLS with HC1 standard errors, for municipalities of 300 people or more, excluding the 1M+ cities themselves. For display, places are split into bands under 30 km, 30–100 km and over 100 km.

## 4. Results

### 4.1 The curve moves with the national growth regime: Japan, 1980–2020

Figure 1A plots smoothed municipal growth against starting size for each of Japan’s eight five-year census intervals. As national growth fell from +0.67% a year in 1980–85 to +0.22% in 1995–2000, and turned negative after the 2010 peak (−0.15% in both 2010–15 and 2015–20), the whole curve sank and its zero crossing moved from about 10,000 people to several hundred thousand. The two post-peak intervals lie almost on top of each other, which is why this paper concentrates on post-peak windows. Relative to national growth (Figure 1B), the curves do not fully collapse: in the 1980s and 1990s mid-sized municipalities of roughly 30,000–300,000 outgrew both the nation and the largest cities, consistent with suburbanization, whereas after the peak the curve rises steadily all the way to the largest cities. National decline and concentration up the size scale changed together.

![Figure 1](../figures/paper1/fig1_japan_5yr_curves.png)

**Figure 1.** Japan, every five-year census interval 1980–2020. A: LOWESS-smoothed annual growth by municipal population at the start of each interval; thick lines are the two post-peak intervals, and the legend gives official national growth. B: the same curves minus national growth. Dotted line: 300,000. In 2000–10, merged municipalities are excluded, so those curves sit above the national rate.

### 4.2 Growth by size in four countries

In the post-peak regime, small places shrink fastest in every country, and the gap narrows steadily with size (Figure 2). In absolute terms, the median municipality under 100,000 is shrinking in all four countries and in both window lengths. Over about ten years, the median Japanese municipality of 1,000–3,000 people shrank by 2.13% a year, Korean counties of 3,000–30,000 by 1.2–1.7%, and Russian towns under 1,000 by 2.07%. Even the 100,000–300,000 class shrank in all four countries (−0.08% to −0.77% a year). Above 300,000 the picture is mixed: Korea’s 300,000–1 million class grew by 0.33% a year (largely the satellite cities around Seoul), Russia’s by 0.18%, Japan’s was flat, and Italy’s shrank by 0.36%.

Relative to national growth (Figure 2C–D), the pattern becomes a staircase that reaches zero just above 300,000. Japan, Korea and Russia follow the four-country average closely. Italy is flatter: its comuni from 3,000 to 300,000 track the national rate within about 0.1 points, and only places under about 3,000 fall clearly behind (Section 4.6). Five- and ten-year windows tell the same story, so the pattern is not an artefact of window length or of the pandemic years.

![Figure 2](../figures/paper1/fig2_growth_by_size_postpeak.png)

**Figure 2.** Median annual growth by municipal size, post-peak. A–B: absolute growth. C–D: growth minus national growth. Windows: about 5 years (Japan 2015–20, Korea 2020–25, Italy 2020–25, Russia 2021–25) and about 10 years (Japan 2010–20, Korea 2019–25, Italy 2015–25, Russia 2010–21). Dashed line in C–D: unweighted average of the four country medians. Dotted line: 300,000. “n=” marks classes with only one or two municipalities.

### 4.3 Four countries combined: the Rule of 300k

Pooling the four countries with equal weight gives the headline result (Figure 3). Median growth relative to the national rate rises steadily with size: −1.63% a year under 1,000 people, −1.21 at 1,000–3,000, −0.99 at 3,000–10,000, −0.84 at 10,000–30,000, −0.65 at 30,000–100,000, −0.29 at 100,000–200,000 and −0.19 at 200,000–300,000. The first class with a positive average is 300,000–500,000 (+0.21). The share of municipalities that shrank tells the same story: 81–84% in every class under 30,000, 76% at 30,000–100,000, 66% at 100,000–300,000, and 48% at 300,000–500,000.

Above 300,000 the pattern is noisier. The 500,000–1 million class dips back to −0.08% a year with 63% shrinking (58 places, mostly Italian and Russian regional capitals), while places over 1 million average +0.10% a year with 41% shrinking. The rule as stated is that places above 300,000 have a realistic chance of holding steady or growing, not that all of them do. Bootstrap estimates of the absolute break-even from the smoothed curves agree: about 480,000 for Japan in 2010–20 (90% interval 379,000–606,000; about 240,000 relative to national growth) and about 235,000 for Russia in 2010–21 (139,000–362,000). In Italy no size class grows in absolute terms, and in Korea the smoothed curve has no single clean crossing because the 300,000–1 million class grows while the largest metropolitan cities shrink. Where it is defined, the current break-even lies between roughly 200,000 and 600,000; 300,000 is a fair round number for that band.

![Figure 3](../figures/paper1/fig3_combined_staircase_postpeak.png)

**Figure 3.** Post-peak growth by municipal size, four countries combined (Japan 2010–20, Korea 2019–25, Italy 2014–25, Russia 2010–21). A: median growth relative to national growth; markers are country medians, bars and the top row the four-country average. B: share of municipalities that shrank. Dark bars: average above zero (A) or fewer than half shrinking (B). Korea has no units under 3,000. n = municipalities in each class.

**Table 2.** Post-peak profile by country (about 10-year windows: Japan 2010–20, Korea 2019–25, Italy 2015–25, Russia 2010–21; absolute growth unless stated).

| Measure | Japan | Korea | Italy | Russia |
| --- | --- | --- | --- | --- |
| Municipalities | 1,706 | 160 | 7,878 | 1,255 |
| Sample growth, %/yr | −0.15 | −0.24 | −0.23 | +0.46 (urban sample) |
| Share of municipalities shrinking | 83% | 79% | 78% | 67% |
| Share of residents in a shrinking municipality | 55% | 73% | 70% | 38% |
| Median growth, smallest class, %/yr | −2.13 (1–3k) | −1.66 (3–10k) | −0.96 (<1k) | −2.07 (<1k) |
| Median growth, 100–300k, %/yr | −0.24 | −0.77 | −0.13 | −0.08 |
| Median growth, 300k–1M, %/yr | 0.00 | +0.33 | −0.36 | +0.18 |
| Median growth, over 1M, %/yr | +0.32 | −0.75 | +0.04 (2 cities) | +0.58 |
| Break-even (smoothed, absolute) | ~480k | no clean crossing | none grows | ~235k |
| Size slope, latest window (%/yr per 10× size) | 0.97 | 0.73 | 0.39 | 0.31 |
| Distance effect (%/yr per 10× farther from a 1M+ city) | −0.35 | −1.34 | −0.68 | −1.03 |

### 4.4 The break-even size rises as national growth falls

The threshold is not fixed (Figure 4A). Japan’s break-even rose from about 10,000 people in 1980–85 to 43,000 in 2000–05, 96,000 in 2005–10, 390,000 in 2010–15 and 580,000 in 2015–20. Korea’s held at 107,000–127,000 from 2008–13 to 2012–17, almost exactly a “Rule of 100k”, then rose to about 260,000 by 2017–22; from 2018–23 on, no size class grew. Italy’s was about 2,000 in the late 1980s, fell to about 300 during the 2003–08 immigration boom, then climbed to about 660,000 in 2014–19; from 2015–20 on, no size class grew. Russia’s break-even was about 500 people in 1970–79 and 1,500 in 1979–89; every size class shrank in 1989–2002; and it was about 250,000 in both 2002–10 and 2010–21.

Plotted against national growth in the same window (Figure 4B), the 50 country-windows with a defined value give a rank correlation of ρ = −0.79. When national growth is above about +0.4% a year, the break-even is in the hundreds or low thousands in Italy and Russia and around 10,000–20,000 in Japan. Near zero growth it is around 100,000. When national population falls by 0.1–0.2% a year it is roughly 250,000–650,000, and below that no size class grows at all. Korea sits above the other countries at the same national growth rate, plausibly because of its strong concentration on the capital region, which passed half of the national population in 2020 (Korea Times 2022). The Rule of 300k is therefore a rule of a demographic stage: low-fertility countries that are still growing sit near a Rule of 100k, countries already in decline near a Rule of 300k.

![Figure 4](../figures/paper1/fig4_moving_threshold_4_countries.png)

**Figure 4.** Break-even size (log scale): the population at which the smoothed growth curve last crosses zero from below. A: over time (Japan, census intervals; Korea and Italy, rolling five-year windows; Russia, census to census). B: against growth of the whole country’s population in the same window (official totals). Top line: no size class grows; bottom line: every size class grows. Italy 2002–07, whose curve never crosses zero from below, is omitted. Russia’s 2021 total excludes Crimea and Sevastopol.

### 4.5 The Matthew effect, measured

All 29 robust slopes of growth on log₁₀ size are positive, and none of their 90% intervals reaches zero (Figure 5A); Gibrat’s law and convergence are rejected in all four countries. In Japan a municipality ten times larger grew about one percentage point a year faster, and the slope stayed between 0.86 and 1.09 for forty years. Korea’s slope ranges from 0.59 to 1.11, with wide intervals because it has only 160 units; Italy’s rose from 0.28 in 2002–07 to 0.63 in 2016–21 before falling to 0.39 in 2020–25; Russia’s is smallest, 0.17–0.31, even though its large cities clearly gain (Section 4.6).

Figure 5B shows why a stable slope produces a rising threshold. Japan’s fitted lines have similar slopes, but each sits lower than the one before as national growth falls, so the implied break-even P* = 10^(−a/b) moves from about 12,000 in 1980–85 to 44,000 in 1995–2000, 116,000 in 2005–10 and 305,000 in 2015–20. This parametric estimate is independent of the smoothed curves in Figure 4, yet reaches nearly the same value for Japan.

![Figure 5](../figures/paper1/fig5_matthew_effect_gibrat_slopes.png)

**Figure 5.** A: robust (Huber) slope of annual growth on log₁₀ population for municipalities of 1,000 or more; bars are 90% intervals. Zero is Gibrat’s law. B: Japan’s fitted lines for four census intervals; dots mark the implied break-even, where fitted growth equals zero.

### 4.6 Distance to a large city

Controlling for size, places farther from a city of 1 million or more grow more slowly in all four countries (Figure 6). For each tenfold increase in distance, relative growth falls by 0.35 percentage points a year in Japan (SE 0.08), 1.34 in Korea (SE 0.50), 0.68 in Italy (SE 0.02) and 1.03 in Russia (SE 0.21), while the size coefficient stays positive in every country (0.37–1.02 per tenfold increase in size). In Italy, comuni within 30 km of Rome or Milan grow faster than the national rate at almost every size, while those more than 100 km away hover at or below it: proximity matters more than size. In Russia, towns near Moscow and St Petersburg grow at almost every size, and places far from any 1M+ city shrink at almost every size up to several hundred thousand, which is why Russia’s overall size slope is small. In Japan, places near a large city reach break-even at about 30,000, while remote places need several hundred thousand. The Rule of 300k is therefore most accurately a rule for places outside a large city’s orbit.

![Figure 6](../figures/paper1/fig6_distance_to_1M_city.png)

**Figure 6.** Smoothed post-peak growth relative to national growth, by size and distance to the nearest city of 1 million or more (under 30 km, 30–100 km, over 100 km). Crosses: 1M+ cities. Subtitles give the OLS coefficient on log₁₀(distance + 10 km), controlling for log₁₀ size, with robust standard errors. Dashed lines: fewer than 30 places.

### 4.7 Robustness

Settlements rebuilt from Japan’s 1 km census grid, whose boundaries never change, show the same size gradient as the municipal data; for 2000–2020 the municipal curve sits slightly above the grid curve between about 30,000 and 300,000, consistent with mergers flattering absorbing towns, so the municipal results are if anything conservative. Every size class contains both growers and shrinkers, and small places vary more. Windows of about 20 years that reach back into growth years show the same gradient but cross zero at smaller sizes, as Section 4.4 predicts. In raw terms, averaged over the four countries, the median place under 5,000 people lost about 16% over 17 years, while places of 300,000 and over grew about 2%. At current median rates, Japanese municipalities of 1,000–30,000 people would halve in about 32–51 years. Supplementary figures for all of these checks are in the repository.

### 4.8 Immigration and Italy’s flatter gradient

Italy’s gentle gradient invites the hypothesis that immigrants settling in small towns flattened it. Splitting each municipality’s change into the contributions of citizens and foreign residents (ISTAT 2026; MIC 2015, 2026) rejects that hypothesis (Figure 7). In Japan, foreign residents added a near-constant 0.10–0.17 points a year to every size class: the slope barely moves (0.98 with foreign residents, 0.97 without), but the break-even falls from about 680,000 to about 480,000. In Italy’s 2005–15 immigration boom the lift was larger, 0.2–0.6 points a year, and it rose with size, so immigration made Italy’s gradient slightly steeper (slope 0.45 with foreign residents, 0.32 for citizens only) while pulling the break-even down from about 11,000 to 1,500. Immigration mainly moves the level of the curve, not its slope. Naturalisation, which moves people from the foreign to the citizen column, means these figures understate immigration’s role after 2015 (Carboni and Benassi 2026).

![Figure 7](../figures/supplementary/S15_immigration_by_size_italy_japan.png)

**Figure 7.** Contribution of foreign residents and of citizens to municipal growth, by size group, Italy and Japan. A: growth added by foreign residents (% of starting population per year). B: growth of citizens only. Italy: ISTAT population by citizenship, 2005–15 and 2015–25; Japan: MIC Basic Resident Register, 2015–26.

Two other factors account for most of Italy’s flatness. First, boundaries: Italy’s comuni are small, so suburbanisation within metropolitan areas appears as small-town growth. Regrouped into commuting zones (ISTAT’s 610 local labour market areas, ISTAT 2015; Kanemoto–Tokuoka urban employment areas for Japan, Kanemoto and Tokuoka 2002), Italy’s gap between places under 10,000 and places of 300,000 or more rises from 0.02 to 0.90 points a year in 2005–15, and from 0.21 to 0.84 in 2015–25, while Japan’s barely changes (1.85 to 1.89). Second, behaviour: on commuting zones, Japan’s small-minus-large gap in domestic migration is almost four times Italy’s (0.89 against 0.24 points a year) and its gap in natural change two and a half times Italy’s (1.13 against 0.44), while moves from abroad are roughly neutral by size in both countries (Table 3, Figure 8). Italians move internally much less than Japanese, a pattern associated with strong family ties, high home ownership and late home-leaving (Bell et al. 2015; Alesina et al. 2015; Bonifazi et al. 2020), and Italy’s small places are consequently much less aged. Italy’s settlement network is also unusually dense, with about six times as many physical settlements per person as Japan or Korea, so a small comune is more often one node in a mesh of towns within commuting range.

**Table 3.** Components of change by commuting-zone size (% of population per year, pooled; Italy 2019–25, Japan 2023–25).

| Commuting-zone size | Natural, Italy | Natural, Japan | Domestic moves, Italy | Domestic moves, Japan | From abroad, Italy | From abroad, Japan |
| --- | --- | --- | --- | --- | --- | --- |
| <10k | −0.84 | −1.72 | −0.22 | −0.81 | +0.32 | +0.40 |
| 10–50k | −0.65 | −1.34 | −0.10 | −0.53 | +0.34 | +0.28 |
| 50–300k | −0.52 | −1.02 | +0.02 | −0.33 | +0.36 | +0.23 |
| 300k+ | −0.40 | −0.59 | +0.02 | +0.08 | +0.37 | +0.36 |
| Gap, small minus large | 0.44 | 1.13 | 0.24 | 0.89 | 0.05 | −0.04 |

![Figure 8](../figures/supplementary/S16_components_by_size_italy_japan.png)

**Figure 8.** Components of change by commuting-zone size, Italy and Japan. A: births minus deaths. B: net domestic moves. C: net moves from abroad. D: gross domestic out-moves. Italy: ISTAT demographic balance 2019–25 on 610 local labour market areas; Japan: Basic Resident Register 2023–25 on Kanemoto–Tokuoka urban employment areas.

## 5. Discussion

### 5.1 Why small places shrink faster

The likely mechanisms are well known, and they compound. Smaller places are older, so they have more deaths and fewer births, which makes them older still (Reynaud and Miccoli 2018). Young adults, and young women in particular, move to larger places for education and work and tend not to return, removing future births as well as current residents (Masuda 2014). Higher-order services locate only where markets are large enough (Christaller 1933), agglomeration raises productivity in larger places (Krugman 1991; Duranton and Puga 2004), and many urban outputs scale superlinearly with size (Bettencourt et al. 2007), so each closure in a small place encourages the next departure. Durable housing slows decline without reversing it (Glaeser and Gyourko 2005). Each advantage feeds on the one before: the structure of a Matthew effect.

### 5.2 Why the threshold moves

The straight-line model makes the moving threshold easy to see. If growth is approximately a + b·log₁₀ P, the break-even is P* = 10^(−a/b). In Japan the slope *b* stayed close to 1 while the intercept *a* fell from about −4.0 in 1980–85 to about −5.3 in 2015–20; a drop of 1.4 in *a* multiplies the break-even by about 10^1.4 ≈ 25, almost exactly the observed move from 12,000 to 305,000. With a size slope near one point per tenfold size, each further 0.5 points of national decline raises the break-even roughly threefold. If Japan’s decline deepens toward the roughly −0.7% a year implied by the official medium projection for 2015–2065 (IPSS 2017), the threshold would move toward a million unless the size advantage weakens. “300k” is best read as the current reading on a gauge that keeps moving.

### 5.3 Why the countries differ

The four countries share the direction of the gradient but differ in its steepness, in what happens at the top of the size range, and in the role of distance. A tentative reading is that internal migrants move up the size scale everywhere (Mkrtchyan and Gilmanov 2023), and that countries differ in how much international migration arrives, where it settles, and how costly it is to keep small, remote places running. Japan, with little immigration until recently, shows the cleanest staircase and the most stable slope. Korea resembles Japan below 300,000 but its growth concentrates in the capital region’s satellite cities, while most metropolitan cities outside it shrink. Russia combines the fastest-shrinking small towns, the fastest-growing large cities and the steepest distance penalty; the high cost of maintaining cold, remote settlements (Hill and Gaddy 2003), a history of resettling “unpromising” villages, and labour migration concentrated in Moscow (Florinskaya 2024) are all consistent with this. Italy is the exception: as Section 4.8 shows, much of its flatness reflects small administrative units, low internal mobility and a dense settlement network rather than immigration. If that interpretation is right, other densely settled, polycentric countries may also show weaker gradients on small administrative units, a prediction the same commuting-zone and components tests could check.

### 5.4 Relation to the literature

The results fit evidence that the size–growth relationship depends on the stage of development (Desmet and Rappaport 2017; Michaels, Rauch and Redding 2012) and contrast with Eeckhout’s (2004) finding of approximately size-independent growth across US places. A likely reconciliation is that Eeckhout studied a country whose population was growing quickly: in a growing country many small places grow too and Gibrat’s law can approximately hold, while in a shrinking one the losses fall disproportionately on the small. If so, countries now approaching their peaks should see the size slope steepen and the break-even rise, a testable prediction. The results give no support to counterurbanization in the post-peak regime. Japan’s 1980s–1990s data show a suburban phase in which mid-sized places outgrew the largest cities (Figure 1B), but after the national peak that phase is gone and growth rises with size to the top. What appears to be new here is the combination: one method applied to four post-peak countries; a break-even treated as a moving quantity and linked formally to national growth; the Matthew effect measured as a slope rather than named; and a decomposition showing that immigration shifts the level of the curve more than its slope.

### 5.5 Limitations

Municipal units differ across countries in area and function, so size classes mean slightly different things in each. Japan’s pre-2010 windows rely on excluding merger steps, and absorbing towns whose merger added less than 4% a year remain in the sample; the 1 km grid check supports the results but covers only 2000–2020. Korea uses registrations, which can lag actual moves. Russia’s small-town data are patchy, rural districts are excluded, and settlements that were abolished or emptied drop out of the panel, a survivorship effect that if anything understates small-town decline. Break-evens from smoothed curves are sensitive where curves run close to zero, as Japan’s does between 300,000 and 1 million, so the robust finding is the shape of the curve rather than its third significant figure. Only 180 municipalities lie above 300,000, and Italy has just two cities over 1 million. Distances are straight-line, not travel time. Finally, the analysis is descriptive: it shows that size and growth go together, not that size causes growth.

### 5.6 Implications

In a post-peak country, most municipalities will shrink, and growth-oriented plans based on optimistic projections will mostly fail; the shift toward shrinkage-adapted or “smart decline” planning (Hollander 2011; Hollander and Németh 2011; Hattori, Kaido and Matsuyuki 2017) is supported by these results. If places above about 300,000 tend to hold steady, small municipalities may benefit from organising services, transport and labour markets at that scale through regional cooperation, and good connections to a large city lower the effective threshold. Countries with below-replacement fertility whose populations are still growing sit near a Rule of 100k today; if they follow the four leaders, their thresholds will rise too. The rule says that most places below about 300,000 are losing ground; it does not say that every small place is doomed or that every large one is safe.

## 6. Conclusion

In countries whose population is declining, at current rates, most municipalities below about 300,000 people continue to lose population, while municipalities above that size have a good chance of holding steady or growing. The data show an elbow in the 200,000–500,000 range, and 300,000 is a fair round number for it. Underneath the rule is a Matthew effect that operates across the municipalities of all four countries: Gibrat’s law and convergence are rejected in every country and period tested. The number depends on the stage of national decline. When these countries had low fertility but growing populations, the same process gave a break-even closer to 100,000, and Japan’s was about 10,000 people in the early 1980s. As national growth fell, a stable size advantage pushed the break-even upward, and proximity to a large city lowers it. The Rule of 300k, and the Matthew effect behind it, offer a simple frame for planning in the countries that are first to face sustained population decline, and a preview for those that will follow.

## Data and code availability

All cleaned data, processed tables, figures, supplementary figures and code are openly available at https://github.com/lanceculnane/300k, together with a longer working-paper version of this article with additional exploratory analysis. Data and figures are released under CC BY 4.0 and code under the MIT licence; data derived from Russian Wikipedia remain under CC BY-SA. Data sources: Statistics Bureau of Japan, Population Census and 1 km grid statistics (e-Stat); Ministry of Internal Affairs and Communications, Basic Resident Register; Ministry of the Interior and Safety, Republic of Korea, resident registration statistics; ISTAT, population reconstructions, POSAS, demographic balance and local labour market areas; Rosstat census results as compiled in Russian Wikipedia; Wikidata; Natural Earth.

## Acknowledgements

The author used AI-based tools (Claude, Anthropic) for assistance with data processing code, figure preparation and editing; all analyses and conclusions are the author’s responsibility.


## References

Alesina, A., Algan, Y., Cahuc, P., & Giuliano, P. (2015). Family values and the regulation of labor. *Journal of the European Economic Association*, 13(4), 599–630.

Batunova, E., & Gunko, M. (2018). Urban shrinkage: an unspoken challenge of spatial planning in Russian small and medium-sized cities. *European Planning Studies*, 26(8), 1580–1597.

Bell, M., Charles-Edwards, E., Ueffing, P., Stillwell, J., Kupiszewski, M., & Kupiszewska, D. (2015). Internal migration and development: comparing migration intensities around the world. *Population and Development Review*, 41(1), 33–58.

Berry, B. J. L. (Ed.) (1976). *Urbanization and Counterurbanization.* Beverly Hills: Sage.

Bettencourt, L. M. A., Lobo, J., Helbing, D., Kühnert, C., & West, G. B. (2007). Growth, innovation, scaling, and the pace of life in cities. *Proceedings of the National Academy of Sciences*, 104(17), 7301–7306.

Bonifazi, C., Heins, F., Licari, F., & Tucci, E. (2020). The regional dynamics of internal migration intensities in Italy. *Population, Space and Place*, 27(7), e2331.

Carboni, G., & Benassi, F. (2026). Demographic engines at work: disentangling natural and migratory dynamics at local scale for Italian and foreign citizens. In *Rethinking Rural: Data-Driven Approaches for Sustainable Development* (pp. 209–225). Elsevier. https://doi.org/10.1016/B978-0-443-45637-4.00006-5

Champion, A. G. (Ed.) (1989). *Counterurbanization: The Changing Pace and Nature of Population Deconcentration.* London: Edward Arnold.

Christaller, W. (1933). *Die zentralen Orte in Süddeutschland.* Jena: Gustav Fischer.

Cleveland, W. S. (1979). Robust locally weighted regression and smoothing scatterplots. *Journal of the American Statistical Association*, 74(368), 829–836.

Desmet, K., & Rappaport, J. (2017). The settlement of the United States, 1800–2000: The long transition towards Gibrat’s law. *Journal of Urban Economics*, 98, 50–68.

DiPrete, T. A., & Eirich, G. M. (2006). Cumulative advantage as a mechanism for inequality: a review of theoretical and empirical developments. *Annual Review of Sociology*, 32, 271–297.

Duranton, G., & Puga, D. (2004). Micro-foundations of urban agglomeration economies. In J. V. Henderson & J.-F. Thisse (Eds.), *Handbook of Regional and Urban Economics*, Vol. 4 (pp. 2063–2117). Amsterdam: Elsevier.

Eeckhout, J. (2004). Gibrat’s law for (all) cities. *American Economic Review*, 94(5), 1429–1451.

Efron, B. (1979). Bootstrap methods: another look at the jackknife. *Annals of Statistics*, 7(1), 1–26.

Florinskaya, Yu. (2024). Labor migration to Russia: reduction of flows accompanied by a little-changing geography. *Journal of the New Economic Association*, 63(2), 223–232.

Gabaix, X. (1999). Zipf’s law for cities: an explanation. *Quarterly Journal of Economics*, 114(3), 739–767.

Geyer, H. S., & Kontuly, T. (1993). A theoretical foundation for the concept of differential urbanization. *International Regional Science Review*, 15(2), 157–177.

Gibrat, R. (1931). *Les inégalités économiques.* Paris: Sirey.

Glaeser, E. L., & Gyourko, J. (2005). Urban decline and durable housing. *Journal of Political Economy*, 113(2), 345–375.

Haase, A., Rink, D., Grossmann, K., Bernt, M., & Mykhnenko, V. (2014). Conceptualizing urban shrinkage. *Environment and Planning A*, 46(7), 1519–1534.

Hartt, M. (2018). How cities shrink: complex pathways to population decline. *Cities*, 75, 38–49.

Hattori, K., Kaido, K., & Matsuyuki, M. (2017). The development of urban shrinkage discourse and policy response in Japan. *Cities*, 69, 124–132.

Hill, F., & Gaddy, C. G. (2003). *The Siberian Curse: How Communist Planners Left Russia Out in the Cold.* Washington, DC: Brookings Institution Press.

Hollander, J. B. (2011). *Sunburnt Cities: The Great Recession, Depopulation and Urban Planning in the American Sunbelt.* London: Routledge.

Hollander, J. B., & Németh, J. (2011). The bounds of smart decline: a foundational theory for planning shrinking cities. *Housing Policy Debate*, 21(3), 349–367.

Huber, P. J. (1964). Robust estimation of a location parameter. *Annals of Mathematical Statistics*, 35(1), 73–101.

ISTAT (2015). *La nuova geografia dei sistemi locali*. Rome: Istituto Nazionale di Statistica. Composition of local labour market areas (SLL 2011) at 1 January 2023 used here.

ISTAT (2026). *Ricostruzione della popolazione residente per cittadinanza, comuni, 2002–2025* (Dati RCS). Rome: Istituto Nazionale di Statistica. demo.istat.it.

Kanemoto, Y., & Tokuoka, K. (2002). Proposal for the standards of metropolitan areas of Japan [in Japanese]. *Journal of Applied Regional Science*, 7, 1–15. Urban Employment Area definitions for 2015: Center for Spatial Information Science, University of Tokyo, https://www.csis.u-tokyo.ac.jp/UEA/

Keilman, N. (1998). How accurate are the United Nations world population projections? *Population and Development Review*, 24(Suppl.), 15–41.

Keyfitz, N. (1971). On the momentum of population growth. *Demography*, 8(1), 71–80.

Kondo, K. (2024). Reexamining the eventual extinction of Japan’s municipalities: what do 40 years of recent data tell us? *RIETI Policy Update* 114. Tokyo: Research Institute of Economy, Trade and Industry.

Korea Times (2022). Korea’s demographic crisis: local towns face extinction. 2 January 2022.

Krugman, P. (1991). Increasing returns and economic geography. *Journal of Political Economy*, 99(3), 483–499.

Lee, S.-H. (2016). Seven analyses of local extinction in Korea [in Korean]. *Employment Trends Brief*, March 2016. Eumseong: Korea Employment Information Service.

Mallach, A., Haase, A., & Hattori, K. (2017). The shrinking city in comparative perspective: contrasting dynamics and responses to urban shrinkage. *Cities*, 69, 102–108.

Martinez-Fernandez, C., Audirac, I., Fol, S., & Cunningham-Sabot, E. (2012). Shrinking cities: urban challenges of globalization. *International Journal of Urban and Regional Research*, 36(2), 213–225.

Masuda, H. (Ed.) (2014). *Chihō shōmetsu: Tōkyō ikkyoku shūchū ga maneku jinkō kyūgen* [Local extinction]. Tokyo: Chūkō Shinsho.

Merton, R. K. (1948). The self-fulfilling prophecy. *The Antioch Review*, 8(2), 193–210.

Merton, R. K. (1968). The Matthew effect in science. *Science*, 159(3810), 56–63.

MIC (Ministry of Internal Affairs and Communications, Japan) (2015, 2026). *Jūmin kihon daichō ni motozuku jinkō, jinkō dōtai oyobi setaisū* [Population, population change and households based on the Basic Resident Register], 1 January 2015 and 1 January 2026, municipal tables for Japanese and foreign residents. Tokyo: MIC.

Michaels, G., Rauch, F., & Redding, S. J. (2012). Urbanization and structural transformation. *Quarterly Journal of Economics*, 127(2), 535–586.

Mkrtchyan, N. V., & Gilmanov, R. I. (2023). Moving up: migration between levels of the settlement hierarchy in Russia in the 2010s. *Regional Research of Russia*, 13(2), 305–315.

National Institute of Population and Social Security Research (IPSS) (2017). *Population Projections for Japan (2016–2065).* Tokyo: IPSS.

National Research Council (2000). *Beyond Six Billion: Forecasting the World’s Population.* Washington, DC: National Academies Press.

Okita, Y. (2009). A stochastic forecast model for Japan’s population. *GRIPS Discussion Paper* 09-06. Tokyo: National Graduate Institute for Policy Studies.

Oswalt, P., & Rieniets, T. (Eds.) (2006). *Atlas of Shrinking Cities.* Ostfildern: Hatje Cantz.

Partridge, M. D., Rickman, D. S., Ali, K., & Olfert, M. R. (2008). Lost in space: population growth in the American hinterlands and small cities. *Journal of Economic Geography*, 8(6), 727–757.

Perc, M. (2014). The Matthew effect in empirical data. *Journal of the Royal Society Interface*, 11(98), 20140378.

Reynaud, C., & Miccoli, S. (2018). Depopulation and the aging population: the relationship in Italian municipalities. *Sustainability*, 10(4), 1004.

Schiavina, M., Freire, S., Carioli, A., & MacManus, K. (2023). *GHS-POP R2023A: GHS population grid multitemporal (1975–2030).* European Commission, Joint Research Centre.

Simon, H. A. (1955). On a class of skew distribution functions. *Biometrika*, 42(3/4), 425–440.

United Nations, Department of Economic and Social Affairs, Population Division (2024). *World Population Prospects 2024: Summary of Results.* New York: United Nations.

Vrandečić, D., & Krötzsch, M. (2014). Wikidata: a free collaborative knowledgebase. *Communications of the ACM*, 57(10), 78–85.

Zipf, G. K. (1949). *Human Behavior and the Principle of Least Effort.* Cambridge, MA: Addison-Wesley.
