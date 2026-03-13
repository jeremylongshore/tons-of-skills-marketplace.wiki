# Skill Inventory

Claude Code skills are markdown files (SKILL.md) that Claude loads as persistent context, giving it specialized domain expertise and tool access.

- **Global skills** — installed at `~/.claude/skills/` and available in every project
- **Plugin-embedded skills** — bundled with plugins in this repo (1,900+ skills)

Browse skills online: [https://tonsofskills.com/skills](https://tonsofskills.com/skills)

## Global Skills

The following 29 skills are installed globally from `~/.claude/skills/`.

| Skill | Version | Description | Allowed Tools (excerpt) |
| --- | --- | --- | --- |
| `airtable` | — |  |  |
| `appaudit` | — | Operator-grade system analysis for DevOps onboarding. Use when auditing a new co | Read,Bash,Glob,Grep,Write |
| `audit-tests` | 5.0.0 | Test orchestration, quality audit, and auto-remediation across any language. Mak | Read, Write, Edit, Glob, Grep, Bash(find:*), Bash(pnpm:*), B… |
| `beads` | 3.0.0 | Universal beads session initialization, auto-update, and context recovery. Use w | Read,Write,Edit,Bash(bd:*,git:*,curl:*,pkill:*,echo:*,grep:*… |
| `bounty` | 2.0.0 | Bounty hunting command center with EV scoring, competition monitoring, evidence | Read,Write,Edit,Bash(bounty:*,gh:*,git:*),Glob,Grep,AskUserQ… |
| `branch-protection` | 1.0.0 | Manage GitHub branch protection rules via API. Temporarily disable for automated | Bash(gh:*,git:*,source:*,chmod:*),Read,Write |
| `braves-booth` | — | Governs all development on the Braves Booth Intelligence dashboard — a real-time | Read, Write, Edit, Glob, Grep, Bash(python:*), Bash(npm:*),… |
| `contacts` | — |  |  |
| `doc-filing` | 4.3.0 | Document Filing System v4.3 - Universal document organization with chronological | Read,Write,Edit,Glob,Grep,Bash(ls:*),Bash(mkdir:*),Bash(mv:*… |
| `email` | 3.0.0 | Interactive email command center for Gmail. Send, search, organize inbox, create | Read,Write,Edit,Glob,Grep,Bash(node:*),Bash(python*:*),Bash(… |
| `frontend-slides` | — | Create stunning, animation-rich HTML presentations from scratch or by converting |  |
| `idea-validator` | — | Validates product ideas against the tonsofskills.com and claude-code-plugins eco | Read,Glob,Grep |
| `irsb` | — | IRSB Ecosystem Navigator - Quick navigation and context for IRSB development |  |
| `landing-page-architect` | — | Make sure to use this skill whenever designing, building, or optimizing landing | Read,Write,Edit,Glob,Grep,WebFetch,AskUserQuestion |
| `pr-review` | — | Orchestrates a multi-AI PR review pipeline for large open-source repositories. M | Read,Write,Edit,Bash(gh:*,git:*,curl:*,jq:*,sleep:*,base64:*… |
| `product-researcher` | — | Competitive intelligence and product analysis for the claude-code-plugins repo a | Read,Glob,Grep,WebSearch,WebFetch,Bash(wc:*),Bash(jq:*) |
| `release` | 2.1.0 | Production-grade release engineering with full repository audit, documentation s | Read,Write,Edit,Bash,Glob,Grep,AskUserQuestion |
| `repo-blueprint` | — | Scaffold a complete plugin and skills repository for any business with MCP serve | Read,Write,Edit,Bash(mkdir:*),Bash(gh:*),Bash(git:*),Bash(ls… |
| `repo-sweep` | 2.0.0 | Fast repository housekeeping: audit PRs, branches, security scan, merge approved | Read,Bash(gh:*,git:*,npm:*,echo:*),Glob,Grep,AskUserQuestion |
| `sitrep` | — | On-demand situational assessment — reviews current work direction, scope, code q | Read,Grep,Glob,Bash(git:*),AskUserQuestion |
| `skill-creator` | 5.0.0 | Create production-grade agent skills aligned with the 2026 AgentSkills.io spec a | Read,Write,Edit,Glob,Grep,Bash(mkdir:*),Bash(chmod:*),Bash(p… |
| `slack` | 1.0.0 | Send Slack messages to channels or @mention team members. Use when user says "sl | Read,Write,Edit,Bash(curl:*),Bash(cat:*),Bash(echo:*),AskUse… |
| `status-update-writer` | — | Generates dual-product status updates for claude-code-plugins repo and tonsofski | Read,Glob,Grep,Bash(git:*),Bash(wc:*),Bash(jq:*) |
| `tasks` | 1.0.0 | Team task management with TaskWarrior backend, Airtable visibility, and email no | Read,Write,Edit,Glob,Grep,Bash(task:*),Bash(node:*),Bash(cat… |
| `terminal-ui-design` | — | Create distinctive, production-grade terminal user interfaces with high design q | Read,Write,Edit,Bash,Glob,Grep |
| `ui-ux-pro-max` | — | UI/UX design intelligence. 50 styles, 21 palettes, 50 font pairings, 20 charts, |  |
| `validate-skillmd` | 1.0.0 | Validate a single SKILL.md file against the Anthropic spec and Intent Solutions | Read, Bash(python3:*), Glob, Grep |
| `visual-explainer` | — | Generate beautiful, self-contained HTML pages that visually explain systems, cod |  |
| `wasteland` | — | Wasteland work coordination hub — browse wanted board, claim tasks, submit compl | Read,Bash(wl:*,export:*,echo:*,grep:*,source:*),Glob,Grep |

## Plugin-Embedded Skills

Plugins in this repository bundle their own SKILL.md files. These are not installed globally — they activate only when their parent plugin is loaded via `/install-plugin` or referenced in your project CLAUDE.md.

| Stat | Value |
| --- | --- |
| Total plugin-embedded skills | ~1,900 |
| SaaS skill packs (42 packs) | ~1,086 skills |
| Standalone plugin skills | ~814 skills |
| Plugins with skills enabled | 267 |

## SKILL.md Frontmatter Reference

```yaml
---
name: my-skill               # required: unique slug
description: |               # required: trigger phrases and purpose
  What this skill does.
  Use when: ...
  Trigger with: "phrase".
version: "1.0.0"             # semver
author: Name <email>         # optional
license: MIT                 # optional
allowed-tools: "Read,Write,Bash(git:*)"   # tool permissions
model: inherit               # or specific model ID
compatible-with: claude-code # runtime targets
tags: [tag1, tag2]           # searchable tags
---

# Skill Title

Instructions for Claude...
```

See [SKILL-md-Specification](SKILL-md-Specification) for the full spec.

## Creating New Skills

Use the `/skill-creator` command (powered by the `skill-creator` global skill) to scaffold new SKILL.md files that conform to the 2026 AgentSkills.io spec.

See [Skill-Creator](Skill-Creator) for a step-by-step walkthrough.


---

*Auto-generated from marketplace data. Last updated: 2026-03-12. [Regenerate](scripts/generate-wiki-inventory.py)*