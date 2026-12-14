"""Cost one supplier-period on a verified plant basis with optional FOB and margin."""
import csv
from pathlib import Path

from validate import V1

ROOT = Path(__file__).resolve().parent
INPUTS = ("Glycine", "Yellow phosphorus", "Liquid chlorine", "Methanol", "Paraformaldehyde", "Triethylamine")
OUTPUTS = ("Six inputs CNY/t", "Model A net CNY/t", "Error vs ledger CNY/t", "Comparable FOB USD/kg",
           "Offer less FOB USD/kg", "Gross margin fraction")

def read_numbers(record, fields):
    if any(record.get(k, "").strip() == "" for k in fields):
        return None
    return [float(record[k]) for k in fields]

def calculate(record):
    prices = read_numbers(record, INPUTS)
    basket = sum(p * q for p, q in zip(prices, V1)) if prices else None
    other = read_numbers(record, ("Auxiliary CNY/t", "Manufacturing CNY/t", "Net recovery CNY/t"))
    net = basket + other[0] + other[1] - other[2] if basket is not None and other else None
    actual = read_numbers(record, ("Actual net ledger CNY/t",))
    error = net - actual[0] if net is not None and actual else None
    export = read_numbers(record, ("Incremental packing", "Inland freight", "Port fees", "Net tax", "FX CNY/USD"))
    fob = (net + sum(export[:4])) / export[4] / 1000 if net is not None and export and export[4] > 0 else None
    quote = read_numbers(record, ("Offer USD/kg",))
    spread = quote[0] - fob if fob is not None and quote else None
    margin = spread / quote[0] if spread is not None and quote[0] > 0 else None
    return (basket, net, error, fob, spread, margin)

if __name__ == "__main__":
    with (ROOT / "data" / "plant-cost-evidence.csv").open(encoding="utf-8-sig", newline="") as source:
        with (ROOT / "plant-cost-checks.csv").open("w", encoding="utf-8-sig", newline="") as target:
            writer = csv.writer(target)
            writer.writerow(("Factory or basis", "Period", "Source", *OUTPUTS))
            for record in csv.DictReader(source):
                writer.writerow((record["Factory or basis"], record["Period"], record["Source"], *calculate(record)))
