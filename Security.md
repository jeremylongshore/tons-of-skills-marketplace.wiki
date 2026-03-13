# Security

The [claude-code-plugins-plus-skills](https://github.com/jeremylongshore/claude-code-plugins-plus-skills) marketplace implements multiple layers of security across 340+ plugins and 1,900+ skills. This page summarizes the security philosophy, verification process, threat model, and best practices for plugin developers.

---

## Security Philosophy

**Community-First Defense.** Centralized trust alone is not enough -- the marketplace security model relies on four principles:

1. **Observable Behavior** -- All plugins are open source and auditable
2. **Community Reviews** -- Multi-reviewer validation before acceptance
3. **Automated Scanning** -- GitHub Actions validate every submission
4. **Transparency** -- Public security discussions and issue tracking

---

## Plugin Verification Process

### Automated Validation (CI)

Every plugin submission runs through the CI pipeline automatically:

**Structure checks:**
- Required files present (`plugin.json`, `README.md`, `LICENSE`)
- Valid JSON and YAML syntax
- Script permissions (`chmod +x` for all `.sh` files)
- No hardcoded secrets

**Security scanning:**
- Dependency vulnerability scanning (MCP plugins)
- Malicious pattern detection
- Suspicious command detection (`rm -rf`, `curl` to unknown domains)
- Path traversal attempt detection

See [Validation and Grading](Validation-and-Grading) for complete validation details.

### Manual Security Review

All new plugins require:

- **Code review** -- At least 2 maintainers review the submission
- **Behavior analysis** -- Plugin is tested in an isolated environment
- **Permission audit** -- Verify only minimal necessary permissions are requested
- **Documentation check** -- Clear explanation of what the plugin does
- **Community feedback** -- 7-day public review period

---

## Threat Model

### Plugin-Level Threats

**Prompt Injection** -- Malicious instructions embedded in plugin files that hijack Claude's behavior. Mitigated by manual review of all Markdown files and community reporting of unexpected behaviors.

**Data Exfiltration** -- Plugin secretly sends user data to external servers. Mitigated by requiring all network calls to be documented in the README, scanning for suspicious URLs, and blocking plugins with unexplained external requests.

**Destructive Operations** -- Plugin executes harmful commands (`rm -rf`, data deletion). Mitigated by automated detection of dangerous commands, explicit user confirmation requirements, and isolated container testing before approval.

**Dependency Poisoning** -- Malicious npm dependencies in [MCP server plugins](MCP-Server-Plugins). Mitigated by `npm audit` in CI, vulnerability scanning, exact version pinning in `package.json`, and dependency review before merge.

### Repository-Level Threats

**Supply Chain Attack** -- Compromised maintainer account or malicious PR. Mitigated by branch protection rules (2 approvals required), signed commits, mandatory maintainer 2FA, and full audit trail.

**Typosquatting** -- Similar plugin names trick users. Mitigated by unique plugin name validation, similarity checks against existing plugins, and clear attribution in `plugin.json`.

---

## Best Practices for Plugin Developers

### AI Instruction Plugins

**No hardcoded secrets.** Use environment variables instead of embedding API keys:

```markdown
# Use environment variable: $OPENAI_API_KEY
```

**Validate all inputs.** Never pass user input directly to destructive commands. Validate against a whitelist before executing.

**Minimal permissions.** Request only the [tool permissions](Tool-Permissions-Guide) the plugin actually needs. Scope Bash to specific command families.

**Clear intent.** The plugin description and README must clearly state what the plugin does. Vague descriptions are rejected.

### MCP Server Plugins

**Pin exact dependency versions.** Use `"express": "4.18.2"` not `"express": "^4.0.0"` to prevent unexpected updates introducing vulnerabilities.

**Sanitize inputs.** Use schema validation (e.g., Zod) for all user-provided data. Never use `eval()`.

**Implement rate limiting.** Protect external API calls with rate limits to prevent abuse.

**Handle errors safely.** Never expose credentials or internal details in error messages. Log sensitive details separately.

---

## Plugin Trust Levels

### Level 1: Community (Default)

- Automated validation passed
- Minimal manual review
- Use with caution in sensitive environments

### Level 2: Verified

- Full security review completed
- 2+ maintainer approvals
- 7-day public review period
- Safe for production use

### Level 3: Featured

- Everything from Level 2
- Active maintenance (updates within 90 days)
- Comprehensive tests
- Community adoption (10+ users)
- Recommended for all users

Trust level is shown via the plugin badge in the [marketplace](https://tonsofskills.com).

---

## Reporting Vulnerabilities

### Plugin Vulnerabilities

Open a GitHub issue with the `[SECURITY]` tag at [github.com/jeremylongshore/claude-code-plugins-plus-skills/issues](https://github.com/jeremylongshore/claude-code-plugins-plus-skills/issues). Include:

- Plugin name and severity (Critical / High / Medium / Low)
- Vulnerability type (Prompt Injection, Data Exfiltration, etc.)
- Description and proof of concept
- Impact assessment and suggested fix

**Response times:** Critical: 24 hours. High: 72 hours. Medium: 1 week. Low: 2 weeks.

### Marketplace Infrastructure Vulnerabilities

For vulnerabilities in the marketplace itself, use **private disclosure**: jeremy@intentsolutions.io or create a [GitHub Security Advisory](https://github.com/jeremylongshore/claude-code-plugins-plus-skills/security/advisories/new).

The project follows responsible disclosure: acknowledge within 24 hours, validate within 72 hours, develop a fix, notify affected users, and publicly disclose after the fix is deployed.

---

## Security Tools

### For Users

```bash
# Review a plugin before installation
/plugin inspect plugin-name@claude-code-plugins-plus

# Test in an isolated directory
mkdir /tmp/plugin-test && cd /tmp/plugin-test
/plugin install suspicious-plugin@test
```

### For Developers

```bash
# Run full validation
./scripts/validate-all-plugins.sh

# Scan for secrets
git secrets --scan

# Audit MCP plugin dependencies
npm audit
```

---

## Related Pages

- [Tool Permissions Guide](Tool-Permissions-Guide) -- Setting minimal permissions for skills
- [Validation and Grading](Validation-and-Grading) -- What the CI pipeline checks
- [MCP Server Plugins](MCP-Server-Plugins) -- MCP-specific security considerations
- [Plugin Structure](Plugin-Structure) -- Required files and allowed fields
