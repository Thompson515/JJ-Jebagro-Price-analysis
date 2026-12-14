# Glyphosate 95% TC procurement research

Read [the decisions](docs/decisions-zh.md) and [the validation task](docs/validation-prompt.md) before using the archived proposals. The current task is historical cost validation. Keep forecasting, dashboards and deployment separate.

- Run `python3 scripts/replay.py` for the public market examples. Run `python3 scripts/quotes.py` with openpyxl for comparable quote checks. An optional positional argument accepts a local dashboard HTML snapshot.
- Treat dated reports and source workbooks as snapshots. Record later corrections in a new dated note. Preserve source identifiers, input units, currencies, recovery basis, release dates and exclusions.
- Keep cost estimates, market prices, offers and completed deals separate. Retain missing values. An industry formula is a proxy for plant costs.
- Work with local raw exports under `local/`. Avoid including contact details, account credentials or unrequested raw exports in commits.
- The earlier buy/wait rules in the archive are research history. Procurement makes the commercial decision.
