# Project Context — Cortex Agent

## Vision
A personal Python AI agent (powered by Gemini) that can research topics, use real tools, and read/write files on the user's computer — evolving step-by-step into a smart assistant with conversation memory, custom tools, and its own `SKILL.md` skill loader.

## Current Status
- **Current Level:** Level 1 (Built — Ready to Test)
- **Last Updated:** Day 1

## Learning Roadmap
- [x] **Level 0:** Set up `AGENTS.md`, `context.md`, and `add-agent-tool` skill
- [x] **Level 1:** Basic tool-using agent (`search_wikipedia` + `save_note`) — built, ready to test
- [ ] **Level 2:** Conversational memory (chat loop) + file tools (`read_note`, `list_notes`)
- [ ] **Level 3:** Clean modular architecture (`tools.py`, `agent.py`, safety guardrails, max steps)
- [ ] **Level 4:** Custom `SKILL.md` loader (teach Cortex Agent to load skills on its own)
- [ ] **Level 5:** Add real-world custom tools & polish Cortex Agent

## Tech Stack
- Python + `google-genai` (`gemini-2.5-flash`)
- `requests` for web/API tools
- `python-dotenv` for `.env` API key management

## Project Files
- `AGENTS.md` — Persistent project rules for OpenCode
- `context.md` — Living project memory & progress tracker
- `.opencode/skills/add-agent-tool/SKILL.md` — Reusable playbook for creating Cortex Agent tools
- `requirements.txt` — `google-genai`, `requests`, `python-dotenv` (kept in git via `!requirements.txt`)
- `.env.example` — Template with `GEMINI_API_KEY=your_api_key_here`
- `.env` — Real API key location (gitignored)
- `.gitignore` — Ignores `.env`, `.venv/`, `__pycache__/`, `*.txt` (except `requirements.txt`)
- `agent.py` — Level 1 agent entry point (loads key, registers tools, runs one task)

## Registered Agent Tools
- `search_wikipedia(query: str) -> str` — Queries the Wikipedia API and returns the top 3 result titles + snippets.
- `save_note(filename: str, content: str) -> str` — Writes text to a file inside the project folder (`utf-8`, blocks `../` path traversal).

## Decisions & Notes
- Project named `cortex-agent`.
- Using `google-genai` free tier with `gemini-2.5-flash` for zero-cost learning.
- Keeping API keys strictly in `.env` (gitignored).
- `agent.py` exits cleanly with a friendly message if the key is missing or still `your_api_key_here`.
- Virtual environment lives in `.venv/` (gitignored); all commands run through it.

## Run Command
```bash
.venv/bin/python agent.py
```
(From the `cortex-agent` project folder. Requires a real key pasted into `.env` first.)

## Next Immediate Step
Paste the real Gemini API key into `.env`, then run `.venv/bin/python agent.py` and test both tools (e.g. "Search Wikipedia for Ada Lovelace and save the results to a note").
