# Capability audit and expansion roadmap

Audit date: 2026-12-25. Scope: agent-skills main branch, direct skill mirrors and pinned source trees.

## Baseline integrity

- 364 direct skill folders under skills/.
- 364 SKILL.md files and 364 matching SOURCE.md provenance records.
- 364 unique direct skill names in SKILL_INDEX.md.
- The first completeness scan found 80 direct mirrors with 503 local companion-resource links that are not copied into their flattened skill folders. Their original source trees remain pinned; these are now reported as warnings so the CI gate can enforce metadata/provenance without hiding this known packaging gap.
- 52 pinned upstream repositories after this expansion.
- Direct mirrors and upstream submodules are separate counts. Submodule contents are not counted as root-level skill folders.

## Capability coverage

| Capability | Existing coverage | Added/expanded source | Assessment |
|---|---|---|---|
| Agent frameworks and harnesses | OpenAI Agents, Anthropic, Google ADK/Gemini, LangChain/DeepAgents, Expo | Microsoft Agent Framework, Pydantic AI/Harness, Strands | Broad framework coverage; track preview/stable status per upstream. |
| Planning and multi-agent orchestration | Spec Kit, Superpowers, DeepAgents, Microsoft collaboration, OpenAI implementation workflows | Microsoft workflows, Strands orchestration and migration guidance, Pydantic Harness | Strong; add framework-specific material only when it changes a real implementation decision. |
| Tool protocols and interoperability | MCP builder, MCP SDK/Inspector references, MCP security review | A2A protocol, MCP Registry | Broader agent-to-agent and tool-discovery coverage. |
| Agent evaluation and regression | OpenAI agent eval, GitHub Agentic Eval, Gemini behavioral evals, Microsoft Waza | Promptfoo eval/red-team skills, Inspect AI | Stronger quality gates; benchmark data and graders still need project-specific calibration. |
| Browser-agent testing | Playwright, Chrome DevTools MCP, Browser Use, Stagehand | BrowserGym | Strong browser interaction coverage. Desktop GUI-agent benchmark coverage remains a separate review target. |
| Security and trust boundaries | OWASP agent security, prompt-injection testing, MCP review, secret handling, supply-chain checks, Trail of Bits | Promptfoo red-team workflows | Strong defensive focus; never run imported scripts or scans without scope and review. |
| Observability and production diagnostics | Runtime tracing, provider-specific observability and logging skills | Pydantic Logfire skills and OpenTelemetry GenAI semantic conventions | Better trace/metric vocabulary and Pydantic instrumentation coverage. |
| Skill authoring and distribution | Agent Skills specification, skill creators, plugin authoring, distribution audit | Additional upstream skill-pack examples | Automated static quality checks added in this expansion. |

## Deliberate gaps and next review targets

1. Desktop computer-use evaluation: BrowserGym covers browser interactions. Add a separate desktop benchmark only after verifying dataset terms, environment requirements and reproducibility.
2. Agent sandboxing and permissions: retain least-privilege, filesystem/network boundaries, approval gates and credential isolation as mandatory review criteria. A framework sandbox does not replace deployment threat modelling.
3. Production reliability: continue tracking official guidance for durable execution, cancellation, retries, idempotency, checkpoint recovery, cost budgets and incident response.
4. Multimodal evaluation: add benchmark sources only when their datasets and scoring licenses permit redistribution or source-only pinning.
5. Skill quality: every future direct import must pass the repository validator, include exact upstream path/commit/license in SOURCE.md, and either vendor its local resources or explicitly document a partial mirror. The current 80-skill/503-link resource gap is a known follow-up, not a verified complete bundle.

## Admission rule

A source is not promoted because it is popular or has many files. It must fill a defined gap, have traceable provenance and licensing, provide maintained material, and add distinct decision guidance or evaluation evidence. Source-only pointers are preferred when copying would create license ambiguity or incomplete skill packages.
