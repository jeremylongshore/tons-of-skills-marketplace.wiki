# Cowork Bundles

Downloadable zip archives of plugins for offline use, air-gapped environments, or bulk installation.

---

## What Are Cowork Bundles?

Cowork bundles are pre-packaged zip archives available at [tonsofskills.com/cowork](https://tonsofskills.com/cowork). They let you download plugins without using the CLI or Claude's built-in install commands.

This is useful for:

- Offline or air-gapped development environments
- Sharing plugins with a team via internal file sharing
- Evaluating plugins before installing them
- Archiving specific versions

---

## Bundle Types

### Individual Plugin Zips

Each of the 343 plugins is available as a standalone zip file. Download just the plugins you need.

### Category Bundles

All plugins in a category (e.g., Security, DevOps, AI/ML) packaged into a single zip. There are 22 category bundles matching the 22 marketplace categories.

### Mega-Zip

The entire marketplace in one archive. Contains all 343 plugins and 1,900+ skills.

---

## How Bundles Are Built

Cowork bundles are generated automatically during the marketplace build process by `build-cowork-zips.mjs`. This script:

1. Scans all plugins in the catalog
2. Creates individual zip archives per plugin
3. Creates category bundles by grouping plugins
4. Creates the mega-zip with everything
5. Generates a manifest file listing all available downloads
6. Computes SHA-256 checksums for each archive

The build runs as step 4 of the 5-step marketplace build pipeline.

---

## Manifest and Checksums

Every build produces a manifest file that lists:

- Archive filename
- Plugin name and version
- File size
- SHA-256 checksum

Use the checksum to verify download integrity:

```bash
sha256sum -c manifest.txt
```

---

## Security Validation

All Cowork bundles pass through two post-build security checks:

**validate-cowork-downloads.mjs** verifies:
- Manifest completeness (every plugin has an archive)
- Checksum correctness
- Download link validity

**validate-cowork-security.mjs** scans zip contents for:
- Hardcoded secrets or API keys
- `node_modules/` directories (should never be bundled)
- Executable files that should not be present
- Suspicious file patterns

These checks run in CI and block the release if any archive fails validation.

---

## Using Downloaded Bundles

After downloading and extracting a zip:

1. Extract to your plugins directory:
   ```bash
   unzip my-plugin.zip -d ~/.claude/plugins/
   ```

2. Restart Claude Code (or it will auto-discover project-level skills)

3. Verify the plugin loaded:
   ```bash
   ccpi list --installed
   ```

---

## Next Steps

- [Installing Plugin Packs](Installing-Plugin-Packs) -- install via CLI or Claude commands
- [Browsing the Marketplace](Browsing-the-Marketplace) -- find specific plugins
- [Data Flow](Data-Flow) -- how the build pipeline works
- [Installation](Installation) -- initial setup guide
