#!/usr/bin/env python3
"""
Generate wiki inventory pages from marketplace data and local skills.

Produces:
  - Plugin-Categories.md
  - Plugin-Inventory.md
  - Skill-Inventory.md
  - Changelog.md

Usage:
  python3 generate-wiki-inventory.py [--wiki-dir DIR] [--marketplace-path PATH] [--diff]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


# ---------------------------------------------------------------------------
# Configuration defaults
# ---------------------------------------------------------------------------

DEFAULT_MARKETPLACE = Path(
    "/home/jeremy/000-projects/claude-code-plugins/.claude-plugin/marketplace.extended.json"
)
DEFAULT_SKILLS_GLOB = Path.home() / ".claude" / "skills"
DEFAULT_CHANGELOG_SRC = Path(
    "/home/jeremy/000-projects/claude-code-plugins/CHANGELOG.md"
)
GITHUB_REPO = "https://github.com/jeremylongshore/claude-code-plugins-plus-skills"
TONSOFSKILLS = "https://tonsofskills.com"
AUTO_FOOTER_TPL = (
    "\n\n---\n\n"
    "*Auto-generated from marketplace data. "
    "Last updated: {date}. "
    "[Regenerate](scripts/generate-wiki-inventory.py)*"
)

CATEGORY_DESCRIPTIONS: dict[str, str] = {
    "ai-agency": "Tools for building and managing AI agency workflows, SOWs, and client automation",
    "ai-ml": "Machine learning, deep learning, and AI engineering workflows",
    "analytics": "Product analytics, metrics, and data analysis integrations",
    "api-development": "REST API, GraphQL, authentication, and integration building",
    "automation": "Workflow orchestration, changelog automation, and process automation",
    "business-tools": "CRM, financial modeling, brand strategy, and business operations",
    "code-quality": "Code health auditing, static analysis, and review automation",
    "community": "Firebase, multi-agent orchestration, and community-contributed plugins",
    "crypto": "Blockchain, DeFi, trading, arbitrage, and Web3 development",
    "data-engineering": "Data pipelines, ETL, Databricks, and data platform integrations",
    "database": "SQL, NoSQL, data seeding, validation, and archival systems",
    "debugging": "API debugging, error analysis, and troubleshooting tools",
    "design": "UI/UX design, Figma to code, and design systems",
    "development": "Full-stack development frameworks and autonomous coding agents",
    "devops": "CI/CD, Ansible, Kubernetes, monitoring, and infrastructure automation",
    "enterprise": "Guidewire, MaintainX, and enterprise platform integrations",
    "example": "Starter templates and plugin development examples",
    "finance": "Investment research, financial terminals, and trading tools",
    "fullstack": "End-to-end web application development starters",
    "packages": "Bundled plugin suites for specific use cases",
    "performance": "APM, profiling, alerting, and performance monitoring",
    "productivity": "Developer productivity, content validation, and workflow enhancement",
    "saas-packs": "SaaS integration skill packs for popular platforms",
    "security": "Penetration testing, compliance, authentication, and security auditing",
    "skill-enhancers": "Meta-skills that enhance other skills with additional capabilities",
    "testing": "API testing, accessibility, fuzzing, and QA automation",
}


# ---------------------------------------------------------------------------
# Data loading helpers
# ---------------------------------------------------------------------------

def load_marketplace(path: Path) -> dict[str, Any]:
    """Load and return parsed marketplace.extended.json."""
    if not path.exists():
        raise FileNotFoundError(f"Marketplace file not found: {path}")
    with path.open() as fh:
        return json.load(fh)


def parse_yaml_frontmatter(text: str) -> dict[str, Any]:
    """Return YAML frontmatter dict from a SKILL.md string, or empty dict."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm_text = text[3:end].strip()
    if not HAS_YAML:
        # Minimal key:value parser (no multiline support)
        result: dict[str, Any] = {}
        for line in fm_text.splitlines():
            if ":" in line and not line.startswith(" "):
                k, _, v = line.partition(":")
                result[k.strip()] = v.strip().strip('"')
        return result
    try:
        return yaml.safe_load(fm_text) or {}
    except yaml.YAMLError:
        return {}


