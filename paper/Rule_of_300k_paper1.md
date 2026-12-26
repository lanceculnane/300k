# The Rule of 300k: in post-peak countries, only cities above about 300,000 people have a good chance of avoiding long-term population decline

*Draft v0.2, 25 December 2026 · [PDF version](Rule_of_300k_paper1_GitHub_draft_v0.2.pdf) · Short SocArXiv version: [PDF](Rule_of_300k_paper1_SocArXiv_v1.pdf), [Markdown](Rule_of_300k_paper1_SocArXiv_v1.md)*

**L. F. Culnane** · Independent researcher · Data, code and figures: [github.com/lanceculnane/300k](https://github.com/lanceculnane/300k)

*GitHub working-paper version (long form). A shorter version is planned for SocArXiv. Preliminary and not peer-reviewed; comments and criticism are welcome.*

## Abstract

In the four countries whose populations are already falling, towns and cities under \~300,000 people mostly shrink, and the smaller they are, the faster they shrink. I assembled municipal population data for Japan (census, 1980–2020), South Korea (resident registration, 2008–2025), Italy (ISTAT, 1982–2025 on fixed boundaries) and Russia (census, 1959–2021, plus 2025 estimates for large cities): about 11,000 municipalities.

In the decade after each country’s population peak, 76–84% of municipalities in each size class under 100,000 shrank (average of the four countries). Growth rises with size like a staircase. Measured against its own country’s national rate, the typical place under 1,000 people grew 1.63 percentage points a year more slowly, the typical place of 200–300k 0.19 points more slowly, and the typical place of 300–500k 0.21 points faster; 300–500k is also the first size class in which fewer than half of places shrank. I call this the Rule of 300k: in a country whose population is falling, places above roughly 300,000 have a realistic chance of holding steady or growing, while most places below it are likely to keep losing people in the short term, if not indefinitely.

The number is not a constant. This break-even number rises as national growth falls (Spearman ρ = −0.79 across 50 country-windows). Japan’s moved from about 10,000 people in the early 1980s to about 95,000 in 2005–10 and to roughly 400,000–600,000 after its 2010 peak; in recent five-year windows in Italy (from 2015–20) and Korea (from 2018–23), no size class grows at all. A “Rule of 100k” fits countries with below-replacement fertility whose populations are still growing; a “Rule of 300k” fits countries already in decline.

Underneath the rule is a persistent Matthew effect, a pattern well known in biology and network science but perhaps underdiscussed in demography. Robust regressions of growth on log size are positive in all 29 country-windows tested (90% intervals exclude zero), which rejects both Gibrat’s law of size-independent growth and the convergence predicted by counterurbanization. In Japan, a place ten times larger has grown about 1%/yr faster for 40 years, even as national growth sank. Distance matters too: controlling for size, places farther from a city of 1 million or more grow more slowly in all four countries.

The rule is offered as a simple, honest summary for planners and the public, with its caveats stated: it describes current observations, and policy, migration and technology can change the number. It is more a simplification of the Matthew effect than a prophecy.

**Keywords:** population decline; shrinking cities; city size; Gibrat’s law; Matthew effect; cumulative advantage; Japan; South Korea; Italy; Russia

## 1. Introduction

### 1.1 An accidental finding

As stated in the abstract, the thesis is this: if current trends continue, most towns and cities below 300,000 people in post-peak countries will continue losing residents, year after year, with no turning point in sight, absent radical changes in society. It did not start as a hypothesis. It came out of exploratory data analysis: looking up town after town in Japan, South Korea, Russia and Italy, one sees that smaller places have been losing a larger share of their population than larger ones. A town of 4,000 losing 31% in twenty years sits next to a city of 350,000 that grew 7% (Supplementary Figure S12).

That pattern is interesting in a purely mathematical sense. If growth depended only on chance, a place’s size would tell you nothing about its future growth rate. Economists call that benchmark Gibrat’s law (Gibrat 1931). If growth instead rewards size, small places fall further behind every year, a compounding process that physicists, sociologists and biologists know as cumulative advantage or the Matthew effect (Merton 1968; Simon 1955; Perc 2014). The question is: which description fits towns in post-peak countries, and is there a simple number that planners and the public can use to understand the break-even point?

### 1.2 Why these four countries: looking ahead of the forecasts

Japan, South Korea, Italy and Russia were chosen because they are leading indicators. They have had below-replacement fertility for decades, all four have passed their population peaks, and together they span East Asia and Europe, census and register data, and very different settlement histories. Their national peaks were about 2010 for Japan, 2014 for Italy, 2019 for South Korea (resident registration) and 1993 for Russia. The United Nations now counts 63 countries, home to 28% of the world’s people, whose populations have already peaked (United Nations 2024). These four are among the furthest along that road, so they offer a preview of what other countries may face if current trends hold.

There is also a practical reason to look at the leaders rather than at forecasts. Actual population lags far behind fertility. Population momentum keeps totals rising for decades after fertility drops below replacement (Keyfitz 1971). Japan’s total fertility rate has been below 2 since 1975, yet its population did not peak until about 2010 (JIL 2026). Korea’s fertility fell into the one-child range in 1984 and reached 0.72 in 2023, the lowest in the world (Statistics Korea 2024), but its registered population only began to fall around 2020. Italy’s long fertility decline began in the late nineteenth century (Livi Bacci 1977), and Italy and Spain were the first countries to reach “lowest-low” fertility in the early 1990s (Kohler, Billari and Ortega 2002). Italy still peaked only in 2014.

Forecasters have repeatedly been caught by this lag. Ex-post evaluations of projection accuracy go back decades (Stoto 1983). A National Research Council review found that every past projection of the year-2000 world population it examined had been too high (National Research Council 2000). UN projections for Europe often overestimated future births (Keilman 1998). In Japan, official forecasts made every five years from 1976 to 2001 repeatedly treated falling fertility as temporary (Okita 2009; see also Ogura 2001), and in 2024 births fell below the official medium projection again, years ahead of schedule. The UN’s own world projection for 2100 is now 700 million lower than it was a decade ago, and its peak has moved forward to the mid-2080s (United Nations 2024); the IHME group projects an even earlier peak, in 2064 (Vollset et al. 2020). The popular memory runs the other way: *The Population Bomb* (Ehrlich 1968) predicted mass famine from overpopulation (Sabin 2013). Recent books argue that the real long-run challenge is depopulation (Bricker and Ibbitson 2019; Spears and Geruso 2025).

The point is not that demographers are careless. It is that population totals are a trailing indicator, that it is professionally uncomfortable to get ahead of the official numbers, and that it is hard to justify scientifically adding an adjustment factor based on past overestimates, however consistent those overestimates have been. The safest way to see the near future is to study the places where it has already arrived, and to focus on the years after each country’s peak. That is the design of this paper.

### 1.3 Why publish a simple number

A “magic number” was not the goal of this work, but one emerged convincingly near 300,000. Errors and nuances around that number are discussed at length below. Some will argue that publishing such a number is unwise because (1) it oversimplifies and (2) it could become a self-fulfilling prophecy that harms rural areas (Merton 1948). Both concerns are valid and deserve discussion in the demographic community. Japan’s experience shows the second risk is real: when the 2014 Masuda report listed 896 municipalities at risk of “disappearing” (Masuda 2014), critics argued that the framing could itself push young people out and justify concentrating resources in fewer places (Yamashita 2014), and Kondo (2024) warned that the word “extinction” can become self-fulfilling.

The opposite risk is also real. In my experience, city officials and the public tend to underestimate population decline and its effects. Planning documents in shrinking Russian towns, for example, mostly ignore or underestimate shrinkage (Batunova and Gunko 2018), and “growth-oriented” planning has persisted in many shrinking cities worldwide (Hattori, Kaido and Matsuyuki 2017; Haase et al. 2014). Overstatement has its own history of backfiring: advocacy that leans on the most dramatic projections can lose public trust when those projections fail (Sabin 2013). Studies of science communication find that exaggeration in news coverage usually starts in the press release rather than the newsroom (Sumner et al. 2014), so authors have a responsibility to provide clear, simplified concepts when possible.

The usual guidance for engaging the press is to simplify technical findings as far as possible without changing their meaning. In that spirit, this paper offers the Rule of 300k: not because it is perfect or permanent, but because simple rules travel well, and this one is not an exaggeration. For the data examined here it is close to self-evident, it states its own conditions (“in a country whose population is falling”), and it survives being repeated in a headline. City and regional leaders can act on it now rather than after the decline has hollowed out their tax base and services.

### 1.4 Size and growth: Gibrat’s law, Zipf’s law and the Matthew effect

The deeper question behind the number is how growth depends on size. Gibrat’s law, the proposition that growth rates are independent of size, is a cornerstone of urban economics because proportional random growth generates the near-power-law (Zipf) distribution of city sizes seen in many countries (Zipf 1949; Gabaix 1999; Ioannides and Overman 2003). Eeckhout (2004) found that Gibrat’s law holds approximately for all US places, small ones included, with city sizes following a log-normal distribution; Rozenfeld et al. (2008) and Mori, Smith and Hsu (2020) document striking regularities in city-size distributions across countries. Other work finds that the law holds only roughly, or only in the upper tail (e.g. González-Val, Lanaspa and Sanz-Gracia 2014).

Crucially, the relationship between size and growth changes over time. Desmet and Rappaport (2017) show that across small US locations growth was strongly negatively correlated with initial size in the nineteenth and early twentieth centuries, that this convergence gave way to moderate divergence from the mid-twentieth century, and that Gibrat’s law emerged only gradually and never completely. Michaels, Rauch and Redding (2012) link such shifts to structural transformation out of agriculture. Theories of counterurbanization predicted the opposite of divergence: from the 1970s, population would shift from large cities to smaller towns and rural areas (Berry 1976; Champion 1989), and the “differential urbanization” model expects small and intermediate cities to gain at later stages of development (Geyer and Kontuly 1993). Many authors have continued to publish in that vein, and in some periods and places the data support them.

To a scientist trained in chemistry and biology, the Matthew effect is one of the most common patterns in nature. Preferential attachment shapes networks (Barabási and Albert 1999), and planetesimals grow by “runaway accretion” in which the largest bodies sweep up the most mass (Kokubo and Ida 1996). Perc (2014) reviews the Matthew effect in empirical data across science, technology, biology and society, and DiPrete and Eirich (2006) review cumulative advantage as a mechanism of inequality. Business professionals know a version of it as the 80/20 rule: the top 20% of real-estate agents (and of many other professions) close about 80% of sales, and within that top group the same split repeats, a fractal pattern that Pareto (1896) first described for incomes and that Newman (2005) links to power laws generally. It is an astonishingly widespread regularity. The data in this paper show that the Matthew effect is alive and well among the municipalities studied, which together cover essentially every municipality in the four countries.

### 1.5 Shrinking cities: what is already known

A large literature on shrinking cities has grown up since the early 2000s (Oswalt and Rieniets 2006; Martinez-Fernandez et al. 2012; Wiechmann and Pallagst 2012; Haase et al. 2014; Hartt 2018). In Europe and the United States, shrinkage has mostly been linked to deindustrialization and economic decline, while in Japan it is driven mainly by demography (Mallach, Haase and Hattori 2017; Hattori, Kaido and Matsuyuki 2017). Japanese research on regional decline is extensive (Matanle and Rausch 2011; Buhnik 2010), and the compact-city and “location normalization” policies are its main planning response. In Italy, depopulation and ageing reinforce each other in a vicious circle (Reynaud and Miccoli 2018), and the National Strategy for Inner Areas (SNAI) targets the 48.5% of municipalities classified as remote from essential services (Barca, Casavola and Lucatelli 2014; ISTAT 2022). Over 70% of Russian cities are shrinking, especially small and medium-sized ones (Batunova and Gunko 2018). In Korea, Lee (2016) adapted the Masuda approach into a “local extinction index” (women aged 20–39 divided by people aged 65 and over), and by 2022 about half of Korea’s 228 cities, counties and districts were classed as at risk (KEIS 2022).

Distance to a large city is a recurring theme. Partridge et al. (2008) find strong negative growth effects of distance to higher-tier urban centres across the US hinterland from 1950 to 2000, and Partridge et al. (2009) find little evidence that large cities cast a growth “shadow” over nearby places, even though the idea that big cities drain their surroundings remains popular and still gets airtime. Durable housing slows decline once it starts, so shrinking cities lose people more slowly than they lose demand (Glaeser and Gyourko 2005).

What is still missing is a simple, comparative, size-based description of shrinkage in the countries that have already peaked: how fast places of each size are shrinking, at what size the shrinking stops, and whether that size is stable. That is the gap this paper fills.

A biologist’s lens may also help with a bias that demographers rarely name: anthropomorphism. Large cities are often said to “steal” people and resources from the countryside, as if growth required a villain. Ecology offers a plainer framing. Across species, the most favourable regions hold the largest populations; a population that is already large in a favourable place tends to keep growing, while a small one in the same region tends to grow slowly or shrink. That is the Matthew effect, and it explains the pattern without anyone having to steal anything.

### 1.6 A note on “extinction”

This paper does not use the word “extinct” for its findings. It describes places as continuing to decrease in population, which at constant rates amounts to the same thing over a long enough horizon. The fuller argument, including towns that have already been abandoned and the arithmetic of repeated halvings, is reserved for a companion paper.

At current rates, the median Japanese municipality of 1,000–30,000 people would halve in roughly 32–51 years (Supplementary Figure S4), so disappearance would take centuries, not decades. Each city and region can decide whether it wants to change that trajectory, and broad changes such as migration, new technology or longer lives could change it for everyone. Words like “extinction” can be called inflammatory and risk becoming self-fulfilling (Kondo 2024). Kondo also shows that 879 of 1,741 Japanese municipalities had already halved their population of women aged 20–39 between 1980 and 2020 without disappearing, a useful reminder that halving is not vanishing.

Yet villages in Russia have emptied, and between 2010 and 2020, 8,370 of Japan’s 180,219 inhabited 1 km census grid cells went from having residents to having none. Would the people who lived there find the word over-dramatic, or would they have wanted more warning before every elementary school, post office and town hall closed? It is a “damned if you do, damned if you don’t” situation. The best response is to present the data, and the nuances in it, as clearly as possible, so that present and future leaders can make clear-eyed decisions, ideally at the urging of an informed public.

### 1.7 What this paper contributes

This paper makes five contributions.

1. It assembles comparable municipal panels for four post-peak countries, including a merger-proof 1 km grid for Japan, and publishes all data and code.
2. It shows that in the post-peak regime the median municipality loses ground relative to its own country at every size up to about 300,000, and that the shrinking share falls below one half only above that size (the Rule of 300k).
3. It shows that the break-even size is not fixed but rises as national growth falls, so the same process gives a “Rule of 100k” in still-growing low-fertility countries and a “Rule of 300k” in shrinking ones.
4. It measures the Matthew effect directly, rejecting Gibrat’s law and convergence in every country and window, and shows that a stable size advantage combined with a sinking national tide is enough to explain the rising threshold.
5. It shows that proximity to a city of 1 million or more lowers the effective threshold, so the rule applies most strongly to places outside a large city’s orbit.

Section 2 describes the data and Section 3 the methods. Section 4 presents the results in six figures, Section 5 discusses mechanisms, exceptions, limitations and implications, and Section 6 concludes.

## 2. Data

The analysis uses the lowest administrative level with consistent population counts over time in each country. I call these units *municipalities* throughout: Japan’s *shichoson* (cities, towns and villages), Italy’s *comuni*, Korea’s *si/gun/gu* (cities, counties and districts) and, for Russia, cities and towns. The table summarises the main post-peak panel; all sources, download dates and processing scripts are in the repository.

| Country | Source | Years used | Units in main post-peak window | Population covered at start | National peak |
| --- | --- | --- | --- | --- | --- |
| Japan | Population Census (e-Stat), boundaries of each census year; 1 km census grid 2000–2020 | 1980–2020, every 5 years | 1,706 (2010–2020) | 127.8 million | \~2010 |
| South Korea | Ministry of the Interior and Safety (MOIS) resident registration, by si/gun/gu | 2008–2025, annual | 160 (2019–2025) | 51.8 million | 2019 (registration) |
| Italy | ISTAT reconstructed series 1982–1991 and 2002–2018, POSAS 2019–2025, all on 2021 boundaries | 1982–1991, 2002–2025, annual | 7,878 (2014–2025) | 60.3 million | 2014 |
| Russia | Rosstat censuses via the Russian Wikipedia list of 174 cities over 100,000; Wikidata census values for smaller towns | 1959–2021 censuses; 2025 estimates for large cities | 1,255 (2010–2021) | 88.6 million | 1993 |

**Japan.** Municipal populations come from the census time series published on e-Stat for 1980–2020, each year on that year’s boundaries. Wards of designated cities are dropped and their parent cities kept, and Tokyo’s 23 special wards are combined into a single unit (code 13100), the same treatment Korea’s statistics give Seoul. Japan’s municipalities were heavily merged in the Heisei amalgamations, which cut their number from 3,232 in 1999 to 1,727 in 2010. Units are harmonised in four steps (script harmonize\_units.py). First, pure code changes, where a municipality changed status (for example, a town becoming a city) without changing territory, are linked across censuses when prefecture and name stem match and population changes by only a few percent. Second, the few mergers of 2010–2020 are folded onto 2020 boundaries, so the post-peak windows use fixed territory. Third, to keep earlier mergers from appearing as growth, a municipality whose growth in any five-year step exceeds +4% per year is dropped from windows containing that step; declines are never used to exclude a place, so genuinely shrinking villages and the towns hit by the 2011 tsunami stay in. Fourth, the twelve Fukushima municipalities affected by the 2011 nuclear evacuation are excluded from windows after 2010, because their losses reflect evacuation orders rather than demographic change. As an independent, merger-proof check, I also rebuilt settlements from the official 1 km census grid for 2000–2020: contiguous cells (8-connected) with at least 300 residents per km² are joined into settlements whose boundaries never change.

**South Korea.** Annual resident-registration populations for every si/gun/gu, 2008–2025, come from the MOIS statistics portal. Metropolitan cities (Seoul, Busan, Daegu, Incheon, Gwangju, Daejeon, Ulsan) are single units, matching Japan’s treatment of Tokyo and designated cities. Renamed provinces (Gangwon and Jeonbuk special self-governing provinces) and recoded units are harmonised, and the reorganisations of the period are folded onto current boundaries (Changwon with Masan and Jinhae, 2010; Cheongwon into Cheongju, 2014; Gunwi into Daegu, 2023; the county-to-city conversions of Dangjin and Yeoju), giving the same 160 units in every year. No unit is excluded for fast growth, so real growth in places such as Sejong, Hanam and Hwaseong is kept. Registration counts are not censuses, but they track the national total closely (51.08 million against 51.12 million in the official series for the same date).

**Italy.** ISTAT publishes municipal populations reconstructed on current boundaries, which makes Italy the cleanest panel in the study. I use the inter-census reconstruction for 1982–1991 and 2002–2018 and the POSAS resident population for 2019–2025, all harmonised to 2021 boundaries; 7,878 comuni have complete series for the main window. Two comuni created by splitting existing ones (Baranzate, 2004; Mappano, 2017) are recombined with the comuni they came from, so that the split does not appear as a loss.

**Russia.** Russia lacks an easily downloadable long municipal panel, so the analysis combines two open sources. For the 174 cities of 100,000 or more, census populations from 1959 to 2021 (and 2025 estimates) come from the Russian Wikipedia list, which compiles Rosstat figures. For smaller towns, census values are taken from Wikidata (population with a point-in-time qualifier; Vrandečić and Krötzsch 2014), matched to the large-city list by name and population (within 15% in 2010 or 2021), so that no city is counted twice. Towns in Crimea and Sevastopol are excluded throughout, so that every window covers the same territory. This captures most urban places but not rural districts, so the Russian sample covers about 89 million of about 143 million residents and is less complete for very small places. The 2021 census includes Crimea and Sevastopol, which were not in the 2010 census; national growth for 2010–2021 is computed on the 2010 territory (about +0.12%/yr rather than +0.27%/yr).

**Geography.** Coordinates come from Wikidata, ISTAT and Natural Earth. Distance to the nearest city of 1 million or more is the great-circle (haversine) distance between municipal centroids. A 1M+ city’s distance to itself is zero, and these cities are analysed separately.

**What was tested and rejected.** The EU’s Global Human Settlement Layer population grid (GHS-POP R2023A; Schiavina et al. 2023) was examined as a harmonised alternative. It was rejected for growth-by-size analysis because each country’s grid derives from a single recent census distributed over time using built-up area, so its growth rates are partly modelled rather than observed. Figures based on it are kept in the repository for transparency, clearly labelled.

Checks. Japan’s summed municipal populations match the official census totals in every year; no unit appears twice in any country-year; and Italy shows no break where the reconstructed series meets POSAS (median change 2018–19 −0.56%, against −0.51% to −0.60% in neighbouring years). No minimum-sample filter is applied to size classes, so classes with one or two places (for example, Italy’s two cities over 1 million, Rome and Milan) are always shown. All cleaned tables, the merged master file (`MASTER_population_long.csv.gz`), raw downloads where licences allow, and the scripts that build every figure are in the repository (Section 7).

## 3. Methods

The methods are deliberately simple: medians by size class, smoothed curves and robust regressions. Every number can be reproduced from the repository with a few lines of Python.

### 3.1 Growth measures

For municipality *i* between years *t0* and *t1*, growth is the compound annual growth rate:

gᵢ = (Pᵢ,ₜ₁ / Pᵢ,ₜ₀)^(1/(t₁ − t₀)) − 1

National growth for the same window is computed the same way from the summed population of all municipalities in the sample, so it is population-weighted:

g\_nat = (Σᵢ Pᵢ,ₜ₁ / Σᵢ Pᵢ,ₜ₀)^(1/(t₁ − t₀)) − 1

*Relative growth* is g\_i − g\_nat, in percentage points per year. It answers the question “is this place gaining or losing ground within its own country?” and removes differences in national growth, so that countries can be compared on one scale. Absolute growth answers the more practical question “is this place getting bigger or smaller?” Both are reported.

### 3.2 Timing: why post-peak windows

The central methodological choice is to look mainly at the years after each country’s population peak: Japan 2010–2020 (census peak 2010), Korea 2019–2025 (registration peak 2019), Italy 2014–2025 (peak 2014) and Russia 2010–2021 (peak 1993; the 2010–2021 census interval is the most recent complete one). Two window lengths are used: about 5 years (Japan 2015–20, Korea 2020–25, Italy 2020–25, Russia 2021–25) and about 10 years (the windows above, with Italy 2015–25 in the four-country figure).

Short, recent windows were chosen over long-run averages because the size–growth relationship changes with a country’s demographic stage. Section 4.1 shows this directly: in Japan the smoothed growth curve sinks with every five-year census interval from 1980 to 2010, while the two post-peak intervals lie almost on top of each other. A 40- or 50-year average would mix a growth regime and a decline regime and describe neither. Longer and pre-peak windows are kept for comparison (Supplementary Figure S6) and are used explicitly in the analysis of how the threshold moves (Section 4.4).

### 3.3 Size classes and the four-country average

Municipalities are grouped by their population at the start of each window: under 1,000; 1,000–3,000; 3,000–10,000; 10,000–30,000; 30,000–100,000; 100,000–300,000 (split into 100–200k and 200–300k where sample sizes allow); 300,000–1 million (split into 300–500k and 500k–1M where possible); and over 1 million. Classifying by start-of-window size avoids the bias that arises when places are classified by their end size.

For each country and class I report the median growth (robust to outliers such as resort towns and disaster areas) and the share of places that shrank. The four-country figures give each country equal weight: they are the unweighted mean of the four country medians or shares. Without this, Italy’s roughly 7,900 comuni would dominate the 160 Korean units. Classes with only one or two municipalities in a country are labelled on the figures.

### 3.4 Smoothed curves and the break-even size

To avoid depending on class boundaries, growth is also smoothed against log₁₀ of starting population with LOWESS (locally weighted regression; Cleveland 1979), using a span of 30–35% of the data. The *break-even size* is the population at which the smoothed curve last crosses zero from below: the size above which places are, on average, not shrinking. The same rule is applied to every country and window. Two edge cases are recorded explicitly rather than forced into a number: windows in which no size class grows (the curve is below zero everywhere) and windows in which every size class grows (above zero everywhere). Where the curve crosses zero only from above, the window is reported as undefined; this happens once, in Italy 2002–07. Confidence intervals for the post-peak break-even come from 100 bootstrap resamples of municipalities (Efron 1979).

The *moving threshold* repeats this for every available window: each five-year census interval for Japan (1980–2020), rolling five-year windows for Korea (2008–2025) and Italy (1982–1991 and 2002–2025), and each intercensal interval for Russia (1959–2021). Each window’s break-even is then compared with national growth in the same window, using Spearman’s rank correlation. National growth here comes from official national totals (Japan’s census totals; the sum of all units for Korea and Italy; Russia’s census totals, with Crimea and Sevastopol excluded in 2021), not from the analysed sample, because merger exclusions make Japan’s 2000–10 sample grow faster than the country.

### 3.5 The Matthew effect: testing Gibrat’s law

Gibrat’s law is tested with a robust (Huber M-estimator; Huber 1964) regression of annual growth, in percent, on log₁₀ starting population, for municipalities of 1,000 people or more:

100·gᵢ = a + b·log₁₀ Pᵢ,ₜ₀ + εᵢ

The slope *b* is the extra growth, in percentage points per year, of a place ten times larger. Gibrat’s law predicts b = 0, convergence or counterurbanization predicts b < 0, and a Matthew effect predicts b > 0. Intervals are 90% (±1.645 standard errors). The fitted line also gives an independent, parametric estimate of the break-even size: the population at which fitted growth equals zero, 10^(−a/b).

### 3.6 Distance to a large city

For each municipality, I compute the great-circle distance to the nearest city of 1 million or more in the same country. Cities of 1 million or more are excluded from these regressions and shown separately. Within each country, relative growth in the post-peak window is regressed on log₁₀ size and log₁₀ (distance + 10 km) by ordinary least squares with heteroskedasticity-robust (HC1) standard errors, for municipalities of at least 300 people. The 10 km offset keeps very close suburbs from producing extreme values. For the figure, municipalities are split into three distance bands (under 30 km, 30–100 km, over 100 km), and growth is smoothed against size within each band. Bands with fewer than 30 places are drawn dashed.

### 3.7 Half-life

To translate growth rates into a time scale, the implied half-life of the median municipality in each class is ln 2 / −ln(1 + g), where g is the class median growth rate. It is defined only for shrinking classes and assumes constant rates, so it is an illustration rather than a forecast.

### 3.8 Software and reproducibility

All analysis uses Python 3 (pandas, NumPy, SciPy, statsmodels, matplotlib). Each main figure has its own script (`paper1_fig1.py` to `paper1_fig6.py`). A setup script builds a working folder from the published data, and the rebuilt figures match the published ones pixel for pixel. Colours follow the national flags (Japan red, Korea yellow from the three-colour *taegeuk*, Italy green, Russia blue) and were checked for colour-blind separation; each country also has its own marker shape.

## 4. Results

### 4.1 Timing matters: Japan, one census interval at a time

The size–growth curve is not a fixed property of a country; it moves with the national growth regime. Figure 1A plots smoothed municipal growth against starting size for each of Japan’s eight five-year census intervals from 1980 to 2020. As national growth fell from +0.67%/yr (1980–85) to +0.22%/yr (1995–2000) and then turned negative after the 2010 peak (−0.15%/yr in both 2010–15 and 2015–20), the whole curve sank. The point where it crosses zero moved from about 10,000 people to several hundred thousand. The two post-peak intervals, drawn thick, lie almost on top of each other, which is the main reason this paper concentrates on post-peak windows: once decline sets in, the pattern is stable from one interval to the next.

Figure 1B removes national growth from each curve. If only the national tide had changed, the curves would collapse onto one line. They do not fully collapse. In the 1980s and 1990s, mid-sized municipalities of roughly 30,000–300,000 grew faster than the nation and faster than the largest cities, consistent with the suburbanization of that era, and the curve was flat or even falling at the top. After the peak the curve rises steadily all the way to the largest cities, and the relative break-even moved from about 40,000–60,000 to about 200,000–300,000. Two things therefore changed at once: the country as a whole slowed, and growth concentrated further up the size scale. A long-run average would blur both. One caution applies to 2000–10, the years of Japan’s Heisei mergers: municipalities that merged are excluded, and the remaining sample grew faster than Japan as a whole, so the 2000–05 and 2005–10 curves sit higher than they would on fixed boundaries.

![Figure 1: Japan, growth by size for every five-year census interval](../figures/paper1/fig1_japan_5yr_curves.png)

**Figure 1.** Japan, every five-year census interval 1980–2020. A: LOWESS-smoothed annual growth by municipal population at the start of each interval; thick lines are the two intervals after the 2010 peak, and the legend gives official national growth in each interval (census totals). B: the same curves minus official national growth. Dotted line: 300,000. Places below about 400 people are omitted because there are only 25–50 of them per census. In 2000–10 merged municipalities are excluded, so those curves sit above the national rate.

### 4.2 Growth by size in four countries

In the post-peak regime, small places shrink fastest in every country, and the gap narrows steadily with size (Figure 2). In absolute terms (panels A and B), the median municipality under 100,000 is shrinking in all four countries and both window lengths. In the ten-year windows, the median Japanese municipality of 1,000–3,000 people shrank by 2.13%/yr and the median Japanese municipality of 3,000–10,000 by 1.74%/yr; Korean counties of 3,000–30,000 shrank by 1.2–1.7%/yr; Russian towns under 1,000 shrank by 2.07%/yr. Even the 100,000–300,000 class shrank in all four countries (−0.08 to −0.77%/yr). Above 300,000 the picture is mixed: Korea’s 300,000–1 million class grew by +0.33%/yr (largely the satellite cities around Seoul), Russia’s by +0.18%/yr, Japan’s was flat (0.00%/yr) and Italy’s shrank (−0.36%/yr).

Relative to each country’s own growth rate (panels C and D), the pattern becomes a clean staircase. The dashed four-country average climbs from about −1.4%/yr at the bottom of the size range to zero just above 300,000. Japan, Korea and Russia follow it closely. Italy is flatter: its comuni from 3,000 to 300,000 track the national rate within about 0.1 percentage points, and only places under about 3,000 fall clearly behind. In absolute terms almost every Italian size class is shrinking. Italy’s case is discussed in Section 5.3, and distance to Rome or Milan turns out to explain much of it (Section 4.6).

The five-year windows (panels A and C) and ten-year windows (B and D) tell the same story, so the pattern is not an artefact of one window length or of the pandemic years.

![Figure 2: growth by size in four countries, post-peak](../figures/paper1/fig2_growth_by_size_postpeak.png)

**Figure 2.** Median annual population growth by municipal size in the post-peak period. A–B: absolute growth. C–D: growth minus each country’s national growth over the same window. Windows: \~5 years (Japan 2015–20, Korea 2020–25, Italy 2020–25, Russia 2021–25) and \~10 years (Japan 2010–20, Korea 2019–25, Italy 2015–25, Russia 2010–21). Dashed line in C–D: unweighted average of the four country medians. Dotted line: 300,000. “n=” marks size classes containing only one or two municipalities. Russia 2021–25 compares the 2021 census with 2025 estimates.

### 4.3 Four countries combined: the Rule of 300k

Pooling the four countries, with each counted equally, produces the paper’s headline result (Figure 3). Median growth relative to the national rate rises steadily with size: −1.63%/yr under 1,000 people, −1.21 at 1,000–3,000, −0.99 at 3,000–10,000, −0.84 at 10,000–30,000, −0.65 at 30,000–100,000, −0.29 at 100,000–200,000 and −0.19 at 200,000–300,000. The first class with a positive average is 300,000–500,000 (+0.21%/yr). The share of municipalities that shrank tells the same story: 81–84% for every class under 30,000, 76% at 30,000–100,000, 66% at 100,000–300,000, and 48% at 300,000–500,000, the first class in which fewer than half of places shrank.

Above 300,000 the pattern is noisier, and it should be reported plainly. The 500,000–1 million class dips back to −0.08%/yr with 63% shrinking (58 places, mostly Italian and Russian regional capitals that have been losing people to their country’s largest city), while places over 1 million average +0.10%/yr with 41% shrinking. This dip does not contradict the rule as stated: the rule says that places above 300,000 have a realistic chance of holding steady or growing, not that all of them do.

Bootstrap estimates of the absolute break-even from the smoothed curves agree: about 480,000 for Japan in 2010–20 (90% interval 379,000–606,000; relative to national growth, about 240,000) and about 235,000 for Russia in 2010–21 (139,000–362,000). In Italy after 2014 no size class grows in absolute terms. In Korea the 300,000–1 million class grows while the largest metropolitan cities shrink, so the smoothed curve has no single clean crossing. Taken together, the break-even in the current regime sits between roughly 200,000 and 600,000 in the three countries where it is defined. 300,000 is a fair round number for that band.

![Figure 3: four countries combined, the Rule of 300k](../figures/paper1/fig3_combined_staircase_postpeak.png)

**Figure 3.** Post-peak growth by municipal size, four countries combined (\~10-year windows: Japan 2010–20, Korea 2019–25, Italy 2014–25, Russia 2010–21). A: median growth relative to the national rate; markers are country medians, and the bars and top row show the average of the four. B: share of municipalities that shrank, averaged across countries. Dark bars: average above zero (A) or fewer than half shrinking (B). The under-1,000 and 1,000–3,000 classes contain three countries, because Korea has no units that small. n = total municipalities in each class.

### 4.4 The break-even size moves with national growth

The threshold is not fixed. It rises as national growth falls, in every country with a long enough record (Figure 4A). Japan’s break-even rose from about 10,000 people in 1980–85 to about 21,000 in 1985–90, 43,000 in 2000–05, 96,000 in 2005–10, 390,000 in 2010–15 and 580,000 in 2015–20. Korea’s held at 107,000–127,000 from 2008–13 to 2012–17, almost exactly a “Rule of 100k”, then rose to about 260,000 by 2017–22; from 2018–23 on, no size class grew at all. Italy’s was about 2,000 in the late 1980s, fell to about 300 during the 2003–08 immigration boom, then climbed steeply after 2010, to about 660,000 in 2014–19; from 2015–20 on, no size class grew. Russia’s record is the longest: every size class grew in 1959–70; the break-even was about 500 people in 1970–79 and 1,500 in 1979–89; every size class shrank in 1989–2002, the post-Soviet collapse; and the break-even was about 250,000 in both 2002–10 and 2010–21.

Figure 4B plots each window’s break-even against national growth in the same window, using official national totals. Across all 50 country-windows with a defined value (only Italy 2002–07, whose curve never crosses zero from below, is undefined), the rank correlation is ρ = −0.79. When national growth is above about +0.4%/yr, the break-even is in the hundreds or low thousands in Italy and Russia and around 10,000–20,000 in Japan. Near zero growth it is around 100,000. When national population falls by 0.1–0.2%/yr, it is roughly 250,000 to 650,000, and below that, in Italy from 2015–20 and Korea from 2018–23, no size class grows at all. Korea sits above the other countries at the same national growth rate: even at +0.6%/yr its break-even was about 110,000. This probably reflects its unusually strong concentration in the capital region; the Seoul metropolitan area passed half of Korea’s population in 2020 (Korea Times 2022). The stage-dependence holds within each country, but each country has its own baseline.

This is the sense in which the Rule of 300k is a rule of a *stage*. Countries with below-replacement fertility whose populations are still growing sit near a Rule of 100k. Countries already in decline sit near a Rule of 300k. If national decline deepens, the same process predicts a still higher number.

![Figure 4: break-even size over time and against whole-country growth](../figures/paper1/fig4_moving_threshold_4_countries.png)

**Figure 4.** Break-even size, in people (log scale): the population at which the LOWESS-smoothed growth curve last crosses zero from below. A: over time (Japan, five-year census intervals; Korea and Italy, rolling five-year windows; Russia, census to census). B: against the growth of the whole country’s population in the same window (official national totals). Each point is one country in one window; the x-axis is the country’s growth, not a town’s. When the country grows, even small towns can grow and the break-even is low; when it shrinks, only large places hold steady and the break-even is high. All 50 country-windows with a defined value are shown (Spearman ρ = −0.79). Points on the top line: no size class grows; on the bottom line: every size class grows. Italy 2002–07, whose curve never crosses zero from below, is omitted. Russia’s 2021 total excludes Crimea and Sevastopol.

### 4.5 The Matthew effect, measured

Growth rises with size in every country and every period tested (Figure 5A). All 29 robust slopes of annual growth on log₁₀ size are positive, and none of their 90% intervals reaches zero. Gibrat’s law (slope zero) and convergence (negative slope) are both rejected in all four countries.

The size advantage differs by country. In Japan, a municipality ten times larger grew about 1 percentage point per year faster, and this slope stayed between 0.86 and 1.09 for forty years, from 1980–85 to 2015–20. Korea’s slope ranges from 0.59 to 1.11, with wide intervals because it has only 160 units. Italy’s rose from 0.28 in 2002–07 to a peak of 0.63 in 2016–21, then fell to 0.39 in 2020–25. Russia’s is smallest, 0.17–0.31, even though its large cities clearly gain; Section 4.6 suggests why.

Figure 5B shows why a stable slope still produces a rising threshold. Japan’s fitted lines for four intervals have similar slopes, but each sits lower than the one before as national growth falls, so the point where each line crosses zero moves to the right: about 12,000 in 1980–85, 44,000 in 1995–2000, 116,000 in 2005–10 and 305,000 in 2015–20. This straight-line estimate is completely separate from the smoothed curves of Figure 4, yet it reaches nearly the same 300,000 for Japan. For Italy and Korea the straight-line break-evens are less reliable (about 36,000 and 1.2 million), because the line is dominated by the thousands of smallest places, or rests on few units. They are best read for direction rather than level.

![Figure 5: Matthew effect slopes and Japan's fitted lines](../figures/paper1/fig5_matthew_effect_gibrat_slopes.png)

**Figure 5.** A: robust (Huber) slope of annual growth on log₁₀ population for municipalities of 1,000 or more; bars are 90% confidence intervals. A slope of zero is Gibrat’s law. B: Japan’s fitted lines for four census intervals; dots mark the implied break-even size, where fitted growth equals zero.

### 4.6 Distance to a large city

Controlling for size, places farther from a city of 1 million or more grow more slowly in all four countries (Figure 6). For each tenfold increase in distance, relative growth falls by 0.35 percentage points per year in Japan (standard error 0.08), 1.34 in Korea (0.50; p ≈ 0.007), 0.68 in Italy (0.02) and 1.03 in Russia (0.21). The size coefficient stays strongly positive in every country (0.37–1.02 per tenfold increase in size).

The countries differ in how distance and size interact. In Italy, comuni within 30 km of Rome or Milan grow faster than the national rate at every size, even under 1,000 people, while comuni more than 100 km away hover at or below the national rate at every size. In Italy, being near a big city matters more than size. In Russia the distance effect is the steepest: towns within 30 km of Moscow and St Petersburg grow at almost every size, while places more than 100 km from any 1M+ city shrink at almost every size up to several hundred thousand. This explains why Russia’s overall size slope is small (Section 4.5): where a town is matters more than how big it is. In Japan, places near a 1M+ city reach break-even at about 30,000, while remote places need about 400,000 or more. In Korea the near group shows a sharp peak around 300,000, the fast-growing satellite cities of Gyeonggi Province such as Hwaseong and Gimpo; the far group is small (20 places) and should be read loosely.

The Rule of 300k is therefore most accurately a rule for places outside a large city’s orbit. Inside it, much smaller towns can hold on or grow.

![Figure 6: growth by size and distance to a 1M+ city](../figures/paper1/fig6_distance_to_1M_city.png)

**Figure 6.** Smoothed post-peak growth relative to the national rate, by municipal size and distance to the nearest city of 1 million or more (purple shades: under 30 km, 30–100 km, over 100 km). Cities of 1 million or more are shown separately (×). Subtitles give the OLS coefficient on log₁₀ (distance + 10 km), controlling for log₁₀ size, with robust standard errors. Dashed lines: fewer than 30 places. Municipalities under 300 people are excluded.

### 4.7 Robustness and plain-language views

Several checks support the main result.

- **Merger-proof grid (Japan).** Settlements rebuilt from the 1 km census grid, whose boundaries never change, show the same size gradient as the municipal data (Supplementary Figure S2). For 2000–2020 the municipal curve sits slightly above the grid curve between about 30,000 and 300,000, consistent with mergers flattering the absorbing towns. The municipal results are therefore, if anything, conservative.
- **Spread within classes.** Medians hide variation. Every size class contains both growers and shrinkers, and small places vary more, partly because small denominators magnify change (Supplementary Figure S5). The rule describes typical places, not every place.
- **Half-lives.** At current median rates, Japanese municipalities of 1,000–30,000 people would halve in about 32–51 years, Korean counties of 10,000–100,000 in about 57–60 years and Russian towns under 1,000 in about 33 years (Supplementary Figure S4).
- **Emptied grid cells.** Of Japan’s 180,219 inhabited 1 km grid cells in 2010, 8,370 (4.6%) had no residents by 2020. Cells with 1–5 residents emptied 33–39% of the time, while cells with more than 250 residents almost never did. The Fukushima evacuation zone accounts for only 394 of them.
- **Other drivers (Italy).** In Italy, size alone explains about 15% of the variation in 2005–2025 growth across comuni. Adding remoteness, the share aged 65 and over, and macro-region raises this to about 53%, and age structure is the strongest single predictor (Supplementary Figure S10). Size is a strong summary, not the whole story; the companion paper on causes will take this further.
- **Pre-peak and longer windows.** Windows of about 20 years that reach back into growth years show the same gradient but cross zero at smaller sizes, as expected from Section 4.4 (Supplementary Figures S3 and S6).

For readers who prefer raw numbers to growth rates, Supplementary Figures S12–S14 show the typical place in each size class over the last \~17–20 years. Averaged over the four countries, the median place under 5,000 people lost about 16%, the median place of 5,000–30,000 about 9%, 30,000–100,000 about 5% and 100,000–300,000 about 0%, while places of 300,000 and over grew by about 2%. In Japan the spread runs from −31% for the smallest class to +7% for the largest (2000–2020). Figure S12 shows one real place per country and size class, chosen as the place closest to its class median, so the examples are typical rather than hand-picked.

### 4.8 Country profiles: what the data show

The four countries share the same direction (bigger is better) but differ in steepness, in what happens at the top of the size range, and in how much distance matters. Table 1 collects the main post-peak measures from Figures 2–6 side by side.

**Table 1.** Post-peak profile of each country (\~10-year windows: Japan 2010–20, Korea 2019–25, Italy 2015–25, Russia 2010–21; absolute growth unless stated).

| Measure | Japan | Korea | Italy | Russia |
| --- | --- | --- | --- | --- |
| Municipalities in window | 1,706 | 160 | 7,878 | 1,255 |
| Growth of the sample as a whole, %/yr | −0.15 | −0.24 | −0.23 | +0.46 (urban sample) |
| Share of municipalities shrinking | 83% | 79% | 78% | 67% |
| Share of residents living in a shrinking municipality | 55% | 73% | 70% | 38% |
| Median growth, smallest size class, %/yr | −2.13 (1–3k) | −1.66 (3–10k) | −0.96 (<1k) | −2.07 (<1k) |
| Median growth, 100–300k, %/yr | −0.24 | −0.77 | −0.13 | −0.08 |
| Median growth, 300k–1M, %/yr | 0.00 | +0.33 | −0.36 | +0.18 |
| Median growth, over 1M, %/yr | +0.32 | −0.75 | +0.04 (2 cities) | +0.58 |
| Break-even size (smoothed, absolute) | \~480k | no clean crossing | none grows | \~235k |
| Size slope, latest window (%/yr per 10× size) | 0.97 | 0.73 | 0.39 | 0.31 |
| Distance effect (%/yr per 10× farther from a 1M+ city) | −0.35 | −1.34 | −0.68 | −1.03 |

The main differences are as follows.

- **Japan** has the cleanest, steepest staircase and the most stable size slope (about 1%/yr per tenfold size for forty years). Small places shrink fast, and the largest cities grow. Japan is the textbook case of the rule.
- **Korea** looks most like Japan below 300,000, but its top end is different. The fastest growth is in the 300,000–1 million satellite cities around Seoul, while most of the big metropolitan cities outside the capital region shrink. It also has the highest share of residents living in shrinking places (73%) and the second steepest distance effect.
- **Italy** has the flattest profile. Its smallest comuni shrink only about half as fast as Japan’s smallest places, while its larger places do not grow either. The gradient is steep below about 10,000 people and nearly flat above it. Proximity to Rome or Milan matters more than size.
- **Russia** has the most extreme ends. Its smallest towns shrink fastest (−2.07%/yr under 1,000 people, a half-life of about 33 years), and its cities over 1 million grow fastest (+0.58%/yr). Its overall size slope is nevertheless the smallest, because distance dominates: towns near Moscow and St Petersburg grow at almost every size, and remote towns shrink at almost every size.

Table 2 adds national context for the last twenty years: net international migration, the share of residents born abroad, and fertility. Italy received by far the most net migration relative to its population in 2005–09 (5.7 per 1,000 per year), the same years in which its break-even size fell to a few hundred people (Figure 4A). Its migration rate was lowest in 2015–19 (1.2 per 1,000), the years when no Italian size class grew. Japan has had the lowest migration rate for most of the period and the smallest foreign-born share. Russia’s net migration has been as large as Italy’s on average, but its foreign-born share has fallen since 2005 as older Soviet-era migrants die. Italy’s fertility is close to Japan’s and above Korea’s; Russia’s is the highest of the four.

**Table 2.** Migration and fertility context, five-year averages, 2005–2024. Net migration and fertility: UN World Population Prospects estimates as published by the World Bank (SM.POP.NETM, SP.DYN.TFRT.IN; rate computed with SP.POP.TOTL). Foreign-born share: UN international migrant stock (SM.POP.TOTL.ZS), first year of each period and 2024.

| Country | Measure | 2005–09 | 2010–14 | 2015–19 | 2020–24 |
| --- | --- | --- | --- | --- | --- |
| Japan | Net migration, thousand/yr | 130 | 84 | 289 | 102 |
| Japan | Net migration per 1,000/yr | 1.0 | 0.7 | 2.3 | 0.8 |
| Japan | Foreign-born share, % (2005, 2010, 2015, 2020; 2024) | 1.5 | 1.7 | 2.0 | 2.6; 2.8 |
| Japan | Total fertility rate | 1.33 | 1.41 | 1.42 | 1.25 |
| Korea | Net migration, thousand/yr | −27 | 243 | 144 | 69 |
| Korea | Net migration per 1,000/yr | −0.6 | 4.8 | 2.8 | 1.3 |
| Korea | Foreign-born share, % | 0.5 | 1.2 | 2.6 | 3.3; 3.5 |
| Korea | Total fertility rate | 1.16 | 1.23 | 1.07 | 0.78 |
| Italy | Net migration, thousand/yr | 335 | 187 | 70 | 144 |
| Italy | Net migration per 1,000/yr | 5.7 | 3.1 | 1.2 | 2.4 |
| Italy | Foreign-born share, % | 5.6 | 7.8 | 9.1 | 10.4; 11.0 |
| Italy | Total fertility rate | 1.39 | 1.41 | 1.33 | 1.22 |
| Russia | Net migration, thousand/yr | 330 | 291 | 381 | 253 |
| Russia | Net migration per 1,000/yr | 2.3 | 2.0 | 2.6 | 1.8 |
| Russia | Foreign-born share, % | 8.1 | 7.8 | 6.3 | 5.0; 5.3 |
| Russia | Total fertility rate | 1.41 | 1.66 | 1.65 | 1.45 |

Modelled migration estimates are uncertain, particularly for Korea’s 2010–14 spike and for Russia in 2022–24, when war-related emigration and arrivals from occupied territories are hard to measure. Over the whole twenty years, net migration was about 3.7 million for Italy (3.1 per 1,000 per year), 3.0 million for Japan (1.2), 2.2 million for Korea (2.1) and 6.3 million for Russia (2.2).

### 4.9 Citizens versus foreign residents: does immigration flatten the gradient?

Section 5.3 asks whether Italy’s flat profile comes from immigrants settling in small towns. That can be tested directly. For Italy, ISTAT’s reconstruction of resident population by citizenship gives Italian and foreign residents in every comune for each year from 2002 to 2025 (ISTAT 2026). For Japan, the Basic Resident Register gives Japanese and foreign residents in every municipality on 1 January 2015 and 1 January 2026 (MIC 2015, 2026). Designated-city wards were folded into their cities and Tokyo’s 23 wards into one unit, as in the main analysis. Each municipality’s change was split into two parts, each expressed as a share of its starting total population per year: the contribution of citizens, (ΔC / P₀) / years, and the contribution of foreign residents, (ΔF / P₀) / years. The two add up to the municipality’s growth. Comparable municipal data were not found for Russia. Korea’s series already counts only registered Korean nationals, because foreign residents are registered separately, so the Korean results in this paper are effectively citizen-only.

**Table 3.** Italy: mean contribution of foreign residents and of Italian citizens to comune growth (% of starting population per year), by starting size.

| Size (2005) | n | Foreign 2005–15 | Citizens 2005–15 | Foreign 2015–25 | Citizens 2015–25 | Foreign share 2005 → 2025 |
| --- | --- | --- | --- | --- | --- | --- |
| <1k | 1,840 | +0.22 | −0.65 | +0.05 | −0.96 | 3.0% → 5.2% |
| 1–3k | 2,580 | +0.27 | −0.22 | +0.02 | −0.68 | 2.8% → 5.7% |
| 3–10k | 2,339 | +0.36 | +0.08 | +0.04 | −0.33 | 3.5% → 7.3% |
| 10–30k | 856 | +0.43 | +0.15 | +0.07 | −0.20 | 3.3% → 8.2% |
| 30–100k | 255 | +0.44 | −0.03 | +0.12 | −0.28 | 2.8% → 8.1% |
| 100–300k | 33 | +0.57 | −0.26 | +0.15 | −0.28 | 5.1% → 12.5% |
| >300k | 10 | +0.55 | −0.40 | +0.12 | −0.34 | 4.7% → 12.5% |
| Huber slope, total vs citizens only |  | 0.45 vs 0.32 |  | 0.48 vs 0.45 |  |  |
| Implied break-even, total vs citizens only |  | 1.5k vs 11k |  | 37k vs 59k |  |  |

**Table 4.** Japan: mean contribution of foreign residents and of Japanese nationals to municipal growth, 1 January 2015 to 1 January 2026 (% of starting population per year).

| Size (2015) | n | Foreign | Japanese | Median total growth | Foreign share 2015 → 2026 |
| --- | --- | --- | --- | --- | --- |
| <1k | 29 | +0.11 | −1.66 | −1.82 | 0.3% → 1.6% |
| 1–3k | 112 | +0.16 | −2.03 | −2.19 | 0.4% → 1.2% |
| 3–10k | 397 | +0.12 | −1.75 | −1.95 | 0.5% → 1.4% |
| 10–30k | 574 | +0.10 | −1.39 | −1.58 | 0.6% → 1.6% |
| 30–100k | 638 | +0.12 | −0.90 | −0.89 | 0.7% → 2.0% |
| 100–300k | 203 | +0.13 | −0.48 | −0.40 | 1.3% → 2.7% |
| 300k–1M | 60 | +0.12 | −0.35 | −0.28 | 1.2% → 2.5% |
| >1M | 12 | +0.17 | +0.07 | +0.14 | 2.1% → 3.8% |
| Huber slope, total vs Japanese only |  |  |  | 0.98 vs 0.97 |  |
| Implied break-even, total vs Japanese only |  |  |  | 478k vs 679k |  |

The two countries tell the same story in different volumes. **Immigration raised every size class but did not flatten the gradient.** In Japan, foreign residents added a near-constant 0.10–0.17 percentage points a year to every size class. That is a uniform lift: the slope barely moves (0.98 with foreigners, 0.97 without), but the break-even falls from about 680k to about 480k. In Italy’s immigration boom (2005–15) the lift was much larger, +0.2 to +0.6 points a year, and it rose with size. Immigration therefore made Italy’s gradient slightly steeper, not flatter (slope 0.45 with foreigners, 0.32 for citizens only), while pulling the break-even down from about 11k to about 1.5k. In 2015–25 the foreign contribution shrank everywhere and the two slopes nearly converged.

![Figure 7: growth added by foreign residents and growth of citizens only, by four size groups, Italy vs Japan](../figures/supplementary/S15_immigration_by_size_italy_japan.png)

Figure 7. Immigration lifted every size class but did not flatten the curve. A: growth added by foreign residents (% of starting population per year) for small (<10k), small-medium (10–50k), large-medium (50–300k) and large (300k+) municipalities; Italy’s 2005–15 immigration boom added 0.3–0.6 points a year, rising with size, while Japan’s lift was a flat 0.1–0.2. B: growth of citizens only, with immigrants removed: Japan’s small places shrink about 1.8 points a year faster than its large cities, Italy’s barely differ. Pooled across municipalities in each group. Italy: ISTAT population by citizenship; Japan: MIC Basic Resident Register.

The flatness of Italy’s curve therefore does not come mainly from immigrants. It comes from Italian citizens themselves. Among citizens, comuni of 3,000–30,000 held steady or grew in 2005–15, while the largest cities lost citizens faster than mid-sized towns did. Section 5.3 returns to what that pattern suggests.

Two caveats apply. First, naturalisation moves people from the foreign to the citizen column. Italy granted citizenship to large numbers of long-term residents after 2015, so the small foreign contribution in 2015–25 understates the role of immigration in that decade, and part of the citizens’ growth in larger comuni is former immigrants. Carboni and Benassi (2026) handle this directly by counting acquisitions of citizenship as a separate flow. Second, contributions are means across municipalities and are sensitive to a few very small units; medians show the same ordering.

### 4.10 Why is Italy’s gradient weaker? Boundaries, behaviour and the settlement network

If immigration does not explain Italy’s gentle size gradient, what does? Three further tests compare Italy with Japan, the country with the cleanest data and the steepest gradient. Figures 8 and 9 show the results.

**Test 1: administrative boundaries.** Italy’s 7,900 comuni are small, so the suburbs of Rome, Milan or Turin are separate comuni. A family moving from Rome to a commuter town 20 km away makes a “large city” shrink and a “small town” grow, even though the household has not left the metropolitan area. Japan’s municipalities, enlarged by two waves of mergers, already contain most of their suburbs. To compare like with like, both countries were regrouped into commuting zones: ISTAT’s 610 local labour market areas (*sistemi locali del lavoro*), drawn from commuting flows rather than administrative borders (ISTAT 2015), and the Kanemoto–Tokuoka Urban Employment Areas for Japan, with municipalities outside any area kept as their own units (Kanemoto and Tokuoka 2002).

**Table 5.** Growth gap between small and large places, administrative units versus commuting zones. Gap = pooled growth of units under 10,000 people minus pooled growth of units of 300,000+ (percentage points per year).

|  | Units | Gap, total population | Huber slope, total | Huber slope, citizens only |
| --- | --- | --- | --- | --- |
| Italy 2005–15 | comuni | 0.02 | 0.45 | 0.32 |
| Italy 2005–15 | commuting zones | 0.90 | 0.54 | 0.44 |
| Italy 2015–25 | comuni | 0.21 | 0.48 | 0.45 |
| Italy 2015–25 | commuting zones | 0.84 | 0.48 | 0.44 |
| Japan 2015–26 | municipalities | 1.85 | 0.98 | 0.97 |
| Japan 2015–26 | commuting zones | 1.89 | 0.71 | 0.71 |

On commuting zones, Italy’s gap between small and large places rises from almost nothing to about 0.85 points a year, while Japan’s barely changes. Part of Italy’s apparent flatness is therefore a boundary effect: suburbanisation inside metropolitan areas, counted as small-town growth. But even on commuting zones Italy’s gradient is less than half of Japan’s in the size-class gap, and about two-thirds of it in slope. The rest is real.

**Test 2: births and deaths versus moving.** Each place’s change was split into natural change (births minus deaths), net moves within the country, and net moves from abroad, using ISTAT’s demographic balance for every comune (2019–2025) and Japan’s Basic Resident Register flows (2023–2025), both on commuting zones.

**Table 6.** Components of change by commuting-zone size (% of population per year, pooled).

|  | Natural, Italy | Natural, Japan | Domestic moves, Italy | Domestic moves, Japan | From abroad, Italy | From abroad, Japan |
| --- | --- | --- | --- | --- | --- | --- |
| <10k | −0.84 | −1.72 | −0.22 | −0.81 | +0.32 | +0.40 |
| 10–50k | −0.65 | −1.34 | −0.10 | −0.53 | +0.34 | +0.28 |
| 50–300k | −0.52 | −1.02 | +0.02 | −0.33 | +0.36 | +0.23 |
| 300k+ | −0.40 | −0.59 | +0.02 | +0.08 | +0.37 | +0.36 |
| **Gap, small minus large** | **0.44** | **1.13** | **0.24** | **0.89** | **0.05** | **−0.04** |

Three results stand out. First, moves from abroad are now almost neutral by size in both countries, and roughly equal in size: Japan’s recent immigration, per head, has caught up with Italy’s. Second, Japan’s domestic-migration gap is almost four times Italy’s. Japanese leave small places much more readily; in the smallest zones about 4.1% of residents move to another municipality each year, against about 2.1% in Italy. (Gross rates are only roughly comparable, because an Italian zone contains more municipalities than a Japanese one; the bias runs against the finding.) Third, Japan’s natural-change gap is two and a half times Italy’s. Japan’s small zones have far fewer births (0.34% a year against 0.56% in Italy) and far more deaths (2.06% against 1.40%). Natural decline is largely migration delayed: decades of young people leaving have left Japan’s small places much older than Italy’s.

![Figure 8: births minus deaths, domestic moves, moves from abroad and gross out-moves by commuting-zone size, Italy vs Japan](../figures/supplementary/S16_components_by_size_italy_japan.png)

Figure 8. Where the size gradient comes from, on commuting zones. A: births minus deaths. B: net moves within the country. C: net moves from abroad. D: gross domestic out-moves, a rough measure of how often people leave. In Japan both natural change and moving away punish small places far more than in Italy; moves from abroad are roughly neutral by size in both. Italy: ISTAT demographic balance 2019–25 on 610 local labour market areas; Japan: Basic Resident Register 2023–25 on Kanemoto–Tokuoka urban employment areas.

**Test 3: the settlement network.** For every place, distances were measured to the nearest other place of 50k, 100k, 300k and 1M people. To avoid the boundary problem altogether, settlements were also identified directly from the EU’s 1 km population grid (GHS-POP R2023A; Schiavina et al. 2023) as contiguous cells of 300+ people per km².

**Table 7.** How many towns, and how close together (physical settlements of 1,000+ people, 2020; distances are medians for small settlements of 1,000–5,000 people).

|  | Italy | Japan | Korea | Russia |
| --- | --- | --- | --- | --- |
| Settlements per million people | 69 | 12 | 10 | 45 |
| Share of settlement population in places under 50k | 36% | 7% | 6% | 30% |
| Other settlements within 10 km | 4 | 1 | 1 | 1 |
| Nearest settlement of 5k+ | 8 km | 11 km | 11 km | 14 km |
| Nearest settlement of 50k+ | 25 km | 25 km | 25 km | 36 km |
| Nearest settlement of 100k+ | 37 km | 37 km | 30 km | 58 km |

Italy really is a country of small towns. Seventy per cent of its comuni have fewer than 5,000 people, against 15% of Japan’s municipalities and none of Korea’s counties and districts, and these small comuni persist: there were 2,028 comuni under 1,000 people in 1982 and 2,023 in 2025. On the physical grid, Italy has about six times as many settlements per person as Japan or Korea. Yet a small Italian village is not closer to a big city than a small Japanese one: the distance to the nearest place of 50k or 100k is the same. What differs is the mesh around it. A typical small Italian settlement has four other settlements within 10 km and a town of 5,000+ within 8 km; its Japanese and Korean counterparts have one. Within each country, distance to the nearest place of 50k–100k predicts growth more strongly than distance to a 1M city (coefficients of about −1.0 in Italy, −1.2 in Japan and −1.9 in Russia per tenfold increase in distance), and adding it reduces Japan’s size slope by about a quarter. Italy is the only country where distance to Rome or Milan still matters once the nearest mid-sized town is accounted for.

![Figure 9: share of administrative units and share of people in physical settlements by size bracket, four countries](../figures/supplementary/S17_settlement_size_distribution.png)

Figure 9. Italy is a country of small towns. A: share of administrative units in each size bracket (Italian comuni 2025, Japanese municipalities 2020, Korean si/gun/gu 2025, Russian towns and cities). B: share of people living in physical settlements of each size, from the EU’s 1 km population grid (contiguous cells of 300+ people per km², settlements of 1,000+, 2020), which ignores administrative borders. Very large metro areas merge into single clusters, which inflates the 500k+ bars for Japan and Korea.

Two caveats apply to Table 7. Very large metropolitan areas merge into single grid clusters, which inflates the share living in 500k+ settlements for Japan and Korea. And Japanese rural settlement often follows narrow valleys and coastlines, where density can fall below the 300 per km² threshold; the grid may undercount Japan’s smallest hamlets. The distance comparisons for small settlements are less affected than the shares.

## 5. Discussion

### 5.1 Why small places shrink faster

This paper documents a pattern rather than testing its causes, but the likely mechanisms are well known, and they all compound.

- **Age structure.** Smaller places are older (see the age-structure charts in the chart book; the gradient is steeper in Japan than in Italy). Older places have more deaths and fewer births, which makes them older still: the vicious circle that Reynaud and Miccoli (2018) document across Italian municipalities over 1951–2011.
- **Selective migration of young adults.** Young people, and young women in particular, move to larger cities for education and work and tend not to return. This is the mechanism at the heart of the Masuda report (Masuda 2014) and Korea’s local extinction index (Lee 2016). Losing people of childbearing age removes future births as well as current residents.
- **Thresholds for services and jobs.** Central place theory predicts that higher-order services, such as hospitals, universities, specialist retail and air links, locate only where the market is large enough (Christaller 1933). Agglomeration economies make firms and workers more productive in larger places (Krugman 1991; Fujita, Krugman and Venables 1999; Duranton and Puga 2004), and many urban outputs scale superlinearly with city size (Bettencourt et al. 2007). Each closure in a small place makes it less attractive, which encourages the next departure.
- **Durable housing.** Housing does not disappear when demand falls, so declining places become cheap and lose people more slowly than they lose jobs (Glaeser and Gyourko 2005). This dampens decline without reversing it, and it may help explain why the gradient is a gentle staircase rather than a cliff.

Each of these advantages feeds on the one before, which is exactly the structure of a Matthew effect: to the places that have, more is given.

### 5.2 Why the threshold moves: a simple arithmetic

The straight-line model of Section 3.5 makes the moving threshold easy to understand. If growth is approximately g(P) = a + b log₁₀ P, then the break-even size is

P\* = 10^(−a/b)

The slope *b* (the size advantage) has been fairly stable, while the intercept *a* falls with national growth. Each fall of one unit in *a/b* multiplies the break-even by ten. In Japan, *b* stayed close to 1 while *a* fell from about −4.0 in 1980–85 to about −5.3 in 2015–20. A drop of about 1.4 in *a* raises the break-even by a factor of about 10^1.4 ≈ 25, which is almost exactly the observed move from 12,000 to 305,000.

This gives a useful rule of thumb. With a size slope near 1%/yr per tenfold increase in size, every additional 0.5 percentage points of national decline raises the break-even roughly threefold. If Japan’s national decline deepens from about −0.15%/yr toward the roughly −0.7%/yr average implied by the official medium projection for 2015–2065 (IPSS 2017), the threshold would move toward a million or more, unless the size advantage itself weakens. The “300k” in the rule’s name is best read as the current reading on a gauge that keeps moving.

### 5.3 Four countries, four stories: why the profiles differ

This section is more speculative than the rest of the paper. It offers explanations for the country differences in Section 4.8, each backed by published evidence where it exists, and flags what would test them. The organising idea is simple. Internal migrants move towards larger places almost everywhere. What differs between countries is (1) how much international migration arrives, (2) *where* those migrants settle, and (3) how costly it is to keep small, remote places running.

#### 5.3.1 Japan and Korea: the closest to a “pure” Matthew effect

Japan and Korea are culturally closer to each other than to Russia or Italy. Both are surrounded by sea (Korea by sea and a closed land border), and both have had little immigration until recently. Their curves are also the most alike below 300,000. Japan has had the lowest net migration of the four for most of the last twenty years (about 1 per 1,000 per year; Table 2), and foreign residents made up only about 3% of its population at the end of 2024 (Immigration Services Agency 2025). That makes Japan the nearest thing in this study to a control case: a country where size-driven internal migration operates with little interference from international arrivals. The result is the cleanest staircase and the most stable size slope.

Korea was once similar but is changing faster. Its foreign-born share rose from 0.5% in 2005 to about 3.5% in 2024 (Table 2), and Korea’s own count of long-term foreign residents reached 2.66 million, 5.1% of the population, in 2025. Where those migrants live matters. The capital area hosts 55.9% of them, and Gyeonggi Province alone about 860,000 (Korea Times 2026). This reinforces the capital region’s pull. Yet a few rural counties with factories or farms now have very high shares of residents with a migration background, for example 22.7% in Yeongam County and 20.3% in Eumseong County (Korea JoongAng Daily n.d.). Korea is therefore a partial control: immigration is still too small to change the national picture, but in a handful of small places it is visibly slowing decline. Korea’s distinctive top end, with satellite cities growing while most other metropolitan cities shrink, fits the extreme concentration on the capital region, which passed half of the national population in 2020 (Korea Times 2022).

#### 5.3.2 Russia: distance, cold and the cost of keeping small places alive

Russia is in many ways the most different of the four. It is the largest country in the world, much colder than the others, and its towns are far apart. In the data it has both the fastest-shrinking small towns and the fastest-growing big cities (Table 1), and the steepest distance penalty (Figure 6).

Several features of Russia plausibly produce this pattern.

- **The cost of cold and distance.** Hill and Gaddy (2003) argue that Soviet planning placed cities and industry in extremely cold, remote places, and that keeping them supplied, heated and connected is far more expensive than in a market economy. The World Bank estimated costs in Russia’s northern cities at about seven times those in the rest of the country (Taipei Times 2004). A small, isolated town has to maintain electricity, heating, water and roads for a dwindling number of people, so its per-person costs rise as it shrinks. That is a mechanical reason for the steep distance gradient.
- **Relocation as well as decline.** Japan and Russia have handled dying places in different ways. Japan’s main response has been administrative: during the Heisei amalgamations, small municipalities were merged into larger neighbours, so the boundary moved but the residents stayed where they were. Russia has a long history of physically closing small places and moving their people. From the 1960s to the 1980s, Soviet planners classed most small villages as “unpromising” and planned to resettle their residents into larger central villages; up to 80% of villages fell into that category (Smirnov, Smirnova and Tkachenko 2020). A study of Tver oblast concludes that this resettlement policy failed, and Soviet sociologists found at the time that it accelerated migration to the cities (Zaslavskaia 1980). Today, regions formally abolish settlements once they have emptied, and some still resettle the residents of remote, small villages; at least 266 settlements were abolished in 2025 alone, according to a Ukrainian intelligence report that should be read with caution. Japan has also relocated a few remote hamlets, mainly in the 1960s–70s (Shinohara 1976), and Russia has also merged municipalities (from about 24,100 in 2008 to about 17,700 by 2024; Carnegie 2024). The contrast is one of emphasis, not kind, but it is real: in Japan a small municipality usually disappears on paper while its people stay; in Russia a small settlement more often disappears on the ground. Russia has also tried to move people out of the far north. A World Bank-supported programme offered housing vouchers to residents of Vorkuta, Norilsk and Susuman from the early 2000s, although uptake was low (Taipei Times 2004; Nuykina 2011). Large numbers of rural settlements now appear in official lists with no residents at all (Tkachenko 2018), and regional authorities still abolish and resettle small villages. Russia also reorganises places administratively. Between 1989 and 2010, reclassifying urban-type settlements as rural added about 2.4 million people to Russia’s rural population on paper (Eco-Vector 2019). Places can therefore leave the urban record by being demoted, abolished or emptied, not only by being merged as in Japan. Some of Russia’s very fast small-town decline may reflect this; better record-keeping on abandoned places could also make the decline more visible in Russia than elsewhere. Both points need checking.
- **Immigration that goes to the biggest cities.** Russia’s net migration has been as large as Italy’s (Table 2), so low immigration cannot explain its steep gradient. What differs is where migrants go. Almost all labour migrants come from other former Soviet states, mainly Central Asia, and they concentrate heavily in Moscow, which alone employs about 800,000 of roughly 4.5 million (Florinskaya n.d.). This matches the OECD-wide pattern: migrants are more concentrated in large metropolitan regions than natives (53% vs 40%; OECD 2022). In Russia, immigration therefore strengthens the Matthew effect rather than offsetting it. Russia’s position between Europe and Asia brings migrants in, but mostly to Moscow and St Petersburg.

These different ways of ending a place also affect the data. Japanese merger steps are removed from the panel (Section 2), so they do not distort growth. Russian settlements that were abolished or emptied before the end of a window have no end-year population, so they drop out of the growth calculation altogether. That is a survivorship effect: the places that declined fastest are missing, so Russia’s small-town decline in this paper is, if anything, understated.

#### 5.3.3 Italy: open borders, dispersed immigrants and “all roads lead to Rome”

Italy is the opposite extreme. It has the flattest profile, the weakest size slope, and the strongest role for proximity to a large city (Rome or Milan). Three features stand out.

- **Immigration that reached small towns, but did not flatten the curve.** Italy had the highest net migration of the four in 2005–09 (5.7 per 1,000 per year), and its foreign-born share doubled from 5.6% to 11% between 2005 and 2024 (Table 2). Foreign residents numbered 2.4 million on 1 January 2005 (ISTAT 2005) and over 5 million by the end of 2014 (ISTAT 2015). Without them, Italy’s population would have been about 4 million lower by 2015 (Strozza and De Santis 2017). Unlike Russia’s, much of this immigration did not stay in the largest cities. Immigrants settled throughout the north and centre, in small and mid-sized comuni with jobs in agriculture, manufacturing, construction and elder care, a pattern Italian researchers have described for years (Osti and Ventura 2012). Foreign presence has grown in Italy’s inner areas too, most in service-centre municipalities and less but still rising in remote ones (Mucciardi 2026). The timing fits Figure 4: Italy’s break-even fell to a few hundred people during its peak immigration years (2003–08) and rose sharply as net migration fell to 1.2 per 1,000 in 2015–19. But the decomposition in Section 4.9 adds an important correction: even in Italy, the foreign contribution to growth was larger in larger comuni. Immigration lifted the whole curve and lowered the threshold; it did not flatten the slope.
- **Open borders and dense connections.** Italy sits inside the Schengen area, joined by rail, road and low-cost flights to some of Europe’s richest regions. EU citizens can live in one country and work in another. About 79,000 Italian residents commute daily into the Swiss canton of Ticino alone (Varesenews 2024), earning Swiss wages while living with Italian housing costs. Korea and Japan have no comparable high-wage neighbour across a land border. Living in a cheaper small Italian town while working, or working remotely, for a richer labour market is a realistic choice in Italy in a way it is not in the other three countries.
- **Few large cities.** Italy has only two cities of more than 1 million and no single dominant primate city on the scale of Tokyo, Seoul or Moscow. Its second-tier cities (Naples, Turin, Genoa) have been losing people. Without a strong top tier pulling migrants upward, the curve is compressed at the top as well as at the bottom.

Italy’s fertility (about 1.2–1.4 over the period) is close to Japan’s and above Korea’s (Table 2), so fertility alone does not explain its flatter profile. Migration and geography seem to matter more. Italy’s high-profile “€1 homes” schemes, run by roughly 60 small towns (Marchetti n.d.), and its National Strategy for Inner Areas (ISTAT 2022) are local and national attempts to steer people towards small places. They are too small to change national patterns, but they are natural experiments for the companion paper on what slows decline.

#### 5.3.4 A synthesis: migrants make location choices too

The comparison, together with the decomposition in Section 4.9, suggests a refinement of the Matthew-effect story with two separate dials. **Immigration mainly moves the level of the curve; internal geography mainly sets its slope.** Within a country, people mostly move up the size scale, towards jobs, universities and services (Mkrtchyan and Gilmanov 2023 document this “upward” migration across nine levels of Russia’s settlement hierarchy). International migrants add to every size class, which lowers the break-even size, but where they settle decides whether they also tilt the curve. In Russia, more than half of all foreign workers are in the two capitals and their surrounding regions (Florinskaya 2024), so immigration steepens the gradient as well as lifting it. In Japan, foreign residents added an almost equal amount to every size class, largely because technical intern trainees are placed in small-town factories and farms (Hashimoto, Ito and Chikamoto 2023); the slope did not change. In Italy, immigrants spread more widely than in Russia, yet still contributed a little more to larger comuni, so even there immigration did not flatten the curve. Economists model location as a trade-off between wages, housing costs and amenities (Roback 1982; Glaeser and Gottlieb 2009), and immigrants respond strongly to regional differences in opportunity (Borjas 2001). Behavioural economics has documented many departures from rational choice (Kahneman 2003), yet the pattern here is consistent with migrants weighing jobs against costs: they go where the work is, and in every country that is somewhat more often in bigger places.

What makes Italy’s slope gentle, then, is mostly the behaviour of Italians and the shape of the country they live in, not where immigrants settle. Section 4.10 shows three pieces. About half of Italy’s apparent flatness is a boundary effect: on commuting zones, the small-versus-large gap rises from near zero to about 0.85 points a year. The remainder comes from Italians moving much less than Japanese, and from Italy’s small places being far less aged, because they never went through Japan’s decades-long exodus of the young. Both fit a large literature. Italy has long been described as a “rooted” society with low internal migration, with strong family ties encouraging people to stay near their parents (Bonifazi, Heins, Licari and Tucci 2020). Internationally, Italy’s internal migration intensity is low (Bell et al. 2015). People who inherit strong family ties are less geographically mobile (Alesina, Algan, Cahuc and Giuliano 2015). High and mostly mortgage-free home ownership goes with little residential mobility (OECD 2023), and about two-thirds of Italians aged 18–34 still lived with their parents in 2017, against an EU average of 50% (Eurostat 2018). Japan’s story is the reverse: young people left rural regions for the metropolitan areas through the high-growth decades, and since the 1990s the pull has narrowed to Tokyo alone (Hamaguchi n.d.; Esaki 2018). Spain offers a useful parallel to Italy’s immigration story: a wave of immigrants in the 2000s briefly brought growth to many small municipalities, but most of the smallest kept shrinking once it passed (Gil-Alonso, Bayona-i-Carrasco and Pujadas-Rúbies 2023).

#### 5.3.5 Italy as the exception: one big city rather than a field of anthills

Putting the pieces together suggests a general interpretation. Growth that concentrates in already-large places is the default for networks of all kinds, from scientific citations to websites and firms (Merton 1968; Barabási and Albert 1999; Perc 2014). A sparse settlement system, where each small town sits alone in its valley or plain with one larger town at a distance, behaves like a field of separate anthills: each competes for the same young people, and the largest wins. Japan, Korea and Russia look like this. A dense, highly connected system behaves differently. In much of Italy a small comune is one node in a mesh of villages, small towns and mid-sized cities within commuting range of each other, so a young person can find work, study or a partner without leaving. The mesh then acts less like many small places and more like one large, spread-out city, and the penalty for being small is weaker. Italy’s dense network of towns is old, rooted in its political fragmentation before unification, and Italian urban scholars have long argued that its many medium and small urban areas helped it limit the polarisation seen elsewhere in Europe.

If this is right, Italy is the exception rather than the rule, and the exception has a recognisable shape: high settlement density, many small and mid-sized towns close together, low residential mobility and strong family ties. That yields a testable prediction for other countries. Densely settled, polycentric countries with many small municipalities, such as parts of Germany, Spain, France, Portugal, Switzerland or the Netherlands, may show a weaker gradient, at least when measured on comuni-style units, while countries with sparse settlement and one dominant city should look like Japan, Korea and Russia. The same tests used here (commuting-zone units, a births-versus-moves split, and distance to the nearest mid-sized town) would show whether the weaker gradient is a boundary effect, a behavioural one, or both. We hope other researchers will extend the comparison.

### 5.4 What is new in this paper

Each ingredient of this paper has a literature, reviewed in Section 1. Gibrat’s law and its violations, shrinking cities, Japan’s “local extinction” debate, Russia’s settlement hierarchy and Italy’s inner areas are all well studied. What we did not find in our search of that literature is the combination below. We state these claims cautiously, since absence of evidence in a search is not proof of absence.

- **One method across four post-peak countries.** Most work on town size and decline is single-country: Japan (Mori and Murakami 2025; Hattori, Kaido and Matsuyuki 2017), Russia (Mkrtchyan and Gilmanov 2023), Italy (Mucciardi 2026; Carboni and Benassi 2026) or Spain (Gil-Alonso, Bayona-i-Carrasco and Pujadas-Rúbies 2023). This paper applies the same growth measure, size classes, smoothing and robust slope to Japan, Korea, Italy and Russia over matched post-peak windows, and reports a pooled break-even.
- **A break-even that moves with national growth.** The paper treats the break-even size as a moving quantity rather than a fixed threshold, tracks it through time in all four countries, and shows it rises as national growth falls (ρ = −0.79 across 50 country-windows). The formula P\* = 10^(−a/b) explains why: a near-constant size slope combined with a falling intercept pushes the threshold up.
- **The Matthew effect measured, not just named.** The phrase “Matthew effect” appears in descriptions of shrinking small cities, especially in Chinese studies, and cumulative advantage is a familiar idea in urban scaling. Here it is measured as a positive size–growth slope in all 29 country-windows tested.
- **Level versus slope.** Native–foreign decompositions of municipal change exist for Italy (Carboni and Benassi 2026) and Japan (Hashimoto, Ito and Chikamoto 2023). We did not find a study that compares Italy and Russia in Matthew-effect terms, or that asks whether immigration changes the *slope* of growth by size or only its *level*. Section 4.9 finds that in both Italy and Japan it changes the level and leaves the slope roughly unchanged or slightly steeper.
- **Distance in all four countries.** The finding that being far from a 1M+ city costs growth at every size, in all four countries, sits alongside the size effect rather than replacing it.

### 5.5 Relation to the literature on Gibrat’s law and counterurbanization

The finding that size matters for growth sits comfortably with the historical evidence that the size–growth relationship changes with a country’s stage of development (Desmet and Rappaport 2017; Michaels, Rauch and Redding 2012). It contrasts with Eeckhout’s (2004) finding of approximately size-independent growth across US places. A likely reconciliation is that Eeckhout studied a country whose population was growing quickly, while the countries here are shrinking. In a growing country, many small places grow too and Gibrat can approximately hold; in a shrinking one, the losses fall disproportionately on the small. If so, the US and other countries now approaching their peaks should see the size slope steepen and the break-even rise, a testable prediction.

The results give no support to counterurbanization in the post-peak regime. Japan’s 1980s–1990s data do show a phase in which mid-sized places outgrew the largest cities relative to the nation (Figure 1B), consistent with the suburban and differential-urbanization phases described by Champion (1989) and Geyer and Kontuly (1993). But after the national peak that phase is gone, and growth rises monotonically with size up to the largest cities.

### 5.6 Limitations

The results should be read with the following limitations in mind.

1. **Units are not identical across countries.** A Japanese *shi*, a Korean *gun* and an Italian *comune* differ in area and function, and size classes therefore mean slightly different things in each country. Functional urban areas (for example the OECD’s) would be a useful complement.
2. **Boundary changes.** Japan’s 2010–20 mergers are folded onto fixed boundaries, but earlier windows rely on excluding merger steps, and absorbing towns whose merger added less than 4% a year remain in the sample; the 1 km grid check supports the results but covers only 2000–2020. Korea’s units are stable apart from a few re-designations handled explicitly.
3. **Korea uses registrations, not a census.** Registration can lag actual moves, especially among students and young workers.
4. **Russia’s small-town data are patchy.** Wikidata census values are incomplete for the smallest places and rural districts are excluded, so Russian results under about 3,000 people are the least certain. The 2021–25 window compares a census with estimates. In addition, Russia’s “national” rate for relative growth is computed from the sample (as for the other countries); because the sample excludes rural districts, it is higher (+0.46%/yr for 2010–21) than the census-based national rate on the same territory (+0.12%/yr) used in Figure 4B. Harmonizing these two choices is a planned revision.
5. **Thresholds from smoothed curves are sensitive where curves are flat.** Between roughly 300,000 and 1 million, Japan’s post-peak curve runs close to zero, so the exact crossing moves between intervals (390,000 vs 580,000). The robust finding is the shape of the curve, not the third significant figure. Bootstrap intervals use 100 resamples and will be extended.
6. **Few large places.** The classes above 300,000 contain only 180 municipalities in total, and Italy has only two cities of 1 million or more. Results there are noisier.
7. **Straight-line distance.** Distance is measured as the crow flies, not by travel time, and the 1-million cut-off is a convention.
8. **Description, not causation.** The analysis shows that size and growth go together; it does not show that size causes growth. Migration, age structure, industry and policy all differ systematically by size. Disentangling these is the subject of the companion paper.
9. **Five-year windows include the pandemic.** COVID-19 disrupted migration in 2020–22, but the five- and ten-year windows give the same pattern.

### 5.7 Communicating a simple rule responsibly

A rule of thumb is useful only if people understand what it does and does not say. The Rule of 300k says that, in a country whose population is already falling, most places below about 300,000 people are losing ground and, absent change, will keep losing it; places above that size have a realistic chance of holding steady or growing. It does not say that every small place is doomed, that every large one will grow, that the number is permanent, or that nothing can be done. Places near a large city, places that attract immigrants, and places with distinctive amenities beat the rule routinely. The number itself moves with national demography.

There is a real risk that a published threshold becomes a self-fulfilling prophecy, encouraging residents, investors or governments to abandon places below it (Merton 1948; Kondo 2024). The best protection is honesty about the caveats and clarity about the purpose. The purpose here is to give planners an early, plain warning, so that decisions about schools, clinics, transport and housing are made deliberately rather than in a crisis, not to tell anyone where to live.

### 5.8 Implications

Policy recommendations are the subject of a later paper in this series, but several implications follow directly from the data.

- **Plan for the trend, not against it.** Most municipalities in post-peak countries will shrink, and growth-oriented plans based on optimistic projections will mostly fail. The planning literature’s shift towards “shrinkage-adapted” or “smart decline” strategies (Hollander 2011; Hollander and Németh 2011; Hattori, Kaido and Matsuyuki 2017) is supported by these results.
- **Scale and networks.** If places above about 300,000 hold steady, small municipalities may benefit from organising services, transport and labour markets at that scale through regional cooperation, even where formal mergers are unpopular. Distance results suggest that good connections to a large city lower the effective threshold.
- **Watch the gauge.** The break-even size is itself a useful indicator. A rising break-even signals that decline is spreading up the urban hierarchy; tracking it annually would give an early warning that a simple national total does not.
- **A preview for other countries.** Countries whose fertility is below replacement but whose populations are still growing, including much of Europe, East Asia and the Americas, sit near a Rule of 100k today. If they follow the four leaders, their thresholds will rise too.

### 5.9 Future work

The series continues with: (2) the long-run fate of small places, including towns that have already been abandoned and the arithmetic of repeated halving; (3) what accelerates or slows decline, including age structure, migration, industry, distance and policy experiments such as Italy’s €1 homes and inner-areas strategy; (4) a data paper documenting the cleaned four-country panel; and (5) policy recommendations based on papers 1–4. Methodological extensions include travel-time distances, functional urban areas, more countries (Germany, Spain, Portugal, Eastern Europe, China, Taiwan), and forecasting the break-even size from projected national growth.

## 6. Conclusion

**The Rule of 300k:** in countries whose population is declining, at current rates, municipalities below about 300,000 people will continue to decrease in population, whereas municipalities above about 300,000 have a good chance of holding steady or growing in the near future.

The data show a clear elbow in the 200,000–500,000 range, and 300,000 is a fair round number for it. The more complete statement is that a Matthew effect operates across the municipalities of all four countries: the larger the place, the higher its growth, and the smaller the place, the faster its decline. Gibrat’s law and convergence are rejected in every country and every period tested.

The number depends on the stage of national decline. When these countries had below-replacement fertility but still-growing populations, the same rule sat closer to 100,000, and Japan’s break-even was about 10,000 people in the early 1980s. As national growth fell, a remarkably stable size advantage pushed the break-even steadily upward. Distance to a large city lowers the effective threshold, so the rule applies most strongly to places outside a big city’s orbit, and migration can shift it markedly, as Italy’s immigration years showed.

If current trends continue, much of the rest of the world will follow these four leading countries. The Rule of 300k, and the Matthew effect behind it, offer a simple and honest frame for data analysis, demographic research and the policy decisions to come. Further studies, implications and policy recommendations will follow in the companion papers.

## 7. Data and code availability

All cleaned data, processed tables, figures and code are openly available at [github.com/lanceculnane/300k](https://github.com/lanceculnane/300k). Data and figures are released under CC BY 4.0 and code under the MIT licence; data derived from Russian Wikipedia remain under CC BY-SA. Raw source downloads are included where licences allow, with links and access instructions for the rest. Each figure can be rebuilt with `scripts/setup_workdir.sh` followed by `scripts/paper1_fig1.py` to `paper1_fig6.py`. A chart book with every figure and short notes is in `docs/300K_rule_chart_book.pdf`.

**Suggested citation:** Culnane, L. F. (2026). *The Rule of 300k: in post-peak countries, only cities above about 300,000 people have a good chance of avoiding long-term population decline.* GitHub working paper, github.com/lanceculnane/300k.

**Acknowledgements.** I thank the statistical agencies of Japan (Statistics Bureau, e-Stat), Korea (Ministry of the Interior and Safety; Statistics Korea), Italy (ISTAT) and Russia (Rosstat) for publishing open municipal data, and the Wikipedia and Wikidata communities for compiling Russian census records. Data processing, figures and drafting were assisted by an AI model (Claude, Anthropic); all analytical choices, interpretations and any errors are the author’s.

**Competing interests.** None.

## Supplementary figures (in the repository)

| Figure | What it shows |
| --- | --- |
| S2 | Japan: merger-proof 1 km grid settlements vs municipalities, 2000–2020 and 2010–2020 |
| S3 | Smoothed growth by size, latest decade, all countries (absolute and relative) |
| S4 | Implied half-life by size class |
| S5 | Spread of growth within each size class (box plots) |
| S6 | Growth by size including pre-peak and \~20-year windows |
| S7 | Russia across Soviet and post-Soviet censuses, 1959–2021 |
| S8 | Italy: rolling five-year windows, 2002–2025 |
| S9 | Korea: rolling five-year windows, 2008–2025 |
| S10 | Italy: size effect by remoteness and macro-region |
| S11 | Japan: size effect by distance to a 1M+ city (grid settlements) |
| S12 | Typical towns by size: raw population, one real place per country and size class |
| S13 | Typical place by size class over \~20 years, each country |
| S14 | Typical place by size class over 17 years, four countries combined |

## Supplementary figures

These figures support the main text and are kept in the GitHub version for readers who want more detail. Each is reproducible from the scripts in the repository (`figures/supplementary/`). Supplementary Figures S15–S17 appear in the main text as Figures 7–9.

![S14: typical place by size class, four countries combined](../figures/supplementary/S14_size_class_trajectories_combined.png)

Figure S14. All four countries: the smaller the place, the faster it shrinks. The typical (median) place in each size class, start = 100, averaged across Japan, Korea, Italy and Russia over 17 years. Places under 5k lost about 16%; 5–30k about 9%; 30–100k about 5%; 100–300k were flat; 300k and over grew about 2%. Census years are linearly interpolated so the countries can share one timeline.

![S13: typical place by size class in each country](../figures/supplementary/S13_size_class_trajectories_by_country.png)

Figure S13. Each country: the typical place by size class over the last \~20 years. Japan shows the cleanest fan (under 5k −31%, 5–30k −20%, 300k and over +7%, 2000–20). Russia shows the same staircase (−18% to +2%). Korea’s small and mid-size counties fall about 12–13%. Italy’s 2005–25 window includes the 2005–14 immigration boom, so only the under-5k class clearly shrinks (−8%).

![S12: raw population of real example towns by size class](../figures/supplementary/S12_example_towns_raw.png)

Figure S12. Real places, raw population (y-axis from zero). For each country and size class, the single place whose change is closest to its class median, so these are typical rather than hand-picked. Suttsu (Japan, a town of about 4,000) lost 31% in 20 years while Kawagoe (350,000) grew 7%. Korea has no units under 5k.

![S2: Japan 1 km mesh settlements vs municipalities](../figures/supplementary/S2_japan_mesh_vs_municipal.png)

Figure S2. Japan: settlements rebuilt from the official 1 km census mesh, so mergers cannot distort them, show the same size gradient as municipal data. For 2000–2020 the municipal curve sits above the mesh curve around 30k–300k, consistent with mergers flattering the absorbing towns. Post-peak 2010–2020 on the right.

![S3: LOWESS curves of growth by size, latest decade, all countries](../figures/supplementary/S3_lowess_latest_decade.png)

Figure S3. All countries, smoothed (LOWESS) growth by size for the latest decade; right panel relative to each country’s own national rate. Bootstrap break-evens (absolute): Japan about 480k (379k–606k), Russia about 235k (139k–362k); Italy has no growing size class.

![S4: implied half-life by size class](../figures/supplementary/S4_half_life_by_size.png)

Figure S4. Implied half-life by size (latest decade): years for the median municipality in each class to halve at its current rate. Japan’s 1k–30k municipalities: about 32–51 years. Blank = median not shrinking.

![S5: spread of growth within each size class, four countries](../figures/supplementary/S5_spread_by_size.png)

Figure S5. Spread of growth within each size class (box = middle 50%, whiskers = 1.5×IQR). Small places vary far more than large ones, so the median understates how fast the worst-off small places are shrinking. Size classes with only one or two places are shown as individual points with their median, not dropped: Italy’s two cities over 1 million, Milan (about +0.2%/yr) and Rome (about −0.1%/yr), 2015–25.

![S6: long windows including pre-peak years](../figures/supplementary/S6_prepeak_comparison.png)

Figure S6. Long (\~20-year) windows that include pre-peak years. The shapes are similar, but the break-evens sit lower because part of each window was still in the growth regime: the reason the paper uses short, recent windows.

![S7: Russia, long-run city size and growth history](../figures/supplementary/S7_russia_history.png)

Figure S7. Russia, towns and cities, census to census 1959–2021. Left: smoothed growth by size for each intercensal period; in 1959–1989 places of nearly every size grew, while after 1989 the curve dropped below zero for all but the largest. Right: the break-even size by census interval rose from about 1,500 people (1979–89) to about 250,000 (2002–10 and 2010–21); in 1989–2002 every size class shrank.

![S8: Italy rolling-window break-even 2002-2025](../figures/supplementary/S8_italy_rolling.png)

Figure S8. Italy, rolling windows 2002–2025. The absolute break-even rose from about 300 people (2003–08, the immigration boom) to about 5k (2010–15), 61k (2012–17), 264k (2013–18) and 660k (2014–19); from 2015–20 on, no size class grows. The relative break-even stays near 5–10k: Italy’s internal gradient is stable while the national tide fell.

![S9: Korea rolling windows 2008-2025](../figures/supplementary/S9_korea_rolling.png)

Figure S9. Korea, rolling five-year windows 2008–2025 (MOIS resident registration). The share of si/gun/gu shrinking rose from 47% (2008–13) to about 75–78% (2018–25) as national growth (dashed line, right axis) turned negative.

![S10: Italy size effect by remoteness and region](../figures/supplementary/S10_italy_remoteness_region.png)

Figure S10. Italy: size effect by remoteness and region. Near big cities (<30 km), comuni of 2–20k grow; remote ones shrink at every size; the South declines at every size. Size alone explains R² 0.15 of 2005–2025 growth; adding remoteness, share aged 65+ and region raises it to 0.53. Age structure is the strongest single predictor.

![S11: Japan size by distance, merger-proof mesh settlements](../figures/supplementary/S11_japan_distance_mesh.png)

Figure S11. Japan, merger-proof mesh settlements 2010–2020: being near a big city helps mid-size places only. Within about 30 km of a 1M+ city, settlements of 10k–100k sit near zero growth instead of −0.5 to −1% a year when remote. Settlements under about 3k shrink about 2% a year wherever they are.

## References

Alesina, A., Algan, Y., Cahuc, P., and Giuliano, P. (2015). Family values and the regulation of labor. *Journal of the European Economic Association*, 13(4), 599–630.

Barabási, A.-L., & Albert, R. (1999). Emergence of scaling in random networks. *Science*, 286(5439), 509–512.

Barca, F., Casavola, P., & Lucatelli, S. (Eds.) (2014). *A strategy for inner areas in Italy: definition, objectives, tools and governance.* Materiali UVAL, Issue 31. Rome: Department for Development and Economic Cohesion.

Batunova, E., & Gunko, M. (2018). Urban shrinkage: an unspoken challenge of spatial planning in Russian small and medium-sized cities. *European Planning Studies*, 26(8), 1580–1597.

Bell, M., Charles-Edwards, E., Ueffing, P., Stillwell, J., Kupiszewski, M., and Kupiszewska, D. (2015). Internal migration and development: comparing migration intensities around the world. *Population and Development Review*, 41(1), 33–58.

Berry, B. J. L. (Ed.) (1976). *Urbanization and Counterurbanization.* Beverly Hills: Sage.

Bettencourt, L. M. A., Lobo, J., Helbing, D., Kühnert, C., & West, G. B. (2007). Growth, innovation, scaling, and the pace of life in cities. *Proceedings of the National Academy of Sciences*, 104(17), 7301–7306.

Bonifazi, C., Heins, F., Licari, F., and Tucci, E. (2020). The regional dynamics of internal migration intensities in Italy. *Population, Space and Place*, 27(7), e2331.

Borjas, G. J. (2001). Does immigration grease the wheels of the labor market? *Brookings Papers on Economic Activity*, 2001(1), 69–133.

Bricker, D., & Ibbitson, J. (2019). *Empty Planet: The Shock of Global Population Decline.* New York: Crown.

Buhnik, S. (2010). From shrinking cities to *toshi no shukushō*: identifying patterns of urban shrinkage in the Osaka metropolitan area. *Berkeley Planning Journal*, 23(1), 132–155.

Champion, A. G. (Ed.) (1989). *Counterurbanization: The Changing Pace and Nature of Population Deconcentration.* London: Edward Arnold.

Christaller, W. (1933). *Die zentralen Orte in Süddeutschland.* Jena: Gustav Fischer.

Carboni, G., and Benassi, F. (2026). Demographic engines at work: disentangling natural and migratory dynamics at local scale for Italian and foreign citizens. In *Rethinking Rural: Data-Driven Approaches for Sustainable Development* (pp. 209–225). Elsevier. https://doi.org/10.1016/B978-0-443-45637-4.00006-5

Carnegie Endowment (2024). Russia’s local government reform will destroy a rare channel for letting off steam. *Carnegie Politika*, November 2024.

Cleveland, W. S. (1979). Robust locally weighted regression and smoothing scatterplots. *Journal of the American Statistical Association*, 74(368), 829–836.

Desmet, K., & Rappaport, J. (2017). The settlement of the United States, 1800–2000: The long transition towards Gibrat’s law. *Journal of Urban Economics*, 98, 50–68.

DiPrete, T. A., & Eirich, G. M. (2006). Cumulative advantage as a mechanism for inequality: a review of theoretical and empirical developments. *Annual Review of Sociology*, 32, 271–297.

Duranton, G., & Puga, D. (2004). Micro-foundations of urban agglomeration economies. In J. V. Henderson & J.-F. Thisse (Eds.), *Handbook of Regional and Urban Economics*, Vol. 4 (pp. 2063–2117). Amsterdam: Elsevier.

Eeckhout, J. (2004). Gibrat’s law for (all) cities. *American Economic Review*, 94(5), 1429–1451.

Efron, B. (1979). Bootstrap methods: another look at the jackknife. *Annals of Statistics*, 7(1), 1–26.

Ehrlich, P. R. (1968). *The Population Bomb.* New York: Ballantine.

Esaki, Y. (2018). From post-war rural exodus to overconcentration in Tokyo. *Ebisu: Études japonaises*, 55.

Eurostat (2018). Share of young adults aged 18–34 living with their parents, 2017 (as reported by ANSA, 17 December 2018).

Eco-Vector (2019). “New” rural settlements: former urban-type settlements \[article on the reclassification of Russian urban-type settlements as rural, 1989–2018; author to be confirmed\].

Florinskaya, Y. (n.d.). Labor migration in Russia. Interview by M. Lipman. *PONARS Eurasia.*

Florinskaya, Yu. (2024). Labor migration to Russia: reduction of flows accompanied by a little-changing geography. *Journal of the New Economic Association*, 63(2), 223–232.

Fujita, M., Krugman, P., & Venables, A. J. (1999). *The Spatial Economy: Cities, Regions, and International Trade.* Cambridge, MA: MIT Press.

Gabaix, X. (1999). Zipf’s law for cities: an explanation. *Quarterly Journal of Economics*, 114(3), 739–767.

Geyer, H. S., & Kontuly, T. (1993). A theoretical foundation for the concept of differential urbanization. *International Regional Science Review*, 15(2), 157–177.

Gibrat, R. (1931). *Les inégalités économiques.* Paris: Sirey.

Gil-Alonso, F., Bayona-i-Carrasco, J., and Pujadas-Rúbies, I. (2023). Is Spanish depopulation irreversible? Recent demographic and spatial changes in small municipalities. *Vienna Yearbook of Population Research*, 21.

Glaeser, E. L., & Gottlieb, J. D. (2009). The wealth of cities: agglomeration economies and spatial equilibrium in the United States. *Journal of Economic Literature*, 47(4), 983–1028.

Glaeser, E. L., & Gyourko, J. (2005). Urban decline and durable housing. *Journal of Political Economy*, 113(2), 345–375.

González-Val, R., Lanaspa, L., & Sanz-Gracia, F. (2014). New evidence on Gibrat’s law for cities. *Urban Studies*, 51(1), 93–115.

Haase, A., Rink, D., Grossmann, K., Bernt, M., & Mykhnenko, V. (2014). Conceptualizing urban shrinkage. *Environment and Planning A*, 46(7), 1519–1534.

Hamaguchi, N. (n.d.). *Monocentric concentration in Tokyo and rural economy vitalization*. RIETI Policy Update 056. Tokyo: Research Institute of Economy, Trade and Industry.

Hartt, M. (2018). How cities shrink: complex pathways to population decline. *Cities*, 75, 38–49.

Hashimoto, Y., Ito, H., and Chikamoto, K. (2023). *The geographic distribution of the foreign-born and Japanese populations (2005–2022)* \[in Japanese\]. RIETI Policy Discussion Paper 23-P-015. Tokyo: Research Institute of Economy, Trade and Industry.

Hattori, K., Kaido, K., & Matsuyuki, M. (2017). The development of urban shrinkage discourse and policy response in Japan. *Cities*, 69, 124–132.

Hill, F., & Gaddy, C. G. (2003). *The Siberian Curse: How Communist Planners Left Russia Out in the Cold.* Washington, DC: Brookings Institution Press.

Hollander, J. B. (2011). *Sunburnt Cities: The Great Recession, Depopulation and Urban Planning in the American Sunbelt.* London: Routledge.

Hollander, J. B., & Németh, J. (2011). The bounds of smart decline: a foundational theory for planning shrinking cities. *Housing Policy Debate*, 21(3), 349–367.

Huber, P. J. (1964). Robust estimation of a location parameter. *Annals of Mathematical Statistics*, 35(1), 73–101.

Immigration Services Agency of Japan (2025). *Number of foreign residents as of end of 2024* \[in Japanese\]. Tokyo: Ministry of Justice.

Ioannides, Y. M., & Overman, H. G. (2003). Zipf’s law for cities: an empirical examination. *Regional Science and Urban Economics*, 33(2), 127–137.

ISTAT (2005). *La popolazione straniera residente in Italia al 1° gennaio 2005.* Rome: Istituto Nazionale di Statistica.

ISTAT (2015). *Resident population and population change, year 2014* (national demographic balance). Rome: Istituto Nazionale di Statistica.

ISTAT (2015). *La nuova geografia dei sistemi locali*. Rome: Istituto Nazionale di Statistica. Composition of local labour market areas (SLL 2011) at 1 January 2023 used here.

ISTAT (2022). *Inner areas: a statistical focus.* Rome: Istituto Nazionale di Statistica.

ISTAT (2026). *Ricostruzione della popolazione residente per cittadinanza, comuni, 2002–2025* (Dati RCS). Rome: Istituto Nazionale di Statistica. demo.istat.it.

Japan Institute for Labour Policy and Training (JIL) (2026). Japan’s declining birthrate: policy history and fertility since the 2010s. *Japan Labor Issues* (report). Tokyo: JILPT.

Kahneman, D. (2003). Maps of bounded rationality: psychology for behavioral economics. *American Economic Review*, 93(5), 1449–1475.

Kanemoto, Y., and Tokuoka, K. (2002). Proposal for the standards of metropolitan areas of Japan \[in Japanese\]. *Journal of Applied Regional Science*, 7, 1–15. Urban Employment Area definitions for 2015: Center for Spatial Information Science, University of Tokyo, https://www.csis.u-tokyo.ac.jp/UEA/

KEIS (Korea Employment Information Service) (2022, 2024). *Regional Industry and Employment* (quarterly), spring 2022 and summer 2024 issues on local extinction risk areas.

Keilman, N. (1998). How accurate are the United Nations world population projections? *Population and Development Review*, 24(Suppl.), 15–41.

Keyfitz, N. (1971). On the momentum of population growth. *Demography*, 8(1), 71–80.

Kohler, H.-P., Billari, F. C., & Ortega, J. A. (2002). The emergence of lowest-low fertility in Europe during the 1990s. *Population and Development Review*, 28(4), 641–680.

Kokubo, E., & Ida, S. (1996). On runaway growth of planetesimals. *Icarus*, 123(1), 180–191.

Kondo, K. (2024). Reexamining the eventual extinction of Japan’s municipalities: what do 40 years of recent data tell us? *RIETI Policy Update* 114. Tokyo: Research Institute of Economy, Trade and Industry.

Korea JoongAng Daily (n.d.). Migrant-background population hits 5.4% of Korea’s total, led by young adults.

Korea Times (2026). Foreign resident population in Korea hits record 2.66 mil. as int’l student numbers surge. 28 October 2026.

Korea Times (2022). Korea’s demographic crisis: local towns face extinction. 2 January 2022.

Krugman, P. (1991). Increasing returns and economic geography. *Journal of Political Economy*, 99(3), 483–499.

Lee, S.-H. (2016). Seven analyses of local extinction in Korea \[in Korean\]. *Employment Trends Brief*, March 2016. Eumseong: Korea Employment Information Service.

Livi Bacci, M. (1977). *A History of Italian Fertility during the Last Two Centuries.* Princeton: Princeton University Press.

Mallach, A., Haase, A., & Hattori, K. (2017). The shrinking city in comparative perspective: contrasting dynamics and responses to urban shrinkage. *Cities*, 69, 102–108.

Marchetti, S. (n.d.). How Italy’s one-euro homes are helping to revive rural villages. *EUobserver.*

Martinez-Fernandez, C., Audirac, I., Fol, S., & Cunningham-Sabot, E. (2012). Shrinking cities: urban challenges of globalization. *International Journal of Urban and Regional Research*, 36(2), 213–225.

Masuda, H. (Ed.) (2014). *Chihō shōmetsu: Tōkyō ikkyoku shūchū ga maneku jinkō kyūgen* \[Local extinction\]. Tokyo: Chūkō Shinsho.

Matanle, P., & Rausch, A. S. (2011). *Japan’s Shrinking Regions in the 21st Century.* Amherst, NY: Cambria Press.

Merton, R. K. (1948). The self-fulfilling prophecy. *The Antioch Review*, 8(2), 193–210.

Merton, R. K. (1968). The Matthew effect in science. *Science*, 159(3810), 56–63.

Michaels, G., Rauch, F., & Redding, S. J. (2012). Urbanization and structural transformation. *Quarterly Journal of Economics*, 127(2), 535–586.

MIC (Ministry of Internal Affairs and Communications, Japan) (2015, 2026). *Jūmin kihon daichō ni motozuku jinkō, jinkō dōtai oyobi setaisū* \[Population, population change and households based on the Basic Resident Register\], 1 January 2015 and 1 January 2026, municipal tables for Japanese and foreign residents. Tokyo: MIC.

Mkrtchyan, N. V., and Gilmanov, R. I. (2023). Moving up: migration between levels of the settlement hierarchy in Russia in the 2010s. *Regional Research of Russia*, 13(2), 305–315.

Mori, T., Smith, T. E., & Hsu, W.-T. (2020). Common power laws for cities and spatial fractal structures. *Proceedings of the National Academy of Sciences*, 117(12), 6469–6475.

Mori, T., and Murakami, D. (2025). Sustainability of cities under declining population and decreasing distance frictions: the case of Japan. arXiv:2505.08333.

Mucciardi, M. (2026). From municipal centres to ultra-remote zones: foreign settlement patterns across Italy’s inner areas. *Rivista Italiana di Economia, Demografia e Statistica.*

National Institute of Population and Social Security Research (IPSS) (2017). *Population Projections for Japan (2016–2065).* Tokyo: IPSS.

National Research Council (2000). *Beyond Six Billion: Forecasting the World’s Population.* Washington, DC: National Academies Press.

Newman, M. E. J. (2005). Power laws, Pareto distributions and Zipf’s law. *Contemporary Physics*, 46(5), 323–351.

Nuykina, E. (2011). *Resettlement from the Russian North: an analysis of state-induced relocation policy.* Arctic Centre Reports 55. Rovaniemi: University of Lapland.

OECD (2022). *OECD Regions and Cities at a Glance 2022.* Paris: OECD Publishing.

OECD (2023). *Housing in Italy through the Telescope and the Microphone* (P. Jarrett). Paris: OECD Publishing.

Ogura, S. (2001). What went wrong with the 1991–92 official population projection of Japan? In S. Ogura, T. Tachibanaki & D. A. Wise (Eds.), *Aging Issues in the United States and Japan* (pp. 361–402). Chicago: University of Chicago Press.

Okita, Y. (2009). A stochastic forecast model for Japan’s population. *GRIPS Discussion Paper* 09-06. Tokyo: National Graduate Institute for Policy Studies.

Osti, G., and Ventura, F. (Eds.) (2012). *Vivere da stranieri in aree fragili: l’immigrazione internazionale nei comuni rurali italiani*. Naples: Liguori. \[Details to be confirmed.\]

Oswalt, P., & Rieniets, T. (Eds.) (2006). *Atlas of Shrinking Cities.* Ostfildern: Hatje Cantz.

Pareto, V. (1896). *Cours d’économie politique.* Lausanne: F. Rouge.

Partridge, M. D., Rickman, D. S., Ali, K., & Olfert, M. R. (2008). Lost in space: population growth in the American hinterlands and small cities. *Journal of Economic Geography*, 8(6), 727–757.

Partridge, M. D., Rickman, D. S., Ali, K., & Olfert, M. R. (2009). Do New Economic Geography agglomeration shadows underlie current population dynamics across the urban hierarchy? *Papers in Regional Science*, 88(2), 445–466.

Perc, M. (2014). The Matthew effect in empirical data. *Journal of the Royal Society Interface*, 11(98), 20140378.

Population Strategy Council (Jinkō Senryaku Kaigi) (2024). *Reiwa 6-nen chihō jichitai “jizoku kanōsei” bunseki repōto* \[2024 analysis of local government sustainability\]. Tokyo.

Reynaud, C., & Miccoli, S. (2018). Depopulation and the aging population: the relationship in Italian municipalities. *Sustainability*, 10(4), 1004.

Roback, J. (1982). Wages, rents, and the quality of life. *Journal of Political Economy*, 90(6), 1257–1278.

Rozenfeld, H. D., Rybski, D., Andrade, J. S., Batty, M., Stanley, H. E., & Makse, H. A. (2008). Laws of population growth. *Proceedings of the National Academy of Sciences*, 105(48), 18702–18707.

Sabin, P. (2013). *The Bet: Paul Ehrlich, Julian Simon, and Our Gamble over Earth’s Future.* New Haven: Yale University Press.

Schiavina, M., Freire, S., Carioli, A., & MacManus, K. (2023). *GHS-POP R2023A: GHS population grid multitemporal (1975–2030).* European Commission, Joint Research Centre.

Simon, H. A. (1955). On a class of skew distribution functions. *Biometrika*, 42(3/4), 425–440.

Spears, D., & Geruso, M. (2025). *After the Spike: Population, Progress, and the Case for People.* New York: Simon & Schuster.

Statistics Korea (2024). *Provisional results of birth and death statistics, 2023.* Daejeon: Statistics Korea.

Stoto, M. A. (1983). The accuracy of population projections. *Journal of the American Statistical Association*, 78(381), 13–20.

Strozza, S., & De Santis, G. (Eds.) (2017). *Rapporto sulla popolazione: le molte facce della presenza straniera in Italia.* Bologna: Il Mulino.

Sumner, P., Vivian-Griffiths, S., Boivin, J., Williams, A., Venetis, C. A., Davies, A., et al. (2014). The association between exaggeration in health related science news and academic press releases: retrospective observational study. *BMJ*, 349, g7015.

Shinohara, S. (1976). Relocation of settlements in the Shikoku Mountains: a case study of Kito-mura in Tokushima Prefecture and Hiyoshi-mura in Ehime Prefecture. *Geographical Review of Japan*, 49(4), 217–235.

Smirnov, I. P., Smirnova, A. A., & Tkachenko, A. A. (2020). Viable and nonviable rural settlements in the Non-Chernozem zone of Russia: plans and reality. *Regional Research of Russia*, 10(3), 401–411.

Taipei Times (2004). \[Report on the Russian government and World Bank resettlement programme for Norilsk, Vorkuta and Susuman\]. 29 January 2004; exact headline to be confirmed.

Tkachenko, A. A. (2018). Real and nominal numbers of rural settlements in present-day Russia and its regions. *Regional Research of Russia*, 8(2), 178–183.

Ukrainian Foreign Intelligence Service (2026). Villages disappearing en masse in Russia: 266 settlements liquidated within a year. 5 January 2026. \[Partisan source; figures not independently verified.\]

United Nations, Department of Economic and Social Affairs, Population Division (2024). *World Population Prospects 2024: Summary of Results.* New York: United Nations.

Varesenews (2024). Cala lievemente il numero dei frontalieri italiani in Svizzera. 7 August 2024.

World Bank (2025). World Development Indicators: net migration (SM.POP.NETM), international migrant stock (SM.POP.TOTL.ZS), total fertility rate (SP.DYN.TFRT.IN) and population (SP.POP.TOTL), from UN World Population Prospects and International Migrant Stock. Accessed 21 December 2026.

Vollset, S. E., Goren, E., Yuan, C.-W., Cao, J., Smith, A. E., Hsiao, T., et al. (2020). Fertility, mortality, migration, and population scenarios for 195 countries and territories from 2017 to 2100: a forecasting analysis for the Global Burden of Disease Study. *The Lancet*, 396(10258), 1285–1306.

Vrandečić, D., & Krötzsch, M. (2014). Wikidata: a free collaborative knowledgebase. *Communications of the ACM*, 57(10), 78–85.

Wiechmann, T., & Pallagst, K. M. (2012). Urban shrinkage in Germany and the USA: a comparison of transformation patterns and local strategies. *International Journal of Urban and Regional Research*, 36(2), 261–280.

Yamashita, Y. (2014). *Chihō shōmetsu no wana: “Masuda repōto” to jinkō genshō shakai no shōtai* \[The trap of local extinction\]. Tokyo: Chikuma Shinsho.

Zaslavskaia, T. (1980). The fate of the small Siberian village \[“Have small villages been written off too hastily?”\], 12 September 1980. English translation in *Seventeen Moments in Soviet History*, Michigan State University.

Zipf, G. K. (1949). *Human Behavior and the Principle of Least Effort.* Cambridge, MA: Addison-Wesley.

**Data sources.** Statistics Bureau of Japan, Population Census and 1 km grid statistics (e-Stat); Ministry of the Interior and Safety of Korea, resident registration statistics (jumin.mois.go.kr); ISTAT, demo.istat.it (ricostruzione 1982–1991 and 2002–2018; POSAS 2019–2025); Rosstat census results via Russian Wikipedia; Wikidata; Natural Earth.
