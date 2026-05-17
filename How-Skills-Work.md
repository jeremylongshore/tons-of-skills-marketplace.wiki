# How Skills Work

A technical guide to Claude Code Agent Skills -- how they are discovered, activated, and executed.

---

## What Are Agent Skills?

Agent Skills are `SKILL.md` files that teach Claude Code **when** and **how** to perform specific tasks. Each skill is a Markdown file with YAML frontmatter metadata and a structured body of instructions.

Skills are the primary extension point for Claude Code. The marketplace contains 2,747 validated skills across 18 categories.

---

## Skills vs. Commands

| | Skills | Commands |
|---|--------|----------|
| **Invocation** | Automatic (intent-matched) | Explicit (`/slash` trigger) |
| **Discovery** | Claude reads frontmatter at startup | Listed in command palette |
| **Context loading** | On demand (frontmatter first, body later) | Full file loaded on invocation |
| **Best for** | Recurring workflows, domain expertise | One-off actions, user-initiated tasks |

Both can coexist in the same plugin. Use skills for anything Claude should recognize and activate on its own. Use commands for actions the user explicitly requests.

---

## The Activation Flow

```
1. INSTALL     /plugin install ansible-playbook-creator@claude-code-plugins-plus
2. STARTUP     Claude reads SKILL.md frontmatter -> learns trigger phrases
3. ACTIVATE    User says "create an ansible playbook for Apache"
4. EXECUTE     Claude matches trigger -> reads full skill body -> follows instructions
```

### Step-by-step detail

**Install**: The skill directory is placed in one of the discovery locations (see below). No restart needed for project-level skills.

**Startup**: Claude scans all skill directories and reads only the YAML frontmatter from each `SKILL.md`. This gives Claude the skill name, description, trigger phrases, and tool permissions -- without loading the full body into context.

**Activate**: When the user says something that matches the trigger phrases in a skill's description, Claude selects that skill through its internal `Skill` meta-tool. The skill's full Markdown body is then loaded into context.

**Execute**: Claude follows the instructions in the body, using only the tools listed in `allowed-tools`.

---

## Where Skills Live

Skills are discovered from four locations, listed from lowest to highest priority:

| Priority | Location | Scope |
|----------|----------|-------|
| 1 (lowest) | `~/.claude/skills/` | Personal (all projects) |
| 2 | `.claude/skills/` | Project-specific |
| 3 | Plugin `skills/` directory | Marketplace plugins |
| 4 (highest) | Built-in | Platform defaults |

If two skills share the same name, the higher-priority location wins.

---

## Progressive Disclosure Architecture (PDA)

PDA is the design principle that keeps skills fast and context-efficient:

1. **Frontmatter** loads at startup (minimal context cost)
2. **Body** loads only when the skill activates (target: 150 lines max)
3. **References** load only when the body explicitly requests them

Heavy content -- lookup tables, detailed templates, advanced patterns -- belongs in a `references/` subdirectory:

```
my-skill/
├── SKILL.md              # Frontmatter + concise body (<=150 lines)
└── references/
    ├── implementation.md  # Detailed templates
    └── patterns.md        # Advanced patterns
```

Reference files from the body using the path variable:

```markdown
See `${CLAUDE_SKILL_DIR}/references/implementation.md` for full templates.
```

---

## Frontmatter: The Metadata Layer

Frontmatter is the YAML block between `---` delimiters at the top of `SKILL.md`. It tells Claude everything it needs to know before loading the full skill.

### Required fields

```yaml
---
name: my-skill-name                      # kebab-case, matches folder name
description: |                           # Must include "Use when..." and triggers
  Describe what this skill does.
  Use when building X or deploying Y.
  Triggers: build X, deploy Y, create X workflow.
allowed-tools: Read, Write, Bash(npm:*)  # Comma-separated, Bash always scoped
version: 1.0.0                           # SemVer
author: Your Name <you@example.com>
license: MIT
---
```

### Optional fields

| Field | Purpose | Example |
|-------|---------|---------|
| `model` | Override the LLM model | `sonnet`, `haiku`, `opus` |
| `context` | Run in subagent | `fork` |
| `agent` | Subagent type | `Explore` |
| `user-invocable` | Hide from `/` menu | `false` |
| `argument-hint` | Autocomplete hint | `"<file-path>"` |
| `hooks` | Lifecycle hooks | `{}` |
| `compatibility` | Environment requirements | `"Node.js >= 18"` |
| `compatibility` | Platform compatibility (free-text) | `Designed for Claude Code` |
| `tags` | Discovery tags | `[devops, ci]` |

---

## Tool Permissions: The Security Boundary

The `allowed-tools` field controls exactly which tools a skill can use. This is the security boundary.

### Valid tools

`Read`, `Write`, `Edit`, `Bash`, `Glob`, `Grep`, `WebFetch`, `WebSearch`, `Task`, `TodoWrite`, `NotebookEdit`, `AskUserQuestion`, `Skill`

### Bash scoping

Bash must always be scoped to specific commands. Never use bare `Bash`.

```yaml
# Correct -- scoped
allowed-tools: Read, Write, Bash(git:*), Bash(npm:*)

# Wrong -- unscoped
allowed-tools: Read, Write, Bash
```

Scoped patterns limit what system commands the skill can run:
- `Bash(git:*)` -- any git subcommand
- `Bash(npm:*)` -- any npm subcommand
- `Bash(python3:*)` -- any python3 invocation
- `Bash(ansible:*)` -- any ansible command

---

## The ${CLAUDE_SKILL_DIR} Path Variable

Use `${CLAUDE_SKILL_DIR}` to reference files relative to the skill's directory. This makes skills portable across different installation locations.

```markdown
See `${CLAUDE_SKILL_DIR}/references/implementation.md` for details.
```

This variable replaced the deprecated `{baseDir}` syntax. All 2,747 skills in the marketplace use the current variable.

---

## The Skill Meta-Tool

Skills do not live in the system prompt. They exist as entries in a meta-tool called `Skill`:

```javascript
tools: [
  { name: "Read", ... },
  { name: "Write", ... },
  {
    name: "Skill",
    inputSchema: { command: string },
    description: "<available_skills>..."
  }
]
```

When Claude decides to activate a skill, it calls the `Skill` tool internally. The skill body then loads into the conversation context.

---

## Skill Quality Grading

Every skill in the marketplace is scored on a 100-point rubric:

| Dimension | Weight |
|-----------|--------|
| Progressive Disclosure | 30 pts |
| Ease of Use | 25 pts |
| Utility | 20 pts |
| Spec Compliance | 15 pts |
| Writing Style | 10 pts |

Grades: **A** (90-100), **B** (80-89), **C** (70-79), **D** (60-69), **F** (<60). The marketplace average is 87/100.

---

## Next Steps

- [SKILL.md Specification](SKILL-md-Specification) -- full frontmatter and body spec
- [Your First Skill](Your-First-Skill) -- hands-on tutorial
- [Skill Template](Skill-Template) -- copy-paste starter
- [Your First Plugin](Your-First-Plugin) -- package skills into a plugin
