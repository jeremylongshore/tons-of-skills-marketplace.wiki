# Playbook 02: Cost Caps & Budget Management
> Cost | 16 min read | 3,200 words

Hard budget controls for AI spending. Real-time spend tracking, automatic shutoffs,
team quotas, and financial safeguards to prevent runaway costs.

## Key Topics

- Anthropic Claude pricing by model (Sonnet, Haiku, Opus) with per-token rates
- Real-time token counting and cost tracking implementation
- Budget enforcement: hard caps, tiered budgets by priority, per-user quotas
- Cost optimization: model selection, context window optimization, caching, batching
- ROI analysis and break-even calculations for AI workflows
- Team-level cost attribution and monthly reporting

## Summary

API costs can spiral quickly when running multi-agent workflows at scale. A single
code review session can range from $0.0075 for a small file to $0.75 for a full
repository using Claude 3.5 Sonnet. Hidden cost drivers compound this problem -- a
multi-agent workflow with 5 agents processing a 250K-token codebase costs $4.05 per
run, reaching $1,215/month with 10 daily runs. The playbook provides a `CostTracker`
class that monitors every API call against a per-model pricing table, tracking input
cost, output cost, total cost, and averages per request.

Budget enforcement strategies range from simple hard daily caps with automatic shutoff
(halting all operations when a $50/day limit is reached, with 80% capacity warnings) to
tiered budgets that allocate different limits by priority level -- Critical operations
get $100/day, High gets $50/day, Medium gets $20/day, and Low gets $5/day. Per-user
quota management tracks individual team member spending against configurable limits,
providing real-time visibility into spend percentages and remaining budgets.

Four optimization strategies deliver significant savings. Intelligent model selection
switches simple tasks from Sonnet to Haiku for 73% cost savings ($990/month on 1,000
daily tasks). Context window optimization sends only relevant files instead of entire
codebases, cutting per-call costs from $0.30 to $0.045 (85% reduction). Response
caching with a 1-hour TTL and 30% hit rate saves $40.50/month. Batch processing
combines 10 individual file reviews into a single API call for 90% reduction.

A production example reviews 258 plugins for security issues within a $10 budget by
combining Haiku model selection with 50% cache hits, completing all plugins for just
$1.55 instead of $11.61. ROI analysis demonstrates that automated code review returns
69,900% ROI when accounting for 30 minutes of developer time saved and 3 bugs caught
per run. The break-even table shows every workflow -- code review, test generation,
documentation, bug triage -- pays for itself in the first run.

## Related Playbooks

- [Multi-Agent Rate Limits](Playbook-01-Multi-Agent-Rate-Limits)
- [Cost Attribution System](Playbook-09-Cost-Attribution)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/02-cost-caps)
