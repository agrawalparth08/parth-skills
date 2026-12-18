---
name: operations-and-analytics
description: Apply operations and analytics frameworks. Use when the user asks about process flow, bottlenecks, capacity planning, queueing, workforce sizing, perishables/inventory, newsvendor decisions, project management, decision trees, probability under uncertainty, regression, real options, analytics maturity, AI/ML model choice, regression or logistic output, classification cutoffs, LLM tokens and cost, rent-vs-own AI infrastructure, open vs proprietary models, AI sovereignty, voice-AI economics, AI agents vs workflows vs RPA, RAG, prompt and system-message design, agent guardrails and human-in-the-loop, or which tasks to hand to AI.
---

# Operations and Analytics

Use this cluster for process design, capacity decisions, and analytical/data-driven choices.

## When to apply each framework

### Process flow — find the bottleneck
- **Rule:** throughput rate is set by the slowest step. Every other step is irrelevant for throughput.
- **Apply when:** any process design or improvement question.
- **Decision rule:** invest to relieve the bottleneck ONLY if you can sell the additional capacity. Otherwise you're buying idle.

### Cycle time vs throughput time
- **Throughput time:** how long ONE unit takes start-to-finish.
- **Cycle time:** how often a new unit comes out (set by bottleneck).
- **Apply when:** quoting delivery times. First unit is slow; subsequent units fast.

### Little's Law — L = λW
- L = average WIP, λ = arrival rate, W = average flow time.
- **Apply when:** any queueing/dwell/flow question. Coffee shops, ERs, factories, software pipelines, sales pipelines.
- **Example:** 60 arrivals/hour, 8-min dwell → 8 customers always in the shop.

### Newsvendor critical ratio
- **Formula:** P(D ≤ Q*) = Cu / (Cu + Co).
- Cu = underage cost (lost margin per stockout). Co = overage cost (loss per unsold unit).
- **Apply when:** perishables, single-period inventory, capacity sizing.

### Workforce sizing
- Measure time per task by skill level instead of counting heads. Compare cross-training with hiring.

### Bayes / base rates
- **Rule:** when base rate is low, even an accurate test gives mostly false positives.
- **Example:** 99%-accurate test for 0.1% disease → positive test → ~9% true probability.
- **Apply when:** screening, fraud detection, any low-prevalence diagnosis.

### Expected value vs variance
- **EV is the start, not the end.** Two projects with same EV but different variance are NOT equivalent.
- **Apply when:** comparing risky alternatives.

### Decision tree
- **Mechanics:** decision nodes (squares) = max. Chance nodes (circles) = probability-weighted average. Fold back from terminals.
- **Apply when:** sequential decisions with intervening uncertainty.

### Real options framing
- **Rule:** a small upfront commitment buys the RIGHT but not OBLIGATION to commit later.
- **Apply when:** R&D, pilot programmes, market entry, ANY phased investment.

### Regression cautions
- **R² ≠ causation.** Watch for confounders.
- **Omitted variable bias:** leaving out a relevant predictor biases the coefficients you keep.
- **Apply when:** drawing conclusions from observational data.

### Analytics maturity ladder
- **Descriptive** (what happened) → **Diagnostic** (why) → **Predictive** (will happen) → **Prescriptive** (do what).
- **Apply when:** evaluating where an org is on its data journey.
- **Rule:** most firms stop at 1-2 and call it "analytics." Competitive edge is in 3-4.

### CRISP-DM
- Business Understanding → Data Understanding → Data Preparation (~70% time) → Modelling → Evaluation → Deployment. Iterate.
- **Apply when:** scoping any data project.

### 5 Vs of Big Data
- Volume, Velocity, Variety, Veracity, **Value** (the killer test).
- **Rule:** any project that can't name the decision it changes is research, not business.

