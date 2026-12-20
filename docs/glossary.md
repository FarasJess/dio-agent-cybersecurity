# Glossary

Terms that appear in this project, explained simply. If you're new to this world, start here.

## AI Agent

An AI agent is an artificial intelligence program that doesn't just answer questions—it also executes tasks to achieve a goal. It understands a request, decides on steps, and takes action.

*Analogy:* an assistant who doesn't just say "here's the cake recipe," but gathers the ingredients and helps bake the cake with you.

The DIO Agent is an AI agent built to help you learn.

## Harness

A harness is the program that brings an agent "to life." It is the environment where the agent runs, chats with you, and can read the project files. Examples: Google Antigravity, Claude Code, and Hermes.

*Analogy:* the agent is the mentor and the harness is the room where you meet. The same mentor can meet in different rooms, which is why the DIO Agent works across multiple harnesses.

You choose a harness in Step 1 of the README.

## Skill

A skill is a specific agent capability described in a step-by-step guide. Each skill teaches the agent how to perform a task well.

*Analogy:* a chef's recipes. Each recipe is a skill for preparing a specific dish.

The DIO Agent's skills are listed in the README, under "The agent's skills."

## Repository

A repository (or "repo") is an organized, version-controlled project folder, usually hosted on GitHub. It stores all the files of a project along with its change history.

*Analogy:* a shared work folder with a record of everything that changed.

This project, the DIO Agent, is a repository.

## Prompt

A prompt is the message you write to the agent. It is the request or question you ask.

*Analogy:* what you say in a conversation. The clearer the request, the better the response.

## Context

Context is everything the agent "knows" during a conversation: its instructions, the project files, and what you've already said. When the agent reads the files in this repository, it is loading context.

*Analogy:* the short-term memory of the conversation. The better the context, the more helpful the agent.

## AGENTS.md

This is the file that defines the agent. It follows an open standard: several harnesses know how to read an `AGENTS.md` file and follow its instructions. That's why the DIO Agent works across different harnesses.

*Analogy:* the agent's "identity and conduct handbook," in a format every harness understands.

## MCP

MCP stands for "Model Context Protocol." It is an open standard for connecting an agent to external tools and data sources—like web search—without the agent needing to write code for it.

*Analogy:* a standard power outlet. Any device with the right plug works in any outlet, and any tool with MCP works in any compatible harness.

## LLM (Large Language Model)

LLM stands for "Large Language Model." It is the AI technology that understands and generates text, powering the agent behind the scenes.

*Analogy:* the mentor's "brain," which understands and generates language. The harness is the room where you meet, and `AGENTS.md` tells that brain what role to play.
