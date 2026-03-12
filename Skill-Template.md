# Skill Template

A copy-paste `SKILL.md` skeleton with all the right sections and placeholder syntax. Fill in the placeholders and ship.

> See the [SKILL.md Specification](SKILL-md-Specification) for the full standard behind this template.

---

## The Template

Copy everything inside the code block below into a new `SKILL.md` file.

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

---

## Directory Layout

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

## Quick Start

```bash
# 1. Create the directory
mkdir -p ~/.claude/skills/my-skill/

# 2. Copy the template above into SKILL.md
# 3. Fill in frontmatter — focus on the description field
# 4. Write all 7 sections with real, service-specific content
# 5. Keep SKILL.md ≤200 lines; extract heavy content to references/

# 6. Test it
#    Invoke with /my-skill and iterate

# 7. Validate
python3 scripts/validate-skills-schema.py --skills-only

# 8. Or use /skill-creator for guided creation
```

---

*See [SKILL.md Specification](SKILL-md-Specification) for the full standard | [Skill Creator](Skill-Creator) for guided creation*
