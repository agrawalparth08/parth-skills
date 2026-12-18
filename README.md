# parth-skills

These are the Claude Code skills I use for management decisions, consulting, writing, research and building with AI. There are 19, in one plugin.

## Install

Run these in a terminal on any machine that has Claude Code:

```bash
claude plugin marketplace add agrawalparth08/parth-skills
```

```bash
claude plugin install parth-skills@parth-skills
```

Start a new session afterwards. Claude picks a skill when your request fits one. You can also call one by name, for example `/parth-skills:decide`.

To update later:

```bash
claude plugin marketplace update parth-skills
```

```bash
claude plugin update parth-skills@parth-skills
```

## Management decisions

Start with `decide`. Describe the situation and it picks the frameworks, applies them to your facts and ends with a plan.

| Skill | Covers |
|---|---|
| `decide` | Chooses the right framework skill for a business situation |
| `strategy-and-markets` | Competition, disruption, expansion, M&A, marketing, advertising, retail |
| `finance-and-cost` | Financial statements, costing, break-even, NPV, WACC, capital structure |
| `operations-and-analytics` | Bottlenecks, inventory, probability, regression, AI cost and automation |
| `economics-and-policy` | Pricing, incentives, macro policy, the Indian economy |
| `people-and-org` | Hiring, appraisal, leadership, change, negotiation, communication |
| `mis-and-legal` | Platforms, IT projects, contracts |
| `governance-and-reputation` | ESG, governance failures, reputation, crisis response |

The legal and finance skills help you think a problem through. They don't replace a lawyer or an accountant. The contract cases are English law.

## Consulting

| Skill | Use it to |
|---|---|
| `mbb-consult` | Structure a case, build an issue tree, write a recommendation |
| `pitch-deck` | Plan a client pitch, proposal or workshop deck |

## Writing and study

| Skill | Use it to |
|---|---|
| `humanizer` | Remove signs of AI writing from a draft |
| `parth-voice` | Write in my voice. Swap in your own rules if you fork this |
| `study-artifact` | Make a one-file HTML study page or case brief |

## Research and building

| Skill | Use it to |
|---|---|
| `rigorous-research` | Research a question with every claim checked against a source |
| `research-cycle` | Run an experiment from pre-registration through independent review |
| `agent-builder` | Turn a brief into a working, evaluated AI agent |
| `deck-motion` | Design click-driven motion for HTML slides |
| `launch-teaser` | Make a 35 to 50 second product teaser in Remotion |
| `fable-core` | Diagnose an AI coding session that went wrong |

`launch-teaser` needs Node, Remotion, ffmpeg and Python with NumPy. It also uses Playwright for screen captures. `fable-core`, `launch-teaser` and `research-cycle` name current Claude models, so update those names as models change.

## Credits

`humanizer` is by Siqi Chen, copied from [blader/humanizer](https://github.com/blader/humanizer) under its [MIT licence](skills/humanizer/LICENSE). The reading list in `mbb-consult` credits its source in the file. Most frameworks name their author in the skill.

Everything else is under the [MIT licence](LICENSE).
