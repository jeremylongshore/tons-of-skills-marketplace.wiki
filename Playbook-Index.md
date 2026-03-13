# Production Playbooks

Production playbooks provide in-depth, battle-tested guidance for operating Claude Code plugin
infrastructure at scale. Each playbook covers a specific operational domain with real-world
examples, code patterns, and implementation checklists.

These wiki pages are **summaries**. Full playbooks with complete code examples, configuration
files, and step-by-step walkthroughs are available at
[tonsofskills.com](https://tonsofskills.com).

## Playbook Catalog

| # | Title | Category | Read Time | Words |
|---|-------|----------|-----------|-------|
| 01 | [Multi-Agent Rate Limits](Playbook-01-Multi-Agent-Rate-Limits) | Cost | 14 min | 2,800 |
| 02 | [Cost Caps & Budget Management](Playbook-02-Cost-Caps) | Cost | 16 min | 3,200 |
| 03 | [MCP Server Reliability](Playbook-03-MCP-Reliability) | Infrastructure | 18 min | 3,500 |
| 04 | [Ollama Migration Guide](Playbook-04-Ollama-Migration) | Infrastructure | 23 min | 4,500 |
| 05 | [Incident Debugging Playbook](Playbook-05-Incident-Debugging) | Operations | 25 min | 5,000 |
| 06 | [Self-Hosted Stack Setup](Playbook-06-Self-Hosted-Stack) | Infrastructure | 28 min | 5,500 |
| 07 | [Compliance & Audit Guide](Playbook-07-Compliance-Audit) | Security | 30 min | 6,000 |
| 08 | [Team Presets & Workflows](Playbook-08-Team-Presets) | Operations | 25 min | 5,000 |
| 09 | [Cost Attribution System](Playbook-09-Cost-Attribution) | Cost | 28 min | 5,500 |
| 10 | [Progressive Enhancement Patterns](Playbook-10-Progressive-Enhancement) | Operations | 28 min | 5,500 |
| 11 | [Advanced Tool Use](Playbook-11-Advanced-Tool-Use) | AI Architecture | 33 min | 6,500 |

## By Category

### Cost Management

- [01 - Multi-Agent Rate Limits](Playbook-01-Multi-Agent-Rate-Limits) --
  Token bucket algorithms, sliding windows, and backpressure handling
- [02 - Cost Caps & Budgets](Playbook-02-Cost-Caps) --
  Hard budget controls, automatic shutoffs, and team quotas
- [09 - Cost Attribution](Playbook-09-Cost-Attribution) --
  Multi-dimensional cost tracking and chargeback models

### Infrastructure

- [03 - MCP Reliability](Playbook-03-MCP-Reliability) --
  Self-healing MCP servers with circuit breakers and health checks
- [04 - Ollama Migration](Playbook-04-Ollama-Migration) --
  Switch from cloud APIs to self-hosted LLMs with benchmarks
- [06 - Self-Hosted Stack](Playbook-06-Self-Hosted-Stack) --
  Full Docker/Kubernetes production deployment with monitoring

### Operations

- [05 - Incident Debugging](Playbook-05-Incident-Debugging) --
  SEV-1/2/3/4 response protocols, root cause analysis, and postmortems
- [08 - Team Presets](Playbook-08-Team-Presets) --
  Plugin bundles, workflow templates, and automated onboarding
- [10 - Progressive Enhancement](Playbook-10-Progressive-Enhancement) --
  Feature flags, A/B testing, canary deployments, and rollback

### Security

- [07 - Compliance & Audit](Playbook-07-Compliance-Audit) --
  SOC 2, GDPR, HIPAA, and PCI DSS implementation with audit logging

### AI Architecture

- [11 - Advanced Tool Use](Playbook-11-Advanced-Tool-Use) --
  Dynamic tool discovery and programmatic orchestration *(Coming Soon)*

## How to Use These Playbooks

Each playbook summary on this wiki includes:

- **Key Topics** -- 3-6 bullet points covering major sections
- **Summary** -- 3-5 paragraphs distilling the essential concepts and patterns
- **Related Playbooks** -- Cross-references to complementary guides
- **Full Link** -- Direct link to the complete playbook on tonsofskills.com

Playbooks are designed to be read independently, but the related playbooks
links help you navigate between interconnected topics. For example, the
cost management playbooks (01, 02, 09) form a natural progression from
rate limiting through budgeting to full attribution.

---

Full versions of all playbooks with complete code examples are available at
[tonsofskills.com/playbooks](https://tonsofskills.com/playbooks).
