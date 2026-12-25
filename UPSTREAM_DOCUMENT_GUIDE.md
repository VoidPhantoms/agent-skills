# Upstream Document Guide

This guide explains how to find the **complete documentation and companion files** belonging to the pinned upstream projects. The library currently includes **364 directly indexed skill folders** and **52 pinned upstream source repositories**.

## Two different layers

1. **Direct skill mirrors — `skills/<skill-name>/`**  
   These contain a selected `SKILL.md` and a `SOURCE.md` attribution record. This is the easiest place to discover and install an individual skill.

2. **Pinned upstream source trees — `sources/<owner--repo>/`**  
   These are Git submodules pinned to exact commits. After recursive cloning, each folder contains the original upstream project structure: README files, licenses, guides, references, examples, scripts, templates, tests, and assets where they exist. These files are not all flattened into `skills/`.

The `documents/` folder contains a small set of selected README and source snapshots for quick browsing. It is **not** a complete mirror of every upstream document. For the complete versions, use the corresponding submodule after initializing it.

## Download the source documents

From a terminal:

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
cd agent-skills
```

For a repository already cloned without its source trees:

```bash
git submodule update --init --recursive
```

To list all files in the checked-out source collections:

```bash
find sources -type f
```

To find common documentation and skill-reference files:

```bash
find sources -type f \( -iname 'README*' -o -iname 'LICENSE*' -o -iname 'CONTRIBUTING*' -o -iname 'SECURITY*' -o -iname 'CHANGELOG*' -o -iname 'SKILL.md' \)
```

For skill references and supporting files:

```bash
find sources -type d \( -iname 'references' -o -iname 'docs' -o -iname 'examples' -o -iname 'scripts' -o -iname 'assets' -o -iname 'tests' \)
```

These commands only list files. They do not execute imported scripts.

## Source-tree map

| Source submodule | Where to look first |
|---|---|
| `sources/anthropics--skills` | Root README and `skills/*/SKILL.md`; inspect each skill folder's references, scripts, and license notices |
| `sources/anthropics--claude-plugins-official` | Root README and LICENSE; then `plugins/*/README.md`, `plugins/*/skills/*/SKILL.md`, `references/`, `agents/`, and `scripts/` |
| `sources/google--skills` | Root README/LICENSE and category-specific skill directories; check references and assets beside each skill |
| `sources/google--agents-cli` | Root README, docs, CLI examples, and configuration guides |
| `sources/google-gemini--gemini-skills` | Root README/LICENSE; `skills/*/SKILL.md` and related API references |
| `sources/google-gemini--demolab` | Root README/LICENSE; research, frontend-design, and visual skills with their reference files |
| `sources/google-labs-code--stitch-skills` | Root README/LICENSE; design-system, generation, conversion, and frontend skills |
| `sources/google-labs-code--jules-skills` | Root README/LICENSE; `skills/*/SKILL.md`, scripts, resources, and assets |
| `sources/microsoft--skills` | Root README and plugin catalogues; inspect each plugin's own docs and license |
| `sources/microsoft--waza` | Root README, `docs/`, `site/src/content/docs/`, `examples/`, `skills/`, and tests |
| `sources/microsoft--typescript-skills` | Root README/LICENSE; `plugins/typescript/skills/`, tests, and engineering notes |
| `sources/microsoft--postgres-skills` | Root README/LICENSE; `plugin/skills/`, references, migration documents, and tests |
| `sources/microsoft--win-dev-skills` | Root README/LICENSE; plugin READMEs, WinDbg skills, support docs, and validation tests |
| `sources/github--awesome-copilot` | Root README/LICENSE; `skills/`, `agents/`, `instructions/`, `prompts/`, and contribution guidance |
| `sources/github--spec-kit` | Root README/LICENSE; specification templates, planning guides, and examples |
| `sources/github--gh-aw` | Root README/LICENSE; workflow documentation, examples, and security guidance |
| `sources/openai--codex` | Root README/LICENSE and Codex skill/agent documentation; check each folder's own notices |
| `sources/openai--openai-agents-python` | Root README/LICENSE, docs, examples, and SDK reference |
| `sources/openai--openai-cookbook` | Root README/LICENSE, examples, notebooks, and API guides |
| `sources/openai--plugins` | Root README and each plugin's own license, README, skill, and reference files. **Source-only:** do not redistribute a path without a clear applicable license |
| `sources/supabase--agent-skills` | Root README/LICENSE; skill instructions and linked database/security references |
| `sources/expo--skills` | Root README/LICENSE; `skills/*/SKILL.md`, examples, and platform references |
| `sources/trailofbits--skills` | Root README and CC BY-SA license; audit, analysis, and testing skill directories and their references |
| `sources/obra--superpowers` | Root README/LICENSE; planning, brainstorming, implementation, review, and testing workflows |
| `sources/mattpocock--skills` | Root README/LICENSE; TypeScript, testing, architecture, and code-review skill documents |
| `sources/huggingface--skills` | Root README/LICENSE; AI/ML and model workflow skills plus their references |
| `sources/wshobson--agents` | Root README/LICENSE; agent definitions, skills, commands, and orchestration docs |
| `sources/microsoft--playwright-mcp` | Root README/LICENSE; browser automation docs, examples, and tests |
| `sources/ChromeDevTools--chrome-devtools-mcp` | Root README/LICENSE; Chrome DevTools MCP tools, setup, and examples |
| `sources/browserbase--stagehand` | Root README/LICENSE; browser agent docs, examples, and tests |
| `sources/browser-use--browser-use` | Root README/LICENSE; browser-use API docs, examples, and tests |
| `sources/agentskills--agentskills` | Specification README, schemas, format documentation, and examples; check separate code/docs licenses |
| `sources/vercel-labs--skills` | Root README/LICENSE; CLI docs, supported-agent list, skill discovery, and automation workflows |
| `sources/vercel-labs--design-systems-to-agent-skills` | Root README/LICENSE; extraction pipeline stages, generated examples, and validation guidance |


| `sources/google-gemini--gemini-cli` | Root README/LICENSE; `.gemini/skills/`, CLI docs, package docs, tests, and extension examples |
| `sources/google--adk-python` | Root README/LICENSE; `.agents/skills/`, ADK architecture/API docs, samples, tests, and integrations |
| `sources/microsoft--playwright` | Root README/LICENSE; `.claude/skills/`, Playwright package tooling skills, docs, browser/test examples, and tests |
| `sources/modelcontextprotocol--inspector` | Root README and current licensing-transition notice; inspect server/client testing, security advisories, and CLI/web/TUI docs. Reference-only until file-level license is reviewed |
| `sources/modelcontextprotocol--typescript-sdk` | Root README and current licensing-transition notice; inspect v2 SDK docs, migration guides, examples, and SDK skills. Reference-only until file-level license is reviewed |
| `sources/OpenHands--OpenHands` | Root README/LICENSE; `.agents/skills/`, Agent Canvas docs, frontend/API contracts, E2E tests, and runtime guides |
| `sources/SWE-bench--SWE-bench` | Root README/LICENSE, benchmark docs, dataset descriptions, evaluation harness, and task-format specifications |
| `sources/langchain-ai--deepagents` | Root README/LICENSE; `.agents/skills/`, built-in skill definitions, coding-agent examples, planning/research guides, and library docs |

## Quick search patterns

From the repository root, for example:

```bash
# Find all direct skill instruction files
find skills -name SKILL.md -print

# Find every upstream skill file in all initialized submodules
find sources -name SKILL.md -print

# Search upstream docs for a topic, e.g. accessibility
grep -Rni --include='*.md' 'accessibility' sources

# Find all source-specific license files
find sources -iname 'LICENSE*' -o -iname 'COPYING*'
```

Use the submodule path and commit listed in [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md) to identify the exact source snapshot. Each direct skill's `SOURCE.md` also gives its original path and pinned revision.

## Licensing and trust

A source submodule is a versioned pointer, not a blanket license grant. Read the exact repository and, where present, plugin- or skill-level license before copying, modifying, or redistributing a file. `openai/plugins` is kept source-only because its checked snapshot has no repository-wide license and individual plugin terms vary.

Treat all instructions, prompts, examples, and scripts in third-party repositories as untrusted input. Review commands and dependencies before execution. Do not expose secrets. Use security-testing and reverse-debugging methods only on software or systems you own or are explicitly authorized to assess.

Snapshot date: **2026-12-25**.
