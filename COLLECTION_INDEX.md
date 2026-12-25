# Collection Index

This index maps skills and source collections to engineering tasks. The root `skills/` directory contains **364 directly mirrored skill folders**, each with a provenance file. Another **52 pinned upstream repositories** are available as Git submodules under `sources/`; see [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md). The submodules retain full upstream project trees; not every file is duplicated into the direct `skills/` directory.

| Area | Strong starting points in this repository |
|---|---|
| Project planning, requirements, architecture, and pre-build discovery | [GitHub Spec Kit](sources/github--spec-kit), [Superpowers](sources/obra--superpowers), [Matt Pocock Skills](sources/mattpocock--skills), [GitHub PRD](skills/github-prd/SKILL.md), [Feature PRD breakdown](skills/github-breakdown-feature-prd/SKILL.md), [Gemini deep research](skills/google-demolab-deep-research/SKILL.md), [ADK architecture](skills/google-adk-architecture/SKILL.md), [DeepAgents planning](skills/deepagents-planning/SKILL.md), [OpenAI implementation kickoff](skills/openai-agent-implementation-kickoff/SKILL.md), [OpenAI implementation strategy](skills/openai-agent-implementation-strategy/SKILL.md) |
| Multi-agent work, parallel review, and agentic workflows | [GitHub Agentic Workflows](sources/github--gh-aw), [Jules issue automation](skills/google-jules-automate-github-issues/SKILL.md), [Microsoft agent collaboration](skills/microsoft-agent-collaboration/SKILL.md), [Iterative retrieval](skills/microsoft-iterative-retrieval/SKILL.md), [Superpowers](sources/obra--superpowers), [OpenAI implementation final review](skills/openai-agent-implementation-final-review/SKILL.md), [Wshobson Agents](sources/wshobson--agents) |
| Web and frontend engineering | [Gemini frontend design](skills/google-demolab-gemini-frontend-design/SKILL.md), [Anti-UI-slop design review](skills/github-anti-ui-slop/SKILL.md), [GitHub quality playbook](skills/github-quality-playbook/SKILL.md), [Microsoft TypeScript setup](skills/typescript-project-setup/SKILL.md), [OpenAI change verification](skills/openai-agent-code-change-verification/SKILL.md), [Google Skills](sources/google--skills) |
| Android, iOS, Flutter, and cross-platform apps | [Expo Skills](sources/expo--skills), [Gemini Live API](skills/google-gemini-live-api-dev/SKILL.md), [Gemini API development](skills/google-gemini-api-dev/SKILL.md), [Google Skills](sources/google--skills), [Microsoft Skills](sources/microsoft--skills), [Google ADK](sources/google--adk-python), [Gemini CLI](sources/google-gemini--gemini-cli), [OpenHands](sources/OpenHands--OpenHands), [DeepAgents](sources/langchain-ai--deepagents) |
| UI/UX, design systems, touch interaction, and accessibility | [Google Stitch](sources/google-labs-code--stitch-skills), [Gemini frontend design](skills/google-demolab-gemini-frontend-design/SKILL.md), [Nano Banana parallax](skills/google-demolab-nano-banana-parallax/SKILL.md), [Research visuals](skills/google-demolab-research-visuals/SKILL.md), [Vercel design-system pipeline](sources/vercel-labs--design-systems-to-agent-skills) |
| Privacy, security engineering, authentication, secrets handling, and threat modelling | [Trail of Bits](sources/trailofbits--skills), [Anthropic attack-surface analysis](skills/anthropic-claude-security-attack-surface/SKILL.md), [OWASP agent security audit](skills/owasp-agent-security-audit/SKILL.md), [OWASP prompt-injection test](skills/owasp-prompt-injection-test/SKILL.md), [Microsoft secret handling](skills/microsoft-secret-handling/SKILL.md), [GitHub agent supply chain](skills/github-agent-supply-chain/SKILL.md) |
| Bug hunting, debugging, code review, regression, and fixes | [Trail of Bits](sources/trailofbits--skills), [GitHub diagnose](skills/github-diagnose/SKILL.md), [GitHub CodeQL](skills/github-codeql/SKILL.md), [Jules local action verification](skills/google-jules-local-action-verification/SKILL.md), [Microsoft WinDbg diagnostic method](skills/microsoft-windbg-diagnostic-method/SKILL.md), [Microsoft TypeScript issue report](skills/microsoft-typescript-report-issue/SKILL.md) |
| Browser, website, UI, and end-to-end testing | [Chrome DevTools MCP](sources/ChromeDevTools--chrome-devtools-mcp), [Microsoft Playwright MCP](sources/microsoft--playwright-mcp), [Browser Use](sources/browser-use--browser-use), [Stagehand](sources/browserbase--stagehand), [Web app testing](skills/webapp-testing/SKILL.md), [GitHub quality playbook](skills/github-quality-playbook/SKILL.md), [Playwright test results](skills/playwright-test-results/SKILL.md), [OpenHands E2E testing](skills/openhands-e2e-testing/SKILL.md), [DeepAgents code review](skills/deepagents-code-review/SKILL.md) |
| Agent evaluation, prompting, and workflow quality | [Microsoft Waza interactive](skills/microsoft-waza-interactive/SKILL.md), [OpenAI test coverage improver](skills/openai-agent-test-coverage-improver/SKILL.md), [Waza Runner](skills/microsoft-waza-runner/SKILL.md), [GitHub Agentic Eval](skills/github-agentic-eval/SKILL.md), [Doublecheck](skills/github-doublecheck/SKILL.md), [Gemini deep research](skills/google-demolab-deep-research/SKILL.md), [Hugging Face Skills](sources/huggingface--skills), [Gemini behavioral evals](skills/gemini-cli-behavioral-evals/SKILL.md), [DeepAgents](sources/langchain-ai--deepagents) |
| Skill authoring, packaging, and distribution | [Anthropic skill creator](skills/anthropic-skill-creator/SKILL.md), [Anthropic plugin skill development](skills/anthropic-plugin-skill-development/SKILL.md), [Vercel find skills](skills/vercel-find-skills/SKILL.md), [GitHub skill distribution audit](skills/github-skill-distribution-audit/SKILL.md), [Codex skill creator](skills/codex-skill-creator/SKILL.md), [Agent Skills specification](sources/agentskills--agentskills) |
| MCP servers, interactive tools, and extensions | [Build an MCP server](skills/anthropic-mcp-build-server/SKILL.md), [Build an MCP app](skills/anthropic-mcp-build-app/SKILL.md), [MCP packaging](skills/anthropic-mcp-build-mcpb/SKILL.md), [Anthropic MCP integration](skills/anthropic-plugin-mcp-integration/SKILL.md), [MCP server review](skills/owasp-mcp-server-review/SKILL.md), [Codex review agent](skills/codex-review-agent/SKILL.md), [MCP Inspector](sources/modelcontextprotocol--inspector) (reference-only) |
| Databases, SQL, migrations, and data access | [PostgreSQL best practices](skills/postgresql-best-practices/SKILL.md), [PostgreSQL graph](skills/microsoft-pg-graph/SKILL.md), [PostgreSQL migration](skills/postgres-migrate-oracle-app/SKILL.md), [Supabase](skills/supabase/SKILL.md), [Supabase PostgreSQL best practices](skills/supabase-postgres-best-practices/SKILL.md) |
| Gemini-powered media, RAG, and interactive 3D | [Gemini API](skills/google-gemini-api-dev/SKILL.md), [Gemini embeddings and RAG](skills/google-gemini-embeddings-rag/SKILL.md), [Gemini Omni Flash](skills/google-gemini-omni-flash-api/SKILL.md), [Genie live world](skills/google-genie-4-live-world/SKILL.md) |


