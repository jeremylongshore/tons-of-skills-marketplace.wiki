# Your First Skill

Build a production-ready agent skill from scratch, validate it, and deploy it.

---

## What Is a Skill?

A skill is a `SKILL.md` file that teaches Claude Code **when** and **how** to perform a specific task. Unlike slash commands that require explicit `/command` triggers, skills activate automatically when Claude detects matching conversation context.

Think of a skill as a persistent onboarding guide: instead of re-explaining your requirements every conversation, the skill file carries those instructions forward permanently.

---

## The Activation Flow

```
1. INSTALL     Plugin installed or skill placed in .claude/skills/
2. STARTUP     Claude reads SKILL.md frontmatter (name, description, triggers)
3. ACTIVATE    User says something that matches trigger phrases
4. EXECUTE     Claude loads the full skill body and follows instructions
```

At startup, Claude only reads the frontmatter metadata. The full body loads on demand, keeping context usage efficient.

---

## What You Will Build

A **test-file-generator** skill that creates test files for source code files.

---

## Step 1: Plan Your Skill

Before writing anything, answer these questions:

| Question | Answer |
|----------|--------|
| **What does it do?** | Generates test files with framework-specific boilerplate |
| **When should it activate?** | When the user asks to create tests, improve coverage, or start TDD |
| **What inputs?** | Source file path, language (auto-detected), test framework |
| **What outputs?** | Test file with imports, setup, and one stub per public function |
| **What tools?** | Read (analyze source), Write (create test), Grep (find functions) |
| **Trigger phrases?** | "generate test", "create test file", "write tests for", "test coverage" |

---

## Step 2: Write the Frontmatter

The frontmatter is YAML between `---` delimiters. Six fields are required:

```yaml
---
name: test-file-generator
description: |
  Generate test files for source code files with framework-specific boilerplate.
  Use when: creating tests, improving coverage, TDD workflow.
  Triggers: generate test, create test file, write tests, test coverage.
allowed-tools: Read, Write, Grep, Bash(npm:*)
version: 1.0.0
author: Your Name <you@example.com>
license: MIT
tags: [testing, tdd, coverage, productivity]
---
```

Key rules:

- **name**: kebab-case, must match the folder name, max 64 characters
- **description**: must include "Use when..." and trigger phrases for auto-activation
- **allowed-tools**: quoted CSV string; Bash must always be scoped (e.g., `Bash(npm:*)`, never bare `Bash`)
- **version**: SemVer format (x.y.z)

Optional fields you can add: `model`, `context`, `agent`, `user-invocable`, `argument-hint`, `hooks`, `compatibility`, `compatible-with`. See [SKILL.md Specification](SKILL-md-Specification) for the full list.

---

## Step 3: Write the Body

The body is Markdown that follows the frontmatter. It must contain seven required sections.

```markdown
# Test File Generator

Generate test files for source code with appropriate boilerplate, imports,
and test case stubs based on detected language and test framework.

## Overview

Analyzes a source file to identify public functions, classes, and exports,
then generates a complete test file with correct framework boilerplate
and one test stub per public symbol.

## Prerequisites

- Source file must exist and be readable
- Project should have a test framework installed (pytest, Jest, Vitest)
- Test directory structure should follow project conventions

## Instructions

### Step 1: Analyze Source File

Use the **Read** tool to read the source file. Detect the programming
language from the file extension and identify public functions and classes.

### Step 2: Determine Test Framework

Use **Grep** to find framework config files:
- Python: `pytest.ini`, `conftest.py`, or `setup.cfg`
- JS/TS: `jest.config.*`, `vitest.config.*`, or `.mocharc.*`
- Go: use the standard `testing` package

### Step 3: Determine Test File Path

Follow project conventions:
- Python: `src/module.py` -> `tests/test_module.py`
- JS/TS: `src/module.ts` -> `src/module.test.ts`
- Go: `module.go` -> `module_test.go` (same directory)

### Step 4: Generate Test File

Use **Write** to create the test file with framework imports,
source module imports, setup/teardown scaffolding, and one test
stub per public function with a TODO marker.

For detailed per-language templates, see:
`${CLAUDE_SKILL_DIR}/references/implementation.md`

## Output

Return a summary listing the created file, generated stubs,
and the command to run the tests.

## Error Handling

| Scenario | Action |
|----------|--------|
| Source file not found | Return error with path suggestion |
| Test file already exists | Ask user whether to overwrite or append |
| Cannot detect language | Ask user to specify |
| No framework detected | Use language defaults, suggest installing one |

## Examples

**Python**: "Generate tests for src/calculator.py" reads the file,
detects pytest, creates tests/test_calculator.py with stubs for
add(), subtract(), multiply().

**TypeScript**: "Create tests for src/utils/parser.ts" detects
Vitest, creates src/utils/parser.test.ts with stubs for all exports.

## Resources

- [pytest docs](https://docs.pytest.org/)
- [Jest docs](https://jestjs.io/docs/getting-started)
- [Vitest docs](https://vitest.dev/guide/)
- See `${CLAUDE_SKILL_DIR}/references/implementation.md` for templates
```

