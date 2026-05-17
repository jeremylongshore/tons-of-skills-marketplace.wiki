# Glossary

Key terms used throughout the Claude Code Plugins Plus Skills ecosystem, in alphabetical order.

---

**Agent Skills** -- Capabilities defined in SKILL.md files that Claude Code can discover and execute. Each skill has YAML frontmatter (configuration) and a Markdown body (instructions). See [SKILL-md-Specification](SKILL-md-Specification).

**Allowed-Tools** -- A required frontmatter field in SKILL.md that declares which tools the skill may use. Either a CSV string OR a YAML list (both valid per schema 3.6.0). Bash must always be scoped: `Bash(git:*)`, never bare `Bash`. See [Lab-Architecture](Lab-Architecture).

**Astro** -- The static site framework used to build [tonsofskills.com](https://tonsofskills.com), the web-based catalog and search interface for the marketplace.

**Category Bundle** -- A collection of plugins grouped by domain (e.g., "security", "database", "testing"). The marketplace organizes its 427 plugins across 18 categories. See [Plugin-Categories](Plugin-Categories).

**ccpi** -- The CLI tool for installing, managing, and discovering plugins. Published as `@intentsolutionsio/ccpi` on npm. Install with `npm install -g @intentsolutionsio/ccpi`. See [Installation](Installation).

**Claude Code** -- Anthropic's official CLI for Claude. The host environment in which plugins and skills run. Skills extend Claude Code's capabilities through the SKILL.md format.

**Colab** -- Google Colaboratory. The [Learning Lab](Learning-Lab) tutorials are Jupyter notebooks that can be opened directly in Colab for interactive, browser-based execution.

**Commands** -- Slash-command shortcuts defined as Markdown files in a plugin's `commands/` directory. They appear in Claude's slash menu (e.g., `/review`). Simpler than skills -- they have minimal frontmatter and a Markdown body.

**Cowork Bundle** -- A curated collection of plugins designed to work together for a specific workflow, such as full-stack development or data engineering.

**Extended Catalog** -- The full catalog of all 427 plugins and 2,747 skills available in the marketplace, searchable via [tonsofskills.com](https://tonsofskills.com) or the ccpi CLI. See [Two-Catalog-System](Two-Catalog-System).

**Frontmatter** -- The YAML configuration block at the top of a SKILL.md file, delimited by `---`. Contains 8 required marketplace-tier fields (`name`, `description`, `allowed-tools`, `version`, `author`, `license`, `compatibility`, `tags`) and optional fields (`model`, `tags`, `context`, etc.). See [Lab-Architecture](Lab-Architecture).

**Fuse.js** -- A lightweight fuzzy-search library used by [tonsofskills.com](https://tonsofskills.com) to provide instant search across all plugins and skills.

**Marketplace** -- The complete collection of plugins and skills in the claude-code-plugins-plus-skills repository. Currently contains 427 plugins and 2,747 skills across 18 categories.

**MCP (Model Context Protocol)** -- A protocol for connecting Claude to external tools and data sources via MCP servers. Some plugins integrate MCP servers to provide capabilities beyond file I/O and Bash. See [Plugin-Structure](Plugin-Structure).

**Mega-zip** -- A single downloadable archive containing the entire marketplace for offline installation or bulk deployment.

**Monorepo** -- The repository structure used by claude-code-plugins-plus-skills. All 427 plugins live in a single repository, managed with pnpm workspaces and synchronized via the sync-marketplace pipeline.

**PDA (Progressive Disclosure Architecture)** -- A pattern for keeping SKILL.md files lean (target 150 lines). Detailed implementation content is moved into `references/` files and loaded on demand via `${CLAUDE_SKILL_DIR}/references/implementation.md`. See [Lab-Architecture](Lab-Architecture).

**Plugin** -- An installable package that bundles one or more skills, optional commands, optional agents, and documentation. Identified by a `.claude-plugin/plugin.json` manifest file. See [Plugin-Structure](Plugin-Structure).

**plugin.json** -- The manifest file for a plugin, located at `.claude-plugin/plugin.json`. Contains metadata: `name`, `version`, `description`, `author`, `license`, `keywords`, `category`, and `repository`. See [Plugin-Structure](Plugin-Structure).

**pnpm** -- The package manager used for workspace management in the monorepo. Required for development and building.

**SaaS Skill Pack** -- A skill collection tailored for a specific SaaS platform (e.g., Stripe, Firebase, Supabase). Provides domain-specific skills for common integration tasks.

**SKILL.md** -- The standard file format for defining an agent skill. Two parts: YAML frontmatter (configuration) and Markdown body (instructions with 7 required sections). See [SKILL-md-Specification](SKILL-md-Specification).

**Slug** -- The URL-friendly identifier for a plugin or skill, derived from its kebab-case name. Used in URLs on [tonsofskills.com](https://tonsofskills.com) and in the ccpi CLI.

**Sync-marketplace** -- The CI/CD pipeline that synchronizes plugin metadata, validates skills, generates the search index, and publishes updates to the catalog. See [CI-CD-Pipeline](CI-CD-Pipeline).

**Tool Permissions** -- The security model that restricts which tools a skill can use. Declared in the `allowed-tools` frontmatter field. Bash access must always be scoped to a namespace. See [Lab-Debugging](Lab-Debugging).

**Validation** -- The process of checking a SKILL.md against the specification using the 100-point grading rubric. Checks frontmatter fields, body sections, size limits, security, and content quality. See [Lab-Debugging](Lab-Debugging) and [Quality-Standards](Quality-Standards).

**Subagent** -- An isolated Claude instance spawned by a skill using `context: fork` and the Task tool. Each subagent gets a fresh context window, preventing cross-contamination between phases. See [Lab-Orchestration](Lab-Orchestration).

**Tags** -- An optional YAML array field in SKILL.md frontmatter used for categorization and discovery (e.g., `tags: [testing, tdd, coverage]`). Not required but recommended for marketplace searchability.

**Test Harness Pattern** -- An orchestration approach where an orchestrator skill spawns sequential phases, validates each output via JSON contracts, and includes an empirical verification phase that runs deterministic scripts. See [Lab-Mental-Model](Lab-Mental-Model).

**Trigger Phrases** -- Keywords and short phrases included in a skill's `description` field that help Claude match user intent to the correct skill. For example: `Triggers: generate test, create test file, write tests`. See [Lab-Architecture](Lab-Architecture).

**Two-Catalog System** -- The marketplace's dual-catalog architecture: a curated core catalog bundled with the repository and an extended catalog available via [tonsofskills.com](https://tonsofskills.com). See [Two-Catalog-System](Two-Catalog-System).

**Validation Gate** -- A checkpoint in an orchestrated workflow where the orchestrator verifies that a phase's JSON output is valid, the report file exists, and all required keys are present before proceeding to the next phase. See [Lab-Orchestration](Lab-Orchestration).

**Verification Phase** -- A phase in an orchestrated workflow that runs deterministic code (scripts) against real data and compares the results to prior LLM conclusions. Produces a reconciliation report of confirmed, revised, and unexpected findings. See [Lab-Orchestration](Lab-Orchestration).

**Version (SemVer)** -- Skills and plugins use three-part semantic versioning: `MAJOR.MINOR.PATCH` (e.g., `1.0.0`). Two-part versions like `1.0` are invalid. See [Lab-Architecture](Lab-Architecture).

**${CLAUDE_SKILL_DIR}** -- A runtime variable that resolves to the directory containing the current skill's SKILL.md file. Used for portable path references (e.g., `${CLAUDE_SKILL_DIR}/references/implementation.md`). Always use this instead of absolute paths.
