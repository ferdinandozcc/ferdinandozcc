<img src="assets/banner.svg" alt="Ferdinando ZCC. Delivery systems where status comes from data and a person decides." width="100%">

I build the systems leaders use to run a business. The programme that turns AI licences into how teams actually work, a PMO for product and engineering, or the operating rhythm around an executive team. In each case status comes from data, every decision has an owner and a date, and customers hear about a slip before they find it.

**[Portfolio](https://ferdinandozcc.github.io/portfolio/)**, every piece on one page and as a PDF · [en español](https://ferdinandozcc.github.io/portfolio/es/)

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"><img src="assets/stack-light.svg" alt="What I work with. Delivery and governance: Jira, Confluence, ServiceNow, Smartsheet, Power BI, SAFe and Scrum, Monte Carlo forecasting. AI: Claude Code, Anthropic API, MCP, evals with code graders, RAG, n8n. Engineering: Python, GitHub Actions, SQL, Git." width="100%"></picture>

## What I build

### AI adoption, team by team

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/adoption-dark.svg"><img src="assets/adoption-light.svg" alt="A first conversation with each team, a use case scored by value and risk, a pilot against a bar set first, automating and augmenting measured apart because hours saved is only half of it, and then the next team." width="100%"></picture>

Each team finds the use case that matters to it. Work the AI does for you and work it helps you do better are measured apart, because hours saved only describes the first.

- [**circuito-adopcion-ia**](https://github.com/ferdinandozcc/circuito-adopcion-ia) · [live](https://ferdinandozcc.github.io/circuito-adopcion-ia/) The demo is in Spanish and the README is also in English. AI adoption across an agency group's teams, each leaving with a 90-day roadmap and pilots judged against a bar set beforehand.
- [**ai-use-case-portfolio**](https://github.com/ferdinandozcc/ai-use-case-portfolio) · [live](https://ferdinandozcc.github.io/ai-use-case-portfolio/) One shared portfolio of AI use cases for a group in several countries, scored the same way everywhere, with EU AI Act risk tiers.
- [**Agents**](https://github.com/ferdinandozcc/Agents) · [live](https://ferdinandozcc.github.io/Agents/) A library of 111 written procedures a team can pick up for its own work, from a status report to reading a tender. Fourteen are graded by code on every change.
- [**permeable**](https://github.com/ferdinandozcc/permeable) · [live](https://ferdinandozcc.github.io/permeable/) The step before that first conversation. Pick a number the company reports and walk back to the data, the work and the team behind it. Every question nobody has answered is counted and put under the role that can answer it. A model that drafts answers from a team's documents is built, with its cases and a bar set beforehand, and it stays switched off until three runs meet that bar. The companies are fictional, and no session has been held with a real team yet.
- [**Batutina**](https://batutina.com) The same method for small firms in Spain and Latin America.

### AI pilots vs internal and external benchmarks

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/pilot-dark.svg"><img src="assets/pilot-light.svg" alt="The bar is set before any run and doesn't move afterwards. The agent is tried on unseen cases, code decides and the model only reads, the pilot is scaled, fixed or stopped by the bar, and then it runs in shadow mode with a client, where nothing is sent." width="100%"></picture>

An AI pilot is judged against a bar agreed before it starts, on cases it has never seen. Code decides anything that costs money, and the model only reads.

- [**contact-deflection-pilot**](https://github.com/ferdinandozcc/contact-deflection-pilot) · [live](https://ferdinandozcc.github.io/contact-deflection-pilot/) An AI support agent that resolved 50% of unseen tickets against 5% for rules, with zero unsafe answers, and still wasn't scaled because it missed the bar.
- [**Agents**](https://github.com/ferdinandozcc/Agents) · [live](https://ferdinandozcc.github.io/Agents/) Fourteen agents graded by plain code on every change. A copy of the input passes only 46% of the checks, and the live runs are shown as recorded, misses included.
- [**overruled**](https://github.com/ferdinandozcc/overruled) · [live](https://ferdinandozcc.github.io/overruled/) · [results](https://github.com/ferdinandozcc/overruled/blob/main/RESULTS.md) A public test of the checks themselves. 38 small cases show where a check that stops invented figures fails right answers or passes wrong ones. On the live page you make the call on a case, then see what each check did. My own check is the first entry, next to two open tools, and no check caught a right number given to the wrong owner.

### The PMO system

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/pmo-dark.svg"><img src="assets/pmo-light.svg" alt="Jira and GitHub feed a data foundation that forecasts with odds. Agents draft the weekly pack and code checks every number in it. The weekly forum decides with owners, a person approves by merging, and customers are told before they find out." width="100%"></picture>

The foundation computes the numbers, the agents draft and check, and the cockpit is where the forum decides. Nothing is published until a person approves it by merging.

- [**pmo-data-foundation**](https://github.com/ferdinandozcc/pmo-data-foundation) · [live](https://ferdinandozcc.github.io/pmo-data-foundation/) Live Jira in, forecasts and DORA out. Claude Code drafts the weekly steering pack, and merging it publishes to Confluence.
- [**product-ops-cockpit**](https://github.com/ferdinandozcc/product-ops-cockpit) · [live](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) The weekly forum. What it decides, who owns each action, and which customer commitments a slip puts at risk.
- [**Agents**](https://github.com/ferdinandozcc/Agents) · [live](https://ferdinandozcc.github.io/Agents/) One tested loop for 111 agents, with cost per run. A prompt change can't merge if its evals regress.

<details><summary>The week I ran it in public, on a programme that started to slip</summary>

| Step | What happened |
|---|---|
| Signal | A daily check with no model warned the owner the same morning ([workflow](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/.github/workflows/early-warning.yml)) |
| Pre-mortem | Asked in plain language over MCP on live Jira. Three causes logged with owners ([memo](https://github.com/ferdinandozcc/pmo-data-foundation/tree/main/docs/decisions)) |
| Options | Three costed options rerun through the forecast, and a recommendation picked by a rule in code ([code](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/pmo/decision.py)) |
| Decision | Five actions with owners and due dates, overdue ones flagged first ([live](https://ferdinandozcc.github.io/pmo-data-foundation/#decisions)) |
| Customers | A note to each affected customer, checked against the data and approved by the account owner ([notes](https://github.com/ferdinandozcc/pmo-data-foundation/tree/main/docs/customers)) |

</details>

### From a signed contract to go-live

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/contract-dark.svg"><img src="assets/contract-light.svg" alt="A signed contract with scope, dates and fee becomes a plan with owners and dates. Changes go to the person who can decide them, UAT and the go or no-go use gates agreed first and a named person signs off, then hypercare and handover." width="100%"></picture>

More than twenty enterprise integrations taught me this sequence. A contract becomes a plan, every change goes to the person who can decide it, and go-live passes gates agreed before testing starts.

- [**sow-to-delivery**](https://github.com/ferdinandozcc/sow-to-delivery) · [live](https://ferdinandozcc.github.io/sow-to-delivery/) A fixed-fee programme from signed contract to go-live. Changes routed by who can decide them, and margin forecast every week.
- [**release-readiness-cockpit**](https://github.com/ferdinandozcc/release-readiness-cockpit) · [live](https://ferdinandozcc.github.io/release-readiness-cockpit/) Go or no-go by market from criteria agreed before UAT.
- [**carf-implementation-desk**](https://github.com/ferdinandozcc/carf-implementation-desk) · [live](https://ferdinandozcc.github.io/carf-implementation-desk/) Three fictional clients taken from kickoff to their first regulatory filing, with the mapping confirmed by a person.

Also [**ceo-office-toolkit**](https://github.com/ferdinandozcc/ceo-office-toolkit) · [live](https://ferdinandozcc.github.io/ceo-office-toolkit/) for how a chief of staff runs a CEO's agenda, [**bid-desk**](https://github.com/ferdinandozcc/bid-desk) · [live](https://ferdinandozcc.github.io/bid-desk/) for public tenders, and [**agile-delivery-cockpit**](https://github.com/ferdinandozcc/agile-delivery-cockpit) · [live](https://ferdinandozcc.github.io/agile-delivery-cockpit/) for five squads on one page.

## Ready for a real team

Two repos are built to run for a client, not only to demo. [pmo-data-foundation](https://github.com/ferdinandozcc/pmo-data-foundation) has a client file with success and stop criteria agreed up front, an operations ledger with one line per run, and a heartbeat that opens an issue and restarts the job if the morning run is missing. [contact-deflection-pilot](https://github.com/ferdinandozcc/contact-deflection-pilot) adds a shadow mode on a real support inbox. Personal data is removed before the model reads a ticket, every draft is judged against what the team actually did, nothing is sent, and one unsafe draft stops the run.

I drilled both alarms on 20 December, before any client depended on them. The drills found two bugs in the restart, and both are fixed with a test and written up in the [runbook](https://github.com/ferdinandozcc/contact-deflection-pilot/blob/main/docs/production/RUNBOOK.md#drills).

## The rules I build by

Each rule is enforced in code or written down as a decision record, so it can be challenged.

- **AI writes sentences, code computes numbers.** A draft that quotes a figure not in the data never reaches a reader ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0002-grounding-check-before-a-human-reads.md)). One such check, the number reader in Agents, is tested in public with its misses shown ([overruled](https://github.com/ferdinandozcc/overruled)).
- **A person approves, by merging.** Everything published has a reviewer and a timestamp ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0005-human-approval-is-a-merge.md)).
- **Metrics describe teams and systems, never individuals** ([ADR](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/adr/0004-metrics-never-judge-individuals.md)).
- **Nothing ships until CI passes.** Lint, type checks, tests and the number check.
- **Permissions are earned.** An agent gets a costly action only after it proves itself on data it never saw.
- **The coding agent follows the same rules.** Each rule in its `CLAUDE.md` points at the test that enforces it, and a hook stops it from approving anything ([example](https://github.com/ferdinandozcc/bid-desk/blob/main/CLAUDE.md)).

### Three questions every agent repo answers with tests

What can it touch, who is watching it, and how do we stop it. Each repo answers with the names of its own tests, and its README shows them. A cell here is a count of those tests, taken from the file each repo publishes, and it opens the picture that names each test and the file it is in. Where a repo has no test for a question, the cell says so.

<!-- strips:start -->
| Repo | What can it touch? | Who is watching it? | How do we stop it? |
|---|---|---|---|
| [Agents](https://github.com/ferdinandozcc/Agents) | [5 tests](https://github.com/ferdinandozcc/Agents/blob/main/docs/readme/strip-light.svg) | [6 tests](https://github.com/ferdinandozcc/Agents/blob/main/docs/readme/strip-light.svg) | [5 tests](https://github.com/ferdinandozcc/Agents/blob/main/docs/readme/strip-light.svg) |
| [pmo-data-foundation](https://github.com/ferdinandozcc/pmo-data-foundation) | [4 tests](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/readme/strip-light.svg) | [4 tests](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/readme/strip-light.svg) | [1 test](https://github.com/ferdinandozcc/pmo-data-foundation/blob/main/docs/readme/strip-light.svg) |
| [contact-deflection-pilot](https://github.com/ferdinandozcc/contact-deflection-pilot) | [4 tests](https://github.com/ferdinandozcc/contact-deflection-pilot/blob/main/docs/readme/strip-light.svg) | [4 tests](https://github.com/ferdinandozcc/contact-deflection-pilot/blob/main/docs/readme/strip-light.svg) | [3 tests](https://github.com/ferdinandozcc/contact-deflection-pilot/blob/main/docs/readme/strip-light.svg) |
| [carf-implementation-desk](https://github.com/ferdinandozcc/carf-implementation-desk) | [3 tests](https://github.com/ferdinandozcc/carf-implementation-desk/blob/main/docs/readme/strip-light.svg) | [4 tests](https://github.com/ferdinandozcc/carf-implementation-desk/blob/main/docs/readme/strip-light.svg) | not covered yet |
| [circuito-adopcion-ia](https://github.com/ferdinandozcc/circuito-adopcion-ia) | [4 tests](https://github.com/ferdinandozcc/circuito-adopcion-ia/blob/main/leeme/strip-light.svg) | [4 tests](https://github.com/ferdinandozcc/circuito-adopcion-ia/blob/main/leeme/strip-light.svg) | [2 tests](https://github.com/ferdinandozcc/circuito-adopcion-ia/blob/main/leeme/strip-light.svg) |
<!-- strips:end -->

<details><summary><b>What I do</b></summary>

- **Make delivery visible.** One source of truth that teams feed as part of their work, live for the people who decide.
- **Forecast with odds.** Dates come from what teams actually finish, simulated thousands of times. A leader hears "85% by this date", not "we'll try".
- **Turn a slip into a decision.** The owner hears first. If it can't be fixed there, the forum gets costed options and a recommendation, and the decision is tracked until its actions close.
- **Run the rhythm around a leader.** Weekly priorities, a one-page brief before the meetings that matter, and commitments tracked to closure.
- **Get AI adopted, not just rolled out.** Each team finds the use case that matters to it, and each pilot is judged against a bar set before it starts.
- **Build the AI layer myself.** Claude Code writes the code with me. I own the design, the data model, the acceptance tests and the review of every change.

</details>

<details><summary><b>How I work</b></summary>

- Find where the work breaks before automating it.
- Add a process only when it removes a recurring problem, and remove it when it stops doing that.
- Adoption is earned team by team. People change how they work when it fixes a job they already dislike.
- Bad news travels early and comes with options.
- Keep the finding that didn't hold. When a headline fails a fair check, I log it and defend the smaller number.
- Review my own work like a vendor's. Models from other vendors read it cold, and outside reviewers get the data dictionary, not the records.
- Measure what the model adds. Where it makes the same choices as the written policy, run without it.
- Report coverage next to precision. A rule that flags almost nothing can pass every quality gate.

</details>

## Elsewhere

I run [Batutina](https://batutina.com), which helps small firms in Spain and Latin America get value from the AI they already pay for. Nothing scales there without passing the bar agreed before the pilot.

Native English, Spanish and Italian. Based in Madrid. All data in these repos is fictional. The method is the point.

<sub>Every image on this page is drawn by <a href="tools/draw.py">tools/draw.py</a>.</sub>
