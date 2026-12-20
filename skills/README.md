# DIO Agent Skills

## What is a skill

A **skill** is a step-by-step guide that teaches the agent how to perform a specific task well. Instead of letting the agent improvise, a skill gives it a clear process to follow.

Each skill lives in a folder with a `SKILL.md` file, following the open standard format for agent skills. What tells the DIO Agent to use a skill is its entry in `AGENTS.md`.

## How the agent uses skills

The student doesn't need to "invoke" a skill. Just talk naturally. The agent identifies the need and applies the right skill behind the scenes.

For example, if the student says "I don't know where to start," the agent uses the study plan skill.

The official list of skills, along with when to use each one, is in the **Skills** section of [`AGENTS.md`](../AGENTS.md).

## How to create a new skill

1. Create a folder inside `skills/` with a short English name (e.g., `study-plan`).
2. Add a `SKILL.md` file with the frontmatter (`name`, matching the folder name, and `description`, explaining when to use the skill) and the step-by-step process. Use existing skills as templates.
3. Register the skill in two places: in the **Skills** table in `AGENTS.md` so the agent knows when to use it, and in the skills table in `README.md` so the student knows it exists.

Keep the skill short and direct. It is read by the agent on every use, so every extra line costs tokens.
