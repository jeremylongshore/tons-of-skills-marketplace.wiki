# Skill Creator

The `/skill-creator` skill is a meta-skill for building, validating, and optimizing agent skills. It supports two modes: **create** new skills from scratch with full validation, or **grade/audit** existing skills with actionable fix suggestions.

> `/skill-creator` v5.0.0 — Jeremy Longshore, Intent Solutions
>
> [Complete source (gist)](https://gist.github.com/jeremylongshore/a99ab0e370347c432a36b2c247e1275a)

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Mode Detection](#mode-detection)
3. [Create Workflow (Steps 1-10)](#create-workflow)
4. [Validation Workflow (Steps V1-V5)](#validation-workflow)
5. [100-Point Rubric Quick Reference](#100-point-rubric-quick-reference)
6. [Description Optimization](#description-optimization)
7. [Evaluation-Driven Development](#evaluation-driven-development)
8. [Running and Evaluating Test Cases](#running-and-evaluating-test-cases)
9. [Improving the Skill](#improving-the-skill)
10. [Description Optimization (Automated)](#description-optimization-automated)
11. [Advanced: Blind Comparison](#advanced-blind-comparison)
12. [Packaging](#packaging)
13. [Platform-Specific Notes](#platform-specific-notes)
14. [Degrees of Freedom](#degrees-of-freedom)
15. [Writing Style](#writing-style)
16. [Reference Files](#reference-files)
17. [Scripts](#scripts)
18. [Examples](#examples)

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

## 100-Point Rubric Quick Reference

### Pillar 1: Progressive Disclosure (30 pts)

| Sub-criterion | Points | Criteria |
|--------------|--------|----------|
| Token Economy | 10 | <=150 lines: 10 pts, 151-300: 7, 301-500: 4, >500: 0 |
| Layered Structure | 10 | Has `references/` with markdown: 10, skill <=100 lines (no refs needed): 8 |
| Reference Depth | 5 | Flat references (no nested subdirs): 5 |
| Navigation Signals | 5 | Short file (<=100 lines) OR has TOC/anchors: 5 |

### Pillar 2: Ease of Use (25 pts)

| Sub-criterion | Points | Criteria |
|--------------|--------|----------|
| Metadata Quality | 10 | name (+2), description >=50 chars (+3), version (+2), allowed-tools (+2), author w/ email (+1) |
| Discoverability | 6 | "Use when" (+3), "Trigger with" (+3) |
| Terminology | 4 | Name matches folder (-2 penalty), consistent casing (-1 penalty) |
| Workflow Clarity | 5 | Numbered steps (+3), >=5 section headers (+2) |

### Pillar 3: Utility (20 pts)

| Sub-criterion | Points | Criteria |
|--------------|--------|----------|
| Problem Solving | 8 | Overview >50 chars (+4), Prerequisites (+2), Output (+2) |
| Degrees of Freedom | 5 | Options/config (+2), alternatives (+2), extensibility (+1) |
| Feedback Loops | 4 | Error Handling section (+2), validation/verification (+1), troubleshooting (+1) |
| Examples | 3 | Examples section (+2), >=2 code blocks (+1) |

### Pillar 4: Spec Compliance (15 pts)

| Sub-criterion | Points | Criteria |
|--------------|--------|----------|
| Frontmatter | 5 | Baseline 5, -1 per missing required field |
| Name Conventions | 4 | Kebab-case, <=64 chars, matches folder |
| Description Quality | 4 | 50-1024 chars, third person, no I/you |
| Optional Fields | 2 | Valid model value |

### Pillar 5: Writing Style (10 pts)

| Sub-criterion | Points | Criteria |
|--------------|--------|----------|
| Voice & Tense | 4 | Imperative verbs in numbered steps |
| Objectivity | 3 | No "you should/can/will" or "I can/will" |
| Conciseness | 3 | <2000 words, <400 lines |

### Modifiers (+/-5 pts)

**Bonuses:** Gerund name (+1), >=7 headers (+1), >=3 labeled examples (+2), resources with links (+1)

**Penalties:** First/second person in description (-2), long file without TOC (-2), XML tags in body (-1)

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

## Running and Evaluating Test Cases

The empirical eval workflow uses subagent-based testing with an interactive HTML viewer for human review. Results are organized in `<skill-name>-workspace/iteration-N/eval-ID/` directories.

### Workflow Summary

1. **Spawn all runs** — For each test case, launch with-skill and baseline subagents in parallel
2. **Draft assertions** — While runs are in progress, draft objectively verifiable assertions
3. **Capture timing** — Save `timing.json` with `total_tokens` and `duration_ms` from task notifications
4. **Grade and aggregate** — Run grader agent, then `aggregate_benchmark.py` to produce `benchmark.json` with pass_rate, time, and tokens (mean +/- stddev)
5. **Launch viewer** — `eval-viewer/generate_review.py` serves an interactive HTML page with Outputs tab (per-test feedback) and Benchmark tab (quantitative comparison)
6. **Read feedback** — User submits `feedback.json`; empty feedback means "looks good"

### The Eval Viewer

The interactive HTML viewer (`eval-viewer/viewer.html`) shows:
- **Outputs tab**: one test case at a time with prompt, outputs, previous iteration outputs (collapsed), formal grades, and feedback textboxes
- **Benchmark tab**: stats summary with pass rates, timing, and token usage per configuration
- Navigation via prev/next buttons or arrow keys
- Static HTML mode for headless/Cowork environments (`--static <output_path>`)

### Grader Agent

The grader (`agents/grader.md`) evaluates each assertion against outputs with structured evidence. Uses fields `text`, `passed`, and `evidence` in `grading.json`. Programmatically checkable assertions are verified via scripts.

---

## Improving the Skill

After running test cases and collecting feedback:

### Key Principles

1. **Generalize from feedback** — Don't overfit to test examples. Generalize failures to broader categories of user intent. Try different metaphors/patterns rather than fiddly changes.
2. **Keep the prompt lean** — Remove instructions that aren't pulling their weight. Read transcripts, not just outputs.
3. **Explain the why** — Explain *why* things matter rather than prescribing rules. If you're writing ALWAYS or NEVER in caps, reframe with reasoning.
4. **Look for repeated work** — If all test runs independently wrote similar helper scripts, bundle that script in `scripts/`.

### The Iteration Loop

1. Apply improvements to the skill
2. Rerun all test cases into `iteration-<N+1>/`
3. Launch viewer with `--previous-workspace` pointing at previous iteration
4. Wait for user review
5. Read new feedback, improve again, repeat

Stop when: user is happy, feedback is all empty, or progress plateaus.

---

## Description Optimization (Automated)

### Pipeline

1. **Generate 20 trigger eval queries** — realistic, messy, human-like. Include casual speech, typos, abbreviations. Focus on edge cases, not clear-cut examples.
2. **Review with user** — present via interactive HTML template (`assets/eval_review.html`). User toggles triggers, adds/removes queries, exports JSON.
3. **Run optimization loop**:
   ```bash
   python -m scripts.run_loop \
     --eval-set eval_set.json \
     --skill-path /path/to/skill \
     --model <model-id> \
     --max-iterations 5 \
     --verbose
   ```
   Splits 60/40 train/test, evaluates current description (3 runs per query for reliability), proposes improvements based on failures, iterates up to 5 times.
4. **Apply result** — `best_description` is selected by test score (not train) to avoid overfitting.

### Writing Good Eval Queries

**Good** (realistic, specific, messy):
> "ok so my boss just sent me this xlsx file (its in my downloads, called something like 'Q4 sales final FINAL v2.xlsx') and she wants me to add a column that shows the profit margin"

**Bad** (generic, too clean):
> "Format this data"

---

## Advanced: Blind Comparison

For rigorous comparison between two skill versions:

1. **Comparator agent** (`agents/comparator.md`) — gives two outputs to an independent agent without revealing which is which. Generates a rubric, scores both, determines winner.
2. **Analyzer agent** (`agents/analyzer.md`) — analyzes *why* the winner won. Surfaces patterns across benchmark results: non-discriminating assertions, high-variance evals, time/token tradeoffs.

This is optional — most users won't need it. The human review loop is usually sufficient.

---

## Packaging

```bash
python -m scripts.package_skill <path/to/skill-folder> [output-directory]
```

Validates the skill first, then creates a zip archive excluding `__pycache__`, `node_modules`, `evals/`, and `.DS_Store`.

---

## Platform-Specific Notes

### Claude Code
Full workflow supported — subagents, eval viewer, description optimization, packaging.

### Claude.ai
- **No subagents** — run test cases yourself, one at a time. Skip baseline runs.
- **No browser** — present results directly in conversation.
- **Skip benchmarking** — it relies on baselines.
- **Skip description optimization** — requires `claude` CLI.
- **Packaging works** — `package_skill.py` runs anywhere with Python.

### Cowork
- **Full subagent workflow** — though you may need to run tests in series if timeouts occur.
- **No browser** — use `--static <output_path>` for eval viewer, share the HTML file link.
- **Generate viewer BEFORE self-evaluation** — get results in front of the human ASAP.
- **Description optimization works** — uses `claude -p` via subprocess.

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

## Reference Files

Located in `references/` within the skill-creator plugin:

| File | Description |
|------|-------------|
| `advanced-eval-workflow.md` | Full eval infrastructure: Steps E1-E5, iteration loop, description optimization pipeline, blind comparison, packaging, platform-specific notes |
| `frontmatter-spec.md` | Complete YAML frontmatter field reference with types, formats, constraints, and validation rules |
| `validation-rules.md` | Detailed sub-criteria for the 100-point grading rubric across all 5 pillars |
| `workflows.md` | Six workflow patterns (Sequential, Conditional, Wizard, Plan-Validate-Execute, Feedback Loop, Search-Analyze-Report) with when-to-use guidance |
| `output-patterns.md` | Five output format patterns (Strict Template, Flexible Template, Examples-Driven, Visual/HTML, Structured Data) |
| `schemas.md` | JSON schemas for evals.json, history.json, grading.json, metrics.json, timing.json, benchmark.json, comparison.json, analysis.json |

---

## Scripts

Located in `scripts/` within the skill-creator plugin:

| Script | Description |
|--------|-------------|
| `validate-skill.py` | Wrapper around the main validator with `--grade` flag for single-file validation |
| `quick_validate.py` | Lightweight standalone validation (frontmatter, naming, description checks) |
| `aggregate_benchmark.py` | Reads `grading.json` files from run directories and produces `benchmark.json` with mean/stddev/min/max stats |
| `run_eval.py` | Tests whether a skill's description causes Claude to trigger for a set of queries using `claude -p` |
| `run_loop.py` | Combines `run_eval.py` and `improve_description.py` in a loop with train/test split (60/40) |
| `improve_description.py` | Uses `claude -p` to generate improved descriptions based on eval failures |
| `generate_report.py` | Generates visual HTML reports from `run_loop.py` output showing each description attempt with pass/fail per query |
| `package_skill.py` | Creates distributable `.skill` zip files after validation |
| `utils.py` | Shared utilities (`parse_skill_md` for frontmatter extraction) |

---

## Examples

### Simple Skill

```
User: Create a skill called "code-review" that reviews code quality

Creates:
~/.claude/skills/code-review/
+-- SKILL.md
+-- evals/
    +-- evals.json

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
+-- SKILL.md              (argument-hint: "[version-tag]")
+-- scripts/
|   +-- parse-commits.py
+-- references/
|   +-- commit-conventions.md
+-- templates/
|   +-- release-template.md
+-- evals/
    +-- evals.json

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

### Eval-Driven Development

```
User: /skill-creator create a data-cleaning skill, then test it

Creates skill, then:
1. Spawns with-skill and baseline subagents on 3+ test cases
2. Grades assertions, aggregates benchmark.json
3. Launches eval viewer at localhost:8000
4. User reviews outputs, submits feedback
5. Iterates until all feedback is addressed
```

---

## Skill File Structure

```
~/.claude/skills/skill-creator/
+-- SKILL.md                        # Core skill definition (510 lines)
+-- scripts/
|   +-- validate-skill.py           # 100-point rubric grading
|   +-- quick_validate.py           # Lightweight validation
|   +-- aggregate_benchmark.py      # Benchmark stats aggregation
|   +-- run_eval.py                 # Trigger accuracy testing
|   +-- run_loop.py                 # Description optimization loop
|   +-- improve_description.py      # LLM-powered description rewriting
|   +-- generate_report.py          # HTML report generation
|   +-- package_skill.py            # .skill zip packaging
|   +-- utils.py                    # Shared utilities
+-- references/
|   +-- frontmatter-spec.md         # Field reference
|   +-- validation-rules.md         # 100-point rubric details
|   +-- workflows.md                # Workflow patterns
|   +-- output-patterns.md          # Output format catalog
|   +-- schemas.md                  # JSON schemas (evals, grading, benchmarks)
|   +-- advanced-eval-workflow.md   # Full eval, iteration, optimization details
+-- agents/
|   +-- grader.md                   # Assertion evaluation agent
|   +-- comparator.md               # Blind A/B comparison agent
|   +-- analyzer.md                 # Benchmark analysis agent
+-- eval-viewer/
|   +-- generate_review.py          # Interactive review server
|   +-- viewer.html                 # HTML viewer (45KB)
+-- assets/
|   +-- eval_review.html            # Trigger eval set editor
+-- templates/
    +-- skill-template.md           # SKILL.md skeleton
```

---

*See [SKILL.md Specification](SKILL-md-Specification) for the full standard | [Skill Template](Skill-Template) for the copy-paste skeleton | [Complete source (gist)](https://gist.github.com/jeremylongshore/a99ab0e370347c432a36b2c247e1275a)*
