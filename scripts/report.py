from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import pandas as pd
ss=getSampleStyleSheet(); B=ss['BodyText']; B.fontSize=9.5; B.leading=13
H1=ss['Heading1']; H2=ss['Heading2']; H2.fontSize=12.5
sm=ParagraphStyle('sm',parent=B,fontSize=8,leading=10)
def P(t,s=B): return Paragraph(t,s)
def T(rows,w=None,fs=7.5):
    t=Table(rows,colWidths=w,repeatRows=1); t.setStyle(TableStyle([('FONTSIZE',(0,0),(-1,-1),fs),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#efefef')),
      ('GRID',(0,0),(-1,-1),0.25,colors.HexColor('#cccccc')),('VALIGN',(0,0),(-1,-1),'TOP')])); return t
st=[]
st+= [P('The 100K Rule — overnight data &amp; EDA report',H1),P('<font color="#666666">Prepared overnight 12 Dec 2026 for Lance Culnane. Preliminary exploratory analysis; numbers will move as the data is cleaned further. Companion: 100K_rule_chart_book.pdf (charts ranked P1–P4).</font>'),Spacer(1,8)]
st+= [P('1. Six things the data says (so far)',H2)]
for t in [
 '<b>The size gradient is real and consistent in Japan, Korea and Russia, weaker in Italy.</b> Smaller municipalities shrink faster, in every window. Latest decade, median growth: Japan &lt;30k municipalities lose ~1.3–1.9%/yr, 100–300k lose ~0.2%/yr, &gt;1M gain ~0.3%/yr. Share shrinking: Japan 95% of 3–10k towns vs 17% of &gt;1M cities.',
 '<b>Where shrinking stops: the 100–300k band (Japan, Korea, Russia).</b> In the latest decade, absolute growth crosses zero at ~300k in Japan (90% CI 237k–388k), ~224k in Russia (158k–299k) and ~224k in Korea (124k–479k, share-shrinking measure). &gt;1M cities grow in Japan and Russia (+0.3%/yr, +0.6%/yr; only 17% shrink). Korea\'s &gt;1M cities (Seoul, Busan, Daegu…) shrink while 300k–1M satellite cities around Seoul grow, a reminder that the municipality is not the functional city. Italy is the outlier: no size class grows after 2015, and relative to its own average the crossover is ~5–7k. Averaging the four countries\' relative-growth curves puts the crossover at ~420k, with a wide CI (211k–1.27M).',
 '<b>The threshold is moving up, fast.</b> Japan\'s absolute break-even size: ~10k (1980–85) → ~43k (2000–05) → ~94k (2005–10) → ~300k (2010–15) → ~320k (2015–20). Italy\'s was ~2k in the 1980s (flat national growth), fell to ~300 people during the 2003–08 immigration boom, then rose to "no size class grows" after 2015. Korea shows it too: its break-even was ~105k in 2008–2015 (the "100K rule" held almost exactly), then rose to ~160k (2015–20), ~210k (2016–21), ~260k (2017–22) and ~420k (2018–23). Russia shows the same thing across its censuses: every size grew in 1959–70, the break-even was ~330 people in 1970–79 and ~1.6k in 1979–89, and ~240–260k in 2002–2021. A "100K rule" is therefore best framed as a snapshot of a rising line, not a constant. It was exactly 100k in Japan around 2005–2010.',
 '<b>Mergers flatter municipal statistics, as you suspected.</b> Japan rebuilt on the official 1 km census grid (merger-proof): for 2000–2020 the municipal curve sits above the grid curve around 30k–300k. The grid-based curve crosses zero only near ~1M.',
 '<b>Extinction is already measurable at hamlet scale.</b> 8,370 of 180,219 inhabited 1 km cells in Japan (4.6%) had zero residents by 2020. Cells with 1–5 residents in 2010 emptied ~33–39% of the time; &gt;250 residents ~0%. Size matters far more than distance to a big city here, and the Fukushima evacuation zone explains under 5% of the emptied cells. Implied half-life of Japan\'s 1k–30k municipalities at current rates: ~37–51 years, close to your ~40-year eyeball estimate. (Paper 2 material.)']:
    st.append(P('• '+t)); st.append(Spacer(1,3))
