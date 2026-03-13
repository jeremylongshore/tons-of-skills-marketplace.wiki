# External Plugin Sync

The marketplace supports syncing plugins from external repositories. This allows plugin authors to maintain their plugins in their own repos while still appearing in the marketplace catalog.

---

## How It Works

External plugin sync is a daily automated process that pulls plugin definitions from third-party repositories into the marketplace. It uses two components:

- **`sources.yaml`** -- Defines which external repositories to sync and what plugins to pull from each.
- **`scripts/sync-external.mjs`** -- The sync script that reads `sources.yaml`, fetches plugin data from each source, and updates the marketplace catalog.

---

## sources.yaml

The `sources.yaml` file is the configuration that drives external sync. Each entry defines a repository and the plugins it provides:

```yaml
- repo: owner/repo-name
  branch: main
  plugins:
    - name: plugin-name
      path: path/to/plugin
      category: productivity
```

Key fields:

| Field | Description |
|-------|-------------|
| `repo` | GitHub repository in `owner/repo` format |
| `branch` | Branch to sync from (typically `main`) |
| `plugins` | List of plugins to pull from this repo |
| `plugins[].name` | Plugin name (kebab-case) |
| `plugins[].path` | Path to the plugin directory within the repo |
| `plugins[].category` | Marketplace category for the plugin |

---

## The Daily Sync Process

1. A scheduled CI job runs `scripts/sync-external.mjs` daily.
2. The script reads `sources.yaml` and fetches plugin metadata from each listed repository.
3. Plugin entries in `marketplace.extended.json` are updated with the latest data from the external sources.
4. The standard `sync-marketplace` pipeline regenerates `marketplace.json` from the updated extended catalog.

---

## Adding an External Plugin Source

To add your plugin as an external source:

1. Ensure your plugin repository follows the standard [plugin structure](Plugin-Structure) with a valid `.claude-plugin/plugin.json`.
2. Open a PR that adds your repository to `sources.yaml` with the correct repo path, branch, and plugin details.
3. The PR goes through the standard [review process](PR-Process).
4. Once merged, your plugin will be synced automatically on the next daily run.

Your plugin will appear in the marketplace catalog and on [tonsofskills.com](https://tonsofskills.com) after the next sync cycle.

---

## Requirements for External Plugins

External plugins must meet the same [quality standards](Quality-Standards) as plugins submitted directly:

- Valid `plugin.json` with all required fields
- Comprehensive README.md
- LICENSE file included
- No hardcoded secrets or credentials
- Working functionality

---

**See also:** [Contributing](Contributing) | [Quality Standards](Quality-Standards) | [Two Catalog System](Two-Catalog-System)
