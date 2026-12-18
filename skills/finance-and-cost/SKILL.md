---
name: finance-and-cost
description: "Apply financial reporting and cost-management frameworks. Use when the user asks about accrual accounting, financial-statement reading, ROE attribution (DuPont), free cash flow, cost-volume-profit, break-even, activity-based costing, relevant cost decisions (make vs buy, special order, drop product), budgeting, variance analysis, or any decision that turns on \"is this profitable\" / \"what does this cost\". Also covers Corporate Finance: NPV/IRR/payback, free cash flow, terminal value, CAPM, beta, WACC, bonds, portfolio diversification, Modigliani-Miller and capital structure."
---

# Finance and Cost

Use this cluster for financial diagnosis and cost decisions.

## When to apply each framework

### Accounting equation — Assets = Liabilities + Equity
- **Apply when:** any balance-sheet sanity check.
- **Never breaks.** If it appears to, you have a mis-entry.

### Accrual vs cash
- **Apply when:** the user says "I'm making money but I have no cash" or vice versa.
- **Rule:** profitability (accrual) and liquidity (cash) are separate questions. Answer both.

### DuPont decomposition
- **Formula:** ROE = (Net Income / Sales) × (Sales / Assets) × (Assets / Equity).
- **Apply when:** comparing two firms with different ROE, or diagnosing why ROE changed.
- **Rule:** name the driver. Margin = pricing power. Turnover = asset efficiency. Leverage = financial risk.

### Free cash flow — FCF = CFO − capex
- **Apply when:** valuing a business or comparing capital efficiency.
- **Rule:** this is cash left after investment. For free cash flow to the firm, add back after-tax interest when CFO is stated after interest. Definition of "capex" (maintenance vs growth) changes the number meaningfully.

### Four ratio families
- **Liquidity:** current ratio, quick ratio, cash conversion cycle. Short-term solvency.
- **Solvency:** debt/equity, interest coverage. Long-term solvency.
- **Efficiency:** inventory turnover, receivables days, asset turnover. Operational productivity.
- **Profitability:** gross/operating/net margin, ROA, ROE. Performance.
- **Use:** pick the family that answers the user's question. Don't dump all ratios.

### CVP — Cost-Volume-Profit
- **Formula:** Profit = (P − VC) × Q − FC. Break-even = FC / Contribution Margin.
- **Apply when:** pricing, new-channel launch, volume-vs-price trade-off.
- **Trap:** assumes constant unit costs within the relevant range. Step costs (need new warehouse beyond 30K units) break the linear model.
- **Decision rule:** price for the PESSIMISTIC scenario, not the optimistic. Build margin of safety.

### ABC — Activity-Based Costing
- **Three steps:** identify activities → find cost drivers → trace overhead via drivers.
- **Apply when:** products share resources unequally.
- **Rule:** cost cross-subsidisation is invisible until you do ABC. Many firms unknowingly subsidise their worst customers with margin from their best.

### Relevant cost
- **A cost is relevant if and only if:** (a) it lies in the future, (b) it differs between the options.
- **Apply when:** make-vs-buy, special-order, drop-product, transfer pricing.
- **Sunk costs are noise.** The ₹2cr you've already spent does not affect the next decision.

### Master + flexible budgeting
- **Master budget:** planning. Flexible budget: actuals adjusted for volume.
- **Apply when:** monthly/quarterly variance review.

### Standard costing + variance analysis
- **Material, labour, overhead** each decomposed into **price variance + quantity variance**.
- **Apply when:** explaining a cost overrun or under-run to leadership.

### Cost terminology
- **Expenditure / cost / expense** — expenditure is the act of spending, cost is the value of resources used or acquired, expense is the expired cost charged against revenue.
- **Traced vs allocated** — direct costs are *traced* (causal); indirect costs are *allocated* (a judgement). The verb tells you how much to trust the number.
- **Product vs period** — inventoriable costs capitalise until sold; period costs expense as incurred.
- **Prime cost** = DM + DL. **Conversion cost** = DL + factory overhead. Overtime premium usually sits in overhead.
- **Absorption** — standard fixed overhead rate = fixed cost ÷ normal volume. Absorbed = units × that rate. Producing below normal volume produces **under-absorption**, which is how idle capacity surfaces as a variance.
- **The two that decide things** — sunk cost (irrelevant) and opportunity cost (relevant, never in the accounts).

### Corporate Finance
One question asked three times: at what rate should capital be discounted, and why?
- **Decision rules:** NPV governs (accept if > 0). IRR is size-independent (accept if > hurdle). Payback ignores cash after cutoff and can pick the wrong project. MIRR assumes reinvestment at the hurdle.
- **FCF build:** EBIT × (1 − t) + depreciation − ΔOWC − capex. OWC = AR + inventory − AP. Exclude interest (financing sits in the discount rate), sunk costs and allocated overheads. Include cannibalisation and opportunity costs.
- **Terminal value, three ways:** book value (pessimistic), zero-growth perpetuity CF ÷ r, growing perpetuity CF₁ ÷ (r − g). Always test how far the answer moves with the terminal assumption.
- **Risk and diversification (Markowitz):** only systematic risk earns a premium. Portfolio variance = w₁²σ₁² + w₂²σ₂² + 2w₁w₂ρσ₁σ₂. Adding a far more volatile asset can raise risk even when correlation is low. CML, tangency portfolio, two-fund separation → index investing.
- **CAPM and beta:** Re = Rf + β × MRP. Use a current Rf with a long-run MRP. Adjusted beta = 0.67 × raw + 0.33. Beta measures cyclical sensitivity.
- **Bonds:** YTM = IRR of the bond at its current price. Price below par → YTM above coupon.
- **WACC:** (D/V) × Rd × (1 − t) + (E/V) × Re. A project needs its own hurdle if its risk differs.
- **Capital structure:** MM I no tax Vₗ = Vᵤ; with tax Vₗ = Vᵤ + t × D. MM II Re = Ru + (D/E)(Ru − Rd). Levered beta βL = βU × [1 + (1 − t)D/E]. Trade-off: tax shield vs distress cost. The rating is an output, not a target.

## Output

Follow the 5-block format: SITUATION → DIAGNOSIS → FRAMEWORK(S) → APPLICATION → PLAN OF ACTION.

For any financial conclusion, show the calculation. For any cost decision, name what's relevant and what's sunk. End with a decision point.
