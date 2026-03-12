# Skill Creator

The `/skill-creator` skill is a meta-skill for building, validating, and optimizing agent skills. It supports two modes: **create** new skills from scratch with full validation, or **grade/audit** existing skills with actionable fix suggestions.

> `/skill-creator` v5.0.0 — Jeremy Longshore, Intent Solutions

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Mode Detection](#mode-detection)
3. [Create Workflow (Steps 1-10)](#create-workflow)
4. [Validation Workflow (Steps V1-V5)](#validation-workflow)
5. [Description Optimization](#description-optimization)
6. [Evaluation-Driven Development](#evaluation-driven-development)
7. [Degrees of Freedom](#degrees-of-freedom)
8. [Writing Style](#writing-style)
9. [Examples](#examples)

---

## Quick Start

```
# Create a new skill (guided 10-step process)
/skill-creator

# Validate an existing skill
/skill-creator validate my skill at ~/.claude/skills/code-review/SKILL.md

# Grade a skill against the 100-point rubric
/skill-creator grade path/to/SKILL.md
```

---

## Mode Detection

The skill-creator determines intent from your prompt:

| Prompt Pattern | Mode | What Happens |
|---------------|------|-------------|
| "create a skill", "build a skill", "new skill" | **Create** | Full 10-step guided creation |
| "validate", "check", "grade", "score", "audit" | **Validate** | Grade existing skill, suggest fixes |

---

## Create Workflow

### Step 1: Understand Requirements

The skill-creator asks about:

**Skill Identity:**
- Name (kebab-case, gerund preferred: `processing-pdfs`, `analyzing-data`)
- Purpose (1-2 sentences: what it does + when to use it)

**Execution Model:**
- User-invocable via `/name`? Or background knowledge only?
- Accepts arguments? (`$ARGUMENTS` substitution)
- Needs isolated context? (`context: fork`)
- Explicit-only invocation? (`disable-model-invocation: true`)

**Required Tools:**
- Read, Write, Edit, Glob, Grep, WebFetch, WebSearch, Task, AskUserQuestion, Skill
- Bash must be scoped: `Bash(git:*)`, `Bash(npm:*)`
- MCP tools: `ServerName:tool_name`

**Complexity:**
- Simple (SKILL.md only)
- With scripts (automation code in `scripts/`)
- With references (documentation in `references/`)
- Full package (all directories + evals)

**Location:**
- Global: `~/.claude/skills/{name}/`
- Project: `.claude/skills/{name}/`

### Step 2: Plan the Skill

Determine degrees of freedom and workflow pattern before writing:

| Pattern | When to Use |
|---------|-------------|
| Sequential | Fixed steps in order — file conversion, builds |
| Conditional | Branch based on input — multi-purpose tools |
| Wizard | Interactive multi-step gathering — complex setup |
| Plan-Validate-Execute | Verifiable intermediates — deployments, migrations |
| Feedback Loop | Iterate until quality met — content, optimization |
| Search-Analyze-Report | Explore and summarize — audits, reviews |

### Step 3: Initialize Structure

Creates the skill directory and any needed subdirectories (`scripts/`, `references/`, `templates/`, `assets/`, `evals/`).

### Step 4: Write SKILL.md

Generates the SKILL.md following the [SKILL.md Specification](SKILL-md-Specification):

**Frontmatter rules:**
- `name` and `description` are required (AgentSkills.io)
- `version`, `author`, `license` are top-level fields (marketplace scored)
- `allowed-tools` must scope Bash
- Description includes what + when + trigger phrases
- Description uses aggressive claiming: "Make sure to use this skill whenever..."

**Body content — marketplace-scored sections:**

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

### Step 5: Create Supporting Files

- **Scripts** — solve problems, don't punt to Claude. Error handling required. No magic numbers without comments.
- **References** — heavy documentation for Level 3 progressive disclosure. TOC for files >100 lines. One-level-deep only.
- **Templates** — boilerplate with `{{PLACEHOLDER}}` syntax.
- **Assets** — static resources.

### Step 6: Validate

Runs two-tier validation (Standard + Enterprise) and 100-point marketplace grading.

### Step 7: Test & Evaluate

Creates `evals/evals.json` with minimum 3 scenarios: happy path, edge case, negative test.

### Step 8: Iterate

Review which assertions passed/failed, modify SKILL.md, re-validate, re-test.

### Step 9: Optimize Description

Creates 20 trigger evaluation queries (10 should-trigger, 10 should-not-trigger). Iterates description until >90% accuracy on both train and test sets.

### Step 10: Report

Presents a summary with location, file list, validation grade, eval results, and usage instructions.

---

## Validation Workflow

For grading/auditing existing skills:

### Step V1: Locate the Skill

Common locations:
- `~/.claude/skills/{name}/SKILL.md` (global)
- `.claude/skills/{name}/SKILL.md` (project)

### Step V2: Run Validator

Runs the built-in validator with `--grade` flag.

### Step V3: Review Grade

100-point rubric across 5 pillars:

| Pillar | Max | What It Measures |
|--------|-----|------------------|
| Progressive Disclosure | 30 | Token economy, layered structure, navigation |
| Ease of Use | 25 | Metadata, discoverability, workflow clarity |
| Utility | 20 | Problem solving, examples, feedback loops |
| Spec Compliance | 15 | Frontmatter, naming, description quality |
| Writing Style | 10 | Voice, objectivity, conciseness |
| Modifiers | +/-5 | Bonuses/penalties for patterns |

Grade scale: A (90+), B (80-89), C (70-79), D (60-69), F (<60)

### Step V4: Report Results

Presents grade report with specific fix recommendations, prioritized by point value.

### Step V5: Auto-Fix (if requested)

If you say "fix it", the skill-creator applies improvements:
1. Add missing sections (Overview, Prerequisites, Output)
2. Add "Use when" / "Trigger with" to description
3. Move author/version from `metadata:` to top-level
4. Fix path variables to `${CLAUDE_SKILL_DIR}/`
5. Re-grade to confirm improvement

---

## Description Optimization

The description field is the primary triggering mechanism. Skills frequently undertrigger because descriptions are too passive.

### Optimization Process

1. **Generate** 20 trigger eval queries (10 should-trigger, 10 should-not-trigger)
2. **Review** with user — bad eval queries lead to bad descriptions
3. **Run optimization loop** — splits eval set into 60% train / 40% test, evaluates current description (3 runs per query), proposes improvements via extended thinking, iterates up to 5 times
4. **Apply** the best description (selected by test score to avoid overfitting)

### Triggering Tips

- Front-load distinctive keywords
- Include specific file types, tools, domains
- Use "Use when...", "Trigger with...", "Make sure to use this skill whenever..."
- Avoid generic terms that overlap with other skills
- Simple one-step queries won't trigger skills — Claude handles those directly

### Token Budget

All installed skill descriptions load at startup. Total budget: ~15,000 chars via `SLASH_COMMAND_TOOL_CHAR_BUDGET`. Keep descriptions impactful but efficient.

---

## Evaluation-Driven Development

The skill-creator supports a full eval loop with parallel subagent testing:

1. **Write skill** — draft SKILL.md and supporting files
2. **Create evals** — `evals/evals.json` with 3+ scenarios
3. **Spawn parallel runs** — Agent A (with skill) vs Agent B (without skill), launched simultaneously
4. **Draft assertions** while runs are in progress — objectively verifiable, descriptive names
5. **Grade** — run grader against outputs, save `grading.json`
6. **Aggregate** — produce `benchmark.json` with pass rates, timing, tokens
7. **Launch viewer** — `generate_review.py` for qualitative + quantitative review
8. **Collect feedback** — user reviews outputs in browser, submits `feedback.json`
9. **Iterate** — improve skill based on feedback, rerun all test cases into new `iteration-N/` directory
10. **Repeat** until user is satisfied or feedback is all empty

### Key Principle

Generalize from the feedback. The goal is skills that work across many prompts, not just the test cases. Avoid overfitting with fiddly changes — try different metaphors and patterns instead.

---

## Degrees of Freedom

Choose the right constraint level:

| Level | Description | When to Use |
|-------|-------------|-------------|
| **High** | Loose guidance, Claude decides specifics | Creative tasks, analysis, open-ended work |
| **Medium** | Defined structure with flexible content | Most skills — defined workflow, flexible execution |
| **Low** | Strict templates, exact output format | Compliance, API calls, deterministic output |

Over-constraining wastes tokens and fights Claude's capabilities. Explain the **why** behind instructions — Claude responds better to reasoning than heavy-handed MUSTs.

---

## Writing Style

- Use imperative form in instructions
- Explain **why** things are important rather than just demanding compliance
- Use theory of mind — write for the model's understanding, not rote execution
- Start with a draft, review with fresh eyes, improve
- If you find yourself writing ALWAYS or NEVER in all caps, reframe and explain the reasoning instead

---

## Examples

### Simple Skill

```
User: Create a skill called "code-review" that reviews code quality

Creates:
~/.claude/skills/code-review/
├── SKILL.md
└── evals/
    └── evals.json

Frontmatter:
---
name: code-review
description: |
  Make sure to use this skill whenever reviewing code for quality, security
  vulnerabilities, and best practices. Use when doing code reviews, PR analysis,
  or checking code quality. Trigger with "/code-review" or "review this code".
allowed-tools: "Read,Glob,Grep"
version: 1.0.0
author: Jeremy Longshore <jeremy@intentsolutions.io>
license: MIT
model: inherit
---
```

### Full Package with Arguments

```
User: Create a skill that generates release notes from git history

Creates:
~/.claude/skills/generating-release-notes/
├── SKILL.md              (argument-hint: "[version-tag]")
├── scripts/
│   └── parse-commits.py
├── references/
│   └── commit-conventions.md
├── templates/
│   └── release-template.md
└── evals/
    └── evals.json

Uses $ARGUMENTS[0] for version tag.
Uses context: fork for isolated execution.
```

### Validate Mode

```
User: Grade my skill at ~/.claude/skills/code-review/SKILL.md

Output:
  Grade: B (84/100)
  Improvements:
    - Add "Trigger with" to description (+3 pts)
    - Add ## Output section (+2 pts)
    - Add ## Prerequisites section (+2 pts)
```

---

*See [SKILL.md Specification](SKILL-md-Specification) for the full standard | [Skill Template](Skill-Template) for the copy-paste skeleton*
