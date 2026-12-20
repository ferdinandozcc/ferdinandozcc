## Ferdinando ZCC

I build the systems leaders use to run a business. A PMO for product and engineering, the operating rhythm around an executive team, or the programme that turns AI licences into how teams actually work. In each case status comes from data, every decision has an owner and a date, and customers hear about a slip before they find it.

**[Portfolio](https://ferdinandozcc.github.io/portfolio/)**, every piece on one page and as a PDF · [en español](https://ferdinandozcc.github.io/portfolio/es/)

### What I do

- **Make delivery visible.** One source of truth that teams feed as part of their work, live for the people who decide.
- **Forecast with odds.** Dates come from what teams actually finish, simulated thousands of times. A leader hears "85% by this date", not "we'll try".
- **Turn a slip into a decision.** The owner hears first. If it can't be fixed there, the forum gets costed options and a recommendation, and the decision is tracked until its actions close.
- **Run the rhythm around a leader.** Weekly priorities, a one-page brief before the meetings that matter, and commitments tracked to closure.
- **Get AI adopted, not just rolled out.** Each team finds the use case that matters to it, and each pilot is judged against a bar set before it starts.
- **Build the AI layer myself.** Claude Code writes the code with me. I own the design, the data model, the acceptance tests and the review of every change.

### The rules I build by

Each rule is enforced in code or written down as a decision record, so it can be challenged.

- **AI writes sentences, code computes numbers.** A draft that quotes a figure not in the data never reaches a reader ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0002-grounding-check-before-a-human-reads.md)).
- **A person approves, by merging.** Everything published has a reviewer and a timestamp ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0005-human-approval-is-a-merge.md)).
- **Metrics describe teams and systems, never individuals** ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0004-metrics-never-judge-individuals.md)).
- **Nothing ships until CI passes.** Lint, type checks, tests and the number check.
- **Permissions are earned.** An agent gets a costly action only after it proves itself on data it never saw.
- **The coding agent follows the same rules.** Each rule in its `CLAUDE.md` points at the test that enforces it, and a hook stops it from approving anything ([example](https://github.com/ferdinandozcc/bid-desk/blob/main/CLAUDE.md)).

### How I work

- Find where the work breaks before automating it.
- Add a process only when it removes a recurring problem, and remove it when it stops doing that.
- Adoption is earned team by team. People change how they work when it fixes a job they already dislike.
- Bad news travels early and comes with options.
- Keep the finding that didn't hold. When a headline fails a fair check, I log it and defend the smaller number.
- Review my own work like a vendor's. Models from other vendors read it cold, and outside reviewers get the data dictionary, not the records.
- Measure what the model adds. Where it makes the same choices as the written policy, run without it.
- Report coverage next to precision. A rule that flags almost nothing can pass every quality gate.

### The PMO system

```
 Jira · GitHub Actions · Jenkins · LaunchDarkly
                  │
                  ▼
   pmo-data-foundation ── forecasts, capacity, DORA, early warning, decision log
                  │                         │
                  │                         └── Agents ── 111 task agents, 13 with evals, callable over MCP
                  ▼
   product-ops-cockpit ── the weekly forum, decisions to closure, stakeholder commitments
```

The foundation computes the numbers, the agents draft and check, and the cockpit is where the forum decides. I ran it end to end for one week in public, on a programme that started to slip.

| Step | What happened |
|---|---|
| Signal | A daily check with no model warned the owner the same morning ([workflow](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/.github/workflows/early-warning.yml)) |
| Pre-mortem | Asked in plain language over MCP on live Jira. Three causes logged with owners ([memo](https://github.com/ferdinandozcc/pmo-data-foundation/tree/main/docs/decisions)) |
| Options | Three costed options rerun through the forecast, and a recommendation picked by a rule in code ([code](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/pmo/decision.py)) |
| Decision | Five actions with owners and due dates, overdue ones flagged first ([live](https://ferdinandozcc.github.io/pmo-data-foundation/#decisions)) |
| Customers | A note to each affected customer, checked against the data and approved by the account owner ([notes](https://github.com/ferdinandozcc/pmo-data-foundation/tree/main/docs/customers)) |

### Ready for a real team

Two repos are built to run for a client, not only to demo. [pmo-data-foundation](https://github.com/ferdinandozcc/pmo-data-foundation) has a client file with success and stop criteria agreed up front, an operations ledger with one line per run, and a heartbeat that opens an issue and restarts the job if the morning run is missing. [contact-deflection-pilot](https://github.com/ferdinandozcc/contact-deflection-pilot) adds a shadow mode on a real support inbox. Personal data is removed before the model reads a ticket, every draft is judged against what the team actually did, nothing is sent, and one unsafe draft stops the run.

I drilled both alarms on 20 December, before any client depended on them. The drills found two bugs in the restart, and both are fixed with a test and written up in the [runbook](https://github.com/ferdinandozcc/contact-deflection-pilot/blob/main/docs/production/RUNBOOK.md#drills).

### Repos

| Repo | What it shows |
|---|---|
| [**pmo-data-foundation**](https://github.com/ferdinandozcc/pmo-data-foundation) · [live](https://ferdinandozcc.github.io/pmo-data-foundation/) | Live Jira in, forecasts and DORA out. Claude Code drafts the weekly steering pack, and merging it publishes to Confluence. |
| [**Agents**](https://github.com/ferdinandozcc/Agents) · [live](https://ferdinandozcc.github.io/Agents/) | One tested loop for 111 agents, with cost per run. A prompt change can't merge if its evals regress, and a copy of the input passes only 42% of the checks. |
| [**contact-deflection-pilot**](https://github.com/ferdinandozcc/contact-deflection-pilot) · [live](https://ferdinandozcc.github.io/contact-deflection-pilot/) | An AI support agent judged against a bar set before it started. It resolved 50% of unseen tickets against 5% for rules, with zero unsafe answers, and still wasn't scaled because it missed the bar. |
| [**product-ops-cockpit**](https://github.com/ferdinandozcc/product-ops-cockpit) · [live](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | The weekly forum. What it decides, who owns each action, and which customer commitments a slip puts at risk. |
| [**sow-to-delivery**](https://github.com/ferdinandozcc/sow-to-delivery) · [live](https://ferdinandozcc.github.io/sow-to-delivery/) | A fixed-fee programme from signed contract to go-live. Changes routed by who can decide them, and margin forecast every week. |
| [**ceo-office-toolkit**](https://github.com/ferdinandozcc/ceo-office-toolkit) · [live](https://ferdinandozcc.github.io/ceo-office-toolkit/) | How a chief of staff runs a CEO's agenda. OKRs, meeting briefs, an investor update that can't quote a number not in the metrics, and acquisitions tracked against their 100-day plan. |
| [**bid-desk**](https://github.com/ferdinandozcc/bid-desk) · [live](https://ferdinandozcc.github.io/bid-desk/) | A business case and working MVP for companies that bid for public contracts. Every requirement quoted with its page. |
| [**circuito-adopcion-ia**](https://github.com/ferdinandozcc/circuito-adopcion-ia) · [live](https://ferdinandozcc.github.io/circuito-adopcion-ia/) | In Spanish. AI adoption across an agency group's teams, each leaving with a 90-day roadmap and pilots judged against a bar set beforehand. |

More demos: [release-readiness-cockpit](https://ferdinandozcc.github.io/release-readiness-cockpit/) · [ai-use-case-portfolio](https://ferdinandozcc.github.io/ai-use-case-portfolio/) · [carf-implementation-desk](https://ferdinandozcc.github.io/carf-implementation-desk/) · [agile-delivery-cockpit](https://ferdinandozcc.github.io/agile-delivery-cockpit/)

### Elsewhere

I run [Batutina](https://batutina.com), which helps small firms in Spain and Latin America get value from the AI they already pay for. Nothing scales there without passing the bar agreed before the pilot.

Native English, Spanish and Italian. Based in Madrid. All data in these repos is fictional. The method is the point.
