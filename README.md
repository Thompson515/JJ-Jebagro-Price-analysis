# Jebagro | Project Footprint

**Glyphosate 95% TC · China procurement research · 草甘膦原药采购研究**

This guide connects each procurement question to its method, source files and deliverables. Start with the report to understand the method, the workbook to follow a calculation or the chart to compare periods.

[Read the report · 验证报告](validation/historical-validation-summary.pdf)  /  [Open the Excel model · 计算工作簿](validation/historical-validation.xlsx)  /  [View the chart · 历史曲线](validation/historical-cost-and-offers.pdf)

## Research map · 研究路径与交付物

| Procurement question | Method · 方法 | Outputs · 产出 |
|---|---|---|
| **01 · Scope** — What product are we comparing? | Specify the technical grade, manufacturing route and unit of measure. 固定产品规格、生产路线和计量单位。 | [Initial assumptions](https://github.com/Thompson515/JJ-Jebagro-Price-analysis/blob/181eb40f2d2c8ea1fa743fe236e4917b237bd29d/docs/archive/v0/README.md) · [Research brief](reports/procurement-research-brief.html) · [Pilot](reports/procurement-forecasting-pilot.pdf) |
| **02 · Evidence** — Which sources are comparable? | Record publication dates, region, grade and delivery terms. 按地区、规格、交货条件及发布日期核验可比性。 | [Source register](validation/data/sources.csv) · [Coverage and gaps](validation/data/coverage-and-gaps.csv) |
| **03 · Cost model** — How do inputs affect production cost? | Multiply unit consumption by input prices and document the calibration. 用工程单耗乘原料单价，单列校准项。 | [Methodology](validation/README.md) · [Calculation code](validation/validate.py) |
| **04 · Validation** — Does the model hold up across dates? | Compare models on common dates and check evidence available at the time. 同日比较各模型，区分历史复算和实时可用性。 | [Scorecard](validation/scorecard.csv) · [Validation workbook](validation/historical-validation.xlsx) |
| **05 · Net cost and FOB** — Which costs still need evidence? | Separate recovery credits from incremental delivery costs. 分开核对副产品抵扣、包装、内运、港杂与税费。 | [Net-cost method](validation/net_validation.py) · [Plant evidence template](validation/data/plant-cost-evidence.csv) · [FOB calculation](validation/factory_cost.py) |
| **06 · Quote review** — What changed between offers? | Match terms and suppliers, then separate input changes from FX effects. 统一询价条件，分别计算原料和汇率影响。 | [September–October review](reports/september-october-2026-quote-review.pdf) · [Comparison workbook](workbooks/september-october-2026-quote-bridge.xlsx) |
| **07 · Market review** — How do monthly and quarterly moves differ? | Compare observation windows and check changes in output and orders. 对照月度拐点、季度均值和同期供需证据。 | [Quarterly report](https://github.com/Thompson515/JJ-Jebagro-Price-analysis/blob/181eb40f2d2c8ea1fa743fe236e4917b237bd29d/reports/glyphosate-2026Q1-vs-2025Q4-public-EN.pdf) · [中文复盘](https://github.com/Thompson515/JJ-Jebagro-Price-analysis/blob/181eb40f2d2c8ea1fa743fe236e4917b237bd29d/reports/quarterly-zh.md) · [Market balance](reports/glyphosate-public-market-balance.pdf) |
| **08 · Forecast review** — What could a buyer have known? | Freeze the information cutoff and compare with the prior offer. 按当时可用信息复盘，和沿用上次报价的做法比较。 | [Research workbook](workbooks/cost-and-quote-research.xlsx) · [November review](reports/november-2026-forecast-vs-quotes.pdf) · [December review](reports/december-2026-week-one-estimate.pdf) |

## How to read the workbooks · 工作簿阅读顺序

- **Validation workbook** — Follow a date from **Results → Cost model → Observations**. Use **Net benchmarks** for recovery assumptions and **Offers to FOB** for delivery terms.
- **Research workbook** — Start with **Procurement Conclusions**. Use **Quote Audit** for inclusion rules, **Monthly Review** for aggregation, and **Month-End Forecast** and **Scores** for forecast evaluation.
- **Comparison workbook** — Start with **Quote Bridge**, inspect **Public Input Prices**, then check **As of 30 Sep** and **Alternative Benchmarks** for sensitivity to date and source.

**阅读提示**　生产成本、市场参考价、供应商报价和实际成交价各有用途。核算成本时先统一计量和回收口径，比较报价时再核对装运港、包装、账期与交期。判断实际利润仍需工厂账务和成交凭证。

## Reproduce the analysis · 如何复算

From the repository root, run these Python 3 scripts to regenerate the result tables. See the [validation guide](validation/README.md) for data definitions and exclusions.

```sh
cd validation
python3 validate.py
python3 net_validation.py
python3 factory_cost.py
```

Use [validation](validation/) on the default branch for the current analysis. The original assumptions and quarterly review link to archived snapshots. Download the HTML brief to view it in a browser. Research files are dated snapshots.
