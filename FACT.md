# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, statistics
r=list(csv.DictReader(open('data/germany-daily-births.csv')))
m={w: statistics.mean(int(x['births']) for x in r if x['weekday']==w and not x['public_holiday']) for w in ('Friday','Sunday')}
print(m, 1-m['Sunday']/m['Friday'])
print(min(r, key=lambda x:int(x['births'])), max(r, key=lambda x:int(x['births'])))
print(open('data/germany-births-by-year.csv').read())
PY
```

Expected: Friday 2,241, Sunday 1,690 (24.6% fewer, "a quarter"); min 2024-12-25 1,230; max 2016-09-16 2,746; 2021 795,492 (series maximum), 2025 654,241. 2016 footnote: 792,141 including undetermined sex vs 792,131 in the table (10).
