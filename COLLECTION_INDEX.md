# Collection Index

This index maps the skills and source collections to engineering tasks. The root `skills/` directory contains **192 directly mirrored skill definitions**. Another 24 upstream repositories are pinned as submodules under `sources/`; see [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md). Not every upstream file or companion asset is duplicated into the direct `skills/` folders.

| Area | Strong starting points in this repository |
|---|---|
| Project planning, requirements, architecture, and pre-build discovery | [GitHub Spec Kit](sources/github--spec-kit), [Superpowers](sources/obra--superpowers), [Matt Pocock Skills](sources/mattpocock--skills), [GitHub Awesome Copilot](sources/github--awesome-copilot), [Gemini deep research](skills/gemini-deep-research/SKILL.md) |
| Multi-agent work, parallel review, and agentic workflows | [GitHub Agentic Workflows](sources/github--gh-aw), [Jules issue automation](skills/jules-automate-github-issues/SKILL.md), [Gemini deep research](skills/gemini-deep-research/SKILL.md), [Superpowers](sources/obra--superpowers), [Wshobson Agents](sources/wshobson--agents) |
| Web and frontend engineering | [Gemini frontend design](skills/gemini-frontend-design/SKILL.md), [Nano Banana parallax](skills/nano-banana-parallax/SKILL.md), [GitHub quality playbook](skills/github-quality-playbook/SKILL.md), [Microsoft TypeScript](skills/typescript-project-setup/SKILL.md), [Google Skills](sources/google--skills) |
| Android, iOS, Flutter, and cross-platform apps | [Expo Skills](sources/expo--skills), [Gemini Live API](skills/gemini-live-api-dev/SKILL.md), [Gemini API development](skills/gemini-api-dev/SKILL.md), [Google Skills](sources/google--skills), [Microsoft Skills](sources/microsoft--skills) |
| UI/UX, design systems, touch interaction, and accessibility | [Google Stitch](sources/google-labs-code--stitch-skills), [Gemini frontend design](skills/gemini-frontend-design/SKILL.md), [Nano Banana parallax](skills/nano-banana-parallax/SKILL.md), [Research visuals](skills/research-visuals/SKILL.md), [Vercel design-system pipeline](https://github.com/vercel-labs/design-systems-to-agent-skills) |
| Privacy, security engineering, authentication, secrets handling, and threat modelling | [Trail of Bits](sources/trailofbits--skills), [Anthropic attack-surface analysis](skills/anthropic-attack-surface-analysis/SKILL.md), [GitHub agent supply chain](skills/github-agent-supply-chain/SKILL.md), [GitHub secret scanning](skills/github-secret-scanning/SKILL.md), [OWASP Secure Agent Playbook](https://github.com/OWASP/secure-agent-playbook) (reference-only; license review required) |
| Bug hunting, debugging, code review, regression, and fixes | [Trail of Bits](sources/trailofbits--skills), [GitHub quality playbook](skills/github-quality-playbook/SKILL.md), [Jules issue automation](skills/jules-automate-github-issues/SKILL.md), [TypeScript strict](skills/typescript-strict/SKILL.md), [Microsoft Waza](skills/microsoft-waza/SKILL.md) |
| Browser, website, UI, and end-to-end testing | [Chrome DevTools MCP](sources/ChromeDevTools--chrome-devtools-mcp), [Microsoft Playwright MCP](sources/microsoft--playwright-mcp), [Browser Use](sources/browser-use--browser-use), [Stagehand](sources/browserbase--stagehand), [GitHub quality playbook](skills/github-quality-playbook/SKILL.md) |
| Agent evaluation, prompting, and workflow quality | [Microsoft Waza](skills/microsoft-waza/SKILL.md), [Waza Talk](skills/microsoft-waza-talk/SKILL.md), [Gemini deep research](skills/gemini-deep-research/SKILL.md), [Hugging Face Skills](sources/huggingface--skills), [GitHub Awesome Copilot](sources/github--awesome-copilot) |
| Skill authoring, packaging, and distribution | [Anthropic skill creator](skills/anthropic-skill-creator/SKILL.md), [Anthropic skill development](skills/anthropic-skill-development/SKILL.md), [Vercel find skills](skills/vercel-find-skills/SKILL.md), [GitHub skill distribution audit](skills/github-skill-distribution-audit/SKILL.md), [Agent Skills specification](sources/agentskills--agentskills) |
| Databases, SQL, migrations, and data access | [PostgreSQL best practices](skills/postgresql-best-practices/SKILL.md), [PostgreSQL migration](skills/postgres-migrate-oracle-app/SKILL.md), [Supabase](skills/supabase/SKILL.md), [Supabase PostgreSQL best practices](skills/supabase-postgres-best-practices/SKILL.md) |
| Gemini-powered media, RAG, and interactive 3D | [Gemini API](skills/gemini-api-dev/SKILL.md), [Gemini embeddings and RAG](skills/gemini-embeddings-rag/SKILL.md), [Gemini Omni Flash](skills/gemini-omni-flash-api/SKILL.md), [Genie live world](skills/genie-4-live-world/SKILL.md) |

## Direct skill index

Browse all 192 direct imports in [SKILL_INDEX.md](SKILL_INDEX.md). Every skill has a companion `SOURCE.md` containing its source repository, path, pinned commit, license, and completeness note.

## Full source catalogues and documents

- [Pinned upstream source register](UPSTREAM_SOURCES.md): full list of 24 submodule pointers, commit pins, license notes, and additional direct-import sources.
- [Source and license register](SOURCES.md): import counts, licenses, exclusions, and safety notes.
- [Upstream document guide](UPSTREAM_DOCUMENT_GUIDE.md): where to find original READMEs, contributing guides, test plans, reference libraries, scripts, and full project trees.

## Count notes

The upstream skill-document counts are discovery counts, not unique global counts. Repositories overlap, and some source projects have per-plugin or per-skill licenses. A source link or submodule pointer does not imply redistribution permission.
