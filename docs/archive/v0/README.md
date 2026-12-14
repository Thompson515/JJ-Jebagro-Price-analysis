# Glyphosate Theoretical Cost Model

A transparent, cost-based framework to explain glyphosate (95% TC) price movements and support procurement timing.

> Status: **draft for review** — methodology only, no internal data.

## Why this exists

We source glyphosate technical (95% TC) and other agrochemicals. Supplier offers (FOB/FCA) arrive continuously, but without a reference for what the product *should* cost, it is hard to judge whether an offer is fair, above cost, or below cost — or which direction prices are heading next.

This project builds a **theoretical cost line** from raw-material prices and compares it to market offers, producing a **margin band** that acts as a procurement signal.

## The model: fixed-proportion cost pass-through

Glyphosate is produced by fixed-proportion chemistry (glycine route, 甘氨酸法). Inputs cannot be substituted for one another, so the cost function is linear:

```
Theoretical cost = Σ ( 单耗_i × raw_price_i ) + processing_cost
```

`单耗` (unit consumption) is the physical quantity of each raw material required per tonne of product, fixed by chemistry and process design.

| Input | 单耗 (t/t, glycine route) |
|---|---|
| Glycine (甘氨酸) | 0.54 – 0.58 |
| Yellow phosphorus (黄磷) | 0.28 – 0.36 |
| Methanol (甲醇) | 1.06 – 1.32 total (0.28 – 0.33 fresh) |
| Paraformaldehyde (多聚甲醛) | 0.435 – 0.49 |
| Liquid chlorine (液氯) | 0.95 – 1.17 |
| Triethylamine (三乙胺, catalyst) | 0.01 – 0.023 |

Values are from public EIA (环评) filings and industry research; see [References](#references).

## Two lines and the margin band

1. **Theoretical cost line** — `Σ 单耗 × historical raw-material prices`. Explains the past and establishes a cost floor.
2. **Market price line** — actual supplier offers (FOB/FCA) over time.

The gap between them is the **margin**:

| Condition | Implication | Action |
|---|---|---|
| Market ≈ or < theoretical cost | producers at/below breakeven | supply will contract → price likely to rise → **buy now** |
| Market >> theoretical cost | healthy margin | capacity will expand → price likely to fall → **wait** |

## Architecture

```
raw-material price history ──► Cost engine (单耗) ──► Theoretical cost line ─┐
                                                                             ├─► Margin band (signal)
market offer history ───────────────────────────────► Market price line ─────┘
```

## Data requirements

- **Raw-material monthly price series** (the critical input): yellow phosphorus, glycine, methanol, paraformaldehyde, liquid chlorine, triethylamine.
  - Public sources: 生意社 (100ppi), 百川盈孚, 卓创资讯.
- **Product market offers**: glyphosate 95% TC FOB/FCA quotes over time.

## Roadmap

- **Phase 0 — Data assembly.** Collect raw-material monthly price series; align market offers to a common calendar.
- **Phase 1 — Cost engine.** Deterministic theoretical cost line + margin band over history.
- **Phase 2 — Verification.** Compare cost pass-through against a constrained regression (cointegration) to quantify the processing/margin residual and detect price stickiness.
- **Phase 3 — Forecast.** Baseline (naive / EWMA) + fundamental overlay; optional qualitative LLM layer.
- **Phase 4 — Dashboard.** Interactive view of the two lines and the margin band.

## Method notes / non-goals

- This is a **cost-pass-through model**, not a cobweb simulation and not a black-box LLM forecaster.
- Cost weights are **engineering coefficients (单耗)**, not statistical weights fitted to price.
- LLMs, if used, are limited to a qualitative overlay (news, policy, seasonality); they do not produce the numeric forecast or estimate the weights.

## Scope & confidentiality

This repository contains methodology and public data only. Internal supplier-offer data and company-specific cost estimates are maintained separately and are not published here.

## References

Public EIA (环评) filings (e.g. 新安建德 3 万吨/年 glyphosate 环评) and industry research reports are the source of the 单耗 ranges above. A full source list is maintained internally.
