# Raw downloads (original files as downloaded, Dec 2026)

| Folder | Source | Contents |
|---|---|---|
| `japan/age3_1980_2020/` | e-Stat, census time series table 6 | 47 prefecture Excel files, municipal population by age group, 1980–2020 |
| `japan/mesh/T*/` | e-Stat census mesh (statsId T000386=2000, T000387=2005, T000608=2010, T000846=2015, T001140=2020) | 1 km / 500 m mesh population, one zip per first-level mesh |
| `italy/` | ISTAT demo.istat.it | POSAS 2019–2025 (comune × age, 1 Jan); reconstruction 2002–2018 and 1982–1991 (split, see below); population by citizenship 2002–2025 (`Dati_RCS.zip`, split); comune boundaries 2024 (`geo/`) |
| `japan/nationality/` | MIC (soumu.go.jp) Basic Resident Register, municipal tables | Japanese and foreign residents by municipality, 1 Jan 2015 (`h27_000366469.xls`, `h27_000366475.xls`) and 1 Jan 2026 (`000892956.xlsx`, `000892960.xlsx`); all-resident tables with flows for 2023–2025 (`000959256.xlsx`, `001023714.xlsx`, `000892952.xlsx`) |
| `italy/bilancio/` | ISTAT demo.istat.it (D7B) | Monthly demographic balance by comune 2019–2025: births, deaths, moves between comuni, moves to/from abroad |
| `italy/sll/` | ISTAT | Composition of the 610 local labour market areas (Sistemi Locali del Lavoro 2011) at 1 Jan 2023 |
| `japan/uea/` | CSIS, University of Tokyo (Kanemoto–Tokuoka) | Urban Employment Areas 2015: municipality → commuting-zone map |
| `korea/mois/` | MOIS jumin.mois.go.kr CSV export | Resident registration population by si/gun/gu, 2008–2025 (CP949 encoding) |
| `russia/` | Wikidata SPARQL exports; Russian Wikipedia wikitext | Town population statements with dates; list of cities over 100k (CC BY-SA) |
| `geo/` | Wikidata | Municipality coordinates (Japan, Korea) |
| `ne/` | Natural Earth | Admin-0 country boundaries (10m) |

## Reassembling split files
Three ISTAT archives exceed GitHub's file limits and are stored in 45 MB parts. On macOS/Linux:

```
cd data/raw/italy
cat PopolazioneEta-Territorio-Comuni.zip.part-* > PopolazioneEta-Territorio-Comuni.zip
cat CDROM-Ricostruzione_1982-1991.zip.part-* > CDROM-Ricostruzione_1982-1991.zip
cat Dati_RCS.zip.part-* > Dati_RCS.zip
shasum -a 256 -c SHA256SUMS.txt
```

## Not included
- **EU JRC GHSL GHS-POP R2023A** 1 km global grids (~3.3 GB): freely available at https://ghsl.jrc.ec.europa.eu. Tested and found unsuitable for growth-by-size analysis, so only the derived cluster tables are kept elsewhere.
