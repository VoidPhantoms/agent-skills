<!--
  VOIDPHANTOMS / AGENT SKILLS
  A practical catalogue for agentic engineering
  White canvas · Atlantic blue · clear source provenance
-->

<div align="center">

  <a href="https://github.com/VoidPhantoms/agent-skills">
    <img src="assets/voidphantoms-agent-skills-motion.svg" alt="VoidPhantoms Agentic Skills Library" width="100%">
  </a>

  <h1>VoidPhantoms Agent Skills Library</h1>
  <p><em>A practical catalogue for agentic engineering.</em></p>
  <p><sub>Some GitHub clients may show animated SVG artwork as a still image. All essential information is also available in the text below.</sub></p>

  <p>
    <a href="SKILL_INDEX.md"><img src="https://img.shields.io/badge/364-DIRECT%20SKILLS-EAF3FB?style=for-the-badge&labelColor=EAF3FB&color=EAF3FB&logo=bookstack&logoColor=286B9E" alt="364 direct skills"></a>
    <a href="UPSTREAM_SOURCES.md"><img src="https://img.shields.io/badge/52-PINNED%20SOURCES-EAF3FB?style=for-the-badge&labelColor=EAF3FB&color=EAF3FB&logo=github&logoColor=286B9E" alt="52 pinned upstream repositories"></a>
    <img src="https://img.shields.io/badge/12-PUBLISHER%20FAMILIES-EAF3FB?style=for-the-badge&labelColor=EAF3FB&color=EAF3FB&logo=opensourceinitiative&logoColor=286B9E" alt="12 publisher families">
    <img src="https://img.shields.io/badge/31-SOURCE%20OWNERS-EAF3FB?style=for-the-badge&labelColor=EAF3FB&color=EAF3FB&logo=github&logoColor=286B9E" alt="31 GitHub source owners">
    <img src="https://img.shields.io/badge/19-LICENSE%20TEXTS-EAF3FB?style=for-the-badge&labelColor=EAF3FB&color=EAF3FB&logo=opensourceinitiative&logoColor=286B9E" alt="19 preserved license texts">
  </p>

  <p>
    <a href="#choose-your-starting-point">Start here</a>
    &nbsp; · &nbsp;
    <a href="#explore-by-engineering-task">Explore by task</a>
    &nbsp; · &nbsp;
    <a href="#publisher-directory">Publishers</a>
    &nbsp; · &nbsp;
    <a href="OFFICIAL_SKILL_PACKS.md">Official skill packs</a>
    &nbsp; · &nbsp;
    <a href="CAPABILITY_AUDIT.md">Capability audit</a>
    &nbsp; · &nbsp;
    <a href="#install-and-download">Install</a>
    &nbsp; · &nbsp;
    <a href="#source-integrity-and-safe-use">Trust and licensing</a>
  </p>

  <h3>Practical skills for the full software lifecycle.</h3>
  <p>Plan with clarity. Build with the right tools. Test with evidence. Keep every source traceable.</p>

</div>

---

## Choose your starting point

You do not need to read the entire repository to use it. Pick the route that matches what you are trying to do.

| I want to... | Open this |
|---|---|
| Find one exact skill | **[Complete skill index](SKILL_INDEX.md)** |
| Find skills for a type of work | **[Collection index](COLLECTION_INDEX.md)** |
| Install one skill into a compatible agent | **[Installation guide](INSTALLATION.md)** |
| Download the original upstream projects too | **[52-source register](UPSTREAM_SOURCES.md)** |
| Find the full original documentation | **[Upstream document guide](UPSTREAM_DOCUMENT_GUIDE.md)** |
| Check where a skill came from and its license | **[Source and license register](SOURCES.md)** |

**New here?** Start with the [Collection Index](COLLECTION_INDEX.md), choose a task, then open the linked skill's \`SKILL.md\`.

## The collection at a glance

