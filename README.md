## Ferdinando Zanardi

I build the systems leaders use to run a business. Sometimes that's a PMO for a product and engineering organisation, sometimes the operating rhythm around the executive team, sometimes the programme that takes AI from a licence everyone has to the way teams actually work. The goal is the same each time. Status comes from data instead of opinion, every decision has an owner and a date, customers hear about a slip before they find it, and teams spend their time on the work rather than on reporting it.

### What I spend my time on

- **Making delivery visible.** One source of truth that teams feed as part of their normal work, live for the people who decide. If an engineer and a leader can't sit down and talk about the same numbers, the system isn't finished.
- **Forecasts with odds, not promises.** Dates come from what teams actually finish, simulated thousands of times. A leader hears "85% by this date" instead of "we'll try", and the forecast respects dependencies between teams.
- **Turning a slip into a decision.** An early warning goes to the owner first. If it can't be fixed there, the forum gets a few options with their cost and a recommendation, and the decision is logged with its actions until they close.
- **The rhythm around a leader.** Weekly priorities, a one-page brief before the meetings that matter, commitments tracked to closure, and updates that can't quote a number the data doesn't have.
- **Getting AI adopted, not just rolled out.** Each team is a customer with its own work and its own blockers. Teams find the use case that matters to them, what gets automated and what gets done better are measured against different bars, and what teams ask for comes back as the programme's backlog.
- **Building the AI layer myself.** Claude Code is my pair programmer. My part is the design (what to measure, who decides what, what a person must approve), the data model, the acceptance tests and the review of every change.

### How I work

- Understand the process before automating it. The first question is where the work actually breaks down, not what we can automate.
- Add a process only when it removes a recurring problem, and remove it when it stops doing that. Teams keep their playbook, and the PMO adds data, not ceremony.
- Every pilot gets a pass bar before it starts. If it doesn't pass, it doesn't scale, even when the result looks good.
- Adoption is earned team by team. Nobody changes how they work because a programme says so. They change when it fixes a job they already dislike, and when a neighbouring team is seen using it.
- Bad news travels early and comes with options.
- Metrics describe teams and systems, never individuals.
- Keep the finding that didn't hold. A headline that falls apart under a fair check goes into a failure log with what replaced it, and the smaller number is the one I defend.
- Review my own work like a vendor's. A second model reads it cold, and a model from another vendor too; outside reviewers get the data dictionary, not the records. The one that caught my biggest mistake was the one that hadn't seen the work being built.
- Measure what the model adds, and say when it adds nothing. Compare its choices with the written policy on the same cases; where it makes the same decisions, run without it.
- A precision metric needs its coverage next to it. A rule that flags almost nothing can pass every quality gate.

### The PMO system: three repos, one loop

```
 Jira · GitHub Actions · Jenkins · LaunchDarkly
                  │
                  ▼
   pmo-data-foundation ── forecasts, capacity, DORA, early warning, decision memos and a decision log
                  │                         │
                  │                         └── Agents ── 111 task agents, 13 with evals, callable over MCP
                  ▼
   product-ops-cockpit ── the weekly forum: gates, decisions to closure, stakeholder commitments
```

The data foundation computes the numbers, the agents draft and check, and the cockpit is where the forum decides. In one week I ran it end to end in public, one reviewed pull request per step, on a programme that started to slip.

