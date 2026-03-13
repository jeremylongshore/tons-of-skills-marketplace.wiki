# CLI Quick Reference

Complete command reference for the `ccpi` CLI and Claude Code built-in plugin commands.

---

## ccpi Commands

Install the CLI: `pnpm add -g @intentsolutionsio/ccpi`

| Command | Description | Example |
|---------|-------------|---------|
| `ccpi search <query>` | Search plugins by keyword | `ccpi search devops` |
| `ccpi install <plugin>` | Install a plugin | `ccpi install devops-automation-pack` |
| `ccpi uninstall <plugin>` | Remove an installed plugin | `ccpi uninstall devops-automation-pack` |
| `ccpi list` | List all available plugins | `ccpi list` |
| `ccpi list --installed` | List installed plugins only | `ccpi list --installed` |
| `ccpi update` | Update all installed plugins | `ccpi update` |
| `ccpi validate <path>` | Validate a plugin directory | `ccpi validate ./my-plugin` |
| `ccpi validate --strict` | Strict validation (CI mode) | `ccpi validate --strict ./my-plugin` |
| `ccpi doctor` | Check CLI health and config | `ccpi doctor` |
| `ccpi --version` | Print CLI version | `ccpi --version` |
| `ccpi --help` | Show help for all commands | `ccpi --help` |

---

## Claude Code Built-in Commands

These commands run inside Claude Code (no CLI installation needed):

| Command | Description |
|---------|-------------|
| `/plugin marketplace add jeremylongshore/claude-code-plugins` | Register the marketplace |
| `/plugin marketplace remove claude-code-plugins` | Remove the marketplace |
| `/plugin install <name>@claude-code-plugins-plus` | Install a plugin |
| `/plugin uninstall <name>@claude-code-plugins-plus` | Uninstall a plugin |

---

## Common Workflows

### First-time setup

```bash
pnpm add -g @intentsolutionsio/ccpi
ccpi doctor
```

Then inside Claude Code:

```
/plugin marketplace add jeremylongshore/claude-code-plugins
```

### Find and install a plugin

```bash
ccpi search "ansible"
ccpi install ansible-playbook-creator
```

### Update everything

```bash
ccpi update
```

### Validate before submitting a PR

```bash
ccpi validate --strict ./plugins/security/my-plugin
```

### Check what is installed

```bash
ccpi list --installed
```

---

## Related Pages

- [Installation](Installation) -- full setup walkthrough
- [Your First Plugin](Your-First-Plugin) -- build and submit a plugin
- [Browsing the Marketplace](Browsing-the-Marketplace) -- find plugins on tonsofskills.com
- [Troubleshooting](Troubleshooting) -- common issues and fixes