| What is counted | Verified total | What it means |
|:--|--:|---|
| Direct skill folders | **364** | Individual skill packages under \`skills/\` |
| Source records | **364 / 364** | Every direct skill has a companion \`SOURCE.md\` |
| Pinned upstream repositories | **52** | Original Git repositories referenced under \`sources/\` |
| Publisher families | **12** | Organizations represented in the direct imports |
| GitHub source owners | **31** | Distinct owners represented in the source map |
| Preserved license texts | **19** | License texts retained in \`LICENSES/\` |

<sub>Repository snapshot: 25 December 2026. The 364 direct skill folders and 52 upstream repositories are different measures. These are different measures; upstream repositories are not additional direct skill folders.</sub>

## How the library is organized

<div align="center">
  <img src="assets/voidphantoms-library-architecture.svg" alt="The library has three connected layers: discover 364 direct skills, verify their individual provenance records, and explore 52 pinned upstream repositories." width="100%">
</div>

The repository keeps three things distinct:

| Layer | Location | What you get |
|---|---|---|
| **Direct skills** | \`skills/<skill-name>/\` | A focused \`SKILL.md\` plus its source record |
| **Provenance** | \`SOURCE.md\`, \`SOURCES.md\`, \`LICENSES/\` | Original path, revision, attribution and license context |
| **Upstream projects** | \`sources/<owner--repo>/\` | Pinned original project trees, including files not copied into direct skill folders |

The \`documents/\` directory contains selected supporting material for quick access. It is **not** a complete mirror of every upstream document. Use the recursive clone instructions to retrieve the full pinned source trees.

---

## Explore by engineering task

The collection covers work from early planning through implementation, hardening, verification and release. These are practical entry points, not exclusive categories. A skill may help with more than one task.

| Engineering task | Good places to start |
|---|---|
| **Plan a product or feature** | [GitHub PRD](skills/github-prd/SKILL.md) · [Feature breakdown](skills/github-breakdown-feature-prd/SKILL.md) · [DeepAgents planning](skills/deepagents-planning/SKILL.md) |
| **Design a distinctive interface** | [Frontend design](skills/frontend-design/SKILL.md) · [Gemini frontend design](skills/google-demolab-gemini-frontend-design/SKILL.md) · [Anti-UI-slop review](skills/github-anti-ui-slop/SKILL.md) |
| **Build agents and applications** | [Google ADK agent builder](skills/google-adk-agent-builder/SKILL.md) · [OpenAI implementation kickoff](skills/openai-agent-implementation-kickoff/SKILL.md) · [Expo source collection](sources/expo--skills) |
| **Work across multiple agents** | [Microsoft agent collaboration](skills/microsoft-agent-collaboration/SKILL.md) · [Jules issue automation](skills/google-jules-automate-github-issues/SKILL.md) · [GitHub agent workflows](sources/github--gh-aw) |
| **Secure AI systems** | [OWASP agent security audit](skills/owasp-agent-security-audit/SKILL.md) · [Prompt-injection testing](skills/owasp-prompt-injection-test/SKILL.md) · [Anthropic attack-surface analysis](skills/anthropic-claude-security-attack-surface/SKILL.md) |
| **Debug and review code** | [GitHub diagnose](skills/github-diagnose/SKILL.md) · [CodeQL](skills/github-codeql/SKILL.md) · [Trail of Bits security skills](sources/trailofbits--skills) |
| **Test websites and applications** | [Web app testing](skills/webapp-testing/SKILL.md) · [Playwright trace analysis](skills/playwright-trace/SKILL.md) · [OpenHands E2E testing](skills/openhands-e2e-testing/SKILL.md) |
| **Evaluate agent quality** | [GitHub Agentic Eval](skills/github-agentic-eval/SKILL.md) · [Microsoft Waza](skills/microsoft-waza-interactive/SKILL.md) · [Gemini CLI behavioral evals](skills/gemini-cli-behavioral-evals/SKILL.md) |
| **Build APIs and data layers** | [Supabase](skills/supabase/SKILL.md) · [Supabase Postgres practices](skills/supabase-postgres-best-practices/SKILL.md) · [PostgreSQL practices](skills/postgresql-best-practices/SKILL.md) |
| **Create MCP tools and integrations** | [Build an MCP server](skills/anthropic-mcp-build-server/SKILL.md) · [Build an MCP app](skills/anthropic-mcp-build-app/SKILL.md) · [MCP source references](UPSTREAM_SOURCES.md) |
| **Create and distribute skills** | [Anthropic skill creator](skills/anthropic-skill-creator/SKILL.md) · [Codex skill creator](skills/codex-skill-creator/SKILL.md) · [Skill distribution audit](skills/github-skill-distribution-audit/SKILL.md) |
| **Research, RAG and knowledge work** | [DeepAgents web research](skills/deepagents-web-research/SKILL.md) · [Gemini deep research](skills/google-demolab-deep-research/SKILL.md) · [Hugging Face skills](sources/huggingface--skills) |

For a broader map with more options in each area, use the **[Collection Index](COLLECTION_INDEX.md)**. To browse every direct folder alphabetically/by source, use the **[Skill Index](SKILL_INDEX.md)**.

## Publisher directory

The 364 direct imports are grouped into 12 publisher families. Counts below are direct skill-folder totals reconciled with [SOURCES.md](SOURCES.md). They are not counts of all skills found inside the upstream projects.

| Publisher or organization | Direct skills | Main areas represented |
|---|---:|---|
| [Trail of Bits](https://github.com/trailofbits) | **98** | Security analysis, vulnerability research, fuzzing and code review |
| [Google](https://github.com/google) | **63** | Gemini, Gemini CLI, Jules, ADK, DemoLab and Stitch |
| [Microsoft](https://github.com/microsoft) | **44** | Waza, TypeScript, PostgreSQL, Windows development and Playwright |
| [Anthropic](https://github.com/anthropics) | **41** | Anthropic Skills and official Claude plugins |
| [OpenAI](https://github.com/openai) | **34** | Codex and OpenAI Agents SDK workflows |
| [Expo](https://github.com/expo) | **25** | Native app development, UI, routing and EAS workflows |
| [OWASP](https://github.com/OWASP) | **18** | Agentic AI security, threat modelling and defensive reviews |
| [GitHub](https://github.com/github) | **17** | Copilot, agent architecture, planning and quality workflows |
| [LangChain](https://github.com/langchain-ai) | **10** | DeepAgents planning, coding, research and agent tooling |
| [OpenHands](https://github.com/OpenHands) | **9** | Application development, frontend work and verification |
| [Vercel](https://github.com/vercel-labs) | **3** | Skills discovery and design-system workflows |
| [Supabase](https://github.com/supabase) | **2** | Supabase and PostgreSQL practices |
| **Total** | **364** | **12 publisher families** |

### Other projects in the upstream network

The 52 pinned repositories include additional engineering ecosystems and community projects such as:

- **AI and model ecosystems:** [Hugging Face](https://github.com/huggingface), [Google ADK](https://github.com/google/adk-python), [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [LangChain DeepAgents](https://github.com/langchain-ai/deepagents).
- **Browser and testing tooling:** [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp), [Browserbase Stagehand](https://github.com/browserbase/stagehand), [Browser Use](https://github.com/browser-use/browser-use), [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp).
- **Specifications and agent infrastructure:** [Agent Skills specification](https://github.com/agentskills/agentskills), [Model Context Protocol Inspector](https://github.com/modelcontextprotocol/inspector), [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk), [SWE-bench](https://github.com/swe-bench/SWE-bench).
- **Independent and community-led work:** [obra / Superpowers](https://github.com/obra/superpowers), [Matt Pocock](https://github.com/mattpocock/skills), [wshobson/agents](https://github.com/wshobson/agents).

The complete [upstream register](UPSTREAM_SOURCES.md) records each repository's pinned commit, path and observed license status. A project being pinned does not mean its contents were directly mirrored into \`skills/\`.

---

## The recommended working loop

<div align="center">
  <img src="assets/voidphantoms-workflow-motion.svg" alt="Understand the task, plan the approach, select skills, build, and verify." width="100%">
</div>

| Stage | What to do | Evidence to keep |
|---|---|---|
| **Understand** | Define the problem, audience, constraints and success criteria. | Requirements and known assumptions |
| **Plan** | Choose architecture, files, dependencies and a test strategy. | Implementation plan and risks |
| **Select** | Read only the skills relevant to the task. | Skill names and source records |
| **Build** | Make small, reviewable changes. | Code, configuration and migration history |
| **Verify** | Run tests, inspect security boundaries and review the result. | Test output, findings and release notes |

This is a suggested workflow, not an automated pipeline. Choose checks appropriate to the system and the access you are authorized to use.

## Install and download

### Option A: Install one skill

1. Open the [complete skill index](SKILL_INDEX.md).
2. Choose the exact folder name.
3. Run the command below in a compatible environment.

\`\`\`bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
\`\`\`

Example:

\`\`\`bash
npx skills@latest add VoidPhantoms/agent-skills --skill frontend-design
\`\`\`

### Option B: Download the library and all pinned upstream projects

A normal GitHub ZIP download does **not** initialize Git submodules. To retrieve the direct skills and the 52 pinned source trees:

\`\`\`bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
\`\`\`

For a clone you already have:

\`\`\`bash
git submodule update --init --recursive
\`\`\`

### Option C: Install from an upstream project

The [installation guide](INSTALLATION.md) includes upstream CLI examples. Install only the skills you need, and inspect the upstream license and individual folder notices first. Some upstream entries are reference-only and should not be treated as redistributable skill packs.

---

## What a direct skill contains

A direct skill folder follows this basic structure:

\`\`\`text
skills/
└── <skill-name>/
    ├── SKILL.md
    └── SOURCE.md
\`\`\`

| File | Purpose |
|---|---|
| \`SKILL.md\` | The task-specific instructions, workflow and relevant guidance |
| \`SOURCE.md\` | Original repository, path, pinned revision, license and import notes |

The skill file tells an agent how to approach a task. The source file tells a maintainer where that guidance came from. Read both before adopting or redistributing a skill.

## Source integrity and safe use

This is a **multi-source collection, not a single-license project**.

- Each direct import remains subject to its upstream license and any path-specific notices.
- The 19 preserved license texts are collected under [LICENSES/](LICENSES/).
- Every direct skill has a provenance record. Use [SOURCES.md](SOURCES.md) and [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md) to trace it.
- A Git submodule is a pointer to an upstream commit. It does not transfer ownership or change the upstream license.
- Some projects are retained as source-only references because the applicable license needs file-level review. Do not assume every file in \`sources/\` is available for redistribution.

### Review before use

Treat all third-party instructions as **untrusted input until reviewed**. Before enabling a skill in an agent:

1. Read the complete \`SKILL.md\` and its linked references.
2. Inspect scripts, shell commands, dependencies and network access.
3. Check what files, credentials and services the workflow can reach.
4. Look for destructive actions, data export and external upload behavior.
5. Use security-testing workflows only on systems you own or are explicitly authorized to assess.

No skill should be treated as safe merely because it appears in a curated index.

### Important source notes

- **OpenAI Plugins:** retained as a pinned, source-only reference because the checked snapshot has no repository-wide license and individual plugin terms vary.
- **MCP Inspector and MCP TypeScript SDK:** retained as source-only references pending file-level license review because their repositories describe a licensing transition.
- **OpenAI Skills:** the upstream repository is marked deprecated; newer Codex and Agents SDK sources are preferred in this collection.
- **Other source projects:** some have per-skill or per-plugin license overrides. The exact folder notice takes precedence over a broad repository assumption.

See [SOURCES.md](SOURCES.md) for the direct-import license register and [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md) for source-specific notes.

---

## Repository map

| Path | Why it exists |
|---|---|
| [\`skills/\`](skills/) | 364 directly indexed skill packages |
| [\`sources/\`](UPSTREAM_SOURCES.md) | 52 pinned upstream source repositories |
| [\`documents/\`](documents/) | Selected supporting documents and snapshots |
| [\`LICENSES/\`](LICENSES/) | Preserved upstream license texts |
| [\`SKILL_INDEX.md\`](SKILL_INDEX.md) | All direct skill folders |
| [\`COLLECTION_INDEX.md\`](COLLECTION_INDEX.md) | Task-oriented skill discovery |
| [\`SOURCES.md\`](SOURCES.md) | Direct import counts and license register |
| [\`UPSTREAM_SOURCES.md\`](UPSTREAM_SOURCES.md) | Upstream URLs, commit pins and source notes |
| [\`UPSTREAM_DOCUMENT_GUIDE.md\`](UPSTREAM_DOCUMENT_GUIDE.md) | Where to find original docs, examples, tests and references |
| [\`INSTALLATION.md\`](INSTALLATION.md) | Skill installation and full-source download |
| [\`VISUAL_IDENTITY.md\`](VISUAL_IDENTITY.md) | README palette, composition and motion rules |
| [\`PROFILE_README.md\`](PROFILE_README.md) | Companion GitHub profile README draft |

## Frequently asked questions

<details>
<summary><strong>Are the 364 skills and 52 repositories the same collection?</strong></summary>

No. The 364 entries are direct skill folders under \`skills/\`. The 52 entries are pinned Git submodules under \`sources/\`. A submodule can contain many documents or skills, but it is counted as one upstream repository.
</details>

<details>
<summary><strong>Does downloading the ZIP include all 52 source repositories?</strong></summary>

No. GitHub's regular ZIP download does not expand submodules. Use \`git clone --recurse-submodules\` to retrieve the complete pinned source trees.
</details>

<details>
<summary><strong>Does this repository have one license?</strong></summary>

No. Direct imports come from multiple upstream projects and license families. Read the individual \`SOURCE.md\`, applicable license file and upstream notices before reuse or redistribution.
</details>

<details>
<summary><strong>Will adding a skill automatically run it?</strong></summary>

No. A skill is an instruction package, not an executable application. A compatible agent must be configured to discover or load it. Review its instructions and any scripts before use.
</details>

<details>
<summary><strong>Where are the complete original documents?</strong></summary>

Use a recursive clone, then follow [UPSTREAM_DOCUMENT_GUIDE.md](UPSTREAM_DOCUMENT_GUIDE.md). The \`documents/\` directory is a selected quick-reference collection, not a complete copy of all upstream documentation.
</details>

---

## Keep the library useful

The quality of a skill library depends on more than its size. It depends on whether instructions are understandable, sources are traceable, licenses are respected and workflows can be checked before use.

**Browse:** [364 direct skills](SKILL_INDEX.md)  
**Navigate:** [Collections by task](COLLECTION_INDEX.md)  
**Trace:** [Sources and licenses](SOURCES.md)  
**Retrieve:** [All 52 pinned source trees](UPSTREAM_SOURCES.md)

<div align="center">
  <h3>VoidPhantoms / Agent Skills</h3>
  <p><strong>Discover the method. Inspect the source. Verify the result.</strong></p>
  <p><a href="https://github.com/VoidPhantoms">VoidPhantoms</a></p>
</div>
