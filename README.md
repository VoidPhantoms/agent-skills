# VoidPhantoms — Agent Skills Library

A curated library of reusable `SKILL.md` instructions for AI coding and creative agents.

## Collection

<badge-placeholder></badge-placeholder>
**159 imported skills** from five source collections with identifiable reuse licenses:

| Source | Skills | Focus |
|---|---:|---|
| Anthropic | 18 | Creative workflows, frontend design, documentation, MCP, testing |
| Supabase | 2 | Supabase and PostgreSQL |
| Google Labs Stitch | 16 | UI/UX, design systems, design-to-code, React |
| Expo | 25 | React Native, mobile UI, EAS, app delivery |
| Trail of Bits | 98 | Defensive security, code review, static analysis, testing |
| **Total** | **159** | |

Browse the full [Skill Index](SKILL_INDEX.md), [Installation Guide](INSTALLATION.md), or [Sources and Licensing](SOURCES.md).

## Layout

- `skills/<skill-name>/SKILL.md` — skill instructions.
- `skills/<skill-name>/SOURCE.md` — upstream file, pinned commit, and license.
- `LICENSES/` — source-level notices; per-skill notices stay with their skill.
- `SKILL_INDEX.md` — list of all 159 imported skills.
- `SOURCES.md` — provenance, licenses, and exclusions.
- `SECURITY_POLICY.md` — safe review and maintenance rules.

## Install with a compatible agent

Install a single skill:

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
```

Install the complete collection:

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill '*'
```

Use the exact folder name from [SKILL_INDEX.md](SKILL_INDEX.md). Review the CLI's current documentation for agent support and options.

## Using with ChatGPT

A GitHub repository does not automatically install arbitrary skills into ChatGPT's underlying model. To use a skill in a ChatGPT conversation, provide the relevant `SKILL.md` as reference material or add it to a ChatGPT Project where file references are supported. This gives the task access to the instructions; it does not modify the model itself.

## Important notes

- This is a curated snapshot, **not every skill published on the internet**. It includes all eligible `SKILL.md` entries found in the five source repositories listed in [SOURCES.md](SOURCES.md) at the pinned revisions.
- The initial import includes skill definitions and legal/provenance notices, not every companion asset or script. Refer to each `SOURCE.md` for the complete upstream package.
- Treat third-party skills as untrusted instructions. Read their contents and any commands they recommend before allowing an agent to run them. No imported script was executed during this import.
- The repository contains multiple licenses. Do not remove license notices or assume one license covers the entire collection.

Snapshot date: **2026-12-24**.
