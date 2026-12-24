# VoidPhantoms — Agent Skills Library

A curated, source-attributed library of AI-agent skills, engineering workflows, design systems, testing methods, and technical references.

## What is inside

- **192 directly mirrored skills** in `skills/`, each with `SKILL.md` and source provenance.
- **24 pinned upstream repositories** under `sources/`, preserving their complete upstream trees and original project structure when cloned recursively.
- **More than 2,100 upstream skill-document entries discovered** across the pinned source snapshots. This is a raw source count, not a unique or blanket-licensed count; sources overlap and some plugin collections have per-folder licensing.

New additions include Gemini API and creative-agent skills, Anthropic plugin development and security workflows, GitHub agent supply-chain and quality skills, Microsoft Waza evaluations, TypeScript and PostgreSQL engineering, and Vercel skill discovery. The detailed additions are listed in the [Direct Skill Index](SKILL_INDEX.md) and their exact upstream revisions are recorded in each `SOURCE.md`.

Start with the [Collection Index](COLLECTION_INDEX.md), [Direct Skill Index](SKILL_INDEX.md), or [Upstream Source Register](UPSTREAM_SOURCES.md).

## Download the complete source library

A normal GitHub ZIP download does not expand submodules. To download all 24 pinned source repositories along with this library, use:

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
```

If you already cloned the repository:

```bash
git submodule update --init --recursive
```

## Install a directly mirrored skill

With a compatible Agent Skills CLI:

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
```

Use an exact folder name from [SKILL_INDEX.md](SKILL_INDEX.md). Source collections in `sources/` are submodules; install directly from their upstream repositories or copy a selected complete skill folder into your agent's skill directory.

## Collection categories

- **Plan before building:** specifications, architecture, project breakdown, implementation plans, design decisions, and research.
- **Multi-agent development:** parallel reviewers, task delegation, agent coordination, and workflow automation.
- **Application engineering:** web, Android, iOS, React Native, backend, databases, APIs, cloud, and AI agents.
- **UI/UX and interaction:** design systems, accessibility, responsive layouts, and mobile interaction patterns.
- **Privacy and protection:** authentication, authorization, secrets handling, encryption review, threat modelling, secure configuration, and audit practices.
- **Testing and debugging:** unit, integration, browser, mobile, performance, regression, accessibility, and evaluation workflows.
- **Codebase analysis:** architecture discovery, migration, maintenance, fault diagnosis, and defensive reverse-engineering references.

See [COLLECTION_INDEX.md](COLLECTION_INDEX.md) for which repositories cover each area.

## Licensing

There is **no single license covering the entire library**. Direct imports preserve their source notices and attribution. Pinned source repositories remain subject to their own upstream and per-folder licenses. See [SOURCES.md](SOURCES.md) and [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md).

## Safety and quality

- Third-party skills are instructions, not security boundaries. Inspect their scripts, dependencies, network actions, and file operations before execution.
- No imported script was executed as part of this repository update.
- Companion references, templates, and scripts are retained inside the pinned source submodules; they are not all duplicated into the top-level `skills/` directory.
- Review the upstream revision and license before copying or distributing individual files.

Snapshot updated: **2026-12-24**. The direct `skills/` directory contains 192 skill definitions, each with a provenance note. Some companion references, assets, and scripts remain in their upstream repositories; direct imports do not imply a complete mirror of every upstream repository.
