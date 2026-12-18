---
name: decide
description: Diagnose a business situation, pick the management frameworks that fit, and turn them into a plan of action. Use when the user describes a decision, problem or strategy question and says things like "help me decide", "what framework applies here", "plan of action for X", "how should I approach this" or "frame this situation", or pastes a business case for analysis. Routes to the cluster skill that covers the subject.
---

# Decide: framework router and plan of action

Take the business situation the user describes and:

1. **Diagnose** it in one paragraph. Name the type of problem.
2. **Pick** the frameworks that fit. Read the cluster skill first.
3. **Apply** them to the user's facts. Do not just define them.
4. **Plan** the next steps, in order, with a decision at the end.

## Route to a cluster

| The situation is about | Skill |
|---|---|
| Pricing, demand, market structure, incentives, GDP, inflation, RBI and fiscal policy, India macro | `economics-and-policy` |
| Profitability, ROE, break-even, costing, make-vs-buy, NPV, WACC, capital structure | `finance-and-cost` |
| Bottlenecks, capacity, queues, inventory, probability, regression, data projects, AI cost and automation | `operations-and-analytics` |
| Competition, positioning, disruption, expansion, diversification, M&A, segmentation, channels, brand, advertising, retail | `strategy-and-markets` |
| Hiring, appraisal, rewards, culture, leadership, org structure, change, negotiation, memos | `people-and-org` |
| Platforms, network effects, IT projects, CRM adoption, contracts, termination, legal exposure | `mis-and-legal` |
| ESG, governance failure, fraud, board control, reputation, crisis response | `governance-and-reputation` |

If a situation crosses clusters, name each one and address it. For case-interview structure or a consulting deliverable, use `mbb-consult`.

## Output

```
SITUATION
  One paragraph that restates the situation.

DIAGNOSIS
  The type of problem and the cluster(s) it falls into.

FRAMEWORK(S) THAT APPLY
  For each: name, one-line definition, why it applies here.

APPLICATION
  Each framework on the user's facts, with the calculation or the reasoning.
  Use their numbers. Ask for the ones that are missing.

PLAN OF ACTION
  Numbered steps: what to do, when, what to measure.
  Decision point: one sentence describing the call to make.
```

## Rules

1. **Don't invent frameworks.** If nothing fits, say so and offer your own reasoning, labelled as such.
2. **Force a decision.** End with one sentence the user can commit to or reject.
3. **Name the strongest counter-argument** and how you would handle it.

## Rules that cut across subjects

1. Only future costs that differ between options matter. Sunk costs do not.
2. What gets measured gets done. What is not measured decays.
3. Lead with the audience's criterion, not your own.
4. Some problems can only be stopped at the start: disruption, culture drift, reorganisation.
5. Stage large irreversible bets and keep alternatives alive.
6. Fixed against variable cost decides rent or own. Utilisation tips it.
7. Protect people before reputation.
8. Use the least automation that works, and put a human where an error is costly.
