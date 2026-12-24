# Installation and Full-Source Download

## Download all pinned upstream repositories

The `sources/` entries are Git submodules pinned to specific upstream commits. A normal GitHub ZIP download does not include their contents.

```bash
git clone --recurse-submodules https://github.com/VoidPhantoms/agent-skills.git
```

For an existing clone:

```bash
git submodule update --init --recursive
```

## Install a skill directly mirrored by this library

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
```

Use a folder name listed in [SKILL_INDEX.md](SKILL_INDEX.md).

## Install from a pinned source collection

The source repositories are preserved under `sources/` after recursive cloning. For CLI installation, use the upstream repository as the source, for example:

```bash
npx skills@latest add google/skills
npx skills@latest add microsoft/skills
npx skills@latest add github/awesome-copilot
npx skills@latest add openai/plugins
npx skills@latest add obra/superpowers
```

The agent skills CLI may ask you to select skills or target agents. Only install what you need. For sources with per-plugin or per-skill licenses, inspect the exact folder's notice before redistributing it.

## ChatGPT and Codex

The repository itself does not silently install instructions into ChatGPT or change a model. Agent Skills are reusable instruction bundles. Codex and other compatible agents can use skills from supported locations; ChatGPT product surfaces follow their own Skills and plugin installation flows. See the current [OpenAI Skills documentation](https://learn.chatgpt.com/docs/build-skills).

## Before using a skill

1. Read the complete `SKILL.md` and its references.
2. Review any scripts and commands before execution.
3. Check whether the skill needs credentials, network access, or destructive file operations.
4. Keep secrets out of prompts, logs, commits, and generated reports.
5. Use only skills and tools that are appropriate for the project and that you are authorized to test.
