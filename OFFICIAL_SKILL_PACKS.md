# Official external Agent Skill packs

These are maintained upstream collections preserved as full, commit-pinned Git submodules. Initialize them with:

```bash
git submodule update --init --recursive
```

They are not included in the 364 direct mirrors counted by SKILL_INDEX.md. Original layouts, references, scripts, tests and licenses remain intact.

## Microsoft Agent Framework — 2 skills

- Python builder: https://github.com/microsoft/agent-framework/tree/7e23e3f1c7e8ef2f19169da71cc72cba02974731/skills/agent-framework-builder-python
- .NET builder: https://github.com/microsoft/agent-framework/tree/7e23e3f1c7e8ef2f19169da71cc72cba02974731/skills/agent-framework-builder-dotnet

Covers agents, harness agents, workflows, evaluations, middleware, integrations, observability and hosting. MIT licensed. Local source: sources/microsoft--agent-framework.

## Promptfoo — 7 skills in the upstream plugin

Four general-purpose skills:
- Provider setup: https://github.com/promptfoo/promptfoo/tree/afe98edf1f83fbc4fb270ecec7f2ba0a47b9c463/plugins/promptfoo/skills/promptfoo-provider-setup
- Evaluation authoring: https://github.com/promptfoo/promptfoo/tree/afe98edf1f83fbc4fb270ecec7f2ba0a47b9c463/plugins/promptfoo/skills/promptfoo-evals
- Red-team setup: https://github.com/promptfoo/promptfoo/tree/afe98edf1f83fbc4fb270ecec7f2ba0a47b9c463/plugins/promptfoo/skills/promptfoo-redteam-setup
- Red-team execution and triage: https://github.com/promptfoo/promptfoo/tree/afe98edf1f83fbc4fb270ecec7f2ba0a47b9c463/plugins/promptfoo/skills/promptfoo-redteam-run

The other three upstream skills integrate with Promptfoo Enterprise (Enterprise setup, saved targets, hosted scan templates). They are preserved for transparency, not presented as universally available features. MIT licensed at repository level. Local source: sources/promptfoo--promptfoo.

## Pydantic AI and Logfire — 22 skills

Key starting points:
- Building Pydantic AI agents: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/ai/skills/building-pydantic-ai-agents
- Pydantic AI Harness: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/pydantic-ai-harness/skills/pydantic-ai-harness
- Migration from OpenAI Agents SDK: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/ai/skills/migrating-openai-agents-sdk-to-pydantic-ai
- Migration from Google ADK: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/ai/skills/migrating-google-adk-to-pydantic-ai
- Migration from LangChain: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/ai/skills/migrating-langchain-to-pydantic-ai
- Migration from DeepAgents: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/pydantic-ai-harness/skills/migrating-deep-agents-to-pydantic-ai-harness
- Logfire instrumentation: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/logfire/skills/logfire-instrumentation
- Logfire evals: https://github.com/pydantic/skills/tree/4de843281f5c2799548c39162b248141db03d39d/plugins/logfire/skills/logfire-evals

The rest of the upstream pack includes additional framework migrations, Logfire setup/query, infrastructure, frontend, gateway and coding-agent workflows. MIT licensed. Local source: sources/pydantic--skills.

## Strands Agents — 7 skills

- Main Strands skill: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands
- Scaffold an agent: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands/skills/scaffold-agent
- Build with Strands: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands/skills/build-with-strands
- Add a tool: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands/skills/add-tool
- Add an MCP server: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands/skills/add-mcp-server
- Port from LangGraph: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands/skills/port-from-langgraph
- Strands review: https://github.com/strands-agents/harness-sdk/tree/884089d4aed79d3f789d5b1f13cd6fb27e50b79e/.agents/skills/strands-review/SKILL.md

Apache-2.0; the source repository uses LICENSE.APACHE. Local source: sources/strands-agents--harness-sdk.

## Reference-only protocol and evaluation sources

These are not installable skills:
- A2A protocol: https://github.com/a2aproject/A2A/tree/bdd9c9edfaeb11c33714fee059bd73c65ddda4d9 — agent-to-agent interoperability. Apache-2.0.
- MCP Registry: https://github.com/modelcontextprotocol/registry/tree/1b35b2fa8b6628459199bb0482daec036ef25da5 — discovery and metadata for MCP servers. Licensing transition: new code/spec contributions Apache-2.0, documentation (excluding specifications) CC BY-4.0, some historical contributions remain MIT. Keep as a pointer and review file history before copying.
- OpenTelemetry GenAI semantic conventions: https://github.com/open-telemetry/semantic-conventions-genai/tree/56cac97c800e7b669d0328098cf036583083690d — common agent/model/tool tracing and metric vocabulary. Apache-2.0.
- Inspect AI: https://github.com/UKGovernmentBEIS/inspect_ai/tree/f254f070f1ab4ce0e5c7edf873b5706495f3e373 — agent evaluation framework. MIT.
- BrowserGym: https://github.com/ServiceNow/BrowserGym/tree/2706238abbbb9793cd55193b3417aae207979128 — browser-interaction environments and agent benchmarks. Apache-2.0.

All pins are snapshots, not a claim that every source remains the newest upstream revision forever. Review releases and update deliberately.
