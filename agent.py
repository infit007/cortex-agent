"""Cortex Agent — Level 1: a basic tool-using agent powered by Gemini."""

import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load secrets from .env before anything else.
load_dotenv()

PROJECT_DIR = Path(__file__).resolve().parent
MODEL = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = (
    "You are Cortex Agent, a personal research and note-taking assistant. "
    "Use the provided tools when they help you complete the user's task: "
    "search_wikipedia to look up facts, save_note to store results in a file. "
    "Keep answers clear, concise, and friendly. "
    "If a tool returns an error, explain the problem instead of guessing."
)


def search_wikipedia(query: str) -> str:
    """Search Wikipedia and return the top 3 results with titles and snippets.

    Use this whenever the user asks about a fact, person, place, or topic
    that may be documented on Wikipedia.

    Args:
        query: The search terms to look up on Wikipedia.
    """
    print(f"🛠️ [Tool] Running search_wikipedia('{query}')")
    try:
        response = requests.get(
            "https://en.wikipedia.org/w/api.php",
            params={
                "action": "query",
                "list": "search",
                "srsearch": query,
                "srlimit": 3,
                "format": "json",
            },
            headers={"User-Agent": "CortexAgent/1.0 (personal learning project)"},
            timeout=10,
        )
        response.raise_for_status()
        results = response.json().get("query", {}).get("search", [])
        if not results:
            return f"No Wikipedia results found for '{query}'."

        lines: list[str] = []
        for index, item in enumerate(results, start=1):
            title = item.get("title", "Untitled")
            # Wikipedia wraps matches in HTML spans — strip them for clean text.
            snippet = (
                item.get("snippet", "")
                .replace('<span class="searchmatch">', "")
                .replace("</span>", "")
            )
            lines.append(f"{index}. {title}\n   {snippet}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error searching Wikipedia: {e}"


def save_note(filename: str, content: str) -> str:
    """Save text content to a file inside the cortex-agent project folder.

    Use this when the user wants to keep research results, summaries, or
    any text as a note file on disk.

    Args:
        filename: Name of the file to create (no directories outside the project).
        content: The full text to write into the file.
    """
    print(f"🛠️ [Tool] Running save_note('{filename}', {len(content)} characters)")
    try:
        # Block path traversal so the agent can only write inside the project.
        if ".." in filename or filename.startswith("/") or "\\" in filename:
            return "Error: filename must stay inside the cortex-agent project folder."
        target = (PROJECT_DIR / filename).resolve()
        if not target.is_relative_to(PROJECT_DIR):
            return "Error: filename escapes the cortex-agent project folder."
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return f"Saved note to {target.relative_to(PROJECT_DIR)} ({len(content)} characters)."
    except Exception as e:
        return f"Error saving note: {e}"


def main() -> None:
    """Ask the user for a task and run the Gemini agent with tools attached."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "your_api_key_here":
        print("🔑 GEMINI_API_KEY is missing or still set to 'your_api_key_here'.")
        print("👉 Please open the .env file, paste your real Gemini API key,")
        print("   save the file, and run this script again.")
        sys.exit(0)

    task = input("What should Cortex Agent do? ")

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL,
        contents=task,
        config=types.GenerateContentConfig(
            tools=[search_wikipedia, save_note],
            system_instruction=SYSTEM_INSTRUCTION,
        ),
    )
    print("\n🧠 Cortex Agent says:\n")
    print(response.text)


if __name__ == "__main__":
    main()
