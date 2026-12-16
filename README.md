# Jebagro | Project Footprint

**Glyphosate 95% TC · China procurement research · 草甘膦原药采购研究**

This guide connects each procurement question to its method, source files and deliverables. Start with the report to understand the method, the workbook to follow a calculation or the chart to compare periods.

[Read the report · 验证报告](validation/historical-validation-summary.pdf)  /  [Open the Excel model · 计算工作簿](validation/historical-validation.xlsx)  /  [View the chart · 历史曲线](validation/historical-cost-and-offers.pdf)

[Formulas · 各章公式](#ch01)  /  [Next steps · 后续工作](#roadmap)

## [成本红线、历史报价与备货判断 · Proposed methods](docs/glyphosate-procurement-method-zh.md)

**16 Dec 2026 · 仅研究设计 / Research design only**　保留当前 A6、历史评分和工作簿。以下是下一轮研究问题，尚未选年、重估系数或发布备货建议。

| Buyer question · 采购问题 | Proposed check · 如何判断 |
|---|---|
| [01 · Why might cost run high? · 红线偏高](docs/glyphosate-procurement-method-zh.md#cost) | Distinguish usage, purchase timing, self-supply and recovery. 先查原料自给、采购时点和副产品抵扣，再用独立耗用证据调整单耗。允许报价低于成本。 |
| [02 · Which year? · 年度双线](docs/glyphosate-procurement-method-zh.md#year) | Rank years by eligible distinct offers. 按去重后的可比报价数选一年，叠加同日成本与区间。报价和成交分列，缺月断线。 |
| [03 · What moved? · 涨跌拆解](docs/glyphosate-procurement-method-zh.md#bridge) | Separate cost, market spread and supplier spread. 逐期计算金额。一次未解释的差额不能直接归类为随机噪声。 |
| [04 · Does an event matter? · 事件权重](docs/glyphosate-procurement-method-zh.md#events) | Compare event windows with similar periods. 先查上涨频率比平时多几个百分点，再看每公斤变动及持续时间。 |
| [05 · Does stocking pay? · 提前买是否省钱](docs/glyphosate-procurement-method-zh.md#stock) | Test buying now, in stages and on schedule. 按同一用货需求比较总支出、资金占用和缺货损失。 |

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

## Chapter formulas · 各章公式与下一步

[01 Scope](#ch01) · [02 Evidence](#ch02) · [03 Cost](#ch03) · [04 Validation](#ch04) · [05 FOB](#ch05) · [06 Offers](#ch06) · [07 Attribution](#ch07) · [08 Forecast](#ch08) · [Roadmap](#roadmap)

Use CNY/t for plant costs and USD/kg for FOB comparisons. Let `E` be CNY per USD and `ΔX = X(t) − X(t−1)`. Use the same product and window on both sides. 工厂端用元/吨，出口端用美元/公斤。E 表示每美元折合人民币，Δ 表示本期减上期。缺项留空，只有已确认的零费用才填 0。

<a name="ch01"></a>
### 01 · Scope / 产品与计量

`USD/kg equivalent = CNY/t ÷ E ÷ 1,000`

Converting currency and mass leaves the delivery basis unchanged. Record the route, grade, pack, lot, port, payment and delivery window on each quote.  
**下一步**　为甘氨酸法草甘膦 95% 原药建立可比条件表。换算单位后仍需核实交货条件，原药生产成本不能直接当作 FOB 成本。

<a name="ch02"></a>
### 02 · Evidence / 月度报价

`Q(t) = median over suppliers s [median of eligible offers for s in month t]`

Take one median per supplier before combining suppliers. Next, record enquiry days, supplier count and the common-supplier change alongside Q.  
**下一步**　保留原始询价日、厂家数及单位回填标记。另算两期都报价的厂商，检查样本变化是否影响中位数。

<a name="ch03"></a>
### 03 · Cost / 六项原料与校准

`q(i) = annual input tonnes ÷ annual design output tonnes`  
`B(t) = Σ q(i) × p(i,t)`  
`K(gross) = industry gross cost at anchor − B(anchor)`  
`A6(gross,t) = B(t) + K(gross)`

The six inputs are glycine, yellow phosphorus, liquid chlorine, methanol, paraformaldehyde and triethylamine. See [coefficients and calibration](validation/validate.py). Freeze usage q and the calibration before testing later prices p.  
**下一步**　每周更新甘氨酸、黄磷、液氯、甲醇、多聚甲醛、三乙胺的价格，保留来源和发布日期。固定校准差额吸收多种口径差异，不能当作实际制造费。

<a name="ch04"></a>
### 04 · Validation / 成本复算误差

`error = A6 gross estimate − industry gross reference on the same date`  
`MAE = mean(abs(error))` · `bias = mean(error)` · `coverage = count(abs(error) ≤ tolerance) ÷ matched dates`

Positive errors mean the estimate runs high. Compare the six-input model, the two-input variants and the previous industry reference on the same dates. See [dated errors and estimates](validation/model-results.csv).  
**下一步**　分开统计历史复算和当时可用数据。新增日期记录平均绝对误差、平均偏差、容差内比例及连续高估次数。验证对象是行业成本，工厂账本需单独核验。

<a name="ch05"></a>
### 05 · Net cost and FOB / 从生产成本到出口成本

`K(net) = industry net cost at net anchor − B(net anchor)`  
`N(proxy) = B + K(net)`  
`N(itemised) = B + auxiliaries + conversion − realised net by-product credit`  
`F = (N + incremental packing + inland freight + port charges + net tax) ÷ E ÷ 1,000`

Choose one net cost N. With itemised evidence, replace the calibration term and deduct recovery once. [Net-cost checks](validation/net-cost-checks.csv) use a separate anchor.  
**下一步**　收集同厂同月的副产品结算、制造费用和出口单据。只加入未计入的费用。未知项目留空，待资料齐全再计算可比 FOB 成本 F。

<a name="ch06"></a>
### 06 · Offers / 三条价格线与两种价差

`Cost gap = Q − F` · `Market gap = Q − M`  
`ΔQ = ΔF + Δ(M − F) + Δ(Q − M)`

Track comparable FOB cost F, market reference M and supplier median Q. The identity separates cost, market spread and relative offer movements. A spread alone cannot establish profit or negotiable savings.  
**下一步**　按月对齐港口、包装、吨位、账期、交期与汇率，绘制三条线。另列成交价和询价日。缺少同条件市场价时，保留空白并说明原因。查看[已有报价与市场记录](validation/data/published-offers-and-market.csv)。

<a name="ch07"></a>
### 07 · Attribution / 月度与季度涨跌复盘

For a fixed basket B, use current and previous FX rates E1 and E0. The historical ten-input review and six-input cost model have different coverage.  
`Input effect = (B1 − B0) ÷ E1 ÷ 1,000`  
`FX effect = B0 × (1/E1 − 1/E0) ÷ 1,000`  
`Unassigned = ΔQ − input effect − FX effect`  
`Share = (input effect + FX effect) ÷ ΔQ`

Recalculate each period. Show amounts only for a zero or near-zero move. For a full quarter average three comparable monthly levels before differencing. The share can be negative or exceed 100%. It is distinct from regression R².  
**下一步**　每期先列金额，再列占比。季度先算三个月均值再做季间差。对同厂样本和替代原料价格做敏感性检验。剩余差额先留待核实。

**Proposed test · 待检验**　[读懂权重与事件窗口](docs/glyphosate-procurement-method-zh.md#events)  
`Δ(M − F) = a + bS × ΔS + bD × ΔD + bR × ΔR + residual`

Build a dated event log for supply S (outages and restarts), demand D (exports and orders), and expectations R (coded public reports). Estimate coefficients only when coverage supports time-ordered tests. Keep freight, FX and inputs already in F out of the second step.  
用公开检修与复产、出口与订单、多空观点作为候选指标，不依赖付费库存。先记录方向和日期，验证后再估算金额。保留残差，不按目标比例倒推权重。

<a name="ch08"></a>
### 08 · Forecast / 预测与采购风险

`Baseline forecast = last comparable offer known at cutoff`  
`Forecast MAE = mean(abs(forecast − next matched firm offer))`  
`Exposure in CNY = lot tonnes × adverse CNY/t move`

Freeze inputs before each prediction and score both methods on the same later offers. Exposure assumes full pass-through.  
**下一步**　记录预测时点和后续可比实盘，滚动检验能否稳定优于沿用上次报价。缺少同条件实盘时暂停评分。

<a name="roadmap"></a>
## Roadmap · 后续工作与验收

[研究顺序与证据不足时的处理 · Study sequence and evidence limits](docs/glyphosate-procurement-method-zh.md#order) · 先做同口径年度双线，补齐独立市场价后再做三线图。Use the same-year offer and cost comparison first. Add the market series when matched evidence is available.

| Priority · 优先级 | Deliverable · 产出 | Evidence required · 验收条件 |
|---|---|---|
| 1 · Weekly / 每周 | Input and offer register · 原料与询价台账 | Dated sources and matched terms · 记录发布日期、询价日、厂家及条款，标记缺项 |
| 2 · Monthly / 每月优先 | Three-series chart and spread table · 三线图与两张价差表 | Verified cost scope and matched FOB terms · 同口径下分别复算 Q−F、Q−M，单列实际成交 |
| 3 · Monthly and quarterly / 月季复盘 | Price bridge and event log · 涨跌拆解与事件表 | Components plus residual reconcile to the observed move · 保留未解释额，核查样本和来源敏感性 |
| 4 · Quarterly / 每季 | Validation and forecast scorecard · 验证与预测评分 | New dates, signed bias and baseline comparison · 新增样本独立评分，保留版本和修订原因 |

## 09 · Inventory decision test / 总部备货情景（拟议）

`Net savings from buying early = total cost on normal schedule − total cost with early purchases`

Hold required quantity and use dates constant. Include incremental financing, storage, insurance, losses, shortage costs and closing stock value once. Compare with staged purchases using information available on each decision date.  
**下一步**　区分确定需求和额外备货。按 1、3、6 个月复核实际可执行价格。没有费用证据时仅列盈亏平衡点，缺少交易凭证时标为报价模拟。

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
