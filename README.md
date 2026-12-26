About a quarter fewer babies are born in Germany on a Sunday than on a Friday, and yearly births fell from 795,000 in 2021 to 654,000 in 2025. Live births in Germany on every day from 2014 to 2025. From the Federal Statistical Office (Destatis).

This is a frozen snapshot of the 2025 report, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Babies keep office hours.** On an ordinary Friday about 2,240 babies are born in Germany; on a Sunday about 1,690, a quarter fewer (2014-2025 averages, leaving out public holidays). Most likely this is because planned caesareans and inductions are usually scheduled on weekdays.
- **Holidays are quieter still.** Nationwide public holidays average about 1,650 births, below even Sundays. The fewest births in the period were on Christmas Day 2024 (1,230); the most on 16 September 2016 (2,746).
- **Births are falling.** Germany recorded 654,000 live births in 2025, down from 795,000 in 2021, the highest year in the series.

## Data

### data/germany-daily-births.csv

One row per day, 1 January 2014 to 31 December 2025 (4,383 rows): `date`, `year`, `weekday`, `public_holiday` (name of the nationwide holiday that day, if any) and `births`.

### data/germany-births-by-year.csv

Live births per year, 2014-2025, from the table's total row.

Daily figures are copied from Destatis table 12612-20 unchanged. The weekday and holiday columns are ours: the nine nationwide public holidays (New Year, Good Friday, Easter Monday, 1 May, Ascension, Whit Monday, 3 October, Christmas Day and 26 December, plus 31 October 2017 for the Reformation anniversary). Regional holidays, which differ by state, are not marked.

## Caveats

- **2016:** the daily figures exclude 10 births of undetermined sex; the 2016 total including them is 792,141.
- **From 2025** Destatis applies a confidentiality procedure, so the days may not add exactly to the total.

## Source and licence

Source: Statistisches Bundesamt (Destatis), Statistischer Bericht Geburten 2025, table 12612-20 "Lebendgeborene nach Tagen, 2014 - 2025" (machine-readable sheet csv-12612-20), published 1 July 2026, https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Geburten/_inhalt.html, retrieved 19 December 2026. `archive/` holds the workbook as downloaded and `SHA256SUMS`.

Terms: the workbook's imprint reads "© Statistisches Bundesamt (Destatis), 2026. Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellenangabe gestattet" (reproduction and distribution, also in extracts, permitted with source attribution). Destatis's [imprint page](https://www.destatis.de/DE/Service/Impressum/_inhalt.html) gives the same terms for its website and downloads: "Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellennachweis gestattet". Please credit: Statistisches Bundesamt (Destatis), Statistischer Bericht Geburten 2025, table 12612-20.

## Upkeep

Frozen snapshot of the 2025 report. Destatis publishes a new report each summer under a new file name; to update, change the URL in `scripts/fetch.sh`, run it and `python3 scripts/build.py` (needs `openpyxl`), and update the figures quoted here.
