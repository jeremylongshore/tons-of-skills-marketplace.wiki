# Tool Permissions Guide

The `allowed-tools` field in SKILL.md frontmatter defines the **security boundary** for a skill. It declares exactly which tools the skill is permitted to use at runtime. This page covers the valid tool names, scoped patterns, and best practices for setting permissions.

---

## How `allowed-tools` Works

When a skill activates, the runtime restricts it to only the tools listed in `allowed-tools`. Any tool call outside this list is blocked. This prevents skills from performing actions beyond their declared scope -- a skill that only needs to read files cannot write or execute commands.

The field must be a **comma-separated string**, not a YAML array:

```yaml
# Correct
allowed-tools: "Read, Glob, Grep, Bash(npm:*)"

# Wrong -- causes parse errors
allowed-tools:
  - Read
  - Glob
```

---

## Valid Tool Names

| Tool | Purpose |
|------|---------|
| `Read` | Read file contents |
| `Write` | Write or overwrite files |
| `Edit` | Make targeted edits to existing files |
| `Bash` | Execute shell commands (always scope -- see below) |
| `Glob` | Find files by pattern |
| `Grep` | Search file contents with regex |
| `WebFetch` | Fetch content from URLs |
| `WebSearch` | Search the web |
| `Task` | Create and manage subagent tasks |
| `TodoWrite` | Write to the todo/task list |
| `NotebookEdit` | Edit Jupyter notebook cells |
| `AskUserQuestion` | Prompt the user for input |
| `Skill` | Invoke another skill |

### MCP Tools

MCP server tools use the `ServerName:tool_name` format:

```yaml
allowed-tools: "Read, Glob, mcp__my-server__search"
```

---

## Scoping Bash

**Never use bare `Bash` in `allowed-tools`.** An unscoped `Bash` grants the skill full shell access, which is a security risk. Always scope it to the specific command families the skill needs:

```yaml
# Good -- scoped to specific commands
allowed-tools: "Read, Write, Bash(git:*), Bash(npm:*)"

# Bad -- unrestricted shell access
allowed-tools: "Read, Write, Bash"
```

### Common Bash Scopes

| Scope | Permits |
|-------|---------|
| `Bash(git:*)` | All git commands |
| `Bash(npm:*)` | All npm commands |
| `Bash(node:*)` | All Node.js commands |
| `Bash(python:*)` | All Python commands |
| `Bash(docker:*)` | All Docker commands |
| `Bash(kubectl:*)` | All kubectl commands |
| `Bash(curl:*)` | curl requests |
| `Bash(jq:*)` | jq JSON processing |

Multiple scopes can be combined:

```yaml
allowed-tools: "Read, Glob, Bash(git:*), Bash(npm:*), Bash(node:*)"
```

---

## Best Practices

### Minimal Permissions

Request only the tools the skill actually uses. A code analysis skill that reads and searches does not need `Write` or `Bash`:

```yaml
# Analysis skill -- read-only
allowed-tools: "Read, Glob, Grep"
```

### Common Permission Sets

**Read-only analysis:**
```yaml
allowed-tools: "Read, Glob, Grep"
```

**Code generation:**
```yaml
allowed-tools: "Read, Write, Edit, Glob, Grep"
```

**Build and test:**
```yaml
allowed-tools: "Read, Write, Edit, Glob, Grep, Bash(npm:*), Bash(node:*)"
```

**DevOps / deployment:**
```yaml
allowed-tools: "Read, Write, Edit, Glob, Grep, Bash(git:*), Bash(docker:*), Bash(kubectl:*)"
```

**Interactive wizard:**
```yaml
allowed-tools: "Read, Write, Edit, Glob, Grep, AskUserQuestion"
```

**Research / web-enabled:**
```yaml
allowed-tools: "Read, Glob, Grep, WebFetch, WebSearch"
```

### Review Checklist

- Does the skill use every tool it requests? Remove unused tools.
- Is `Bash` scoped to specific command families? Never leave it bare.
- Could a read-only permission set work instead of read-write?
- If the skill calls other skills, is `Skill` included?
- If the skill needs user input, is `AskUserQuestion` included?

---

## Related Pages

- [Frontmatter Reference](Frontmatter-Reference) -- All SKILL.md frontmatter fields
- [SKILL.md Specification](SKILL-md-Specification) -- Full skill standard
- [Security](Security) -- Marketplace security policy and threat model
- [Validation and Grading](Validation-and-Grading) -- How tool permissions are validated
