# AGENTS.md — Cortex Agent

## Role & Goal
We are building **Cortex Agent**, a personal Python AI agent (powered by Gemini) that can research topics, use real tools, read/write files, maintain conversation memory, and dynamically load `SKILL.md` playbooks.
Always prioritize clarity and step-by-step learning over over-engineered code.

## Tech Stack (Strict)
- Language: Python 3.10+
- LLM SDK: `google-genai` (`from google import genai`, `from google.genai import types`)
- NEVER use the deprecated `google-generativeai` library.
- Default Model: `gemini-2.5-flash`
- Secrets: `python-dotenv` loading `GEMINI_API_KEY` from `.env`.

## Coding Rules
- Keep code clean, readable, and beginner-friendly with short comments explaining *why*.
- Always use Python type hints and clear docstrings on functions.
- Never hardcode API keys or secrets anywhere in code or markdown files.
- Never modify or delete files outside the `cortex-agent` project folder.

## Workflow & Memory Rules
1. Before starting a new task, read `context.md` to know our current level and architecture.
2. Whenever adding or editing an AI agent tool, load and follow the `add-agent-tool` skill.
3. After completing any change, ALWAYS update `context.md` (completed steps, file list, tools list, and next step).
4. At the end of every response, explain what you built in **3 short, plain-English bullets** so the user learns.