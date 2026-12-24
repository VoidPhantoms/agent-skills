# VoidPhantoms — Agent Skills Library

A curated, source-attributed library of AI-agent skills, engineering workflows, design systems, testing methods, security practices, and technical references.

## What is inside

- **364 directly mirrored skill folders** in `skills/`. Each folder contains a `SKILL.md` instruction file and a `SOURCE.md` provenance record.
- **43 pinned upstream repositories** under `sources/`, recorded as Git submodules at exact commits. They preserve upstream project structures, documentation, reference material, tests, examples, and companion assets when recursively cloned.
- A searchable [Direct Skill Index](SKILL_INDEX.md), [Collection Index](COLLECTION_INDEX.md), [Source and License Register](SOURCES.md), and [Pinned Upstream Source Register](UPSTREAM_SOURCES.md).

The collection spans Gemini CLI and API, Google's Agent Development Kit and Jules, Anthropic skills and official plugins, GitHub Copilot and agentic workflows, OWASP defensive security, Microsoft Waza/TypeScript/PostgreSQL/WinDbg/Playwright, OpenHands, LangChain DeepAgents, Supabase, Expo, Trail of Bits, Vercel, browser automation, and the Agent Skills specification. The direct-folder count includes namespaced aliases where two compatible source collections expose the same or similar skill concept; it is not a count of unique concepts.

Start with the [Collection Index](COLLECTION_INDEX.md) to choose a workflow, or open the [Direct Skill Index](SKILL_INDEX.md) to browse every direct import.

## Download the complete library and all source documentation

A regular GitHub ZIP download does **not** expand Git submodules. To fetch all 43 pinned source repositories and their complete upstream trees:

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
```

For an existing clone:

```bash
git submodule update --init --recursive
```

The `skills/` directory contains selected, directly mirrored skill definitions. The `sources/` submodules preserve complete source trees, including documentation, reference files, scripts, examples, tests, and assets that are not duplicated into `skills/`.

## Install a directly mirrored skill

With a compatible Agent Skills CLI:

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
```

Use the exact folder name from [SKILL_INDEX.md](SKILL_INDEX.md). A source submodule is a full upstream project snapshot, not itself a single installable skill; choose an individual skill from that source when needed.

## Collection categories

- **Plan before building:** requirements, product briefs, user journeys, architecture, technical decisions, project breakdowns, and implementation plans.
- **Multi-agent development:** delegation, parallel reviewers, agent coordination, orchestration, and workflow automation.
- **Application engineering:** web, Android, iOS, React Native, backend, databases, APIs, cloud, and AI-powered applications.
- **UI/UX and interaction:** design systems, visual direction, accessibility, responsive layouts, touch/mobile interactions, and frontend quality.
- **Privacy and protection:** authentication, authorization, secret handling, encryption review, threat modelling, secure configuration, supply-chain assurance, and defensive audits.
- **Testing and debugging:** unit, integration, browser, mobile, performance, regression, accessibility, multi-model evaluation, and CI workflows.
- **Codebase analysis:** architecture discovery, migrations, fault diagnosis, code review, crash analysis, and authorized defensive reverse-debugging.
- **Agent quality and prompting:** skill authoring, prompt evaluation, evidence-based review, benchmark design, and repeatable verification.

See [COLLECTION_INDEX.md](COLLECTION_INDEX.md) for recommended starting points.

## Licensing

There is **no single license covering the entire library**. Direct imports preserve source attribution and applicable license notices. Each pinned upstream repository and path-specific exception remains governed by its own terms. See [SOURCES.md](SOURCES.md), [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md), and the individual `SOURCE.md` files before redistribution.

Some repositories are deliberately source-only because licensing varies by folder or a suitable redistribution license could not be established. A submodule pointer does not grant new rights to its upstream content.

## Safety and quality

- Third-party skills are untrusted instructions, not security boundaries. Review their commands, scripts, dependencies, network access, and file operations before enabling them.
- Security and reverse-debugging workflows are intended for defensive use on systems and code you own or are authorized to assess.
- No imported upstream script or executable was run during these imports.
- Some skills require host-specific plugins, connectors, credentials, or companion files. Read the full skill and its upstream references before use.
- Keep tokens, passwords, API keys, private URLs, and personal data out of prompts, logs, reports, and commits.

MCP Inspector and the MCP TypeScript SDK are pinned as reference-only sources while their licensing transition is in progress.

Snapshot updated: **2026-12-24**. The direct `skills/` directory contains **364 skill folders**. The source library contains **43 pinned upstream repositories**. The collection is a curated scan of relevant maintained sources, not a claim that every public repository or every skill on the internet has been found.
