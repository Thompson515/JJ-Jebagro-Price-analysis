"""Audit the dashboard against the English workbook. Requires openpyxl."""
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median
from openpyxl import load_workbook

root = Path(__file__).resolve().parents[1]
book = load_workbook(root / "workbooks/cost-and-quote-research.xlsx", data_only=True, read_only=True)
rows = list(book["Quote Audit"].values)[4:]
book.close()
if len(sys.argv) > 1:
    html = Path(sys.argv[1]).read_text(encoding="utf-8")
    payload = json.loads(html.split('id="snapshot-data"', 1)[1].split('>', 1)[1].split('</script>', 1)[0])
    raw = {r["quote_id"]: r for r in payload["rows"]}
    for row in rows:
        src = raw[int(row[1])]
        if (src["quote_date"] != str(row[2])[:10] or src["observation_hash"] != row[26]
                or float(src["fob_price"]) != float(row[13])):
            raise ValueError(f"Dashboard mismatch at quote {row[1]}")
    print(len(raw), "dashboard records. All workbook IDs checked.")
print(f"{len(rows)} product records, {sum(r[17]=='Yes' for r in rows)} eligible")


def prices(day, loose=False):
    grouped = defaultdict(list)
    for row in rows:
        if str(row[2])[:10] != day or row[19 if loose else 17] != "Yes":
            continue
        if not loose and row[11] != "UN/DG marking":
            continue
        if row[6] == 18 and row[7] == "600 kg" and row[12] == "USD":
            grouped[row[4]].append(float(row[13])*1000)
    return {name: median(values) for name, values in grouped.items()}


def compare(start, end, loose=False):
    a, b = prices(start, loose), prices(end, loose)
    same = a.keys() & b.keys()
    if not same:
        raise ValueError("No supplier in common")
    points = [median(x[k] for k in same) for x in (a, b)]
    matched = points[1] - points[0]
    change = median(b.values()) - median(a.values())
    print(start, end, "USD/t", "all eligible change", round(change, 2),
          "matched", len(same), points, "mix", round(change-matched, 2))
    return points, change, matched


if __name__ == "__main__":
    (a, b), _, _ = compare("2022-04-26", "2022-05-27")
    print("Matched CNY/t change at daily fixings", round(b*6.7387-a*6.5590, 2))
    _, delta, pair = compare("2026-02-25", "2026-03-25", loose=True)
    print("Next-day port move USD/t", 4180-3460, "change in offer gap", round(delta-720, 2),
          "matched gap change", round(pair-720, 2))
    compare("2026-09-02", "2026-10-27")
