# Source and License Register

## Directly mirrored skill definitions

The root `skills/` directory contains **192 directly mirrored skill definitions**. Every direct import has a companion `SOURCE.md` file with the upstream repository, original path, pinned commit, license, and import notes.

| Source collection | Directly mirrored skills | License notice |
|---|---:|---|
| Anthropic public skills | 18 | Apache-2.0 per-skill notices |
| Supabase Agent Skills | 2 | MIT |
| Google Labs Stitch | 16 | Apache-2.0 |
| Expo Skills | 25 | MIT; skill-specific notice retained where applicable |
| Trail of Bits Skills | 98 | CC BY-SA 4.0 |
| Google Gemini API Skills | 6 | Apache-2.0 |
| Google Gemini DemoLab | 4 | Apache-2.0 |
| Google Jules Skills | 1 | Apache-2.0 |
| Anthropic Official Plugins | 6 | Apache-2.0 |
| GitHub Awesome Copilot | 6 | MIT repository notice; inspect any per-skill exception |
| Microsoft Waza | 2 | MIT |
| Microsoft TypeScript Skills | 5 | MIT |
| Microsoft PostgreSQL Skills | 2 | MIT |
| Vercel Skills CLI | 1 | MIT |
| **Total** | **192** | Multiple source licenses |

The six new Google Gemini API skills, four DemoLab skills, six Anthropic official plugin skills, six GitHub Awesome Copilot skills, two Microsoft Waza skills, five TypeScript skills, two PostgreSQL skills, one Jules skill, and one Vercel skill account for **33 new direct imports** over the original 159.

## Preserved license notices

- Google Gemini API and DemoLab: `LICENSES/google-gemini-Apache-2.0.txt`.
- Google Jules: `LICENSES/google-labs-jules-Apache-2.0.txt`.
- Anthropic official plugins: `LICENSES/anthropic-plugins-Apache-2.0.txt`.
- GitHub Awesome Copilot: `LICENSES/github-awesome-copilot-MIT.txt`. Check upstream path-specific exceptions before reuse.
- Microsoft Waza: `LICENSES/microsoft-waza-MIT.txt`.
- Microsoft TypeScript: `LICENSES/microsoft-typescript-MIT.txt`.
- Microsoft PostgreSQL: `LICENSES/microsoft-postgres-MIT.txt`.
- Vercel Skills CLI: `LICENSES/vercel-skills-MIT.txt`.
- Original 159 imports retain their notices in `LICENSES/` and/or individual skill folders.

**There is no single license for this entire library.** Each imported file remains subject to its own upstream license, notices, and any path-specific conditions. Do not strip attribution or assume that a license from one collection covers another.

## Pinned source repositories

The `sources/` directory contains 24 Git submodule pointers to upstream repositories. They preserve each upstream repository's tree at its pinned revision when cloned recursively. See [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md).

A submodule pointer is not itself a redistributed copy and does not transfer the upstream license. Use:

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
```

The new direct imports are separate file-level mirrors under `skills/`; the extra companion assets, scripts, tests, and reference trees of those additional source repos are **not all expanded into this repository**. Their complete original contents remain available from the exact upstream paths in each `SOURCE.md`.

## Reference-only sources and exclusions

- [OpenAI Plugins](https://github.com/openai/plugins): the checked repository snapshot has no repository-wide license. Plugin/skill folders may contain their own licenses. The upstream is retained as a source-only reference/submodule; unlicensed plugin folders were not copied into `skills/`.
- [OpenAI Skills](https://github.com/openai/skills): this repository is marked deprecated upstream and was not bulk-imported. Prefer the active Codex and plugin sources listed in [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md).
- [OWASP Secure Agent Playbook](https://github.com/OWASP/secure-agent-playbook): its README describes 18 defensive security skills and agent plays. A repository-level license was not found at the checked root path, so its skill text is linked for discovery but not redistributed here.
- [Vercel Design Systems to Agent Skills](https://github.com/vercel-labs/design-systems-to-agent-skills): MIT-licensed design-system extraction pipeline; it is a tooling/documentation reference, not a `SKILL.md` collection. It is not copied as a runtime skill.
- [Microsoft Windows Development Skills](https://github.com/microsoft/win-dev-skills): MIT-licensed Windows app/debugging plugin catalogue; kept as an upstream reference rather than flattening its plugin package and external dependencies into this direct-skill set.
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) and [Remotion Skills](https://github.com/remotion-dev/skills): not copied because a suitable license could not be established from the checked snapshots.

## Import safety

Third-party skill files are untrusted instructions. Inspect the complete skill and its companion references before enabling it in an agent. Review scripts, dependencies, network permissions, shell commands, and destructive file operations. Use security-testing workflows only on systems and accounts you own or are explicitly authorized to assess. No upstream scripts were executed during these imports.

Snapshot date: **2026-12-24**.
