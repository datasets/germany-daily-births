"""Build data/*.csv from archive/geburten.xlsx (Destatis, Statistischer Bericht Geburten 2025).
    python3 scripts/build.py        (needs openpyxl)

  data/germany-daily-births.csv   one row per day, 2014-2025: live births, weekday, public holiday
  data/germany-births-by-year.csv one row per year: total live births (the table's 'Insgesamt' row)
From the machine-readable sheet csv-12612-20 ("Lebendgeborene nach Tagen"). Weekday and German
nationwide public holidays (New Year, Good Friday, Easter Monday, 1 May, Ascension, Whit Monday,
3 October, 25 and 26 December, plus 31 October 2017 for the Reformation anniversary) are added
by this script. The build stops if a day is missing or repeated, or a year's days do not add up to
its total (from 2025 Destatis's confidentiality rounding allows small differences).
"""
import csv, datetime as dt, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def fail(msg):
    raise SystemExit(f"build: {msg}")


def easter(y):  # Anonymous Gregorian algorithm
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    return dt.date(y, month, (h + l - 7 * m + 114) % 31 + 1)


def holidays(y):
    e = easter(y)
    days = {dt.date(y, 1, 1): "New Year's Day", e - dt.timedelta(2): "Good Friday", e + dt.timedelta(1): "Easter Monday",
            dt.date(y, 5, 1): "Labour Day", e + dt.timedelta(39): "Ascension Day", e + dt.timedelta(50): "Whit Monday",
            dt.date(y, 10, 3): "German Unity Day", dt.date(y, 12, 25): "Christmas Day", dt.date(y, 12, 26): "Boxing Day"}
    if y == 2017:
        days[dt.date(2017, 10, 31)] = "Reformation Day (500th anniversary)"
    return days


ws = openpyxl.load_workbook(ROOT / "archive" / "geburten.xlsx", read_only=True, data_only=True)["csv-12612-20"]
rows = list(ws.iter_rows(values_only=True))
if list(rows[0]) != ["Statistik", "Gebiet", "Jahre", "Geburtsdatum", "Lebendgeborene_insgesamt"]:
    fail(f"header changed: {rows[0]}")
daily, totals = {}, {}
for r in rows[1:]:
    if r[1] != "Deutschland":
        fail(f"unexpected area {r[1]}")
    y = int(r[2])
    if r[3] == "Insgesamt":
        totals[y] = int(r[4])
        continue
    if r[3] == "29.02." and r[4] == ".":
        continue  # 29 February in a non-leap year: '.' (no value)
    d = dt.date(y, int(r[3][3:5]), int(r[3][0:2]))
    if d in daily:
        fail(f"repeated {d}")
    daily[d] = int(r[4])
days = sorted(daily)
if days[0] != dt.date(2014, 1, 1) or len(days) != (days[-1] - days[0]).days + 1:
    fail("days are not consecutive from 2014-01-01")
for y, t in totals.items():
    s = sum(v for d, v in daily.items() if d.year == y)
    if abs(s - t) > (50 if y >= 2025 else 0):
        fail(f"{y}: days add to {s}, total {t}")

out = []
for d in days:
    h = holidays(d.year).get(d, "")
    out.append({"date": d.isoformat(), "year": d.year, "weekday": WEEKDAYS[d.weekday()], "public_holiday": h, "births": daily[d]})
with open(ROOT / "data" / "germany-daily-births.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
with open(ROOT / "data" / "germany-births-by-year.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year", "births"], lineterminator="\n")
    w.writeheader()
    w.writerows({"year": y, "births": totals[y]} for y in sorted(totals))
print(f"data/germany-daily-births.csv: {len(out)} rows; data/germany-births-by-year.csv: {len(totals)} rows")
