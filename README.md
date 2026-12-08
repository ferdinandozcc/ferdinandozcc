## Ferdinando Zanardi · PMO and product delivery

I run delivery between technology and product. Most recently I ran the PMO at Pearson for three and a half years, and before that I was chief of staff at Arbor, a fintech. The work I care about is making delivery data visible to the people who decide, so status stops being an opinion.

This year I've been building the AI layer of a PMO in the open, with Claude Code as my pair programmer. My part is the design (what to measure, who decides what, what a person must approve), the data model, the acceptance tests and the review of every change.

### Start here: a 5-minute tour for engineering leaders

The three repos are one system.

```
 Jira · GitHub Actions · Jenkins · LaunchDarkly
                  │
                  ▼
   pmo-data-foundation ── forecasts, DORA, capacity, a steering pack AI drafts and a gate checks
                  │                         │
                  │                         └── Agents ── 108 task agents; the 10 with evals are callable over MCP
                  ▼
   product-ops-cockpit ── the weekly forum on top: gates, decisions to closure, stakeholder commitments
```

| Repo | Open this first | What it shows |
|---|---|---|
| [**pmo-data-foundation**](https://github.com/ferdinandozcc/pmo-data-foundation) · [live](https://ferdinandozcc.github.io/pmo-data-foundation/) | [`steering-pack.yml`](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/.github/workflows/steering-pack.yml) | Live Jira in, Monte Carlo forecasts and DORA computed, Claude Code drafts the steering pack in GitHub Actions, a check blocks any number that isn't in the data, and a pull request waits for a human. Merging publishes to Confluence. |
| [**Agents**](https://github.com/ferdinandozcc/Agents) | [`shared/base_agent.py`](https://github.com/ferdinandozcc/Agents/blob/main/shared/base_agent.py) | One tested loop for 108 agents: retries, prompt caching, sandboxed tools, cost per run. Graders are code, and a prompt change can't merge if its evals regress. |
| [**product-ops-cockpit**](https://github.com/ferdinandozcc/product-ops-cockpit) · [live](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | [the crisis week](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | The governance rhythm: what the forum decides this week, who owns each action, and which customer commitments a slip puts at risk. |

**The rules I build by**, written down as decision records:

- AI writes sentences and code computes numbers. A draft that quotes a figure not in the data doesn't get to a reader ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0002-grounding-check-before-a-human-reads.md)).
- Approval is a merge, so every published pack has a reviewer and a timestamp ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0005-human-approval-is-a-merge.md)).
- Delivery metrics describe teams and systems, never individuals ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0004-metrics-never-judge-individuals.md)).
- Understand the process before automating it. The first question is where the work actually breaks down, not what we can automate.

All data in these repos is fictional. The method is the point.
