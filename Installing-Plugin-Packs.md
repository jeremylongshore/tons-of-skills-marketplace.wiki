# Installing Plugin Packs

Plugin packs are curated bundles of related plugins and skills designed for specific workflows or platforms.

---

## What Are Plugin Packs?

A plugin pack groups multiple skills into a single installable unit. Instead of installing plugins one at a time, you install a pack and get an entire workflow covered.

For example, the `devops-automation-pack` includes skills for CI/CD pipelines, infrastructure-as-code, container orchestration, and deployment automation.

---

## Installing via ccpi

```bash
ccpi install devops-automation-pack
```

This downloads and installs the pack with all its skills. Use `ccpi list --installed` to confirm.

---

## Installing via Claude Built-in Commands

```bash
/plugin install devops-automation-pack@claude-code-plugins-plus
```

This works inside Claude Code without the CLI installed.

---

## SaaS Skill Packs

The marketplace includes 42 SaaS skill packs covering 1,086 skills for specific platforms and services:

- **Deepgram** -- speech-to-text, transcription workflows
- **LangChain** -- LLM orchestration, RAG pipelines
- **Linear** -- issue tracking, project management
- **Gamma** -- presentation generation
- And 20+ more platforms

Each SaaS pack typically includes:

| Skill Type | Purpose |
|------------|---------|
| Install/Auth | Platform setup and authentication |
| Core Workflows | Primary use cases for the platform |
| Debugging | Common troubleshooting patterns |
| Deployment | Production deployment guides |
| Advanced Patterns | Complex integrations and optimizations |

Browse all SaaS packs at [tonsofskills.com/explore](https://tonsofskills.com/explore) and filter by the SaaS category.

---

## Category Bundles

Category bundles group all plugins in a single category into one installable unit. They are available as downloadable archives from the [Cowork page](https://tonsofskills.com/cowork).

Examples:

- All security plugins in one bundle
- All DevOps plugins in one bundle
- All AI/ML plugins in one bundle

---

## Managing Installed Plugins

### List installed packs

```bash
ccpi list --installed
```

### Update all packs

```bash
ccpi update
```

### Uninstall a pack

```bash
ccpi uninstall devops-automation-pack
```

Or via Claude:

```bash
/plugin uninstall devops-automation-pack@claude-code-plugins-plus
```

---

## Next Steps

- [Cowork Bundles](Cowork-Bundles) -- download zip archives for offline use
- [Browsing the Marketplace](Browsing-the-Marketplace) -- explore all 427 plugins
- [Installation](Installation) -- initial setup guide
- [CLI Quick Reference](CLI-Quick-Reference) -- all ccpi commands
