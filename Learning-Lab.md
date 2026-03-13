# Learning Lab

The Learning Lab is a collection of interactive tutorials built as Jupyter notebooks. They walk you through the Claude Code Plugins Plus Skills ecosystem from first concepts to production-ready multi-agent orchestration.

## How It Works

Each tutorial is a `.ipynb` notebook you can run locally or open directly in Google Colab. The notebooks contain explanations, runnable code cells, and hands-on exercises so you learn by doing, not just reading.

## Prerequisites

- Basic familiarity with Claude Code (installed and running)
- Python 3.8+ (for running notebooks locally)
- A GitHub account (for Colab access)
- Recommended: complete [Installation](Installation) first

## Tutorial Tracks

### Skills Track

Build, validate, and debug agent skills from scratch.

| # | Notebook | Description | Links |
|---|----------|-------------|-------|
| 01 | What Is a Skill? | Introduction to skills and how Claude discovers them | [Wiki: Lab-Architecture](Lab-Architecture) |
| 02 | Skill Anatomy | Deep dive into SKILL.md structure, frontmatter, and the 7 required body sections | [Wiki: Lab-Architecture](Lab-Architecture) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/skills/02-skill-anatomy.ipynb) |
| 03 | Build Your First Skill | Hands-on guide to planning, writing, validating, and saving a skill | [Wiki: Lab-Build-Your-Own](Lab-Build-Your-Own) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/skills/03-build-your-first-skill.ipynb) |
| 04 | Advanced Patterns | Multi-phase skills, sub-agents, skill composition, and context optimization | [Wiki: Lab-Debugging](Lab-Debugging) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/skills/04-advanced-patterns.ipynb) |
| 05 | Skill Validation | The 100-point grading rubric, security scanning, and CI integration | [Wiki: Lab-Debugging](Lab-Debugging) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/skills/05-skill-validation.ipynb) |

### Plugins Track

Package skills into installable, shareable plugins.

| # | Notebook | Description | Links |
|---|----------|-------------|-------|
| 01 | What Is a Plugin? | Plugin concepts and the marketplace model | |
| 02 | Plugin Structure | Directory layout, plugin.json, and metadata | |
| 03 | Build Your First Plugin | Create a multi-skill plugin with commands and docs | [Wiki: Lab-Build-Your-Own](Lab-Build-Your-Own) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/plugins/03-build-your-first-plugin.ipynb) |
| 04 | MCP Server Plugins | Model Context Protocol integration | |

### Orchestration Track

Compose skills into multi-phase, verified workflows.

| # | Notebook | Description | Links |
|---|----------|-------------|-------|
| 01 | Mental Model | The test harness pattern and why structured workflows beat wall-of-text agents | [Wiki: Lab-Mental-Model](Lab-Mental-Model) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/orchestration/01-mental-model.ipynb) |
| 02 | Orchestration Pattern | Subagent delegation, contracts, verification, and production patterns | [Wiki: Lab-Orchestration](Lab-Orchestration) &middot; [Colab](https://colab.research.google.com/github/jeremylongshore/claude-code-plugins-plus-skills/blob/main/tutorials/orchestration/02-orchestration-pattern.ipynb) |

## Suggested Learning Path

1. Start with [Lab-Mental-Model](Lab-Mental-Model) to understand the big picture
2. Work through [Lab-Architecture](Lab-Architecture) for SKILL.md anatomy
3. Get hands-on with [Lab-Build-Your-Own](Lab-Build-Your-Own)
4. Level up with [Lab-Debugging](Lab-Debugging) for advanced patterns and validation
5. Go production with [Lab-Orchestration](Lab-Orchestration) for multi-skill workflows

## Running Notebooks Locally

If you prefer running notebooks on your own machine instead of Colab:

```bash
pip install jupyter
git clone https://github.com/jeremylongshore/claude-code-plugins-plus-skills.git
cd claude-code-plugins-plus-skills/tutorials
jupyter notebook
```

The 11 notebooks are organized into three directories: `skills/`, `plugins/`, and `orchestration/`.

## See Also

- [Installation](Installation) -- get the marketplace set up
- [SKILL-md-Specification](SKILL-md-Specification) -- full specification reference
- [Skill-Template](Skill-Template) -- starter template for new skills
- [FAQ](FAQ) -- answers to common questions
- [Glossary](Glossary) -- key terms defined
- [Contributing](Contributing) -- how to add tutorials or improve existing ones
