# Templates and Examples

The repository provides starter templates and a guided skill creator to help you build plugins quickly. This page covers the available templates, the skill creator tool, and a walkthrough of creating a plugin from scratch.

---

## Available Templates

The `templates/` directory in the [repository](https://github.com/jeremylongshore/claude-code-plugins-plus-skills) contains four starter templates:

| Template | Contents | Best For |
|----------|----------|----------|
| `minimal` | `plugin.json` + `README.md` | Learning the basics, single-skill plugins |
| `command` | Adds a `commands/*.md` slash command | Plugins with explicit user-invoked commands |
| `agent` | Adds an `agents/*.md` custom agent | Plugins that define specialized agents |
| `full` | Commands, agents, and skills directories | Complete plugins with multiple capabilities |

Each template includes valid `plugin.json` metadata and placeholder content that passes the [validation pipeline](Validation-and-Grading).

---

## Skill Template

The [Skill Template](Skill-Template) wiki page provides a complete, copy-paste-ready `SKILL.md` file with:

- Valid frontmatter with all recommended fields
- All 7 marketplace-scored body sections (Overview, Prerequisites, Instructions, Output, Error Handling, Examples, Resources)
- A pre-ship checklist
- The recommended directory layout

Start from this template to ensure your skill scores well on the [100-point grading rubric](Validation-and-Grading).

---

## Skill Creator

The [Skill Creator](Skill-Creator) is a built-in skill (`/skill-creator`) that guides you through creating a new skill interactively. It handles:

- Frontmatter generation with proper field ordering
- Body section scaffolding
- Built-in validation and grading
- Evaluation scenario generation (`evals/evals.json`)
- Description optimization with trigger phrase testing

Invoke it with `/skill-creator` in Claude Code.

---

## Creating a Plugin from Template

Here is the workflow for creating a new plugin from a template:

### 1. Copy the template

```bash
# Choose a template and copy it to the correct category
cp -r templates/full plugins/[category]/my-plugin-name
```

### 2. Edit plugin.json

Fill in the required fields in `.claude-plugin/plugin.json`:

```json
{
  "name": "my-plugin-name",
  "version": "1.0.0",
  "description": "What this plugin does",
  "author": "Your Name <you@example.com>"
}
```

See [Plugin Structure](Plugin-Structure) for the complete list of allowed fields.

### 3. Write your SKILL.md

Edit `skills/my-skill/SKILL.md` using the [Frontmatter Reference](Frontmatter-Reference) and the [SKILL.md Specification](SKILL-md-Specification) as guides. Focus on:

- A strong `description` field with what/when/trigger phrases
- Scoped `allowed-tools` (see [Tool Permissions Guide](Tool-Permissions-Guide))
- All 7 marketplace-scored body sections

### 4. Add to the catalog

Add an entry to `.claude-plugin/marketplace.extended.json` and sync:

```bash
pnpm run sync-marketplace
```

### 5. Validate

```bash
# Full plugin validation
./scripts/validate-all-plugins.sh plugins/[category]/my-plugin-name/

# Skill-specific grading
python3 scripts/validate-skills-schema.py --skills-only --verbose
```

See [Validation and Grading](Validation-and-Grading) for what gets checked and how scoring works.

---

## Related Pages

- [Skill Template](Skill-Template) -- Copy-paste SKILL.md starter
- [Skill Creator](Skill-Creator) -- Guided interactive skill creation
- [Plugin Structure](Plugin-Structure) -- Directory layout and plugin.json fields
- [SKILL.md Specification](SKILL-md-Specification) -- The full skill standard
- [Validation and Grading](Validation-and-Grading) -- Rubric and validation commands
