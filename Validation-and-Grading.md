# Validation and Grading

Every plugin and skill in the marketplace goes through automated validation. Skills are additionally scored on a 100-point grading rubric. This page covers the validation tools, what they check, and how grading works.

---

## Validation Commands

### Full Plugin Validation

```bash
./scripts/validate-all-plugins.sh
```

Runs all structural and security checks across the entire repository. Pass a specific plugin path to validate a single plugin:

```bash
./scripts/validate-all-plugins.sh plugins/[category]/[plugin-name]/
```

### Skill-Specific Validation

```bash
# All content types (skills, commands, agents)
python3 scripts/validate-skills-schema.py --verbose

# SKILL.md files only
python3 scripts/validate-skills-schema.py --skills-only

# Commands only
python3 scripts/validate-skills-schema.py --commands-only
```

### Skill Creator Validator

The `/skill-creator` skill includes a built-in validator that grades a single SKILL.md:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/validate-skill.py --grade path/to/SKILL.md
```

---

## What Gets Checked

### Structure Validation

- `plugin.json` exists and contains only [allowed fields](Plugin-Structure)
- `README.md` is present
- Valid JSON syntax in all `.json` files
- Valid YAML frontmatter in all commands, agents, and skills
- Script files have executable permissions (`chmod +x`)
- No hardcoded secrets detected

### Frontmatter Schema

- `name` is kebab-case, 1-64 characters, matches directory name
- `description` is present, 1-1024 characters, third person voice
- `allowed-tools` is a CSV string OR YAML list with scoped Bash (no bare `Bash`)
- `version`, `author`, `license` are top-level (not nested in `metadata:`)
- No invalid or unknown fields

### Security Scanning

- Dependency vulnerability scanning (MCP plugins)
- Malicious pattern detection
- Suspicious command detection (`rm -rf`, `curl` to unknown domains)
- Path traversal attempt detection
- No hardcoded secrets or API keys

See the [Security](Security) page for the full threat model.

---

## Two-Tier Validation

### Standard Tier (AgentSkills.io Minimum)

The baseline that all skills must pass:

- `name` and `description` present and valid
- Body under 500 lines
- No absolute paths
- No first/second person in description

### Enterprise Tier (Marketplace Default)

Everything in Standard, plus:

- `author` and `version` present at top level
- `allowed-tools` with scoped Bash
- Recommended body sections present
- Error handling documented
- `${CLAUDE_SKILL_DIR}` used for all internal path references
- All referenced resource files exist

---

## 100-Point Grading Rubric

Skills are scored across five pillars plus modifiers:

| Pillar | Max Points | What It Measures |
|--------|------------|------------------|
| Progressive Disclosure | 30 | Token economy, layered loading, navigation between levels |
| Ease of Use | 25 | Metadata quality, discoverability, workflow clarity |
| Utility | 20 | Problem solving depth, examples, feedback loops |
| Spec Compliance | 15 | Frontmatter correctness, naming conventions, description quality |
| Writing Style | 10 | Voice consistency, objectivity, conciseness |
| Modifiers | +/-5 | Bonuses for good patterns, penalties for anti-patterns |

### Grade Scale

| Grade | Score | Meaning |
|-------|-------|---------|
| A | 90-100 | Production ready, all sections present and substantial |
| B | 80-89 | Good quality, minor improvements possible |
| C | 70-79 | Functional but missing sections or thin content |
| D | 60-69 | Needs significant work |
| F | <60 | Missing critical elements |

### Body Section Scoring

The marketplace validator scores these specific sections:

| Section | Points | Requirement |
|---------|--------|-------------|
| `## Overview` | +4 | Present with >50 characters of content |
| `## Prerequisites` | +2 | Present |
| `## Instructions` | +3 | Present with numbered steps (1. 2. 3.) |
| `## Output` | +2 | Present |
| `## Error Handling` | +2 | Present |
| `## Examples` | +2 | Present |
| `## Resources` | +1 | Present |
| 5+ sections total | +2 | Bonus for comprehensive coverage |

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

---

## Compliance Metric

**Compliance** is the percentage of skills with zero validation warnings. The marketplace target is 90% or higher. Track compliance by running the validator with `--verbose` and counting clean results.

---

## Related Pages

- [SKILL.md Specification](SKILL-md-Specification) -- The full standard that the validator enforces
- [Frontmatter Reference](Frontmatter-Reference) -- Field-by-field reference
- [Quality Standards](Quality-Standards) -- Contributing quality expectations
- [Templates and Examples](Templates-and-Examples) -- Start from a template that passes validation