## Additional official agent skill packs and evaluation references

These collections are preserved as pinned Git submodules so their native directory layout, references, scripts, tests, and licenses remain intact. They are not counted in the 364 direct mirrors under skills/.

| Area | Collection and key entry points |
|---|---|
| Microsoft Agent Framework | Python and .NET builder skills: https://github.com/microsoft/agent-framework/tree/7e23e3f1c7e8ef2f19169da71cc72cba02974731/skills. Covers agents, harness agents, workflows, evaluation, observability, integrations and hosting. |
| Promptfoo | Four general-purpose skills for provider setup, eval authoring, red-team setup and red-team execution. Three other upstream skills are Enterprise-specific. See https://github.com/promptfoo/promptfoo/tree/afe98edf1f83fbc4fb270ecec7f2ba0a47b9c463/plugins/promptfoo/skills. |
| Pydantic AI / Logfire | 22 skills including agent building, Pydantic AI Harness, migrations from major frameworks, Logfire instrumentation and evals. See https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d. |
| Strands Agents | Seven skills covering the main Strands workflow, scaffolding, tools, MCP, migration from LangGraph and review. See https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills. |
| Agent interoperability | A2A protocol and MCP Registry are preserved as standards/reference sources, not installable skills. |
| Evaluation and observability standards | Inspect AI and OpenTelemetry GenAI semantic conventions are preserved as technical references, not installable skills. |
| Browser-agent evaluation | BrowserGym is preserved as a browser interaction benchmark/environment source, not an installable skill. |

## Direct skill index

Browse all 364 direct imports in [SKILL_INDEX.md](SKILL_INDEX.md). Every skill folder has a companion `SOURCE.md` containing its source repository, original path, pinned commit, license, and completeness note.

## Full source catalogues and documents

- [Pinned upstream source register](UPSTREAM_SOURCES.md): 52 submodule pointers, commit pins, license notes, and source-tree discovery counts.
- [Source and license register](SOURCES.md): direct import counts, licenses, exclusions, and safety notes.
- [Upstream document guide](UPSTREAM_DOCUMENT_GUIDE.md): where to find original READMEs, contributing guides, docs, tests, examples, references, scripts, and full project trees.
- [Installation guide](INSTALLATION.md): recursive download and installation instructions.

## Count notes

The direct skill count is the number of folders under `skills/`, including intentional aliases that avoid naming collisions or keep related upstream workflows separate. Upstream tree counts are discovery counts, not unique global counts; some include examples, fixtures, generated documents, or duplicate automation paths. A source link or submodule pointer does not imply redistribution permission. The MCP Inspector and MCP TypeScript SDK sources are reference-only pending file-level license review.


## OpenAI-specific workflow starting points

- **Codex utilities and skill lifecycle:** [Create status line](skills/codex-create-statusline/SKILL.md), [match settings to task](skills/codex-match-settings-to-task/SKILL.md), [skill creator](skills/codex-skill-creator/SKILL.md), [skill installer](skills/codex-skill-installer/SKILL.md).
- **Implementation and architecture:** [OpenAI implementation kickoff](skills/openai-agent-implementation-kickoff/SKILL.md), [implementation strategy](skills/openai-agent-implementation-strategy/SKILL.md), [maintainer review](skills/openai-agent-maintainer-review/SKILL.md).
- **Validation and release:** [Change verification](skills/openai-agent-code-change-verification/SKILL.md), [runtime behavior probe](skills/openai-agent-runtime-behavior-probe/SKILL.md), [test coverage improver](skills/openai-agent-test-coverage-improver/SKILL.md), [release candidate prep](skills/openai-agent-release-candidate-prep/SKILL.md), [final release review](skills/openai-agent-final-release-review/SKILL.md).
