# Raw downloads (original files as downloaded, Dec 2026)

| Folder | Source | Contents |
|---|---|---|
| `japan/age3_1980_2020/` | e-Stat, census time series table 6 | 47 prefecture Excel files, municipal population by age group, 1980–2020 |
| `japan/mesh/T*/` | e-Stat census mesh (statsId T000386=2000, T000387=2005, T000608=2010, T000846=2015, T001140=2020) | 1 km / 500 m mesh population, one zip per first-level mesh |
| `italy/` | ISTAT demo.istat.it | POSAS 2019–2025 (comune × age, 1 Jan); reconstruction 2002–2018 and 1982–1991 (split, see below); comune boundaries 2024 (`geo/`) |
| `korea/mois/` | MOIS jumin.mois.go.kr CSV export | Resident registration population by si/gun/gu, 2008–2025 (CP949 encoding) |
| `russia/` | Wikidata SPARQL exports; Russian Wikipedia wikitext | Town population statements with dates; list of cities over 100k (CC BY-SA) |
| `geo/` | Wikidata | Municipality coordinates (Japan, Korea) |
| `ne/` | Natural Earth | Admin-0 country boundaries (10m) |

## Reassembling split files
Two ISTAT archives exceed GitHub's file limits and are stored in 45 MB parts. On macOS/Linux:

```
cd data/raw/italy
cat PopolazioneEta-Territorio-Comuni.zip.part-* > PopolazioneEta-Territorio-Comuni.zip
cat CDROM-Ricostruzione_1982-1991.zip.part-* > CDROM-Ricostruzione_1982-1991.zip
shasum -a 256 -c SHA256SUMS.txt
```

## Not included
- **EU JRC GHSL GHS-POP R2023A** 1 km global grids (~3.3 GB): freely available at https://ghsl.jrc.ec.europa.eu. Tested and found unsuitable for growth-by-size analysis, so only the derived cluster tables are kept elsewhere.
- ISTAT `Dati_RCS.zip` (citizenship flows, not used).
