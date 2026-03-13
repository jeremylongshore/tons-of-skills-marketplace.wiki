# Playbook 09: Cost Attribution System
> Cost | 28 min read | 5,500 words

Multi-dimensional cost tracking (team/project/user/workflow). Automatic tagging,
chargeback models, budget enforcement, and usage analytics for AI operations.

## Key Topics

- Cost attribution dimensions: team, project, user, workflow, environment, region, cost center
- Automatic cost tagging with PostgreSQL, InfluxDB, and CSV export storage options
- Budget management: multi-entity enforcement with alerts at 50%, 80%, and 90% utilization
- Chargeback models: direct pay-per-use, allocated proportional budgets, tiered volume pricing
- Usage analytics: monthly reports with top projects, top users, and daily cost trends
- Cost optimization: automated recommendations for model selection, caching, and batching

## Summary

Tracking AI infrastructure costs by team, project, user, and workflow enables accurate
chargeback, budget management, and cost optimization. The attribution system uses a
hierarchical model that rolls up from individual API calls through six levels: a single
API call at $0.015 aggregates into a code-review workflow ($0.045 for 3 calls), a
user's daily spend ($2.50), a project total ($75/day), a team budget ($300/day), and
a cost center allocation ($1,200/day). Each attribution record captures primary
dimensions (team, project, user, workflow), secondary dimensions (environment, region,
cost center), and cost details (provider, model, input/output token counts, USD amount).

The automatic cost tagging implementation intercepts every API call, calculates cost
from token usage and model-specific pricing ($3/1M input, $15/1M output for Sonnet),
resolves the cost center from a team mapping, and persists the attribution record.
Three storage options serve different needs: PostgreSQL for relational queries and
joins across dimensions, InfluxDB for time-series metrics with tag-based filtering
and grafana integration, and CSV append for billing system integration and spreadsheet
analysis. Each record includes a millisecond-precision timestamp for trend analysis.

Budget management supports daily, weekly, and monthly periods scoped to teams, projects,
or individual users. Budgets are configured with a hard limit and configurable alert
thresholds (default: 50%, 80%, 90%). When enforcement is enabled, the system checks
remaining budget before every API call and blocks requests that would exceed the limit,
throwing a descriptive error with current spend and limit. Budget period boundaries are
calculated automatically (day start, week start on Sunday, month start on the 1st).

Three chargeback models serve different organizational needs. Direct chargeback bills
actual API costs plus a configurable markup (default 20%) for infrastructure overhead.
Allocated chargeback distributes a total budget proportionally based on each team's
historical usage share. Tiered pricing provides volume discounts at configurable
thresholds -- the default tiers charge $15/M tokens for the first million, $12/M for
1M-10M, and $10/M above 10M.

The usage analytics engine generates monthly reports covering total cost, total tokens,
average cost per request, top 10 projects and users by spend, and daily cost trends
sorted chronologically. A cost optimization engine analyzes usage patterns and generates
ranked recommendations: switching simple prompts from Sonnet to Haiku (flagged when
50%+ of short prompts use Sonnet), implementing Redis caching for duplicate prompts,
and batching sequential requests within 1-second windows. Each recommendation includes
category, description, estimated monthly savings, implementation effort (low/medium/high),
and a specific implementation instruction.

## Related Playbooks

- [Cost Caps & Budget Management](Playbook-02-Cost-Caps)
- [Team Presets & Workflows](Playbook-08-Team-Presets)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/09-cost-attribution)