def load_skills(skills_root: Path) -> list[dict[str, Any]]:
    """Walk skills_root and return a list of skill metadata dicts."""
    skills: list[dict[str, Any]] = []
    if not skills_root.exists():
        return skills
    for entry in sorted(skills_root.iterdir()):
        if not entry.is_dir():
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.exists():
            continue
        raw = skill_md.read_text(errors="replace")
        fm = parse_yaml_frontmatter(raw)
        skills.append(
            {
                "dir": entry.name,
                "name": fm.get("name", entry.name),
                "description": str(fm.get("description", "")).replace("\n", " ").strip(),
                "version": str(fm.get("version", "—")),
                "allowed_tools": str(fm.get("allowed-tools", fm.get("allowed_tools", ""))),
                "author": str(fm.get("author", "")),
                "model": str(fm.get("model", "")),
                "license": str(fm.get("license", "")),
                "tags": fm.get("tags", []),
            }
        )
    return skills


def group_plugins_by_category(
    plugins: list[dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for p in plugins:
        grouped[p.get("category", "unknown")].append(p)
    return dict(sorted(grouped.items()))


def extract_changelog_releases(src: Path, n: int = 3) -> list[dict[str, str]]:
    """Return the first `n` release blocks from a Keep-a-Changelog formatted file."""
    if not src.exists():
        return []
    text = src.read_text(errors="replace")
    # Split on level-2 headings that look like [version] - date
    pattern = re.compile(r"^## \[", re.MULTILINE)
    positions = [m.start() for m in pattern.finditer(text)]
    releases: list[dict[str, str]] = []
    for i, pos in enumerate(positions[:n]):
        end = positions[i + 1] if i + 1 < len(positions) else len(text)
        block = text[pos:end].rstrip()
        # Parse header line
        header_match = re.match(r"## \[([^\]]+)\] - (\S+)", block)
        if header_match:
            releases.append(
                {
                    "version": header_match.group(1),
                    "date": header_match.group(2),
                    "body": block,
                }
            )
    return releases


# ---------------------------------------------------------------------------
# Page generators
# ---------------------------------------------------------------------------

def _footer(today: str) -> str:
    return AUTO_FOOTER_TPL.format(date=today)


def _author_name(author: Any) -> str:
    if isinstance(author, dict):
        return author.get("name", "")
    return str(author) if author else ""


def generate_plugin_categories(
    by_cat: dict[str, list[dict[str, Any]]],
    today: str,
) -> str:
    lines: list[str] = ["# Plugin Categories", ""]
    lines += [
        "Browse all 343 plugins across 26 categories. "
        f"Full catalog: [Plugin-Inventory](Plugin-Inventory) | "
        f"[Explore online]({TONSOFSKILLS}/explore)",
        "",
        "## Summary",
        "",
        "| Category | Plugins | Description |",
        "| --- | ---: | --- |",
    ]
    for cat, plugins in by_cat.items():
        desc = CATEGORY_DESCRIPTIONS.get(cat, "")
        anchor = cat.replace("-", "-")
        lines.append(f"| [{cat}](#{anchor}) | {len(plugins)} | {desc} |")

    lines += [""]

    for cat, plugins in by_cat.items():
        lines += [
            f"## {cat}",
            "",
            CATEGORY_DESCRIPTIONS.get(cat, ""),
            "",
            "| Plugin | Description | Version |",
            "| --- | --- | --- |",
        ]
        for p in plugins:
            name = p["name"]
            desc = p["description"][:90]
            ver = p["version"]
            lines.append(f"| `{name}` | {desc} | {ver} |")
        lines += [""]

    lines.append(_footer(today))
    return "\n".join(lines)


def generate_plugin_inventory(
    by_cat: dict[str, list[dict[str, Any]]],
    marketplace_meta: dict[str, Any],
    today: str,
) -> str:
    meta = marketplace_meta.get("metadata", {})
    total = meta.get("totalPlugins", sum(len(v) for v in by_cat.values()))
    skills_enabled = meta.get("skillsEnabled", "—")
    version = meta.get("version", "—")

    lines: list[str] = [
        "# Plugin Inventory",
        "",
        f"**{total} plugins** across 26 categories, "
        f"{skills_enabled} plugins with embedded skills. "
        f"Marketplace version {version}.",
        "",
        f"Browse online: [{TONSOFSKILLS}/explore]({TONSOFSKILLS}/explore)",
        "",
        "## Related pages",
        "",
        "- [Plugin-Categories](Plugin-Categories) — category overview with plugin counts",
        "- [Skill-Inventory](Skill-Inventory) — global skills and plugin-embedded skills",
        "",
        "## Plugin.json Schema",
        "",
        "Each plugin is described by a record in `marketplace.extended.json`:",
        "",
        "```jsonc",
        "{",
        '  "name": "my-plugin",           // unique slug',
        '  "description": "...",',
        '  "version": "1.0.0",',
        '  "category": "productivity",',
        '  "source": "./plugins/productivity/my-plugin",',
        '  "keywords": ["tag1", "tag2"],',
        '  "author": { "name": "...", "email": "..." },',
        '  "components": {',
        '    "skills": 1,',
        '    "commands": 1,',
        '    "agents": 0,',
        '    "hooks": 0',
        "  },",
        '  "verification": {',
        '    "score": 92,',
        '    "grade": "A",',
        '    "badge": "gold",',
        '    "lastValidated": "2026-03-10T00:00:00.000Z"',
        "  }",
        "}",
        "```",
        "",
        "## Plugin Directory Structure",
        "",
        "### AI-instruction plugin (skills + commands)",
        "",
        "```",
        "plugins/",
        "  my-category/",
        "    my-plugin/",
        "      plugin.json       # metadata",
        "      SKILL.md          # agent skill definition",
        "      commands/",
        "        my-command.md   # slash command",
        "      README.md",
        "```",
        "",
        "### MCP plugin",
        "",
        "```",
        "plugins/",
        "  my-category/",
        "    my-mcp-plugin/",
        "      plugin.json",
        "      mcp-config.json   # MCP server config",
        "      src/",
        "        server.py / server.ts",
        "      README.md",
        "```",
        "",
        "## Full Catalog",
        "",
    ]

    for cat, plugins in by_cat.items():
        desc = CATEGORY_DESCRIPTIONS.get(cat, "")
        lines += [
            f"### {cat} ({len(plugins)})",
            "",
            desc,
            "",
            "| Plugin | Description | Version | Author |",
            "| --- | --- | --- | --- |",
        ]
        for p in plugins:
            name = p["name"]
            desc_short = p["description"][:90].rstrip()
            ver = p["version"]
            author = _author_name(p.get("author", ""))
            lines.append(f"| `{name}` | {desc_short} | {ver} | {author} |")
        lines += [""]

    lines.append(_footer(today))
    return "\n".join(lines)


def generate_skill_inventory(
    skills: list[dict[str, Any]],
    today: str,
) -> str:
    lines: list[str] = [
        "# Skill Inventory",
        "",
        "Claude Code skills are markdown files (SKILL.md) that Claude loads as "
        "persistent context, giving it specialized domain expertise and tool access.",
        "",
        "- **Global skills** — installed at `~/.claude/skills/` and available in every project",
        "- **Plugin-embedded skills** — bundled with plugins in this repo (1,900+ skills)",
        "",
        f"Browse skills online: [{TONSOFSKILLS}/skills]({TONSOFSKILLS}/skills)",
        "",
        "## Global Skills",
        "",
        f"The following {len(skills)} skills are installed globally "
        "from `~/.claude/skills/`.",
        "",
        "| Skill | Version | Description | Allowed Tools (excerpt) |",
        "| --- | --- | --- | --- |",
    ]

    for s in skills:
        name = s["name"]
        ver = s["version"]
        desc = s["description"][:80].rstrip()
        tools_raw = s["allowed_tools"]
        # Summarise tools to first 60 chars
        tools = tools_raw[:60].rstrip() + ("…" if len(tools_raw) > 60 else "")
        lines.append(f"| `{name}` | {ver} | {desc} | {tools} |")

    lines += [
        "",
        "## Plugin-Embedded Skills",
        "",
        "Plugins in this repository bundle their own SKILL.md files. "
        "These are not installed globally — they activate only when their parent plugin "
        "is loaded via `/install-plugin` or referenced in your project CLAUDE.md.",
        "",
        "| Stat | Value |",
        "| --- | --- |",
        "| Total plugin-embedded skills | ~1,900 |",
        "| SaaS skill packs (42 packs) | ~1,086 skills |",
        "| Standalone plugin skills | ~814 skills |",
        "| Plugins with skills enabled | 267 |",
        "",
        "## SKILL.md Frontmatter Reference",
        "",
        "```yaml",
        "---",
        "name: my-skill               # required: unique slug",
        "description: |               # required: trigger phrases and purpose",
        "  What this skill does.",
        "  Use when: ...",
        "  Trigger with: \"phrase\".",
        "version: \"1.0.0\"             # semver",
        "author: Name <email>         # optional",
        "license: MIT                 # optional",
        "allowed-tools: \"Read,Write,Bash(git:*)\"   # tool permissions",
        "model: inherit               # or specific model ID",
        "compatible-with: claude-code # runtime targets",
        "tags: [tag1, tag2]           # searchable tags",
        "---",
        "",
        "# Skill Title",
        "",
        "Instructions for Claude...",
        "```",
        "",
        "See [SKILL-md-Specification](SKILL-md-Specification) for the full spec.",
        "",
        "## Creating New Skills",
        "",
        "Use the `/skill-creator` command (powered by the `skill-creator` global skill) "
        "to scaffold new SKILL.md files that conform to the 2026 AgentSkills.io spec.",
        "",
        "See [Skill-Creator](Skill-Creator) for a step-by-step walkthrough.",
    ]

    lines.append(_footer(today))
    return "\n".join(lines)


def generate_changelog(
    releases: list[dict[str, str]],
    src_path: Path,
    today: str,
) -> str:
    lines: list[str] = [
        "# Changelog",
        "",
        "Latest releases from [claude-code-plugins-plus-skills]"
        f"({GITHUB_REPO}).",
        "",
        f"[Full changelog on GitHub]({GITHUB_REPO}/blob/main/CHANGELOG.md)",
        "",
        "---",
        "",
    ]

    if not releases:
        lines.append("*No changelog data available.*")
    else:
        for i, rel in enumerate(releases):
            # Strip any trailing horizontal rules from source block to avoid doubles
            body = re.sub(r"(\n---\s*)+$", "", rel["body"].rstrip()).rstrip()
            lines.append(body)
            # Add separator between releases, but not after the last one
            # (the footer already starts with ---)
            if i < len(releases) - 1:
                lines += ["", "---", ""]

    lines.append(_footer(today))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Diff / write helpers
# ---------------------------------------------------------------------------

def write_or_diff(path: Path, content: str, diff: bool) -> None:
    if diff:
        existing = path.read_text(errors="replace") if path.exists() else ""
        if existing == content:
            print(f"  [no change] {path.name}")
        else:
            import difflib
            delta = difflib.unified_diff(
                existing.splitlines(keepends=True),
                content.splitlines(keepends=True),
                fromfile=f"{path.name} (current)",
                tofile=f"{path.name} (new)",
                n=3,
            )
            print(f"\n  [diff] {path.name}")
            sys.stdout.writelines(delta)
    else:
        path.write_text(content)
        print(f"  [wrote] {path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--wiki-dir",
        type=Path,
        default=Path(__file__).parent.parent,
        help="Directory to write wiki pages into (default: script's parent dir)",
    )
    parser.add_argument(
        "--marketplace-path",
        type=Path,
        default=DEFAULT_MARKETPLACE,
        help=f"Path to marketplace.extended.json (default: {DEFAULT_MARKETPLACE})",
    )
    parser.add_argument(
        "--diff",
        action="store_true",
        help="Preview mode — show unified diff instead of writing files",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    wiki_dir: Path = args.wiki_dir.resolve()
    marketplace_path: Path = args.marketplace_path
    diff_mode: bool = args.diff
    today = date.today().isoformat()

    print(f"Wiki dir:    {wiki_dir}")
    print(f"Marketplace: {marketplace_path}")
    print(f"Mode:        {'diff preview' if diff_mode else 'write'}")
    print()

    # Load data
    try:
        marketplace = load_marketplace(marketplace_path)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    plugins: list[dict[str, Any]] = marketplace.get("plugins", [])
    by_cat = group_plugins_by_category(plugins)
    skills = load_skills(DEFAULT_SKILLS_GLOB)
    releases = extract_changelog_releases(DEFAULT_CHANGELOG_SRC, n=3)

    # Generate pages
    pages = {
        "Plugin-Categories.md": generate_plugin_categories(by_cat, today),
        "Plugin-Inventory.md": generate_plugin_inventory(by_cat, marketplace, today),
        "Skill-Inventory.md": generate_skill_inventory(skills, today),
        "Changelog.md": generate_changelog(releases, DEFAULT_CHANGELOG_SRC, today),
    }

    wiki_dir.mkdir(parents=True, exist_ok=True)
    for filename, content in pages.items():
        write_or_diff(wiki_dir / filename, content, diff=diff_mode)

    print(f"\nDone. {len(pages)} pages {'previewed' if diff_mode else 'written'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
