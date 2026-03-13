# Two Catalog System

The repository maintains two catalog JSON files in `.claude-plugin/`. One is the source of truth for humans and the marketplace; the other is an auto-generated subset for the CLI. This separation keeps rich metadata available for the website while ensuring the CLI receives a lean, stable schema.

## The Two Files

### `marketplace.extended.json` (Source of Truth)

This is the file you edit. It contains the full metadata for every plugin, including fields that only the marketplace website needs:

- `featured` -- Whether the plugin appears in featured listings
- `mcpTools` -- MCP tool definitions for MCP server plugins
- `pluginCount` -- Number of skills in a plugin or pack
- `pricing` -- Pricing tier information
- `components` -- UI component mappings for the marketplace
- `zcf_metadata` -- Internal classification metadata
- `external_sync` -- External integration sync configuration

### `marketplace.json` (Auto-Generated)

This file is consumed by the `ccpi` CLI and published to GitHub Pages. **Never edit it directly** -- it is regenerated on every sync. It contains only the fields the CLI needs: identifiers, descriptions, categories, versions, and installation metadata.

## How Sync Works

The `sync-marketplace` script transforms the extended catalog into the CLI-compatible catalog:

```
pnpm run sync-marketplace
```

The script reads `marketplace.extended.json`, strips the extended-only fields listed above, and writes the result to `marketplace.json`. The output is deterministic -- running the script twice on the same input produces identical output.

### Fields Stripped During Sync

| Field | Purpose | Used By |
|-------|---------|---------|
| `featured` | Featured plugin promotion | Marketplace site only |
| `mcpTools` | MCP tool declarations | Marketplace site only |
| `pluginCount` | Skill count display | Marketplace site only |
| `pricing` | Pricing tier info | Marketplace site only |
| `components` | UI component mapping | Marketplace site only |
| `zcf_metadata` | Internal classification | Build tooling only |
| `external_sync` | External integrations | Build tooling only |

## CI Enforcement

The **validate** job in the [CI/CD Pipeline](CI-CD-Pipeline) checks that `marketplace.json` is in sync with `marketplace.extended.json`. If someone edits the extended file but forgets to run the sync, CI fails with a clear diff showing what changed.

This prevents two classes of errors:
1. **Stale CLI catalog** -- A plugin is added or updated in the extended file but the CLI catalog is not regenerated.
2. **Manual edits to the generated file** -- Someone edits `marketplace.json` directly, and their changes are silently overwritten on the next sync.

## Workflow

1. Edit `marketplace.extended.json` with your changes.
2. Run `pnpm run sync-marketplace` to regenerate `marketplace.json`.
3. Commit both files together.
4. CI validates the sync is clean.

## Related Pages

- [Repository Structure](Repository-Structure) -- Where the catalog files live
- [Data Flow](Data-Flow) -- How the catalogs move from repo to live site to CLI
- [CI/CD Pipeline](CI-CD-Pipeline) -- Validation details
