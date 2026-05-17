# Lab: Debugging and Validation

[![Open In Colab - Advanced](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/skills/04-advanced-patterns.ipynb) (Advanced Patterns)
&nbsp;&nbsp;
[![Open In Colab - Validation](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/skills/05-skill-validation.ipynb) (Validation)

**Track**: Skills | **Level**: Advanced | **Time**: 45 minutes

This page covers debugging common skill issues, advanced skill patterns, and the 100-point validation rubric. Based on `skills/04-advanced-patterns.ipynb` and `skills/05-skill-validation.ipynb`.

---

## Common Skill Issues

### Skill Not Discovered

- SKILL.md must be in `.claude/skills/<name>/SKILL.md` (project) or `~/.claude/skills/<name>/SKILL.md` (personal)
- File must be named exactly `SKILL.md` (case-sensitive)
- Frontmatter must be valid YAML between `---` delimiters

### Skill Not Auto-Activating

- Check the `description` field for "Use when..." phrases and trigger words
- Triggers must match how users naturally phrase requests
- If `user-invocable: false` is set, the skill only activates via other skills, not from user input

### Wrong Tools Available

- `allowed-tools` must be a quoted CSV string, not a YAML array
- Bash must be scoped: `Bash(git:*)` not bare `Bash`
- Check for typos in tool names (case-sensitive: `Read` not `read`)

### Skill Too Slow

- Body may be too large -- target 150 lines, use PDA for overflow
- Model selection matters: `haiku` for simple tasks, `sonnet` for complex reasoning
- Avoid loading unnecessary context; use `references/` for heavy content

---

## Advanced Patterns

### Multi-Phase Skills (Progressive Context Loading)

Large skills waste context by loading everything upfront. Instead, load only the current phase and use `references/` for subsequent phases:

```markdown
# Phase 1: Discovery
[Current phase instructions -- 100 lines]

For Phase 2 details, see:
${CLAUDE_SKILL_DIR}/references/phase-2.md
```

Benefits: 70-80% context reduction, faster invocation, clearer instructions.

### Skill Composition

Skills can delegate to other skills. An orchestrator skill coordinates specialized skills:

```markdown
## Step 1: Validate Input
Delegate to the schema-validator skill.

## Step 2: Process Data
Delegate to the data-transformer skill.

## Step 3: Generate Output
Delegate to the report-generator skill.
```

Each component skill can be tested independently.

### Subagent Orchestration (context: fork)

Use the `context: fork` frontmatter field and the Task tool to spawn sub-agents for parallel work:

```yaml
context: fork
agent: Explore
allowed-tools: "Read,Grep,Bash(test:*),Task"
```

When to use sub-agents:

| Scenario | Sub-agents? | Why |
|----------|------------|-----|
| Sequential steps | No | Main agent is faster |
| Parallel operations | Yes | Concurrent execution |
| Independent tasks | Yes | Isolation prevents conflicts |
| Heavy analysis | Yes | Distribute cognitive load |

Task tool usage must be justified in the skill body.

### Tool Authorization Patterns

| Security Level | Example | Use Case |
|---------------|---------|----------|
| Safe | `Read,Write` | File I/O only |
| Scoped | `Bash(git:*)` | Git operations only |
| Multi-scoped | `Bash(git:*),Bash(npm:*)` | Git + npm |
| Unscoped `Bash` | **Blocked** | Never allowed |

---

## The 100-Point Grading Rubric

Every skill is scored on a 100-point scale across multiple categories.

### Grade Scale

| Grade | Score | Meaning |
|-------|-------|---------|
| **A** | 90-100 | Production ready |
| **B** | 80-89 | Good, minor improvements needed |
| **C** | 70-79 | Needs work |
| **D** | 60-69 | Significant issues |
| **F** | < 60 | Major rewrite needed |

### Point Deductions

| Issue | Category | Deduction | Severity |
|-------|----------|-----------|----------|
| Missing required frontmatter field | `[frontmatter]` | -15 per field | CRITICAL |
| Invalid field format | `[frontmatter]` | -10 | CRITICAL |
| Bare (unscoped) Bash | `[frontmatter]` | -15 | CRITICAL |
| `allowed-tools` as array | `[frontmatter]` | -10 | CRITICAL |
| Missing required body section | `[body]` | -5 per section | HIGH |
| Body exceeds 500 lines | `[body]` | -10 | HIGH |
| Body exceeds 2,000 words | `[body]` | -8 | HIGH |
| Hardcoded secrets | `[scripts]` | -15 | CRITICAL |
| Absolute paths | `[scripts]` | -15 | CRITICAL |
| Content quality issue | `[content-quality]` | -3 per issue | MEDIUM |

### Validation Categories

| Category | What It Checks |
|----------|---------------|
| `[frontmatter]` | Required fields, formats, naming, tool authorization |
| `[body]` | Required sections, size limits |
| `[content-quality]` | Purpose statements, code blocks, magic numbers |
| `[scripts]` | Secrets detection, absolute paths, security |

---

## Fixing Common Validation Failures

### "Missing required field"

Add all 8 required marketplace-tier fields: `name`, `description`, `allowed-tools`, `version`, `author`, `license`, `compatibility`, `tags`.

### "allowed-tools must be CSV string"

Change from array syntax to quoted CSV:

```yaml
# wrong
allowed-tools: [Read, Write]

# right
allowed-tools: "Read,Write"
```

### "Bash must be scoped"

Never use bare `Bash`. Always scope to a namespace:

```yaml
# wrong
allowed-tools: "Read,Bash"

# right
allowed-tools: "Read,Bash(git:*),Bash(npm:*)"
```

### "Version must be SemVer"

Use three parts: `MAJOR.MINOR.PATCH`.

```yaml
# wrong
version: 1.0

# right
version: 1.0.0
```

### "Missing required section"

Include all 7 body sections: Overview, Prerequisites, Instructions, Output, Error Handling, Examples, Resources.

### "Absolute path detected"

Replace absolute paths with the portable variable:

```markdown
<!-- wrong -->
See /home/user/scripts/analyze.sh

<!-- right -->
See ${CLAUDE_SKILL_DIR}/scripts/analyze.sh
```

### "Body exceeds limits"

Move detailed content into `${CLAUDE_SKILL_DIR}/references/implementation.md` and reference it from the main body. This is the Progressive Disclosure Architecture (PDA) pattern.

---

## Security Scanning

The validator scans for:

- **AWS keys**: patterns matching `AKIA[0-9A-Z]{16}`
- **Generic API keys**: 32+ character alphanumeric strings
- **Private keys**: `BEGIN RSA PRIVATE KEY` or `BEGIN PRIVATE KEY`
- **Absolute paths**: `/home/`, `/Users/`, `~/`
- **Hardcoded passwords**: common password assignment patterns

Files in `tests/fixtures/` and content containing `EXAMPLE`, `DUMMY`, or `test-` are exempted.

## CI Integration

### Pre-Commit Hook

```bash
#!/bin/bash
for skill in $(git diff --cached --name-only | grep 'SKILL\.md$'); do
  python3 scripts/validate-skill.py "$skill"
  if [ $? -ne 0 ]; then
    echo "Validation failed for $skill"
    exit 1
  fi
done
```

### GitHub Actions

```yaml
name: Validate Skills
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: python3 scripts/validate-all-skills.py
```

## See Also

- [Quality-Standards](Quality-Standards) -- full quality standards documentation
- [SKILL-md-Specification](SKILL-md-Specification) -- the complete specification
- [Lab-Architecture](Lab-Architecture) -- understand skill anatomy
- [Lab-Build-Your-Own](Lab-Build-Your-Own) -- build and test skills
- [Lab-Orchestration](Lab-Orchestration) -- multi-skill workflows
