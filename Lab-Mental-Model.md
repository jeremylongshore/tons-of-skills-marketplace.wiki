# Lab: Mental Model

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/orchestration/01-mental-model.ipynb)

**Track**: Orchestration | **Level**: Beginner | **Time**: 15 minutes

This page covers the mental model for understanding how Claude Code's extension system works -- from individual skills up through orchestrated multi-phase workflows. It is based on the `orchestration/01-mental-model.ipynb` tutorial notebook.

---

## The Problem

When you ask an LLM to do multi-step work ("analyze this codebase, find bottlenecks, suggest optimizations, verify your suggestions, write a report"), you typically get:

- A wall of unstructured text
- No way to verify whether work was actually done
- No machine-readable outputs
- Silent failures you cannot trace
- No ability to reuse or automate the process

## The Solution: The Test Harness Pattern

Think of it as a CI/CD pipeline for LLM work. An **orchestrator** skill creates an isolated session directory, spawns phases in order, validates outputs before continuing, and aggregates final results.

```
ORCHESTRATOR
  │
  ├─▶ Phase 1: Initial Analysis     ──▶ report + JSON
  │       ▼ (validate)
  ├─▶ Phase 2: Deep Analysis         ──▶ report + JSON
  │       ▼ (validate)
  ├─▶ Phase 3: Risk Assessment       ──▶ report + JSON
  │       ▼ (validate)
  ├─▶ Phase 4: VERIFICATION (script) ──▶ report + JSON
  │       ▼ (validate)
  └─▶ Phase 5: Recommendations       ──▶ report + JSON
          │
          ▼
      Final structured output
```

Each phase produces a human-readable Markdown report **and** a machine-readable JSON summary. The orchestrator validates both before proceeding.

## Key Concepts

### 1. Session Directory

Every workflow run gets its own timestamped folder:

```
reports/runs/2025-01-15_143022/
├── 01-initial-analysis.md
├── 02-deep-analysis.md
├── 03-risk-assessment.md
├── 04-verification.md
└── 05-recommendations.md
```

This provides an evidence trail -- you can inspect what was actually done at any time.

### 2. Strict JSON Contracts

Every phase must return:

```json
{
  "status": "complete",
  "report_path": "/absolute/path/to/report.md",
  "phase_summary": {
    "key1": "value1",
    "key2": "value2"
  }
}
```

Machine-readable outputs let the orchestrator validate programmatically rather than relying on narrative text.

### 3. Validation Gates

After each phase, the orchestrator checks:

- JSON is valid (not malformed)
- `status` is `"complete"`
- `report_path` file exists on disk
- Required summary keys are present

If any check fails, the pipeline stops immediately. No wasted work on later phases.

### 4. The Verification Phase

This is the phase that makes the pattern trustworthy:

1. Reads conclusions from prior LLM phases
2. Runs an **actual script** (deterministic, not LLM-generated)
3. Compares script output against LLM conclusions
4. Reports confirmed, revised, and unexpected findings

The script provides ground truth. LLM claims are checked against empirical data.

### 5. Progressive Disclosure Architecture (PDA)

Skills keep their main `SKILL.md` lean (target 150 lines). Detailed instructions for each phase live in `references/` files that the agent reads on demand:

```
references/
├── 01-phase-1.md
├── 02-phase-2.md
├── 03-phase-3.md
├── 04-verify-with-script.md
└── 05-phase-5.md
```

This reduces context usage and keeps instructions focused.

## The Extension Hierarchy

The marketplace organizes everything in a clear hierarchy:

| Level | What | Contains |
|-------|------|----------|
| **Marketplace** | The full collection | 343 plugins, 1,900+ skills |
| **Plugin** | An installable package | Skills, commands, agents, docs |
| **Skill** | A single capability | SKILL.md with frontmatter + instructions |
| **Command** | A slash-command shortcut | Quick access to skill functionality |
| **Agent** | A specialized sub-agent | Isolated context for a specific task |

Plugins bundle skills. Skills do the work. Commands provide quick access. Agents provide isolation.

## How Skills Activate

1. **User says something** ("generate tests for this file")
2. **Claude matches intent** to a skill's `description` field (trigger phrases)
3. **Skill frontmatter loads** -- Claude gets the name, tools, and configuration
4. **Skill body loads** -- Claude gets step-by-step instructions
5. **Tool permissions apply** -- only `allowed-tools` are available
6. **Skill executes** -- Claude follows the instructions and produces output

The `description` field with its "Use when..." phrases and trigger words is what makes auto-activation work. Well-written triggers mean the right skill fires at the right time.

## Quick Terminology

| Term | Meaning |
|------|---------|
| **Orchestrator** | Main skill that creates session dir, spawns phases, validates outputs |
| **Phase Agent** | Subagent that executes one step of a workflow |
| **Session Directory** | Isolated run folder with timestamp |
| **Reference Doc** | Step-by-step instructions for a phase |
| **JSON Contract** | Required output format: `{ status, report_path, summary }` |
| **Validation Gate** | Orchestrator check after each phase |
| **Verification Phase** | Phase that runs real code to validate prior conclusions |
| **Frontmatter** | YAML configuration block at the top of SKILL.md |
| **PDA** | Progressive Disclosure Architecture -- keep SKILL.md lean, overflow to `references/` |

## Why This Works

Traditional LLM workflows produce text you cannot verify. The test harness pattern produces **structured, validated, empirically verified** outputs with an audit trail. That is the difference between a chatbot and a production system.

## Next Steps

- [Lab-Architecture](Lab-Architecture) -- deep dive into SKILL.md structure
- [Lab-Orchestration](Lab-Orchestration) -- build orchestrated multi-phase workflows
- [How Skills Work](SKILL-md-Specification) -- the full SKILL.md specification
- [Open the notebook in Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/orchestration/01-mental-model.ipynb)