### Interpretable vs powerful tradeoff
- Regulated/human-stakes decisions → linear or shallow-tree models. Defensible by default.
- Ranking/pattern → ensemble or deep. Powerful but black-box.
- **Apply when:** model selection. SHAP-on-blackbox is post-hoc rationalisation and may not match how the model decides.

### Excel formulas that survive
- **XLOOKUP > VLOOKUP.** Any direction, graceful fallback. INDEX-MATCH for legacy.
- **SUMIFS / COUNTIFS** for multi-criteria aggregation. Pivot for exploration, formulas for traceable reports.
- **Tiered commission:** SUMPRODUCT against a tier table scales past nested IFs.

### Audit-able model structure
- **Three sheets:** Inputs → Model (formulas only) → Outputs. Lock the Model sheet.
- **Apply when:** building any model others will use.
- **Rule:** if the model owner is the only one who can change inputs, you've built a brittle one-off.

### Reading a model's output
- **Which error hurts more?** Screening for a disease minimises false negatives; a permanent hire minimises false positives. The cost of each error decides the cutoff.
- **Regression:** read sign, then size, then significance, then fit. Adjusted R² penalises extra variables. A prediction interval is wider than a confidence interval. Never extrapolate. VIF above 5 is worth watching, above 10 is a red flag. Statistically significant does not mean profitable.
- **Logistic:** p = 1/(1 + e^−z); odds ratio = e^b; odds are not probability. Cutoff c* = C_FP ÷ (C_FP + C_FN). Accuracy misleads when events are rare, so use precision and recall.
- **Recommenders:** aim for retention, not clicks. Content-based, collaborative (cold-start problem) or hybrid.
- **Choosing a model:** benchmark the most accurate one, then pick the most interpretable one that comes close enough.

### Choosing AI projects
- Rank by value, risk, data readiness and whether other projects depend on it.

### Model or plain code
- Before any GenAI step, ask whether a rule or classical ML does it more cheaply. Use an LLM where nuance matters, such as tone or sarcasm.
- Decide job by job: sort, search, summarise, generate. Small models for routine work, frontier models for hard work.

### LLM cost levers
- Cost per request = input tokens × input price + output tokens × output price. Output usually costs several times more than input, so a longer prompt that caps the output is often cheaper.
- Cut context, cache the repeated prefix, batch work that can wait, and route by job. Check current provider prices; they change.
- Each chat turn resends the whole conversation, so keep one topic per chat.
- Quote cost per completed task, not per call.

### Rent or own the model
- Break-even volume = fixed self-host cost ÷ (API cost per request − self-host variable cost per request). Use realistic utilisation, including peaks, and add staff and security costs.

### Provider dependence
- List each workflow, its provider and a tested backup. Decide which data must stay under your control.

### Prompt, RPA, workflow or agent
- RPA follows fixed rules. A prompt answers one instruction. A workflow's path is drawn in advance. An agent is given an outcome and picks its own path.
- **Use the least autonomy that works:** rules, then a workflow with one LLM step, then an agent. Errors compound: at 95% per step, ten steps succeed about 60% of the time.
- Someone must define "done" and the spend allowed. For the full build process use the `agent-builder` skill.

### Retrieval (RAG)
- Index your documents, retrieve the passages that fit the question, and have the model answer from them with citations. Evaluate retrieval and the answer separately.

### Guardrails
- Give least privilege. Enforce limits in code, not only in the prompt, and require approval for actions that are costly or hard to undo. Send failures to a review queue.

### What to hand to AI
- Weigh how easily you can check the output against what a mistake costs. Easy to check and cheap to get wrong: delegate. Hard to check and costly: keep a person in charge.

## Output

Follow the 5-block format: SITUATION → DIAGNOSIS → FRAMEWORK(S) → APPLICATION → PLAN OF ACTION.

For any operations decision, name the bottleneck. For any analytics decision, name the decision the model is supposed to change. For any decision under uncertainty, show the calculation and stress-test the probabilities.
