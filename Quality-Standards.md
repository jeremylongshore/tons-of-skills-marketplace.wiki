# Quality Standards

All plugins and skills in the marketplace must meet baseline quality standards. This page covers code quality, documentation, security, and style requirements.

---

## Code Quality

- **Clear and readable** -- Others should understand your code without extensive explanation.
- **Well-commented** -- Explain complex logic with inline comments. All magic numbers (values >= 200) in code blocks must have an inline comment.
- **Error handling** -- Handle edge cases gracefully. Bash scripts should use `set -euo pipefail`. Dangerous commands (`rm`, `curl`, `pip`, `npm`, `docker`, `kubectl`) must include error handling.
- **No warnings** -- Code should run without warnings or errors.
- **Minimal dependencies** -- Keep external dependencies to a minimum and ensure they are up to date.

---

## Documentation Quality

- **Clear installation steps** -- Anyone should be able to install and use your plugin by following the README alone.
- **Working examples** -- Examples should be copy-paste ready. Show both input and expected output.
- **Accurate information** -- No outdated or incorrect details. Keep documentation in sync with functionality.
- **Proper formatting** -- Use Markdown correctly. Code blocks specify the language. Headers use sentence case.

---

## Security Standards

- **No secrets in code** -- Never hardcode API keys, passwords, tokens, or credentials. Use environment variables.
- **Input validation** -- Validate all user inputs before processing.
- **Principle of least privilege** -- Request only the permissions your plugin needs.
- **Scoped Bash** -- In SKILL.md `allowed-tools`, never use bare `Bash`. Always scope it: `Bash(git:*)`, `Bash(npm:*)`.
- **Minimal dependencies** -- Fewer dependencies means a smaller attack surface. Keep them updated.

CI runs secret scanning and dangerous pattern detection on every PR. See [CI/CD Pipeline](CI-CD-Pipeline) for details.

---

## Style Guidelines

### Markdown

- Headers use sentence case
- **Bold** for emphasis, *italic* for introducing terms
- `code` for commands, file names, and identifiers
- Code blocks always specify the language (` ```bash `, ` ```json `, etc.)

### JSON

```json
{
  "useTwoSpaces": true,
  "quotesDouble": true,
  "trailingCommas": false,
  "sortKeys": false
}
```

### Bash Scripts

```bash
#!/bin/bash
# Clear comment explaining the script's purpose

set -euo pipefail

# Use descriptive variable names
file_path="/path/to/file"

# Check for errors
if [[ ! -f "$file_path" ]]; then
  echo "Error: File not found"
  exit 1
fi

# Use functions for complex logic
function process_file() {
  local file="$1"
  # Processing logic
}
```

---

## SKILL.md Grading Rubric

Skills submitted to the marketplace are graded on a 100-point scale across five pillars:

| Pillar | Max Points | What It Measures |
|--------|-----------|------------------|
| Progressive Disclosure | 30 | Token economy, layered structure, navigation |
| Ease of Use | 25 | Metadata completeness, discoverability, workflow clarity |
| Utility | 20 | Problem solving, examples, feedback loops |
| Spec Compliance | 15 | Frontmatter correctness, naming, description quality |
| Writing Style | 10 | Voice, objectivity, conciseness |
| Modifiers | +/-5 | Bonuses and penalties for specific patterns |

| Grade | Score | Meaning |
|-------|-------|---------|
| A | 90-100 | Production ready, all sections present and substantial |
| B | 80-89 | Good quality, minor improvements possible |
| C | 70-79 | Functional but missing sections or thin content |
| D | 60-69 | Needs significant work |
| F | < 60 | Missing critical elements |

For the full specification of scored sections, frontmatter requirements, and content quality rules, see the [SKILL.md Specification](SKILL-md-Specification).

Run the validator locally before submitting:

```bash
python3 scripts/validate-skills-schema.py --skills-only --verbose
```

See [Validation and Grading](Validation-and-Grading) for detailed scoring breakdowns and how to improve your grade.

---

**See also:** [Contributing](Contributing) | [PR Process](PR-Process) | [SKILL.md Specification](SKILL-md-Specification) | [Validation and Grading](Validation-and-Grading)
