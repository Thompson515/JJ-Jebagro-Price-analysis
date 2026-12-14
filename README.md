# JJ-Jebagro Price analysis

Jebagro’s research on Chinese glyphosate 95% technical material (TC) tracks supplier offers, estimates how raw-material prices affect cost, and tests forecasts against the offers procurement collected. Prices are in USD per kilogram FOB unless a table specifies another basis.

## Jebagro价格分析 · 2026-12-14

**从这里继续。** 先读[中文决策与实测记录](docs/decisions-zh.md)，再按 [Codex 验证任务](docs/validation-prompt.md)做历史验证。本轮优先核算草甘膦 95% 原药的成本中枢与误差。旧版买入、等待和预测规则只作历史资料。

| 目录 | 内容 |
| --- | --- |
| 项目交接 | [AGENTS.md](AGENTS.md) · [历史验证提示词](docs/validation-prompt.md) · [中文研究决策](docs/decisions-zh.md) |
| 初始方案 | [V0 原文](docs/archive/v0/README.md) · [HTML](docs/archive/v0/index.html) · [公式优化任务书](docs/archive/Jebagro_Glyphosate_Formula_Research_Brief.md) |
| 季度复盘 | [2025 Q4 至 2026 Q1 中文公开摘要](reports/quarterly-zh.md) · [Public market review in English](reports/glyphosate-2026Q1-vs-2025Q4-public-EN.pdf) · [16 期旬报与汇率](data/quarterly.json) |
| 供需研究 | [市场供需公开报告](reports/glyphosate-public-market-balance.pdf) · [报价归因研究](reports/company/glyphosate-market-balance-and-quote-attribution.pdf) |
| 9–10 月复盘 | [四页历史稿](reports/company/Jebagro_Glyphosate_95TC_FOB_Quote_Review_Sep-Oct_2026.pdf) · [六页版本](reports/september-october-2026-quote-review.pdf) |
| 可复算材料 | [成本观测值](data/cost-snapshots.csv) · [模型与季度复算](scripts/replay.py) · [历史样本核对](scripts/quotes.py) |

### Reproduce the examples

Run these commands in the repository root with Python 3.9 or later. Only the second script requires openpyxl.

```sh
python3 scripts/replay.py
python3 -m pip install openpyxl
python3 scripts/quotes.py
```

The first script reproduces six dated cost examples and the quarterly price breakdown. The second reads the existing **Quote Audit** sheet, matches suppliers and separates the supplier mix effect. To reconcile IDs and observation hashes against a local snapshot, pass its path as the last argument to `scripts/quotes.py`. The snapshot and its copy contain the same observations. Use only one.

This branch contains a historical handoff. The full multi-product dashboard, the two seven-page company quarterlies and the five-page Chinese public PDF are outside this branch. The public quarterly summary uses national market data. The existing Excel workbooks and earlier company analyses are listed below. No live connection to Google Sheets or automatic sync is configured.

## Reports

| Report | What it covers |
| --- | --- |
| [September–October 2026 FOB quote review](reports/september-october-2026-quote-review.pdf) | The company median rose from $3.895 to $4.370/kg. Page 3 reconstructs what buyers could see on 30 September. Pages 5–6 show the arithmetic and the eight underlying offers. |
| [November 2026 forecast versus the recorded offer](reports/november-2026-forecast-vs-quotes.pdf) | The $4.131/kg forecast and the $4.10 offer recorded on 23 November. The offer covered 75.6 tonnes, and its price denominator is unconfirmed. The report identifies the differences from the model's 18-tonne target. |
| [December 2026 first-week estimate](reports/december-2026-week-one-estimate.pdf) | The model estimated $4.166/kg for 1–6 December. A 3 December public port reference was $3.878/kg. A matched company offer for the week was unavailable. |
| [Procurement research brief](reports/procurement-research-brief.html) | The engineering basis, historical quote coverage, forecast errors, charts and source links. Download the HTML file and open it in a browser to view the formatted brief. |
| [Procurement forecasting pilot](reports/procurement-forecasting-pilot.pdf) | The 26 November 2026 discussion draft outlining a possible forecasting and procurement evaluation programme. |

## Excel workbooks

| Workbook | Where to start |
| --- | --- |
| [Cost and quote research](workbooks/cost-and-quote-research.xlsx) | Start with **Procurement Conclusions**. **Quote Audit** lists 282 product-matched supplier offers and the inclusion decision for each. **Market Observations** lists 876 price and FX observations. **Month-End Forecast** and **Scores** show the historical estimates and errors. |
| [September–October 2026 quote bridge](workbooks/september-october-2026-quote-bridge.xlsx) | Start with **Quote Bridge**. **Company Quotes** ties the result to individual suppliers. **Public Input Prices** gives the source, date and terms for each market input. **As of 30 Sep** contains the information available at the September cutoff. **Alternative Benchmarks** tests how the result changes with the price series. |

## How the September–October comparison works

The main sample uses 18-tonne offers for 95% TC in palletised 600 kg bags. Each supplier receives one vote: take that supplier’s monthly median, then the median across suppliers. September had two eligible offers from two suppliers. October had six from five. Fuhua appears in Jebagro’s own quote records on 2 September, 8 October and 27 October.

For each covered material, multiply the October-minus-September price change in CNY/t by the fixed V1 tonnes of input per tonne of product. Divide by October CNY per USD and by 1,000 to obtain USD/kg. The FX line values the same September basket at both months’ exchange rates.

The ten covered input prices and FX account for **$0.0663/kg (14.0%)** of the **$0.4750/kg** increase. The remaining **$0.4087/kg** is unassigned. Attributing that balance would require additional evidence on plant costs, commercial terms and pricing decisions.

The company snapshot ends on 23 November 2026. An offer records an asking price. The strict historical sample uses the per-kilogram unit backfill documented in the workbook. Cutoff reconstructions assume procurement received each quote on its quoted date. Research and source dates are given in the individual reports.
