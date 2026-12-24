# Source and License Register

## Directly mirrored skill definitions

The root `skills/` directory contains **364 skill folders**. Every folder has a `SKILL.md` and a companion `SOURCE.md` identifying its upstream repository, exact source path, pinned commit, license, and import notes. Counts below are folder counts, not unique concepts: a small number of related skills are intentionally kept as separate namespaced imports from different sources.

| Source collection | Direct skill folders | License / attribution |
|---|---:|---|
| Anthropic public skills | 18 | Apache-2.0; per-skill notices retained |
| Supabase Agent Skills | 2 | MIT |
| Google Labs Stitch | 16 | Apache-2.0 |
| Expo Skills | 25 | MIT; skill-specific notice retained where applicable |
| Trail of Bits Skills | 98 | CC BY-SA 4.0 |
| Google Gemini API Skills | 12 | Apache-2.0; includes namespaced aliases |
| Google Gemini DemoLab | 8 | Apache-2.0; includes namespaced aliases |
| Google Jules Skills | 3 | Apache-2.0; includes a namespaced alias |
| Anthropic Official Plugins | 23 | Apache-2.0 |
| GitHub Awesome Copilot | 17 | MIT repository notice; inspect path-specific exceptions |
| Microsoft Waza | 11 | MIT; some workflows assume Waza/Squad conventions |
| Microsoft TypeScript Skills | 6 | MIT |
| Microsoft PostgreSQL Skills | 3 | MIT |
| Vercel Skills CLI | 3 | MIT |
| Microsoft Windows Development / WinDbg | 11 | MIT |
| OWASP Secure Agent Playbook | 18 | CC BY 4.0 |
| Google Gemini CLI | 13 | Apache-2.0 |
| Google Agent Development Kit (ADK) | 11 | Apache-2.0 |
| OpenAI Codex | 7 | Apache-2.0; sample skill files |
| OpenAI Agents SDK | 27 | MIT |
| Microsoft Playwright | 13 | Apache-2.0 |
| OpenHands | 9 | MIT |
| LangChain DeepAgents | 10 | MIT |
| **Total** | **364** | Multiple independent licenses |

## Preserved license notices

- Google Gemini API, Gemini CLI, Gemini DemoLab, Google ADK, and Microsoft Playwright: standard Apache-2.0 text is preserved in `LICENSES/google-gemini-Apache-2.0.txt`; each skill's `SOURCE.md` links to its exact upstream license and source revision.
- Google Jules: `LICENSES/google-labs-jules-Apache-2.0.txt`.
- Anthropic official plugins: `LICENSES/anthropic-plugins-Apache-2.0.txt`.
- GitHub Awesome Copilot: `LICENSES/github-awesome-copilot-MIT.txt`; inspect path-specific exceptions before reuse.
- Microsoft Waza: `LICENSES/microsoft-waza-MIT.txt`.
- Microsoft TypeScript: `LICENSES/microsoft-typescript-MIT.txt`.
- Microsoft PostgreSQL: `LICENSES/microsoft-postgres-MIT.txt`.
- Microsoft Win Dev: `LICENSES/Microsoft-Win-Dev-Skills-MIT.txt`.
- OpenHands: `LICENSES/OpenHands-MIT.txt`.
- OpenAI Codex: `LICENSES/OpenAI-Codex-Apache-2.0.txt`.
- OpenAI Agents SDK: `LICENSES/OpenAI-Agents-SDK-MIT.txt`.
- LangChain DeepAgents: `LICENSES/LangChain-DeepAgents-MIT.txt`.
- OWASP Secure Agent Playbook: `LICENSES/OWASP-Secure-Agent-Playbook-CC-BY-4.0.txt`.
- Vercel Skills CLI: `LICENSES/vercel-skills-MIT.txt`.
- Original collections retain their notices in `LICENSES/` and/or individual skill folders.

**There is no single license for this entire library.** Each imported file remains subject to its own upstream license, notices, and any path-specific conditions. Preserve attribution. Do not assume that a repository-level license overrides a more specific license in an individual plugin or skill folder.

## Pinned source repositories

The `sources/` directory contains **43 Git submodule pointers** to upstream repositories. Each pointer is pinned to a commit recorded in [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md). Recursive cloning preserves the entire upstream tree, including documentation, tests, scripts, example projects, and companion reference files that are not all copied into the direct `skills/` folders.

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
```

A submodule pointer is not itself a redistributed copy and does not transfer or change the upstream license.

## Reference-only sources and exclusions

- [Model Context Protocol Inspector](https://github.com/modelcontextprotocol/inspector) and [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk): pinned as source-only references. Their repositories describe an ongoing license transition (Apache-2.0 for new code/spec contributions, CC BY 4.0 for documentation, with earlier contributions subject to historical terms). No files from these repositories were directly mirrored; check exact file history and license before copying.
- [OpenAI Plugins](https://github.com/openai/plugins): the checked snapshot has no repository-wide license. Plugin/skill folders may carry individual notices; the upstream is pinned as a source-only reference. Unlicensed plugin folders were not bulk-copied into `skills/`.
- [OpenAI Skills](https://github.com/openai/skills): this repository is marked deprecated upstream and was not bulk-imported. Prefer the active Codex, Agents SDK, Cookbook, and plugin sources listed in [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md).
- [Vercel Design Systems to Agent Skills](https://github.com/vercel-labs/design-systems-to-agent-skills): MIT-licensed extraction pipeline. The full tool/project is retained as a source submodule; the library does not copy its example UI skill as a generic design system because that example is tied to its own sample package.
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) and [Remotion Skills](https://github.com/remotion-dev/skills): retained as external references only because a suitable license could not be established in the checked snapshots.

## Import safety

Third-party skills are untrusted instructions. Inspect the complete skill and its companion references before enabling them in an agent. Review scripts, dependencies, network permissions, shell commands, and destructive file operations. Security and reverse-debugging workflows are for systems and software you own or are explicitly authorized to assess. No upstream scripts or executables were run during these imports.

Snapshot date: **2026-12-24**.
