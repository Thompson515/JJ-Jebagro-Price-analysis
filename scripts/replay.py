"""Reproduce the public retrospective cases. Python 3.9+, no network or packages."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data"
V1 = [v / 30000 for v in (17100, 9151.65, 31425, 41215.31, 14970, 535.67)]
INDUSTRY = [.58, .345, 1.173, 1.32, .485, .015]
MODELS = {"A": V1, "B": V1[:2], "V0": [.56, .32, 1.06, 1.19, .4625, .0165]}


def basket(prices, usage):
    return sum(prices[i] * u for i, u in enumerate(usage))


def replay_costs():
    offsets, errors = {}, defaultdict(list)
    print("CNY/t    date      role             reference        A        B       V0")
    with (DATA / "cost-snapshots.csv").open(encoding="utf-8") as f:
        rows = csv.DictReader(f)
        for row in rows:
            prices = [float(row[k]) for k in rows.fieldnames[3:9]]
            label, role = row["series"], row["role"]
            if role == "reconstructed":
                ref = basket(prices, INDUSTRY) + 4000
            else:
                ref = float(row["reference_cny_t"])
            results = []
            for name, usage in MODELS.items():
                key = label, name
                raw = basket(prices, usage)
                if role == "anchor":
                    if key in offsets:
                        raise ValueError("Repeated calibration")
                    offsets[key] = ref - raw
                predicted = raw + offsets[key]
                results.append(predicted)
                if role == "published":
                    errors[key].append(abs(predicted - ref))
            print(f"{row['date']:18} {role:16} {ref:9.2f}", *(f"{v:8.2f}" for v in results))
    for (series, name), ae in errors.items():
        print(f"{series} {name} published comparisons n={len(ae)} MAE={mean(ae):.2f}")
    return errors


def quarterly():
    data = json.loads((DATA / "quarterly.json").read_text(encoding="utf-8"))
    grouped = defaultdict(list)
    for label, acid, caustic, methanol, tc, url in data["rows"]:
        grouped[label.split("月")[0]].append([acid, caustic, methanol, tc])
    def average(rows):
        return list(map(mean, zip(*rows)))
    months = [average(block) for block in grouped.values()]
    if list(map(len, grouped.values())) != [2, 3, 3, 3, 2, 3]:
        raise ValueError("Unexpected period coverage")
    def move(a, b):
        change = [new - old for old, new in zip(a, b)]
        inputs = basket(change, [4000/30000, 71736.89/30000, V1[3]])
        return change[-1], inputs
    for title, (tc, inputs) in [
        ("Q1 vs Q4", move(average(months[:3]), average(months[3:]))),
        ("Mar vs Feb", move(months[4], months[5])),
    ]:
        print(f"{title}: TC {tc:+.2f}, inputs {inputs:+.2f}, residual {tc-inputs:+.2f}, share {inputs/tc:.1%}")
    usd = [m[-1]/fx for m, fx in zip(months, data["fx"])]
    print(f"Quarterly domestic price change translated into USD/t: {mean(usd[3:])-mean(usd[:3]):+.2f}")


if __name__ == "__main__":
    replay_costs()
    quarterly()