| Step | What happened | Where to see it |
|---|---|---|
| Signal | A daily check, with no model involved, warned the owner the same morning | [Early warning workflow](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/.github/workflows/early-warning.yml) |
| Pre-mortem | Asked in plain language over MCP on live Jira, answered with the evidence, three reasons logged with owners | [Decision memo](https://github.com/ferdinandozcc/pmo-data-foundation/tree/main/docs/decisions) |
| Options | Three costed options, each rerun through the forecast with the customers it moves, and a recommendation picked by a rule in code | [`pmo/decision.py`](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/pmo/decision.py) |
| Decision | Logged with five actions, owners and due dates, overdue ones flagged first | [Decisions tab](https://ferdinandozcc.github.io/pmo-data-foundation/#decisions) |
| Customers | A note to each affected customer, checked against the data and approved by the account owner before sending | [Customer notes](https://github.com/ferdinandozcc/pmo-data-foundation/tree/main/docs/customers) |
| The story | One paragraph a day, in my own words | [Journal](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/journal.md) |

| Repo | Open this first | What it shows |
|---|---|---|
| [**pmo-data-foundation**](https://github.com/ferdinandozcc/pmo-data-foundation) · [live](https://ferdinandozcc.github.io/pmo-data-foundation/) | [`steering-pack.yml`](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/.github/workflows/steering-pack.yml) | Live Jira in, Monte Carlo forecasts and DORA computed. Claude Code drafts the weekly steering pack in GitHub Actions, a check blocks any number that isn't in the data, and a person approves it by merging. Merging publishes to Confluence. |
| [**Agents**](https://github.com/ferdinandozcc/Agents) | [`shared/base_agent.py`](https://github.com/ferdinandozcc/Agents/blob/main/shared/base_agent.py) | One tested loop for 111 agents, with retries, prompt caching, sandboxed tools and cost per run. Graders are code, and a prompt change can't merge if its evals regress. |
| [**product-ops-cockpit**](https://github.com/ferdinandozcc/product-ops-cockpit) · [live](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | [the crisis week](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | The governance rhythm. What the forum decides this week, who owns each action, and which customer commitments a slip puts at risk. |

### The office around a leader: two repos

| Repo | Open this first | What it shows |
|---|---|---|
| [**ceo-office-toolkit**](https://github.com/ferdinandozcc/ceo-office-toolkit) · [live](https://ferdinandozcc.github.io/ceo-office-toolkit/) | [Overview](https://ferdinandozcc.github.io/ceo-office-toolkit/) | How a chief of staff runs a CEO's agenda. The company rhythm and OKRs, meeting briefs, an investor update that is blocked if a number isn't in the metrics, a strategic project from market sizing to a decision paper, and acquired companies tracked against their 100-day plan and synergies. |
| [**bid-desk**](https://github.com/ferdinandozcc/bid-desk) · [live](https://ferdinandozcc.github.io/bid-desk/) | [the business case](https://github.com/ferdinandozcc/bid-desk#readme) | A business case with a working MVP for companies that bid for public contracts. Every requirement is quoted with its page, a missing requirement brings partners who have it, and obligations and spend are traced after the award. |

### AI adoption across teams: one repo

| Repo | Open this first | What it shows |
|---|---|---|
| [**circuito-adopcion-ia**](https://github.com/ferdinandozcc/circuito-adopcion-ia) · [live](https://ferdinandozcc.github.io/circuito-adopcion-ia/) | [the live demo](https://ferdinandozcc.github.io/circuito-adopcion-ia/) | In Spanish. How I would run AI adoption across the teams of an agency group. A scripted assistant holds the first conversation with each team, so a small expert unit can reach all of them, and every conversation leaves a record of what that team needs. A team works out where AI helps in its own work and leaves with a 90-day roadmap. The programme lead sees adoption by team, pilots judged against a bar fixed beforehand, whole processes before and after a redesign, and what teams are asking for. Automation is counted in discounted hours. Work that gets better is judged by blind comparison and never priced in euros. |

### The rules I build by

Written down as decision records, so they can be challenged:

- AI writes sentences and code computes numbers. A draft that quotes a figure not in the data doesn't get to a reader ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0002-grounding-check-before-a-human-reads.md)).
- Approval is a merge, so everything published has a reviewer and a timestamp ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0005-human-approval-is-a-merge.md)).
- Delivery metrics describe teams and systems, never individuals ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0004-metrics-never-judge-individuals.md)).
- A change ships only when lint, type checks, tests and the grounding check all pass in CI.
- Costly permissions are earned on data the agent never saw, and kill gates are computed by code, not written in a slide.
- The coding agent follows the same rules as the agents it builds. Each rule in its `CLAUDE.md` points at the test that enforces it, and a hook stops it from approving anything or editing the gates ([example](https://github.com/ferdinandozcc/bid-desk/blob/main/CLAUDE.md)).

### Elsewhere

I run [Batutina](https://batutina.com), which helps small firms in Spain and Latin America get value from the AI they already pay for. Same rule as above: a pass bar before the pilot, and nothing scales without passing it.

Native English, Spanish and Italian. Based in Madrid. All data in these repos is fictional. The method is the point.