### Body Rules

- **Purpose statement**: the first paragraph after `# Title` must be 1-2 sentences, max 400 characters
- **Target length**: 150 lines or fewer (500 absolute max)
- **Heavy content**: offload to a `references/` subdirectory using Progressive Disclosure Architecture (PDA)
- **Path variable**: use `${CLAUDE_SKILL_DIR}` to reference files within the skill directory

---

## Step 4: Add References (Optional)

If your skill needs detailed templates, examples, or lookup tables, create a `references/` directory:

```
test-file-generator/
├── SKILL.md
└── references/
    └── implementation.md
```

Reference it from the body:

```markdown
See `${CLAUDE_SKILL_DIR}/references/implementation.md` for full templates.
```

Claude loads reference files only when the skill activates, keeping startup overhead minimal.

---

## Step 5: Save the Skill

For personal use, save to your home directory:

```bash
mkdir -p ~/.claude/skills/test-file-generator
# Save SKILL.md into that directory
```

For a project, save to the project root:

```bash
mkdir -p .claude/skills/test-file-generator
# Save SKILL.md into that directory
```

Skill discovery locations (lowest to highest priority):

| Location | Scope |
|----------|-------|
| `~/.claude/skills/` | Personal (all projects) |
| `.claude/skills/` | Project-specific |
| Plugin `skills/` | Marketplace plugins |
| Built-in | Platform defaults |

---

## Step 6: Test the Skill

Run through this checklist:

1. **Discovery**: Ask Claude "List available skills" -- your skill should appear
2. **Auto-invocation**: Say "Generate tests for myfile.py" -- Claude should activate the skill automatically
3. **Manual invocation**: Type `/test-file-generator myfile.py`
4. **Output**: Verify the generated test file has correct boilerplate and stubs
5. **Error handling**: Try a non-existent file and confirm a helpful error message

---

## Step 7: Validate with the Grading Rubric

Every skill in the marketplace is graded on a 100-point scale:

| Dimension | Weight | What It Measures |
|-----------|--------|------------------|
| Progressive Disclosure | 30 pts | File length, references/ usage, navigation |
| Ease of Use | 25 pts | Metadata quality, discoverability, workflow clarity |
| Utility | 20 pts | Problem solving, flexibility, error handling |
| Spec Compliance | 15 pts | Frontmatter validity, naming, description quality |
| Writing Style | 10 pts | Imperative voice, objectivity, conciseness |

Grades: **A** (90-100), **B** (80-89), **C** (70-79), **D** (60-69), **F** (<60)

Run the validator:

```bash
python3 scripts/validate-skills-schema.py --verbose --skills-only
```

Target a B grade (80+) at minimum. The marketplace average is 87/100.

---

## Common Mistakes to Avoid

- Using camelCase or snake_case for the name (must be kebab-case)
- Writing `allowed-tools` as an array instead of a quoted CSV string
- Using bare `Bash` instead of scoped `Bash(npm:*)` or `Bash(git:*)`
- Forgetting "Use when..." and trigger phrases in the description
- Exceeding 150 lines without using PDA and `references/`
- Using the deprecated `${CLAUDE_PLUGIN_ROOT}` instead of `${CLAUDE_SKILL_DIR}`
- Missing any of the 7 required body sections

---

## Next Steps

- [SKILL.md Specification](SKILL-md-Specification) -- complete spec reference
- [Skill Template](Skill-Template) -- copy-paste starter template
- [How Skills Work](How-Skills-Work) -- architecture deep dive
- [Your First Plugin](Your-First-Plugin) -- package skills into a plugin
- [Contributing](Contributing) -- submit to the marketplace
