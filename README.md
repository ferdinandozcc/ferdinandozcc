## Ferdinando Zanardi

I build the systems leaders use to run a business. Sometimes that's a PMO, sometimes the operating rhythm around a CEO. Either way the goal is the same. Status comes from data instead of opinion, every decision has an owner and a date, and teams spend their time on the work rather than on reporting it.

### What I spend my time on

- **Making delivery visible.** One source of truth that teams feed as part of their normal work, live for the people who decide. If an engineer and a leader can't sit down and talk about the same numbers, the system isn't finished.
- **Forecasts with odds, not promises.** Dates come from what teams actually finish, simulated thousands of times. A leader hears "85% by this date" instead of "we'll try".
- **Turning ambiguity into a decision.** A messy problem becomes a few options with their cost, a recommendation and a decision someone owns. Then the actions are followed until they close.
- **The rhythm around a leader.** Weekly priorities, a one-page brief before the meetings that matter, commitments tracked to closure, and updates that can't quote a number the data doesn't have.
- **Building the AI layer myself.** Claude Code is my pair programmer. My part is the design (what to measure, who decides what, what a person must approve), the data model, the acceptance tests and the review of every change.

### How I work

- Understand the process before automating it. The first question is where the work actually breaks down, not what we can automate.
- Add a process only when it removes a recurring problem, and remove it when it stops doing that.
- Every pilot gets a pass bar before it starts. If it doesn't pass, it doesn't scale, even when the result looks good.
- Bad news travels early and comes with options.
- Metrics describe teams and systems, never individuals.

### A tour

Five repos, two systems. One runs a portfolio, the other runs the office around a CEO.

```
 Jira · GitHub Actions · Jenkins · LaunchDarkly
                  │
                  ▼
   pmo-data-foundation ── forecasts, capacity, early warning, decision memos and a decision log
                  │                         │
                  │                         └── Agents ── 111 task agents, 13 with evals, callable over MCP
                  ▼
   product-ops-cockpit ── the weekly forum: gates, decisions to closure, stakeholder commitments


   ceo-office-toolkit ── a CEO's operating rhythm, investors, opportunities and acquisitions
                  │
                  └── bid-desk ── public tenders read with citations, partners for missing solvency, spend traced after the award
```

| Repo | Open this first | What it shows |
|---|---|---|
| [**pmo-data-foundation**](https://github.com/ferdinandozcc/pmo-data-foundation) · [live](https://ferdinandozcc.github.io/pmo-data-foundation/) | [the week's journal](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/journal.md) | A week run in public as a PMO lead. A daily check warns the owner when a programme slips, a pre-mortem logs the reasons with owners, a memo puts three costed options in front of the forum, and the decision goes into a log with its actions. Claude Code drafts the weekly steering pack, a check blocks any number that isn't in the data, and a person approves it by merging. |
| [**Agents**](https://github.com/ferdinandozcc/Agents) | [`shared/base_agent.py`](https://github.com/ferdinandozcc/Agents/blob/main/shared/base_agent.py) | One tested loop for 111 agents, with retries, prompt caching, sandboxed tools and cost per run. Graders are code, and a prompt change can't merge if its evals regress. |
| [**product-ops-cockpit**](https://github.com/ferdinandozcc/product-ops-cockpit) · [live](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | [the crisis week](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | The governance rhythm. What the forum decides this week, who owns each action, and which customer commitments a slip puts at risk. |
| [**ceo-office-toolkit**](https://github.com/ferdinandozcc/ceo-office-toolkit) · [live](https://ferdinandozcc.github.io/ceo-office-toolkit/) | [Acquisitions](https://ferdinandozcc.github.io/ceo-office-toolkit/#acq) | How a chief of staff runs a CEO's agenda. The company rhythm, meeting briefs, an investor update that is blocked if a number isn't in the metrics, opportunities with go or no-go rules, and acquired companies tracked against their 100-day plan and synergies. |
| [**bid-desk**](https://github.com/ferdinandozcc/bid-desk) · [live](https://ferdinandozcc.github.io/bid-desk/) | [the business case](https://github.com/ferdinandozcc/bid-desk#readme) | A business case with a working MVP for companies that bid for public contracts. Every requirement is quoted with its page, a missing requirement brings partners who have it, and obligations and spend are traced after the award. |

**The rules I build by**, written down as decision records:

- AI writes sentences and code computes numbers. A draft that quotes a figure not in the data doesn't get to a reader ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0002-grounding-check-before-a-human-reads.md)).
- Approval is a merge, so everything published has a reviewer and a timestamp ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0005-human-approval-is-a-merge.md)).
- Delivery metrics describe teams and systems, never individuals ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0004-metrics-never-judge-individuals.md)).

### Elsewhere

I run [Batutina](https://batutina.com), which helps small firms in Spain and Latin America get value from the AI they already pay for. Same rule as above: a pass bar before the pilot, and nothing scales without passing it.

Native English, Spanish and Italian. Based in Madrid. All data in these repos is fictional. The method is the point.
