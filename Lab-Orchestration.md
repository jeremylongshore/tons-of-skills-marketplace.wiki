# Lab: Orchestration

[![Open In Colab - Mental Model](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/orchestration/01-mental-model.ipynb) (Mental Model)
&nbsp;&nbsp;
[![Open In Colab - Patterns](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/orchestration/02-orchestration-pattern.ipynb) (Patterns)

**Track**: Orchestration | **Level**: Advanced | **Time**: 45 minutes

This page covers multi-skill orchestration patterns: how skills compose with each other, subagent delegation, strict contracts, empirical verification, and production-ready workflow design. Based on `orchestration/01-mental-model.ipynb` and `orchestration/02-orchestration-pattern.ipynb`.

---

## Why Orchestrate?

A monolithic prompt crams everything into one context window (60k+ tokens). Attention is diluted, mistakes propagate silently, and a failure at step 4 means restarting from scratch.

Orchestrated workflows split work into isolated phases. Each phase gets a fresh context with only what it needs.

### Context Budget Comparison

| Approach | Tokens | Attention | Recovery Cost |
|----------|--------|-----------|--------------|
| Monolithic | 60,000 in one window | Diluted across everything | 100% -- restart from beginning |
| Orchestrated | 8-12k per phase | Focused per task | 20% -- restart failed phase only |

---

## The Contract Pattern

### Dual Output: Reports + JSON

Every phase produces two outputs:

1. **Human-readable report** (Markdown file) -- detailed narrative, full reasoning, audit trail
2. **Machine-readable summary** (JSON) -- structured data passed to the next phase

This separation is critical. The report is for understanding. The JSON is for handoff.

### Phase Contract Structure

```markdown
# Phase N: [Name]

## Input Contract
- session_dir: where to write the report
- previous_outputs: JSON from prior phases

## Procedure
Read: references/0N-phase-N.md
Follow instructions exactly.

## Output Contract
### File Output
Write report to: {session_dir}/0N-report-name.md

### JSON Return
{
  "status": "complete",
  "report_path": "/absolute/path/to/report.md",
  "phase_data": {
    "key_metric_1": <value>,
    "findings": [...]
  }
}

### Failure Response
{
  "status": "failed",
  "error": "description",
  "partial_work": "/path/if/any"
}
```

### Validation Gates

After each phase the orchestrator checks:

- Valid JSON?
- `status` is `"complete"`?
- Report file exists on disk?
- Required keys present?
- Phase-specific data valid?

If any check fails, the pipeline stops immediately.

---

## The Verification Phase

This is what turns "LLM analyzed my code" into "LLM + script verified with evidence."

### How It Works

1. Read conclusions from prior LLM phases
2. Run a **deterministic script** on the actual data
3. Compare script output against LLM conclusions
4. Produce a reconciliation report: confirmed, revised, unexpected findings

### What Can Be Verified

| LLM Claim | Verification Script |
|-----------|-------------------|
| "23 fields are unused" | Count null percentages in actual data |
| "This function is never called" | Static analysis / grep |
| "These files are duplicates" | Hash comparison |
| "API response time is 200ms" | Actual HTTP request timing |
| "Total cost is $5,000/month" | Calculator with real prices |

### Verification Script Requirements

- **Deterministic**: same input always produces same output
- **Standalone**: can run outside the LLM pipeline
- **Simple**: one thing done well
- **Documented**: clear usage, input/output format, exit codes
- **Safe**: includes `set -euo pipefail`

---

## Building an Orchestrated Skill

### Directory Structure

```
your-skill/
├── SKILL.md                     # Orchestrator
├── agents/
│   ├── phase_1.md               # Phase 1 system prompt + contract
│   ├── phase_2.md
│   ├── phase_3.md
│   ├── phase_4_verify.md        # Verification phase
│   └── phase_5_synthesize.md    # Synthesis phase
├── references/
│   ├── 01-phase-1-procedure.md  # Step-by-step for Phase 1
│   ├── 02-phase-2-procedure.md
│   ├── shared-best-practices.md # Cross-cutting docs
│   └── output-templates.md
├── scripts/
│   └── verify_domain.sh         # Verification script
└── reports/
    ├── _samples/                # Example outputs
    └── {project}/               # Project-scoped sessions
        └── {timestamp}/
```

### Session Management

Every run gets a unique timestamped directory. For multi-project use, scope by project name:

```
reports/
├── client-alpha-api/
│   └── 2025-01-15_143022/
├── internal-billing/
│   └── 2025-01-12_160000/
```

### Shared References

Not all reference docs map 1:1 to phases. Include cross-cutting documents and be explicit in each phase agent about which references to read:

```markdown
## References to Read
Primary: references/02-json-analysis.md
Also consult: references/json-api-best-practices.md
```

---

## Advanced Orchestration Patterns

### Retry with Feedback

When a phase fails validation, retry with the error message as additional context. Limit retries to 2-3 to avoid infinite loops.

### Parallel Phases

When phases are independent, run them simultaneously:

```
                 ┌─▶ Phase 2a: Code Analysis  ──┐
Phase 1 ────────┼─▶ Phase 2b: Doc Analysis   ───┼─▶ Phase 3
                 └─▶ Phase 2c: Test Analysis  ──┘
```

Use the Task tool to spawn sub-agents. Wait for all to complete, then merge in the next phase.

### Conditional Phases

Skip phases based on prior results:

```
if phase_2 complexity == "low":
    skip Phase 3 (deep analysis)
    proceed to Phase 4
```

### Human-in-the-Loop

Pause at critical decision points for human approval before proceeding.

### Checkpointing

Save state after each phase so that on failure you can resume from the last checkpoint rather than starting over.

---

## Context Passing Rules

Pass summaries and file paths between phases -- not full report content.

```json
{
  "phase_1_summary": { "tables": 42, "fields": 367 },
  "phase_1_report_path": "/session/01-report.md"
}
```

Each phase reads full prior reports only if it needs the detail. This keeps context lean.

---

## Common Pitfalls

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Over-passing context | Sending full reports to every phase | Pass summaries + paths |
| Vague contracts | "Return your findings" | Specify exact JSON structure with types |
| No failure path | Only defining success | Always define `status: "failed"` response |
| Verification theater | Script echoes LLM claims | Script does independent computation |
| Missing session isolation | Runs overwrite each other | Use timestamped directories |

---

## Real-World Examples

### Schema Optimization

5 phases: scan schemas, analyze utilization, assess impact, **verify with script**, synthesize recommendations. Result: storage cost reduction backed by empirical evidence.

### Release Validation

5 phases: analyze git diff, predict test impact, assess risk, **run actual test suite**, produce go/no-go recommendation.

### API Documentation Sync

5 phases: scan code for APIs, extract documented APIs, compare code vs docs, **run doc examples**, produce update plan.

---

## The Orchestration Equation

```
Monolithic Prompt (60k tokens, diluted attention)
    vs.
5 Focused Phases (8-12k tokens each, peak attention)
    +
Empirical Verification (deterministic scripts)
    =
Production-Ready Agent System
```

## See Also

- [Lab-Mental-Model](Lab-Mental-Model) -- the foundational mental model
- [Lab-Architecture](Lab-Architecture) -- SKILL.md anatomy
- [SKILL-md-Specification](SKILL-md-Specification) -- full specification
- [Plugin-Structure](Plugin-Structure) -- how plugins package skills
- [Data-Flow](Data-Flow) -- system data flow diagrams
