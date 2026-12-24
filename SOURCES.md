# Source and License Register

## Directly mirrored skills

The following five collections supplied the 159 skill definitions currently copied into the root `skills/` directory:

| Collection | Directly mirrored skills | License |
|---|---:|---|
| Anthropic | 18 | Apache 2.0, per-skill notices |
| Supabase | 2 | MIT |
| Google Labs Stitch | 16 | Apache 2.0 |
| Expo | 25 | MIT; Expo Animation includes its own notice |
| Trail of Bits | 98 | CC BY-SA 4.0 |
| **Total** | **159** | Multiple licenses |

Each mirrored skill has a `SOURCE.md` with its upstream path, pinned source revision, and license attribution. Applicable notices are preserved in the skill folder or `LICENSES/`.

## Full upstream source repositories

The much broader source inventory is now pinned under `sources/` as Git submodules. See [UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md) for exact commits and source-specific license notes.

A submodule pointer is not a copy of the upstream content and does not transfer its license. Clone with `--recurse-submodules` to retrieve the exact source tree. Review the license of the exact skill/plugin path before copying it into another project.

## Important exclusions

- `openai/skills` is marked deprecated upstream; the current source collection is [openai/plugins](https://github.com/openai/plugins) plus [openai/codex](https://github.com/openai/codex).
- `vercel-labs/agent-skills` and `remotion-dev/skills` were not copied because no repository-wide or per-skill license was identified in the checked snapshots.
- No unlicensed OpenAI plugin content has been copied into the top-level `skills/` folder. The OpenAI Plugins repository is present as a source-only submodule because it has per-plugin/per-skill licensing and no single repository-level license was found.

Snapshot date: 2026-12-24.
