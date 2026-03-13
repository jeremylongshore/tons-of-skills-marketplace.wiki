# Data Flow

This page traces the full path that plugin data follows -- from a local edit in the repository through CI, the build pipeline, and deployment to the live site and CLI users.

## High-Level Flow

```
marketplace.extended.json (source of truth)
  → pnpm run sync-marketplace
marketplace.json (auto-generated, CLI-compatible)
  → CI validates and deploys to GitHub Pages
tonsofskills.com/catalog.json (live catalog)
  → ccpi CLI fetches and caches locally
```

Each stage is described in detail below.

## Stage 1: Editing the Catalog

All plugin metadata changes begin in `.claude-plugin/marketplace.extended.json`. This is the single source of truth for plugin listings, categories, descriptions, and extended metadata. See [Two Catalog System](Two-Catalog-System) for the full schema breakdown.

After editing the extended file, run:

```
pnpm run sync-marketplace
```

This generates `.claude-plugin/marketplace.json` by stripping fields the CLI does not need. Both files must be committed together.

## Stage 2: Marketplace Build Pipeline

When the marketplace site is built (`npm run build` inside `marketplace/`), a sequence of scripts transforms raw plugin data into a complete static site.

### Build Stages

| Order | Script | Purpose |
|-------|--------|---------|
| 1 | `discover-skills.mjs` | Scans all `plugins/` directories, reads each `SKILL.md`, and writes structured data into `marketplace/src/data/` |
| 2 | `sync-catalog.mjs` | Copies the catalog JSON files into the marketplace data directory so Astro can import them at build time |
| 3 | `generate-unified-search.mjs` | Processes all discovered skill data and builds a [Fuse.js](https://www.fusejs.io/) search index for client-side search |
| 4 | `build-cowork-zips.mjs` | Generates downloadable archives: individual plugin zips, category bundles, and a mega-zip containing everything |
| 5 | `astro build` | Astro 5 static site generation, producing the final HTML, CSS, and JS |

### Skill Discovery (Stage 1 Detail)

The `discover-skills.mjs` script walks every directory under `plugins/`, looking for `SKILL.md` files. It extracts frontmatter (name, description, category, tags) and content, then writes JSON data files that Astro pages consume during the build. This is how the 343 plugins and 1,900+ skills are indexed without manual catalog maintenance for skill-level data.

### Cowork Zip Generation (Stage 4 Detail)

The `build-cowork-zips.mjs` script creates three tiers of downloadable archives:

- **Individual plugin zips** -- One zip per plugin for selective installation
- **Category bundles** -- All plugins in a category combined
- **Mega-zip** -- The entire plugin collection in a single download

## Stage 3: Post-Build Validation

After the Astro build completes, a suite of validators runs to catch broken links, missing routes, and packaging issues:

| Validator | Checks |
|-----------|--------|
| `validate-routes` | Every expected page route exists in the build output |
| `validate-playbook-routes` | Playbook-specific routes are correct |
| `validate-internal-links` | No broken internal links between pages |
| `validate-links` | General link integrity |
| `validate-cowork-downloads` | Every generated zip is valid and downloadable |
| `validate-cowork-security` | Zip files contain no secrets or dangerous patterns |

These validators run as part of the **marketplace-validation** CI job. See [CI/CD Pipeline](CI-CD-Pipeline) for the full job breakdown.

## Stage 4: Deployment

CI deploys the built marketplace to GitHub Pages. The catalog JSON is served at a well-known URL that the `ccpi` CLI fetches from.

## Stage 5: CLI Consumption

The `ccpi` CLI (from `packages/cli`) fetches the catalog from [tonsofskills.com](https://tonsofskills.com) and caches it locally. Users can then search, browse, and install plugins without needing to clone the repository. The CLI only reads `marketplace.json` fields, which is why the [Two Catalog System](Two-Catalog-System) strips extended metadata before publishing.

## Summary Diagram

```
Developer edits marketplace.extended.json
        │
        ▼
  sync-marketplace ──► marketplace.json
        │                     │
        ▼                     ▼
  git commit + push     CI validation (sync check)
        │
        ▼
  Marketplace Build Pipeline
  ┌─────────────────────────────┐
  │ 1. discover-skills.mjs      │
  │ 2. sync-catalog.mjs         │
  │ 3. generate-unified-search  │
  │ 4. build-cowork-zips        │
  │ 5. astro build              │
  └─────────────────────────────┘
        │
        ▼
  Post-build validators (6 checks)
        │
        ▼
  Deploy to GitHub Pages
        │
        ▼
  tonsofskills.com/catalog.json
        │
        ▼
  ccpi CLI fetches + caches
```

## Related Pages

- [Repository Structure](Repository-Structure) -- Where all these files and scripts live
- [Two Catalog System](Two-Catalog-System) -- Deep dive on the dual catalog design
- [CI/CD Pipeline](CI-CD-Pipeline) -- How validation and deployment are automated