st.append(P('• <b>The Matthew effect is measurable and stable.</b> Gibrat\'s law (growth independent of size) is rejected in every country and every window. Robust regressions of growth on log10(size) give a size advantage of about +0.9 to +1.1%/yr per 10× larger municipality in Japan, unchanged for 40 years (1980–2020); about +0.6 to +1.1 in Korea; +0.3 to +0.6 in Italy, rising since 2002; +0.2 to +0.3 in Russia. This gives a simple mechanism for the moving threshold: the slope stays put while the whole line sinks as national growth falls, so the zero-crossing slides to larger sizes. With Japan\'s slope of ~1%/yr per 10×, every 1%/yr drop in the line moves the break-even about tenfold. A testable "threshold law" for the paper.')); st.append(Spacer(1,3))
st.append(P('<b>Near a big city?</b> In Japan\'s merger-proof grid, being within ~30 km of a 1M+ city keeps 10k–100k settlements near zero growth (vs −0.5 to −1%/yr when remote), but settlements under ~3k shrink ~2%/yr wherever they are. Italy shows the same: near-city comuni of 2–20k grow, remote ones shrink at every size. Your metro/port exception holds for mid-size towns, not villages.')); st.append(Spacer(1,3))
st+= [Spacer(1,6),P('<b>Honest caveats on the headline.</b> Italy breaks the single-number story: its curve rises steeply to ~10k then goes flat, and its big cities stagnate while towns near them grow. In Italy, size alone explains R-squared = 0.15 of 2005–2025 growth; adding distance to a 250k+ city, share aged 65+, and macro-region raises it to 0.53, and age structure is the single strongest predictor. Reviewers will ask whether "size" is a proxy for aging and remoteness, so the paper should show both.')]
st+= [Spacer(1,6),Image('figs/00_HEADLINE_growth_by_size_bucket_5_10_20yr.png',width=7.3*inch,height=4.4*inch),P('<font size=8 color="#666666">Headline chart (also P1 in the chart book).</font>'),PageBreak()]
st+= [P('2. What was collected',H2)]
inv=[['Country','Dataset','Units','Years','Status'],
 ['Japan','Census time series by municipality, incl. age 0–14/15–64/65+ (e-Stat, 47 files)','~1,700–3,300 municipalities','1980–2020 (5-yr)','Clean. Boundaries of each census year; merger steps flagged (>4%/yr jumps)'],
 ['Japan','Census 1 km mesh (500 m for 2000/2005, aggregated) — real counts','193k cells → 4,029 settlements','2000, 05, 10, 15, 20','Clean. Totals match national census exactly. Merger-proof.'],
 ['Italy','ISTAT reconstructed population by comune &amp; single year of age (2002–2018) + POSAS (2019–2025)','7,914 comuni','2002–2025 annual','Clean. Fixed 2021 boundaries to 2018; small boundary noise after.'],
 ['Italy','ISTAT comune boundaries 2024 → centroid, area, distance to 1M/250k/100k cities','7,899','2024','Clean'],
 ['Russia','Wikidata census values for towns/cities + Rosstat census table for all 174 cities over 100k (via ru.wikipedia, cities proper)','~1,270 towns with 2010+2021','1897–2025 (100k+); 1959–2021 towns','Usable. Big cities complete; small-town coverage via Wikidata is broad but not exhaustive. Rosstat itself unreachable.'],
 ['Korea','MOIS resident-registration population by si/gun/gu (jumin.mois.go.kr CSV export)','168 units (metropolitan cities as single units; provinces at si/gun level)','2008–2025 annual','Clean. Totals match national figures. Registration data, not census. Renamed provinces (Gangwon, Jeonbuk) harmonized.'],
 ['All 4','GHSL GHS-POP 1 km global grid (EU JRC), 1975–2020; settlement clusters built','~1.9k–8.6k clusters/country','1975–2020','Downloaded and processed, but NOT suitable for growth-by-size (see §4).']]
