# Browsing the Marketplace

Find and explore plugins and skills at [tonsofskills.com](https://tonsofskills.com).

---

## Overview

The marketplace website is the visual frontend for the catalog. It provides browsable pages for all 343 plugins and 1,900+ skills, organized into 22 categories.

The site is built with Astro 5 and deployed to GitHub Pages. Data comes from `marketplace.extended.json`, the source of truth for all plugin metadata.

---

## Browse by Category

The marketplace organizes plugins into 22 categories:

Explore the full category list at [tonsofskills.com/explore](https://tonsofskills.com/explore). Categories span development workflows (DevOps, Testing, Security), languages and frameworks (Python, TypeScript, Go), platforms (AWS, GCP, Firebase), and specialized domains (AI/ML, Data Engineering, Mobile).

Each category page lists all plugins in that category with their description, skill count, and grade.

---

## Search

The search bar on every page uses a Fuse.js-powered fuzzy search index. It searches across:

- Plugin names
- Plugin descriptions
- Skill names
- Skill descriptions
- Keywords and tags

The search index is generated at build time by `generate-unified-search.mjs`, so results are always up to date with the latest marketplace release.

Type a keyword like "ansible" or "security scanner" to find matching plugins and skills instantly.

---

## Plugin Detail Pages

Each plugin has a dedicated page showing:

- **Name, version, and author**
- **Description** and category
- **Skills list** with individual skill descriptions
- **Commands** (slash commands included in the plugin)
- **Install command** (copy-paste ready)
- **Quality grade** (A through F, based on the 100-point rubric)
- **Keywords and tags** for discoverability

---

## Skill Detail Pages

Individual skills also have their own pages showing:

- **Frontmatter metadata** (name, description, tools, version)
- **Trigger phrases** extracted from the description
- **Tool permissions** (the allowed-tools list)
- **Parent plugin** link
- **Grade breakdown** by dimension

---

## Explore Page

The [Explore page](https://tonsofskills.com/explore) provides a high-level view of the entire catalog:

- Category cards with plugin counts
- Featured and recently updated plugins
- Quick filters for plugin type (instruction, MCP, SaaS pack)
- Statistics: total plugins, total skills, community contributions

---

## Next Steps

- [Installation](Installation) -- install plugins you find
- [Installing Plugin Packs](Installing-Plugin-Packs) -- install curated bundles
- [Cowork Bundles](Cowork-Bundles) -- download zip archives
- [CLI Quick Reference](CLI-Quick-Reference) -- search from the command line
