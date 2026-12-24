<!--
  VOIDPHANTOMS / AGENT SKILLS
  A curated field manual for modern AI-assisted engineering.
-->

<div align="center">

# ◈ VOIDPHANTOMS
# AGENT SKILLS LIBRARY

### Build smarter. Design sharper. Ship with confidence.

*A curated, source-attributed field library for AI agents, developers, designers, and technical teams.*

<br/>

![Skills](https://img.shields.io/badge/Direct%20skills-364-7C3AED?style=for-the-badge&logo=bookstack&logoColor=white)
![Upstream sources](https://img.shields.io/badge/Upstream%20repos-43-0EA5E9?style=for-the-badge&logo=github&logoColor=white)
![Source publishers](https://img.shields.io/badge/Publishers%20%26%20maintainers-24-14B8A6?style=for-the-badge&logo=opensourceinitiative&logoColor=white)
![License](https://img.shields.io/badge/Licensing-Mixed%20%26%20attributed-F59E0B?style=for-the-badge)

[Explore the Skills](SKILL_INDEX.md) · [Browse by Category](COLLECTION_INDEX.md) · [All Sources](UPSTREAM_SOURCES.md) · [Installation](INSTALLATION.md)

</div>

---

## ✦ Welcome to your engineering advantage

The **VoidPhantoms Agent Skills Library** brings together practical instructions, repeatable workflows, and full upstream project references from leading AI and open-source ecosystems.

Use it to help an AI agent plan a project before writing code, create polished interfaces, build apps and websites, investigate bugs, test software, review security, and coordinate complex multi-agent work.

This is more than a folder of prompts. It is a structured collection with source attribution, pinned upstream revisions, and navigation designed to help you find the right workflow quickly.

## 📊 The library at a glance

| Collection metric | Current total | What it means |
|---|---:|---|
| **Direct skills** | **364** | Skill folders in `skills/`, each with `SKILL.md` and `SOURCE.md` |
| **Pinned upstream repositories** | **43** | Original repositories referenced under `sources/` |
| **Source publishers / maintainers** | **24** | Distinct GitHub owners represented in the source register |
| **License texts preserved** | **19** | License documents collected in `LICENSES/` |
| **Direct skill provenance** | **100%** | Every direct skill folder has a source record |

<sub>Counts reflect the repository snapshot dated 24 December 2026. Direct skills are folder counts, not a count of unique concepts; related skills and aliases may overlap. Upstream repositories are pinned references, not 43 additional direct skill folders.</sub>

## 🌐 Ecosystems represented

The collection draws from official projects and respected open-source maintainers across these ecosystems:

- **AI platforms & agent tooling:** Google, Google Gemini, Anthropic, OpenAI, Microsoft, GitHub, Hugging Face, LangChain.
- **Application & cloud development:** Supabase, Expo, Vercel, Microsoft, Google.
- **Security & assurance:** Trail of Bits, OWASP, and defensive security communities.
- **Automation & agent frameworks:** OpenHands, Browser Use, Stagehand, Chrome DevTools, Model Context Protocol projects.
- **Engineering methods & standards:** Agent Skills specification, GitHub Spec Kit, Superpowers, SWE-bench, and independent maintainers.

**24 source owners are represented** across the 43 pinned repositories. This includes companies, open-source organizations, project teams, and individual maintainers—not 24 companies.

## 🧭 Find the right skill for the job

| Your goal | Explore |
|---|---|
| Plan before building: requirements, architecture, milestones | [Project planning & architecture](COLLECTION_INDEX.md) |
| Build web apps, Android apps, APIs, and backend systems | [Application engineering](COLLECTION_INDEX.md) |
| Create premium UI, design systems, responsive and touch-first interfaces | [UI/UX & interaction design](COLLECTION_INDEX.md) |
| Improve privacy, authentication, encryption reviews, and secure configuration | [Security & privacy](COLLECTION_INDEX.md) |
| Find bugs, diagnose failures, review code, and validate fixes | [Debugging & code quality](COLLECTION_INDEX.md) |
| Test websites, browser flows, mobile experiences, and releases | [Testing & QA](COLLECTION_INDEX.md) |
| Coordinate agents, automate workflows, and evaluate model output | [Agent workflows & evaluation](COLLECTION_INDEX.md) |
| Create, package, and maintain reusable agent skills | [Skill authoring](COLLECTION_INDEX.md) |

### A few useful starting points

- **Project planning:** [GitHub Spec Kit](sources/github--spec-kit), [Superpowers](sources/obra--superpowers)
- **Visual design:** [Google Stitch](sources/google-labs-code--stitch-skills), [Vercel Design Systems](sources/vercel-labs--design-systems-to-agent-skills)
- **Security review:** [Trail of Bits](sources/trailofbits--skills), [OWASP Secure Agent Playbook](sources/OWASP--secure-agent-playbook)
- **Browser testing:** [Playwright](sources/microsoft--playwright), [Chrome DevTools MCP](sources/ChromeDevTools--chrome-devtools-mcp)
- **Agent development:** [Google ADK](sources/google--adk-python), [OpenAI Agents SDK](sources/openai--openai-agents-python), [OpenHands](sources/OpenHands--OpenHands)

For every directly imported skill, open its `SKILL.md` for instructions and `SOURCE.md` for the original source, revision, license, and import notes.

## ⚡ Get started

### Option 1 — Install one skill

If you use a compatible Skills CLI, install a skill by its exact folder name:

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
```

Find the exact name in the [Direct Skill Index](SKILL_INDEX.md).

### Option 2 — Clone the library and all 43 upstream repositories

A normal GitHub ZIP download does **not** expand Git submodules. To fetch the direct skills plus the pinned upstream source trees and their accompanying documentation, use:

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
```

If you already cloned the repository:

```bash
git submodule update --init --recursive
```

The `skills/` folder contains the 364 directly imported skill folders. The `sources/` entries point to complete upstream repositories at pinned commits; they preserve original project layouts, documentation, examples, tests, scripts, and assets when submodules are initialized.

## 🗂️ Repository map

| Path | What's inside |
|---|---|
| [`skills/`](skills/) | 364 directly imported skills with source records |
| [`sources/`](UPSTREAM_SOURCES.md) | 43 pinned upstream repository references |
| [`documents/`](documents/) | Supporting documents and collected reference material |
| [`LICENSES/`](LICENSES/) | Preserved license texts |
| [`SKILL_INDEX.md`](SKILL_INDEX.md) | Searchable list of all 364 direct skills |
| [`COLLECTION_INDEX.md`](COLLECTION_INDEX.md) | Browse by engineering task and category |
| [`SOURCES.md`](SOURCES.md) | Direct import counts, license notes, and exclusions |
| [`UPSTREAM_SOURCES.md`](UPSTREAM_SOURCES.md) | Upstream repositories, pinned commits, and source notes |
| [`UPSTREAM_DOCUMENT_GUIDE.md`](UPSTREAM_DOCUMENT_GUIDE.md) | Guide to original documentation and source trees |
| [`INSTALLATION.md`](INSTALLATION.md) | Installation and recursive download instructions |
| [`SECURITY_POLICY.md`](SECURITY_POLICY.md) | Security and safe-use guidance |

## 🛡️ Trust, safety & licensing

A useful skill should be understandable, traceable, and safe to evaluate.

- **Know the source:** every direct skill includes a `SOURCE.md` provenance record.
- **Review before running:** third-party instructions, scripts, and dependencies are untrusted until reviewed.
- **Defensive security only:** security testing and reverse-debugging workflows are intended for systems and code you own or are authorized to assess.
- **No automatic execution:** imported upstream scripts were not run as part of collection.
- **Protect secrets:** never place passwords, API keys, tokens, private URLs, or personal data in prompts, logs, or commits.

### Licensing is not one-size-fits-all

There is **no single license for the entire library**. Each imported file and upstream repository remains subject to its own license, attribution requirements, and any path-specific exceptions. A Git submodule pointer does not grant redistribution rights or change the upstream license.

Before copying, modifying, or redistributing material, read [SOURCES.md](SOURCES.md), [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md), the relevant `SOURCE.md`, and the original license. Some repositories are intentionally source-only references. In particular, the MCP Inspector and MCP TypeScript SDK are pinned as reference-only while their licensing history is reviewed.

## 🔭 Project scope

This is a curated snapshot of useful public agent and engineering resources—not a claim that every skill, repository, or document on the internet has been discovered. Upstream projects evolve, so pinned revisions provide a reproducible reference point; review the source register before updating or relying on newer versions.

---

<div align="center">

### ◈ Made for people who build with intent.

**VoidPhantoms · Agent Skills Library**

[GitHub Repository](https://github.com/VoidPhantoms/agent-skills) · [Skill Index](SKILL_INDEX.md) · [Source Register](UPSTREAM_SOURCES.md)

<sub>Snapshot: 24 December 2026 · 364 direct skills · 43 upstream repositories · 24 source owners</sub>

</div>
