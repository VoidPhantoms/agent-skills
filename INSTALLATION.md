# Installation and Use

## One skill

With a compatible agent environment and the Skills CLI:

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill <skill-name>
```

## All imported skills

```bash
npx skills@latest add VoidPhantoms/agent-skills --skill '*'
```

## Choose a skill

Open [SKILL_INDEX.md](SKILL_INDEX.md), copy the exact folder name, and use it for `<skill-name>`.

## ChatGPT

GitHub access is not a permanent skill-install mechanism for ChatGPT. Attach or provide the selected `SKILL.md` as reference material, or keep it in a ChatGPT Project where file references are supported. The skill acts as task context; it does not change the model.

## Before enabling tools

Read the skill and its `SOURCE.md`. Inspect any shell commands, scripts, network actions, and repository changes before allowing an agent to run them. A skill file is an instruction document, not a security boundary.
