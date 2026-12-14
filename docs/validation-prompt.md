# Codex task • Historical validation and stress testing

Use this prompt on the Jebagro价格分析 branch. Read AGENTS.md first. Deliver the historical tests before building any interface. Work on Chinese glyphosate 95% technical material produced via the glycine route. Exclude glufosinate, formulations and other concentrations.

## Decision to support

Estimate the cost to produce one tonne, convert it to like-for-like FOB, and compare with market references and dated offers. Test whether buyers can monitor just two inputs between full cost reviews. Report how exposed a fixed-price sale remains while procurement is open. Leave procurement timing, negotiations and acceptance to people.

## Inputs and methods

1. Inspect the original assumptions under docs/archive/v0, the formula research brief, the dated case notes and the existing workbooks. Use the engineering quantities from Engineering Inputs. Reconcile quote IDs with the optional local 23 November 2026 dashboard when supplied. Count its copies once.
2. Model A uses tonnes per tonne of 95% TC. Multiply the prices of glycine, yellow phosphorus, liquid chlorine, methanol, paraformaldehyde and triethylamine by (17100, 9151.65, 31425, 41215.31, 14970, 535.67) / 30000, respectively. Add auxiliaries, energy, labour, depreciation, environmental costs and other conversion costs once. Deduct supported net recovery income once. Separate purchased intermediate, integrated and external feedstock cases. Distinguish replacement, cash and full cost.
3. Model B uses 0.57 × glycine + 0.305055 × yellow phosphorus + K. Estimate K only from earlier cost observations on the same basis. Compare fixed K with a monthly refresh using the last available prior observation. Run a sensitivity check for commodity price changes and raw-material delays. Compare against V0 midpoints and last known cost. A quote-derived residual mixes cost and commercial margin. Label it separately.
4. Log source title, URL, date observed, first date known, grade, region, tax and freight basis, underlying count, uncertainty and transformations. Search NBS, OilChem, Mysteel, SunSirs, industry research, environmental filings, issuer disclosures and official FX series. Identify reposts and shared source inputs. Keep missing values visible. Record estimates and interpolation separately from observations.
5. Use 18 t, 600 kg palletised USD/kg FOB offers as the primary sample. Split by UN status. Compare fixed supplier sets, then the wider sample. Use supplier medians before cross-supplier medians, flag backfilled units and exclude unsupported denominators. Log days, suppliers, validity, payment, earliest shipment, packaging, loading port and actual deals separately. Keep FCA apart.
6. For each period, calculate production CNY/t, FOB cost, quote, public FOB, quote minus cost and quote minus public FOB. Add only incremental packaging, port, inland freight and net tax adjustments, then divide by CNY per USD and 1000. Use scenarios for unknown amounts. Quantify margin ranges only when costs and revenue share the same basis.

## Validation design

- Reproduce 18 January, 29 April and 5 May 2022 first. The January anchor is CNY 41,800.20/t. April is reconstructed and May has a published benchmark of CNY 35,912.65/t. Keep the two company quote dates separate from the two input dates.
- Next examine December 2024, then September to November 2026. Include the 3 December 2026 follow-up. Search 2020–2026 for all other eligible months and publish the exclusion log. Mark already inspected windows as exploratory.
- Register the next untouched test period before looking at errors. Use rolling calendar cutoffs. Compare all candidates on identical eligible dates. Keep the entire month on one side of each split. Preserve vintage dates and distinguish retrospective attribution from forecasts.
- Score MAE, RMSE, MAPE where denominators permit, bias, worst month, direction hits and eligible pairs, and coverage within 500, 1000 and 1500 CNY/t. Give separate scorecards for industry estimates and actual production records. For quotes, compare with carrying forward the last comparable offer in USD/kg.
- Proposed review targets are MAE at most 1000 CNY/t, at least 80% within ±1000, and at least 75% direction hits. Record misses and sample size. Avoid tuning to these targets. State when evidence is insufficient.

## Deliverables for the next validation run

Produce an editable Excel workbook, raw input register with provenance, reproducible calculation scripts, A/B and baseline comparison, gap log, and Chinese and English validation summaries. Plot estimated cost in red with a shaded ±1000 CNY/t management tolerance, supplier quotes in blue and an independent market reference in grey. Convert each series to one delivery basis and currency or separate the panels. Break lines over unsupported intervals.

Conclude which model to use, how often to refresh K, which inputs to monitor weekly, which data purchase would most improve accuracy, and where the model fails. Preserve originals. Leave live deployment and automated trading out of this run.
