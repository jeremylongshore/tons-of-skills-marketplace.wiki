# CI/CD Pipeline

The repository uses a GitHub Actions workflow (`validate-plugins.yml`) that runs **five parallel jobs** plus additional test suites. Every pull request must pass all jobs before merging. This page documents what each job checks and how they gate releases.

## Pipeline Overview

```
validate-plugins.yml
├── validate              (structure + sync + security)
├── test                  (matrix: MCP, Python, CLI)
├── check-package-manager (pnpm/npm policy)
├── marketplace-validation(build + routes + links + perf)
├── playwright-tests      (E2E: chromium, webkit, mobile)
└── cli-smoke-tests       (CLI build + basic commands)
```

All six jobs run in parallel. A failure in any job blocks the merge.

## Job Details

### 1. validate

Core structural checks that run fast and catch the most common errors.

| Check | Description |
|-------|-------------|
| JSON validity | All JSON files parse without errors |
| Plugin structure | Every plugin directory has required files and correct frontmatter |
| Catalog sync | `marketplace.json` matches what `sync-marketplace` would produce from `marketplace.extended.json` (see [Two Catalog System](Two-Catalog-System)) |
| Secret scanning | No API keys, tokens, or credentials in committed files |
| Dangerous patterns | No `eval()`, `exec()`, or other unsafe patterns in plugin content |

### 2. test (Matrix)

A matrix job that fans out across the different plugin types and tools:

- **MCP plugin builds + vitest** -- Compiles all TypeScript MCP server plugins and runs their unit tests with [Vitest](https://vitest.dev/).
- **Python pytest** -- Runs any Python test suites in the repository.
- **ccpi validate --strict + frontmatter** -- Runs the CLI's own validation logic against all plugins, including strict frontmatter schema checks.

Each matrix entry runs independently, so a failure in MCP tests does not block Python test results from appearing.

### 3. check-package-manager

Enforces the package manager policy described in [Repository Structure](Repository-Structure):

- **pnpm** must be used everywhere except `marketplace/`.
- **npm** must be used in `marketplace/`.
- The job fails if a `package-lock.json` appears outside `marketplace/` or a `pnpm-lock.yaml` appears inside it.

### 4. marketplace-validation

The most comprehensive job. It builds the full marketplace site and validates the output.

| Step | Description |
|------|-------------|
| Astro build | Full static site generation via `npm run build` in `marketplace/` |
| Route validation | Confirms all expected page routes exist in the build output |
| Link validation | Checks internal and external links for 404s |
| Smoke tests | Basic HTTP checks against the built site |
| Cowork validation | Verifies generated zip files are valid and contain expected plugins |
| Performance budget | Asserts page sizes and asset counts stay within defined limits |

The build pipeline stages (discover-skills, sync-catalog, generate-unified-search, build-cowork-zips) all run as part of the Astro build. See [Data Flow](Data-Flow) for details on each stage.

### 5. playwright-tests

End-to-end browser tests using [Playwright](https://playwright.dev/) across multiple targets:

- **Chromium** -- Desktop Chrome/Edge rendering
- **WebKit** -- Desktop Safari rendering
- **Mobile** -- Mobile viewport and touch interaction tests

These tests verify that the marketplace site works correctly for real users: navigation, search, plugin detail pages, download links, and responsive layout.

### 6. cli-smoke-tests

Quick verification that the CLI is functional:

| Check | Description |
|-------|-------------|
| CLI build | `packages/cli` compiles without errors |
| `--help` | Help text renders correctly |
| `--version` | Reports the expected version (currently 4.17.0) |
| `npm pack` | The package produces a valid tarball for publishing |

## Merge Gating

All six jobs must pass for a PR to be mergeable. GitHub branch protection rules enforce this on the main branch. There are no manual approval bypasses for CI failures.

## Deployment

After a merge to main, CI deploys the marketplace build output to GitHub Pages, making the updated catalog and site available at [tonsofskills.com](https://tonsofskills.com). The `ccpi` CLI picks up catalog changes on its next fetch cycle.

## Related Pages

- [Repository Structure](Repository-Structure) -- Monorepo layout and package manager policy
- [Two Catalog System](Two-Catalog-System) -- Catalog sync validation details
- [Data Flow](Data-Flow) -- Build pipeline stages validated by this pipeline
