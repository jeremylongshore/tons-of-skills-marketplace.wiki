# Contributing Guide

Thank you for your interest in contributing. This marketplace thrives on community contributions. Whether you are submitting a plugin, improving documentation, or reporting bugs, your help makes this resource better for everyone.

---

## Ways to Contribute

- **Submit new plugins** -- Share your creations with the community
- **Improve existing plugins** -- Bug fixes, enhancements, documentation
- **Write documentation** -- Help others understand plugins and skills
- **Report bugs** -- Help identify and fix issues
- **Suggest features** -- Ideas for improving the marketplace
- **Review pull requests** -- Help maintain [quality standards](Quality-Standards)

---

## Plugin Requirements

Every submitted plugin **must** include:

1. **Valid `.claude-plugin/plugin.json`** -- All required fields filled in, valid JSON (test with `jq`), accurate semver version number.
2. **Comprehensive README.md** -- What the plugin does, installation instructions, usage examples with code blocks, requirements, files explanation, and license info.
3. **LICENSE file** -- MIT or Apache-2.0 recommended. Must be compatible with the marketplace license.
4. **Working functionality** -- Tested locally before submission. All commands, hooks, and agents work as documented.
5. **Security compliance** -- No hardcoded secrets, API keys, or credentials. Use environment variables for sensitive data. Scripts validate inputs. No destructive operations without confirmation.
6. **Proper permissions** -- All shell scripts are executable (`chmod +x`).

---

## Submission Process

### 1. Fork the Repository

```bash
git clone https://github.com/YOUR-USERNAME/claude-code-plugins-plus-skills.git
cd claude-code-plugins-plus-skills
```

### 2. Create Your Plugin

```bash
# Option A: Use a template
cp -r templates/command-plugin plugins/community/my-plugin

# Option B: Start from scratch
mkdir -p plugins/community/my-plugin/.claude-plugin
mkdir -p plugins/community/my-plugin/commands
```

### 3. Develop Your Plugin

Create `.claude-plugin/plugin.json` with accurate metadata, add your commands/agents/hooks, write a comprehensive README.md, add a LICENSE file, and make scripts executable.

### 4. Test Locally

Set up a test marketplace, install your plugin, and verify all functionality. See [Your First Plugin](Your-First-Plugin) for detailed testing steps.

### 5. Update the Marketplace Catalog

Edit `.claude-plugin/marketplace.extended.json` to add your plugin entry, then regenerate the CLI-facing catalog with `pnpm run sync-marketplace`. See [Two Catalog System](Two-Catalog-System).

### 6. Create a Pull Request

```bash
git checkout -b add-my-plugin
git add plugins/community/my-plugin/
git add .claude-plugin/marketplace.extended.json .claude-plugin/marketplace.json
git commit -m "Add my-plugin: Brief description of what it does"
git push origin add-my-plugin
```

Open a pull request on GitHub using the PR template. See [PR Process](PR-Process) for what happens next.

---

## Plugin Categories

Available categories: `productivity`, `security`, `testing`, `deployment`, `documentation`, `analysis`, `integration`, `ai`, `example`, `other`. See [Plugin Categories](Plugin-Categories) for descriptions.

---

## Naming and Versioning

**Plugin names** -- Use kebab-case (`my-awesome-plugin`). Be descriptive. Avoid generic names like `tool`, `helper`, `utils`. Check for existing plugins with similar names.

**Files** -- Commands: `commands/command-name.md`. Agents: `agents/agent-name.md`. Scripts: `scripts/descriptive-name.sh`.

**Versions** -- Use [Semantic Versioning](https://semver.org/). Major for breaking changes, minor for new features, patch for bug fixes. Start at `1.0.0`.

---

## Community Guidelines

**Be respectful.** Treat everyone with kindness, welcome newcomers, provide constructive feedback, and assume good intentions.

**Be collaborative.** Share knowledge, give credit where due, be open to feedback, and celebrate others' contributions.

**Be professional.** Keep discussions on-topic, avoid inflammatory language, respect differing opinions, and follow the code of conduct.

---

## Quick Checklist

Before submitting, verify:

- [ ] Plugin tested locally and working
- [ ] README.md is comprehensive with examples
- [ ] LICENSE file included
- [ ] `plugin.json` is valid JSON with all required fields
- [ ] All scripts are executable (`chmod +x`)
- [ ] No hardcoded secrets or credentials
- [ ] `marketplace.extended.json` updated and `sync-marketplace` run
- [ ] Branch is up-to-date with main
- [ ] Commit messages are clear and descriptive
- [ ] PR uses the template

---

## Getting Help

- **Discord**: [Claude Developers](https://discord.com/invite/6PPFFzqPDZ)
- **Discussions**: [GitHub Discussions](https://github.com/jeremylongshore/claude-code-plugins-plus-skills/discussions)
- **Email**: community@tonsofskills.com

---

**Next steps:** [PR Process](PR-Process) | [Quality Standards](Quality-Standards) | [External Plugin Sync](External-Plugin-Sync)