st+= [T([[P(c,sm) for c in r] for r in inv],[0.6*inch,2.4*inch,1.2*inch,1.0*inch,2.2*inch]),Spacer(1,8)]
st+= [P('<b>Master file:</b> master/MASTER_population_long.csv (59 MB, one row per unit-year: country, unit type, id, name, year, population, age groups, women 20–39 where available, lat/lon, area, distance to big cities, source). Cleaned + master files total ~66 MB, which fits GitHub. Raw downloads total ~3.1 GB (mostly GHSL), which do not fit and should be referenced by URL. A per-file MANIFEST.csv lists every file with size and source.')]
st+= [P('3. Methods used tonight',H2)]
for t in ['Growth = compound annual growth rate between two dates, computed per unit, summarized by starting-size bucket (median, IQR, share shrinking) and by LOWESS smoothing on log10(size).',
 '"Relative" growth = unit growth minus its country\'s population-weighted growth over the same window. This removes national trends (e.g. Italy\'s immigration-driven 2000s) so countries can be pooled.',
 'Break-even size = the largest upward zero-crossing of the LOWESS curve; uncertainty from 100–150 bootstrap resamples (5th–95th percentile). Also computed: size at which fewer than 50% of units shrink.',
 'Japan merger handling: in the municipal series, any unit with a 5-year step above 4%/yr in absolute value is treated as a boundary change and dropped for windows spanning it. In the 1 km grid, settlements are connected cells with >= 300 residents/km² in any census year, which keeps footprints fixed over time.',
 'A hinge (piecewise-linear) regression was also tried; its breakpoint was unstable (it often snapped to the edge of the size range), so it is not reported as a headline.']:
    st.append(P('• '+t))
st+= [P('4. Problems found (important for the paper)',H2)]
for t in ['<b>GHSL cannot test growth-by-size.</b> Its R2023A input metadata shows each country is built from ONE census (~2010), with growth back- and forward-cast at prefecture level for Japan and federal-subject level for Russia (comune level for Italy, district level for Korea). Within a region, growth is spread almost evenly, which flattens the size gradient (Japan looks flat at −0.45%/yr at every size). The GHSL charts are kept in the chart book marked CAUTION. This belongs in the methods section, and it is a useful warning for others.',
 '<b>Russia\'s small-town data is patchy.</b> Wikidata is inconsistent about which places carry census-dated population (the 100k+ cities were replaced with a complete Rosstat-sourced table). Values can also mix city-proper and urban-district boundaries (e.g. Balashikha 148k→521k after absorbing neighbors). Rosstat and the Internet Archive were unreachable from the workspace.',
 
 '<b>Boundary changes</b> are handled differently by source: Italy uses fixed boundaries to 2018, Japan uses jump-flagging plus the mesh grid, Russia has no fix. Worth harmonizing before the paper.',
 '<b>citypopulation.de</b> explicitly blocks Anthropic\'s crawlers in its robots.txt, so it was not scraped.']:
    st.append(P('• '+t)); st.append(Spacer(1,2))
st+= [P('<b>Exceptions worth a look (paper 2):</b> only 5% of Japanese municipalities under 10k grew in 2010–2020 (Italy: 19% in 2015–2025). The top Japanese growers are commuter suburbs (Higashikagura near Asahikawa, Hisayama near Fukuoka), factory towns (Ohira, home to a Toyota plant; Oshino, home to Fanuc), and Toshima village in the remote Tokara islands south of Kagoshima, which rose from 657 to 740 residents (not to be confused with Tokyo\x27s Toshima ward in the Masuda/Kondo debate). Full list: reports/small_towns_that_grew.csv. Also: 88% of Italian comuni fall below the 0.5 Masuda/Lee "extinction" line, big cities included, so in very-low-fertility countries that index stops separating places. A size-based rule complements it.'),Spacer(1,4)]
st+= [P('5. Things you can unblock in a few minutes',H2)]
for t in ['<b>Korea before 2008:</b> optional. The MOIS export starts in 2008; KOSIS has census-based series back to the 1990s if a longer window is wanted.',
 '<b>Russia:</b> if you can open rosstat.gov.ru in a browser, the 2010 and 2021 census "population of urban settlements" tables (and the 2002 one) would replace Wikidata entirely. Otherwise I can try other mirrors next session.',
 '<b>Japan pre-1980:</b> optional. The census time series goes back to 1920 on boundaries of the time.']:
    st.append(P('• '+t))
