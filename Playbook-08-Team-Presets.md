# Playbook 08: Team Presets & Workflows
> Operations | 25 min read | 5,000 words

Team standardization and collaboration. Plugin bundles, workflow templates, automated
onboarding, and multi-layer configuration hierarchy (org/team/project/individual).

## Key Topics

- Configuration hierarchy: organization, team, project, and individual layers
- Plugin bundles: pre-built packs for backend, frontend, and DevOps teams
- Workflow templates: code review, hotfix, and feature development processes
- Onboarding automation: shell scripts and interactive CLI for new team members
- Configuration management: centralized Git repository with bidirectional sync
- Collaborative development: AI pair programming and automated code review scoring

## Summary

Standardizing Claude Code configurations across engineering teams accelerates onboarding,
ensures consistency, and enables collaborative development. The configuration strategy
uses four layers with clear precedence: organization (security policies, approved plugins,
compliance settings), team (shared workflows, coding standards), project (dependencies,
custom agents, specific tools), and individual (personal preferences, API keys, editor
settings). A comprehensive team configuration file in `.claude/team-config.json` covers
required, recommended, and forbidden plugins, available workflows, coding and security
standards, and onboarding steps with documentation links.

Three pre-built plugin bundles serve different team profiles. Backend engineering includes
6 plugins (code-reviewer, test-automator, database-optimizer, security-auditor,
api-documenter, performance-engineer) paired with skills for TypeScript, Node.js,
PostgreSQL, and REST API design. Frontend engineering includes 4 plugins focused on
UI validation, frontend security, and SEO with skills for React, CSS architecture,
accessibility, and responsive design. DevOps includes 5 plugins covering cloud
architecture, Kubernetes, Terraform, observability, and deployment with matching
operational skills. A bundle installation script parses the JSON pack file and installs
each plugin.

Workflow templates define repeatable processes with specific triggers, steps, and success
criteria. The code review workflow runs pre-review analysis (linter, tests, type checking),
automated code review with security and performance scans, generates a severity-categorized
report, and submits for human review. The hotfix workflow specifies different approval
requirements by severity (SEV-1: single on-call approver, SEV-2: two approvers, SEV-3:
standard review) with automatic rollback if error rate exceeds 5%. The feature development
workflow spans 6 phases over 6-10 days, from requirements gathering through deployment,
each with specific deliverables, assigned AI agents, and approval gates.

Onboarding automation provides both a shell script and an interactive CLI. The script
installs Claude Code, copies team configuration, installs the team plugin bundle, sets up
Git hooks, installs the Beads task tracker, clones team repositories, and generates a
personalized welcome document with next steps, quick commands, and team contacts. The
interactive CLI guides new members through team and role selection and project assignment
before running the same setup steps.

Configuration management uses a centralized Git repository (`team-configs/`) organized by
team, with sync tooling that pulls team configs to local machines and pushes local changes
back upstream. The automated code review system runs parallel security, performance, and
style checks, calculates a composite score factoring in issue severity and test coverage,
and auto-approves PRs scoring 85+ with no critical issues.

## Related Playbooks

- [Cost Caps & Budget Management](Playbook-02-Cost-Caps)
- [Compliance & Audit Guide](Playbook-07-Compliance-Audit)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/08-team-presets)
