# MCP Server Plugins

MCP (Model Context Protocol) server plugins are TypeScript implementations that expose custom tools to Claude Code. Unlike AI instruction plugins (which are pure Markdown), MCP plugins run as local server processes and provide programmatic capabilities that Markdown alone cannot deliver.

MCP plugins make up roughly 2% of the catalog and live under `plugins/mcp/`.

---

## What MCP Does

The Model Context Protocol is an open standard for connecting AI assistants to external tools and data sources. An MCP server:

1. Declares a set of **tools** (functions with typed parameters)
2. Runs as a local process that Claude Code communicates with via stdio
3. Receives tool calls from the LLM, executes them, and returns results

This enables plugins to interact with APIs, databases, file systems, and other services in ways that go beyond Markdown instructions and scoped Bash commands.

---

## Directory Structure

```
plugins/mcp/[plugin-name]/
├── .claude-plugin/plugin.json    # Required -- plugin metadata
├── src/                          # TypeScript source files
│   └── index.ts                  # Server entry point
├── dist/
│   └── index.js                  # Compiled output (must be executable)
├── package.json                  # Dependencies and build scripts
├── tsconfig.json                 # TypeScript configuration
└── .mcp.json                     # MCP server declaration
```

### Key Files

- **`src/index.ts`** -- The server implementation. Declares tools, handles requests, and returns responses.
- **`dist/index.js`** -- The compiled entry point. Must include a shebang and be executable (see below).
- **`.mcp.json`** -- Declares the server to Claude Code so it knows how to start it.
- **`package.json`** -- Standard Node.js manifest. Pin exact dependency versions for [security](Security).

---

## Building an MCP Plugin

### 1. Write the server

Create `src/index.ts` using the MCP SDK. The server declares tools with typed input schemas and implements handlers for each:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({
  name: "my-plugin",
  version: "1.0.0",
});

server.tool(
  "my-tool",
  "Description of what this tool does",
  { query: z.string().describe("The search query") },
  async ({ query }) => {
    // Implementation here
    return { content: [{ type: "text", text: `Result for: ${query}` }] };
  }
);

const transport = new StdioServerTransport();
await server.connect(transport);
```

### 2. Build and make executable

```bash
cd plugins/mcp/my-plugin/
pnpm build
chmod +x dist/index.js
```

The compiled `dist/index.js` **must** start with the Node.js shebang line:

```
#!/usr/bin/env node
```

Without this, Claude Code cannot execute the server. The `chmod +x` step is validated by CI.

### 3. Configure .mcp.json

The `.mcp.json` file tells Claude Code how to start the server:

```json
{
  "mcpServers": {
    "my-plugin": {
      "command": "node",
      "args": ["dist/index.js"],
      "cwd": "."
    }
  }
}
```

### 4. Create plugin.json

Same as any plugin -- see [Plugin Structure](Plugin-Structure) for required fields:

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "What this MCP plugin does",
  "author": "Your Name <you@example.com>"
}
```

---

## Testing MCP Plugins

### Local Testing

```bash
cd plugins/mcp/my-plugin/
pnpm build && chmod +x dist/index.js

# Test the server starts and responds
echo '{"jsonrpc":"2.0","method":"initialize","params":{},"id":1}' | node dist/index.js
```

### CI Testing

MCP plugins are built and tested as part of the `test` matrix job in the [CI pipeline](CI-CD-Pipeline). The CI verifies:

- TypeScript compiles without errors
- `dist/index.js` exists and is executable
- Vitest tests pass (if present)
- Dependencies have no known vulnerabilities (`npm audit`)

---

## Using MCP Tools in Skills

Other skills can reference MCP tools in their `allowed-tools` using the `ServerName:tool_name` format:

```yaml
allowed-tools: "Read, Glob, mcp__my-plugin__my-tool"
```

This lets Markdown-based skills leverage the capabilities provided by MCP server plugins.

---

## Security Considerations

MCP plugins carry additional security responsibility because they execute arbitrary code. See the [Security](Security) page for details on:

- Dependency pinning (exact versions, no ranges)
- Input sanitization with Zod or similar
- Rate limiting for external API calls
- Error handling that never leaks credentials

---

## Related Pages

- [Plugin Structure](Plugin-Structure) -- Directory layout and plugin.json fields
- [Security](Security) -- Security policy and MCP-specific best practices
- [Repository Structure](Repository-Structure) -- Where MCP plugins live in the monorepo
- [CI/CD Pipeline](CI-CD-Pipeline) -- How MCP plugins are validated in CI
