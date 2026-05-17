# Frequently Asked Questions

## General

### What is Claude Code Plugins Plus Skills?

Claude Code Plugins Plus Skills is the largest open-source marketplace for Claude Code plugins and agent skills. It provides 427 plugins and 2,747 skills across 18 categories, all installable via the `ccpi` CLI or manual copy. The project is at version 4.30.0.

- Repository: [github.com/jeremylongshore/claude-code-plugins-plus-skills](https://github.com/jeremylongshore/claude-code-plugins-plus-skills)
- Website: [tonsofskills.com](https://tonsofskills.com)

### What is the difference between a plugin and a skill?

A **skill** is a single capability defined in a `SKILL.md` file. It has frontmatter (configuration) and a body (instructions). A **plugin** is an installable package that bundles one or more skills, plus optional slash commands, agents, and documentation. Think of skills as individual tools and plugins as toolboxes. See [Plugin-Structure](Plugin-Structure) and [SKILL-md-Specification](SKILL-md-Specification).

### What is tonsofskills.com?

[tonsofskills.com](https://tonsofskills.com) is the web-based catalog and search interface for the marketplace. It is built with Astro and uses Fuse.js for fuzzy search across all plugins and skills.

### What is ccpi?

`ccpi` (published as `@intentsolutionsio/ccpi` on npm) is the CLI tool for installing, managing, and discovering plugins. Install it with `npm install -g @intentsolutionsio/ccpi`. See [Installation](Installation).

---

## Installation and Setup

### How do I install plugins?

Three methods:

1. **ccpi CLI** (recommended): `ccpi install <plugin-name>`
2. **Manual copy**: copy the plugin directory to `~/.claude/plugins/`
3. **Git clone**: clone a plugin repo directly into your plugins directory

See [Installation](Installation) for full instructions.

### How do I install skills without a plugin?

Copy a skill directory (containing `SKILL.md`) into `.claude/skills/<skill-name>/` (project-level) or `~/.claude/skills/<skill-name>/` (personal). Claude Code discovers skills automatically.

---

## Skills

### How do skills auto-activate?

Claude matches user intent against the `description` field in each skill's frontmatter. The "Use when..." phrase and trigger words tell Claude when the skill is relevant. When a user says something like "generate tests for this file," Claude looks for skills whose triggers match and activates the best one. See [Lab-Mental-Model](Lab-Mental-Model).

### What is the SKILL.md specification?

SKILL.md is the standard format for defining agent skills. It consists of YAML frontmatter (8 required marketplace-tier fields: `name`, `description`, `allowed-tools`, `version`, `author`, `license`, `compatibility`, `tags`) and a Markdown body (7 required sections: Overview, Prerequisites, Instructions, Output, Error Handling, Examples, Resources). See [SKILL-md-Specification](SKILL-md-Specification) and [Lab-Architecture](Lab-Architecture).

### What tools can a skill use?

Skills declare their tools in the `allowed-tools` frontmatter field as a CSV string OR YAML list (both are valid per schema 3.6.0). Common tools include `Read`, `Write`, `Edit`, `Grep`, `Glob`, `WebFetch`, `WebSearch`, and `Task`. Bash access must always be scoped to a namespace: `Bash(git:*)`, `Bash(npm:*)`, etc. Bare `Bash` is never allowed. See [Lab-Architecture](Lab-Architecture).

---

## Creating Content

### How do I create my own skill?

1. Plan: identify what, when, inputs, outputs, and tools
2. Write frontmatter with 8 required fields (marketplace tier)
3. Write body with 7 required sections
4. Validate against the grading rubric
5. Save to `.claude/skills/<name>/SKILL.md`
6. Test discovery and execution

The full walkthrough is in [Lab-Build-Your-Own](Lab-Build-Your-Own). Start from [Skill-Template](Skill-Template) for a blank starter.

### How do I create my own plugin?

1. Create the directory structure with `.claude-plugin/plugin.json`
2. Add skills in `skills/` subdirectories
3. Optionally add commands in `commands/`
4. Add `README.md` and `LICENSE`
5. Validate and install

See [Lab-Build-Your-Own](Lab-Build-Your-Own) and [Plugin-Structure](Plugin-Structure).

### What is the 100-point grading rubric?

Every skill is scored on a 100-point scale: A (90-100, production ready), B (80-89, good), C (70-79, needs work), D (60-69, significant issues), F (<60, major rewrite). Points are deducted for missing fields, invalid formats, unscoped Bash, missing sections, security issues, and content quality problems. See [Lab-Debugging](Lab-Debugging) and [Quality-Standards](Quality-Standards).

---

## Advanced Topics

### What are Cowork bundles?

Cowork bundles are curated collections of plugins designed to work together for a specific workflow (e.g., a full-stack development bundle combining frontend, backend, testing, and deployment plugins).

### What are SaaS skill packs?

SaaS skill packs are skill collections tailored for specific SaaS platforms (e.g., a Stripe skill pack for payment integration, a Firebase skill pack for backend services).

### How does orchestration work?

Orchestration splits complex workflows into isolated phases, each running as a subagent with its own context window, strict JSON contracts, and validation gates. A verification phase runs deterministic scripts to confirm LLM conclusions. See [Lab-Orchestration](Lab-Orchestration) and [Lab-Mental-Model](Lab-Mental-Model).

---

## Contributing and Community

### How do I contribute?

See [Contributing](Contributing) for the full guide. In summary: fork the repo, create a feature branch, add or improve plugins/skills following the standards, validate with the grading rubric, and open a pull request. See [PR-Process](PR-Process) for PR conventions.

### How do I report a security issue?

Do not open a public issue. Email the maintainers directly at the address listed in the repository's security policy. Include the affected skill/plugin name, description of the vulnerability, and steps to reproduce.

### Where do I get help?

- [GitHub Issues](https://github.com/jeremylongshore/claude-code-plugins-plus-skills/issues) for bugs and feature requests
- [GitHub Discussions](https://github.com/jeremylongshore/claude-code-plugins-plus-skills/discussions) for questions
- The [Learning Lab](Learning-Lab) tutorials for self-guided learning
- The [Glossary](Glossary) for terminology
