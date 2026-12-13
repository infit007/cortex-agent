---
name: add-agent-tool
description: Use whenever creating, modifying, or registering a Python tool function for Cortex Agent.
---

# Skill: Add a New Cortex Agent Tool

Follow this exact checklist every time a new tool is added to Cortex Agent:

## 1. Function Signature & Docstring
- Every parameter MUST have a strict Python type hint (`str`, `int`, `float`, `bool`, etc.).
- Return type MUST be `-> str` (LLMs handle clean string observations best).
- Include a crystal-clear docstring describing:
  - What the tool does
  - When Cortex Agent should use it
  - What each argument expects

## 2. Visibility & Safety
- Print a clear terminal log when called so the user can watch the agent think and act (e.g., `🛠️ [Tool] Calling <tool_name>...`).
- Wrap all network requests, file I/O, or risky operations in `try / except Exception as e:`.
- On failure, NEVER crash the program — return a helpful error string like `f"Error: {e}"` so the agent can recover and try again.
- For any file operations, always use `encoding="utf-8"` and restrict paths to inside the `cortex-agent` project folder (prevent `../` path traversal).

## 3. Code Template
```python
def example_tool(query: str) -> str:
    """Short, clear description of what this tool does and when to use it.

    Args:
        query: What this input should contain.
    """
    print(f"🛠️ [Tool] Running example_tool('{query}')")
    try:
        # Tool logic here
        return f"Done with {query}"
    except Exception as e:
        return f"Error running example_tool: {e}"
```

## 4. Wiring & Memory Update
- Register the new function in the agent's `tools=[...]` list.
- Update the `## Registered Agent Tools` section inside `context.md` with the tool's name and a 1-line description.