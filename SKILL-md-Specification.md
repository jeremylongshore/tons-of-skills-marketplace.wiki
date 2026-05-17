# SKILL.md Specification

The Intent Solutions Skill Standard — the method used to build all 2,747 skills in the [tonsofskills.com](https://tonsofskills.com) marketplace.

This specification synthesizes:
- **[AgentSkills.io](https://agentskills.io)** open standard (required/optional fields)
- **Anthropic Best Practices** (progressive disclosure, degrees of freedom)
- **Claude Code Extensions** (platform-specific runtime fields)
- **Intent Solutions Enterprise** (100-point marketplace grading)

> This page is maintained alongside the [`/skill-creator`](https://github.com/jeremylongshore/claude-code-plugins-plus-skills) skill.
> Shareable gist: [intent-skill-standard](https://gist.github.com/jeremylongshore/557edc474fe392ecb2324102485207ed)

---

## Table of Contents

1. [The Structure](#the-structure)
2. [The Frontmatter](#the-frontmatter)
3. [Progressive Disclosure Architecture](#progressive-disclosure-architecture)
4. [Writing the Body](#writing-the-body)
5. [Code Blocks](#code-blocks-in-skills)
6. [Content Quality Rules](#content-quality-rules)
7. [Workflow Patterns](#workflow-patterns)
8. [Validation & Grading](#validation--grading)
9. [Quick Start Template](#quick-start-template)
10. [Pre-Ship Checklist](#pre-ship-checklist)

---

## The Structure

Every skill is a directory with one required file and optional supporting directories:

```
skill-name/
├── SKILL.md           # The skill itself — frontmatter + instructions
├── scripts/           # Automation code that does real work
├── references/        # Heavy documentation, loaded on demand
│   └── implementation.md  # Detailed implementation patterns
├── templates/         # Boilerplate for generation
├── assets/            # Static resources (configs, examples)
└── evals/             # Evaluation scenarios (evals.json)
```

The only file that matters at startup is `SKILL.md`. Everything else loads when needed.

---

## The Frontmatter

Every `SKILL.md` starts with YAML frontmatter between `---` delimiters.

```yaml
---
name: processing-invoices
description: |
  Parse invoice PDFs, extract line items, and generate reconciliation
  reports. Use when processing vendor invoices or during monthly closes.
  Trigger with 'process invoices', 'reconciliation', 'invoice PDF'.
allowed-tools: "Read, Glob, Grep, Bash(python:*)"
version: 1.0.0
author: Your Name <you@example.com>
license: MIT
compatible-with: claude-code, codex, openclaw
---
```

### Required Fields (AgentSkills.io Minimum)

Only two fields are strictly required by the AgentSkills.io open standard:

| Field | Type | Constraints |
|-------|------|-------------|
| `name` | string | 1-64 chars, kebab-case (`^[a-z][a-z0-9-]*[a-z0-9]$`), no consecutive hyphens, must match directory name |
| `description` | string | 1-1024 chars, third person, what + when + trigger phrases |

**`name`** — Kebab-case only. Must match the directory name. Gerund naming preferred: `processing-invoices`, `analyzing-logs`.

**`description`** — The most important field. It determines whether and when the skill activates.

- Third person always. "Generates reports..." not "I generate..." or "You can generate..."
- Must include **what** it does, **when** to use it (`Use when...`), and **trigger phrases** (`Trigger with '...'`)
- Use action verbs (analyze, detect, generate, configure, deploy)
- Every description loads into the system prompt at startup — keep it efficient
- Skills frequently undertrigger; use aggressive claiming: "Make sure to use this skill whenever..."

### Identity Fields (Top-Level — Marketplace Scored)

These are optional per the open standard but **scored by the marketplace 100-point validator**. Place them at the top level — do NOT nest under `metadata:`.

| Field | Type | Notes |
|-------|------|-------|
| `version` | string | Semver: `1.0.0` |
| `author` | string | `Name <email>` format |
| `license` | string | SPDX identifier: `MIT`, `Apache-2.0` |
| `allowed-tools` | string OR list | CSV string OR YAML list. Both valid as of schema 3.6.0. **Always scope Bash**: `Bash(git:*)`, `Bash(npm:*)` |
| `compatibility` | string | Free-text platform compatibility per agentskills.io spec. Example: `Designed for Claude Code`. (Older `compatible-with` is deprecated as of schema 3.4.0 — use the migration script to update.) |
| `tags` | array | Discovery tags: `[devops, ci, deployment]` |

**`allowed-tools`** — Either a CSV string OR a YAML list. Both are valid (CSV is older, YAML list is the spec-compliant modern form per schema 3.6.0). The validator accepts either. **Never use bare `Bash`** — always scope it:

```yaml
# Good
allowed-tools: "Read, Write, Edit, Bash(npm:*), Glob"

# Bad — security risk
allowed-tools: "Read, Write, Bash"
```

Valid tools: `Read`, `Write`, `Edit`, `Bash`, `Glob`, `Grep`, `WebFetch`, `WebSearch`, `Task`, `TodoWrite`, `NotebookEdit`, `AskUserQuestion`, `Skill`

MCP tools use `ServerName:tool_name` format.

### Claude Code Extension Fields

Platform-specific fields not in the AgentSkills.io open standard:

| Field | What It Does | Example |
|-------|-------------|---------|
| `model` | Model override | `inherit`, `sonnet`, `opus`, `haiku` (use short names, not full IDs) |
| `context: fork` | Run skill in forked subagent context | — |
| `agent` | Subagent type (requires `context: fork`) | `Explore`, `Plan`, `general-purpose` |
| `argument-hint` | Autocomplete hint after `/name` | `"<file-path>"` |
| `user-invocable: false` | Hide skill from `/` menu (background knowledge only) | — |
| `disable-model-invocation` | Only activate via explicit `/name` | — |
| `hooks` | Skill-scoped lifecycle hooks | `{ PreToolUse: ... }` |
| `compatibility` | Environment requirements | `"Node.js >= 18"` |

### Recommended Field Order

```yaml
---
# Required (AgentSkills.io)
name: skill-name
description: |
  What it does. Use when [scenario].
  Trigger with "/skill-name" or "[natural phrase]".

# Tools (recommended)
allowed-tools: "Read,Write,Glob,Grep"

# Identity (top-level — marketplace validator scores these here)
version: 1.0.0
author: Name <email>
license: MIT

# Claude Code extensions (as needed)
model: inherit
argument-hint: "[arg]"
context: fork
agent: general-purpose

# Discovery (optional)
compatible-with: claude-code, codex, openclaw
tags: [devops, automation]
---
```

### Watch Out For

- `disable-model-invocation: true` + `user-invocable: false` = unreachable skill
- Unscoped `Bash` is a security risk. Always scope: `Bash(git:*)`, `Bash(npm:*)`
- Hardcoded model IDs break on deprecation. Use `inherit`, `sonnet`, `opus`, `haiku`
- `allowed-tools` may be CSV string OR YAML list (both valid as of schema 3.6.0)
- `version`, `author`, `license`, `tags`, `compatible-with` must be TOP-LEVEL, not nested under `metadata:`

---

## Progressive Disclosure Architecture

This is the core architectural idea. Skills load in three levels:

**Level 1 — Metadata (~100 tokens).** Just `name` and `description`. Loads for every installed skill at startup. This is your discovery surface. Total budget: ~15,000 chars via `SLASH_COMMAND_TOOL_CHAR_BUDGET`.

**Level 2 — SKILL.md body (<500 lines / <5,000 tokens).** Loads when the skill activates. Your instructions, examples, edge cases. Keep it concise — Claude is already capable.

**Level 3 — Bundled resources (unlimited).** `references/`, `scripts/`, `templates/`, `assets/`. Loaded only when explicitly needed during execution. Put heavy content here.

### Line Budgets

| Component | Guideline | Hard Max |
|-----------|-----------|----------|
| SKILL.md body | ≤200 lines (optimal) | 500 lines |
| Word count | ≤3,500 words | 5,000 words |
| Description | ≤200 chars (efficient) | 1,024 chars |

If your SKILL.md exceeds 200 lines, extract detailed content to `references/implementation.md` and link with:

```markdown
See [implementation details](${CLAUDE_SKILL_DIR}/references/implementation.md) for advanced patterns.
```

### Progressive Disclosure Scoring

| Metric | Score |
|--------|-------|
| SKILL.md under 200 lines | +2 |
| SKILL.md 200-400 lines | +1 |
| SKILL.md 400-500 lines | 0 |
| SKILL.md over 500 lines | -2 |
| Has `references/` directory | +1 |
| Has `scripts/` directory | +1 |
| Description under 200 chars | +1 |
| Description over 500 chars | -1 |

Score 4+: Excellent. Score 2-3: Good. Score 0-1: Needs improvement.

The goal: a skill that's cheap to discover, fast to activate, and deep when it needs to be.

---

## Writing the Body

### Body Format

Anthropic's official position is **"no format restrictions"** — the body is flexible markdown. However, the marketplace 100-point grading system scores specific sections. Including them maximizes your grade.

### Marketplace-Scored Sections

```
## Overview       (>50 chars content: +4 pts)
## Prerequisites  (+2 pts)
## Instructions   (numbered steps: +3 pts)
## Output         (+2 pts)
## Error Handling (+2 pts)
## Examples       (+2 pts)
## Resources      (+1 pt)
5+ sections total: +2 pts bonus
```

### Example Structure

```markdown
# Skill Title

Purpose statement (1-2 sentences, imperative voice).

## Overview

What this skill does and key capabilities.

## Prerequisites

- Required tools, APIs, credentials
- Environment setup needed
- Knowledge assumptions

## Instructions

1. First step with concrete action
2. Second step with specific details
3. Third step with validation

## Output

- What artifacts this skill produces
- Expected format and location

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| Auth failure | Expired credentials | Re-authenticate |
| Config conflict | Incompatible settings | Review parameters |

## Examples

**Basic usage**: Description of simple case.

**Advanced scenario**: Description of complex case.

## Resources

- Links to documentation
- Related skills
- External references
```

### Section Guidelines

| Section | Min Content | Notes |
|---------|-------------|-------|
| `## Overview` | 1+ sentence | What + capabilities |
| `## Prerequisites` | Bullet list | Tools, APIs, knowledge |
| `## Instructions` | 40+ chars | **Must use numbered steps** (1. 2. 3.) or `### Step N:` headings |
| `## Output` | 20+ chars | Artifacts produced |
| `## Error Handling` | 20+ chars | Table format preferred |
| `## Examples` | 20+ chars | Concrete input/output pairs |
| `## Resources` | 20+ chars | Links, related skills |

### Purpose Statement

The first paragraph after `# Title` (or the first paragraph in `## Overview`) is the **purpose statement**:

- 1-2 sentences (not 3+)
- Imperative voice: "Configure X for Y" not "This skill helps you configure X"
- No first person ("I can...") or second person ("You should...")

### What Makes Good Instructions

- **Numbered steps** — required for marketplace points. Bullets alone trigger a warning.
- Concrete examples over abstract rules
- Show input AND expected output
- Include edge cases that actually occur
- If the body exceeds 200 lines, split heavy content into `references/`

### String Substitutions

Skills accept dynamic input:

| Syntax | Resolves To |
|--------|-------------|
| `$ARGUMENTS` | Everything after `/skill-name` |
| `$ARGUMENTS[0]` | First positional argument |
| `$0`, `$1`, `$2` | Positional argument shorthand |
| `${CLAUDE_SKILL_DIR}` | Skill's directory path (portable references) |
| `${CLAUDE_SESSION_ID}` | Current session identifier |
| `` !`command` `` | Runs command at activation, injects output |

**Always use `${CLAUDE_SKILL_DIR}`** for file references — never absolute paths or `{baseDir}` (legacy alias, still works but prefer the standard).

---

## Code Blocks in Skills

### Error Handling

All bash code blocks with dangerous commands (`rm`, `curl`, `pip`, `npm`, `docker`, `kubectl`) **must** include error handling:

```bash
set -euo pipefail
curl -s "https://api.example.com/data" | jq '.results'
```

### Magic Numbers

All numbers ≥200 in code blocks **must** have an inline comment that includes the number itself:

```bash
curl -s localhost:9090/api/v1/query  # port 9090 - Prometheus
sleep 300  # 300s = 5 min timeout
if [ "$status" -eq 429 ]; then  # 429 Too Many Requests
  echo "Rate limited"
fi
```

---

## Content Quality Rules

### Avoid

| Don't | Why | Do Instead |
|-------|-----|-----------|
| Absolute paths | Not portable | `${CLAUDE_SKILL_DIR}/` |
| Unscoped Bash | Security risk | `Bash(git:*)` |
| Over-verbose instructions | Wastes tokens | Be concise, ≤200 lines |
| Vague descriptions | Poor discovery | Specific keywords + what/when/trigger |
| Monolithic SKILL.md | Slow loading | Split into `references/` |
| Hardcoded model IDs | Break on deprecation | Use `inherit`, `sonnet`, `opus`, `haiku` |
| First/second person | Breaks discovery, spec violation | Third person always |
| Deeply nested references | Loading failures | Keep one level deep |
| Time-sensitive info | Goes stale | Generic references |
| Stub scripts with `pass`/`TODO` | Dead code warnings | Delete or implement |
| Placeholder text (`REPLACE_ME`) | Validator warnings | Use real example values |
| Generic boilerplate | Content quality flags | Service-specific content |
| Nesting identity fields in `metadata:` | Marketplace validator misses them | Top-level `version`, `author`, `license` |
| Windows-style paths | Not portable | Unix paths or `${CLAUDE_SKILL_DIR}/` |

### README Manifests

If you use `references/README.md` or `assets/README.md` with checkbox file lists, **every listed file must exist**:

```markdown
# References
- [x] implementation.md     ← must exist in references/
- [x] api_patterns.md       ← must exist in references/
```

---

## Workflow Patterns

Pick the pattern that fits your skill:

| Pattern | When to Use | Example |
|---------|-------------|---------|
| **Sequential** | Fixed steps in order | File conversion, builds |
| **Conditional** | Branch on input type | Multi-purpose tools |
| **Wizard** | Interactive gathering with `AskUserQuestion` | Complex setup |
| **Plan-Validate-Execute** | High-stakes with verification | Deployments, migrations |
| **Search-Analyze-Report** | Codebase exploration | Audits, reviews |
| **Feedback Loop** | Iterate until quality threshold | Content, optimization |
| **Template-Based** | Generate output from templates | Scaffolding, configs |
| **Visual Output** | Generate HTML artifacts | Dashboards, reports |

### Degrees of Freedom

Choose the right constraint level for your skill:

| Level | When to Use |
|-------|-------------|
| **High** | Creative/open-ended tasks (analysis, writing) |
| **Medium** | Defined workflow, flexible content (most skills) |
| **Low** | Strict output format (compliance, API calls, configs) |

Over-constraining wastes tokens and fights Claude's capabilities. Explain the **why** behind constraints — Claude responds better to reasoning than rigid MUSTs.

---

## Validation & Grading

### Two-Tier Validation

**Standard Tier (AgentSkills.io Minimum):**
- `name` and `description` present and valid
- Body under 500 lines
- No absolute paths
- No first/second person in description

**Enterprise Tier (Marketplace Default):**
- Everything in Standard, plus:
- `author` and `version` present (top-level)
- `allowed-tools` with scoped Bash
- Recommended sections present
- Error handling documented
- `${CLAUDE_SKILL_DIR}` for all internal paths
- All referenced resources exist

### 100-Point Marketplace Grading

Skills are graded across 5 pillars:

| Pillar | Max | What It Measures |
|--------|-----|------------------|
| Progressive Disclosure | 30 | Token economy, layered structure, navigation |
| Ease of Use | 25 | Metadata, discoverability, workflow clarity |
| Utility | 20 | Problem solving, examples, feedback loops |
| Spec Compliance | 15 | Frontmatter, naming, description quality |
| Writing Style | 10 | Voice, objectivity, conciseness |
| Modifiers | +/-5 | Bonuses/penalties for patterns |

| Grade | Score | Meaning |
|-------|-------|---------|
| A | 90-100 | Production ready, all sections present and substantial |
| B | 80-89 | Good quality, minor improvements possible |
| C | 70-79 | Functional but missing sections or thin content |
| D | 60-69 | Needs significant work |
| F | <60 | Missing critical elements |

**Compliance** = percentage of skills with zero warnings. Target: ≥90%.

### Running Validation

```bash
# Marketplace validator (in the claude-code-plugins repo)
python3 scripts/validate-skills-schema.py --skills-only --verbose

# Skill-creator's built-in validator
python3 ${CLAUDE_SKILL_DIR}/scripts/validate-skill.py --grade path/to/SKILL.md
```

### Evaluation-Driven Development

The `/skill-creator` skill supports a full eval workflow:

1. Write skill
2. Create `evals/evals.json` with at least 3 scenarios (happy path, edge case, negative test)
3. Test with parallel subagent methodology (Agent A with skill vs Agent B without)
4. Iterate based on evaluation results
5. Optimize description with trigger eval queries (10 should-trigger, 10 should-not-trigger)
6. Use train/test split (14/6) for description optimization — target >90% accuracy

---

## Quick Start Template

Copy everything below into a new `SKILL.md` file and fill in the placeholders.

````markdown
---
name: your-skill-name
description: |
  What this skill does in 1-2 sentences. Use when [specific scenarios].
  Trigger with 'keyword1', 'keyword2', 'keyword3'.
allowed-tools: "Read, Glob, Grep, Bash(npm:*)"
version: 1.0.0
author: Your Name <you@example.com>
license: MIT
compatible-with: claude-code, codex, openclaw
---

# Your Skill Title

One-line purpose statement in imperative voice.

## Overview

What this skill does, its key capabilities, and the domain it operates in. Keep to 1-2 sentences.

## Prerequisites

- Required CLI tools installed and authenticated
- API access or credentials configured
- Familiarity with the relevant domain concepts

## Instructions

1. Assess the current state of the target system
2. Identify specific requirements and constraints
3. Apply the recommended configuration or code changes
4. Validate the changes against expected behavior
5. Document the results for team reference

## Output

- Configuration files or code changes applied to the project
- Validation report confirming correct implementation
- Summary of changes and their rationale

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| Authentication failure | Invalid or expired credentials | Re-authenticate with the service |
| Configuration conflict | Incompatible settings | Review and resolve conflicting parameters |
| Resource not found | Referenced resource missing | Verify resource exists and permissions are correct |

## Examples

**Basic usage**: Apply this skill to a standard project setup with default configuration.

**Advanced scenario**: Customize for production environments with multiple constraints and team-specific requirements.

## Resources

- Official documentation for the target service
- See [implementation details](${CLAUDE_SKILL_DIR}/references/implementation.md) for advanced patterns
- Related skills in this plugin pack
````

### Directory Layout

After creating the SKILL.md, your skill directory should look like:

```
your-skill-name/
├── SKILL.md                          # Required — the skill itself
├── evals/                            # Evaluation scenarios
│   └── evals.json
└── references/                       # Optional — heavy docs
    └── implementation.md             # Detailed patterns, loaded on demand
```

---

## Pre-Ship Checklist

Before shipping, verify:

- [ ] `name` is kebab-case and matches directory name
- [ ] `description` includes "Use when..." and "Trigger with '...'"
- [ ] `description` is third person (no "I can...", "You should...")
- [ ] `allowed-tools` scopes Bash (e.g., `Bash(npm:*)`, not bare `Bash`)
- [ ] `version`, `author`, `license` are top-level (not nested in `metadata:`)
- [ ] `author` includes email: `Name <email>`
- [ ] All 7 scored sections present: Overview, Prerequisites, Instructions, Output, Error Handling, Examples, Resources
- [ ] Instructions use numbered steps (1. 2. 3.)
- [ ] Purpose statement is 1-2 sentences, imperative voice
- [ ] SKILL.md is ≤200 lines (extract to `references/` if longer)
- [ ] No stub scripts, placeholder text, or dead file references
- [ ] Code blocks have `set -euo pipefail` and commented magic numbers
- [ ] `${CLAUDE_SKILL_DIR}/` for all internal file references
- [ ] No absolute paths, no Windows paths
- [ ] No hardcoded model IDs

---

*[Intent Solutions](https://intentsolutions.io) — Jeremy Longshore | [tonsofskills.com](https://tonsofskills.com)*