st+= [P('6. Suggested next steps',H2)]
for t in ['Decide the framing: "the 100K rule" as a rising break-even line (with today\'s value ~100–300k for Japan/Russia) vs a fixed number. The data favors a band plus a moving-threshold chart.',
 'Harmonize boundaries (Italy merger crosswalk; a Russian urban-district fix).',
 'Formal models for paper 1: quantile regression of growth on log size with country fixed effects; segmented regression with bootstrap; size × remoteness × age-structure interactions.',
 'Paper 2: survival analysis on Japan\'s 1 km cells (time to zero), plus the Russian "settlements without population" census counts.']:
    st.append(P('• '+t))
st+= [Spacer(1,6),P('<b>Key tables</b> (in master/ and reports/): threshold_estimates_municipal.csv, japan_moving_threshold.csv, italy_moving_threshold.csv, headline_bucket_table.csv, italy_regressions.txt, japan_cell_abandonment_2010_2020.csv.',sm)]
st+= [PageBreak(),P('Appendix A. Break-even estimates (bootstrap 90% CI; % of resamples where a crossing was found)',H2)]
tt=pd.read_csv('reports/threshold_table.csv').fillna('')
st+= [T([[P(str(c),sm) for c in tt.columns]]+[[P(str(c),sm) for c in r] for r in tt.values.tolist()],[1.4*inch,0.8*inch,0.5*inch,1.6*inch,1.6*inch,1.6*inch]),P('<font size=7>abs0 = size where absolute growth crosses 0; rel0 = size where growth crosses the national average; dec50 = size above which fewer than half of units shrink.</font>',sm)]
jm=pd.read_csv('master/japan_moving_threshold.csv')
st+= [Spacer(1,8),P('Appendix B. Japan break-even size by census interval',H2),T([['Period','Break-even size','Share of municipalities shrinking']]+[[r.period,f'{r.zero_size:,.0f}',f'{r.share_neg:.0f}%'] for r in jm.itertuples()],[1.2*inch,1.4*inch,2*inch],8)]
hb=pd.read_csv('master/headline_bucket_table.csv'); hb=hb[(hb.window=='10 years')&(~hb.relative)]
pv=hb.pivot(index='bucket',columns='country',values='median_pct'); sv=hb.pivot(index='bucket',columns='country',values='share_shrinking')
order=['<1k','1–3k','3–10k','10–30k','30–100k','100–300k','300k–1M','>1M']
rows=[['Size','Japan %/yr','Italy %/yr','Russia %/yr','Japan % shrinking','Italy % shrinking','Russia % shrinking']]
for b in order:
    if b in pv.index: rows.append([b]+[('' if pd.isna(pv.loc[b].get(c)) else f'{pv.loc[b][c]:+.2f}') for c in ['Japan','Italy','Russia']]+[('' if pd.isna(sv.loc[b].get(c)) else f'{sv.loc[b][c]:.0f}%') for c in ['Japan','Italy','Russia']])
st+= [Spacer(1,8),P('Appendix C. Latest decade: median annual growth and share shrinking by size (Japan 2010–20, Italy 2015–25, Russia 2010–21)',H2),T(rows,None,8)]
SimpleDocTemplate('reports/100K_rule_data_report.pdf',pagesize=letter,leftMargin=.6*inch,rightMargin=.6*inch,topMargin=.6*inch,bottomMargin=.6*inch).build(st)
print('ok')
