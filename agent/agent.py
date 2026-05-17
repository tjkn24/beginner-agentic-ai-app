"""
Agent — The Brain of the App
==============================
This file contains the ReAct loop:
  Reason → Act → Observe → Reason → Act → Observe → ... → Answer

The agent keeps looping until the LLM produces a final text answer
instead of requesting another tool call.
"""

from tools import ALL_TOOLS
from agent.llm import call_llm

# Safety limit — prevents infinite loops if the LLM gets confused
MAX_STEPS = 6

SYSTEM_PROMPT = """
You are a helpful AI assistant with access to tools.
When given a goal, reason step by step about what you need to do.
Use tools when necessary. Once you have enough information, provide a clear final answer.
Do not make up information — if you don't know something, say so.
""".strip()


def run_agent(user_goal: str) -> str:
    """
    Run the agent loop for a given user goal.

    This function implements the core ReAct pattern:
      1. Send the goal + conversation history to the LLM
      2. If the LLM calls a tool → run the tool, add the result, go to 1
      3. If the LLM replies with text → that is the final answer, return it

    Parameters
    ----------
    user_goal : str — what the user wants the agent to do

    Returns
    -------
    str — the agent's final answer
    """
    # Build a lookup so we can call tools by name quickly
    tool_map: dict[str, callable] = {t["name"]: t["function"] for t in ALL_TOOLS}

    # The conversation starts with the system instructions and the user's goal
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_goal},
    ]

    for step in range(1, MAX_STEPS + 1):
        print(f"[Step {step}] Asking the LLM...")

        # ── REASON ───────────────────────────────────────────────────────────
        response = call_llm(messages, tools=ALL_TOOLS)

        # ── ACT ──────────────────────────────────────────────────────────────
        if response["tool_call"]:
            tool_name = response["tool_call"]["name"]
            tool_input = response["tool_call"]["arguments"]

            print(
                f"[Step {step}] LLM chose tool: '{tool_name}' with input: '{tool_input}'"
            )

            # Run the tool
            if tool_name in tool_map:
                observation = tool_map[tool_name](tool_input)
            else:
                observation = f"Error: tool '{tool_name}' not found."

            print(f"[Step {step}] Tool result: {observation}")

            # ── OBSERVE ───────────────────────────────────────────────────────
            # Add the tool call and its result to the conversation so the LLM
            # can use this information in the next reasoning step
            messages.append(
                {
                    "role": "assistant",
                    "content": None,
                    "tool_calls": [
                        {
                            "id": response["tool_call"]["raw_id"],
                            "type": "function",
                            "function": {
                                "name": tool_name,
                                "arguments": f'{{"input": "{tool_input}"}}',
                            },
                        }
                    ],
                }
            )
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": response["tool_call"]["raw_id"],
                    "content": observation,
                }
            )

        else:
            # The LLM gave a final text answer — we're done!
            print(f"[Step {step}] LLM produced a final answer.")
            return response["content"]

    # If we hit the step limit without a final answer, return what we have
    return "Agent reached the maximum number of steps without a final answer. Please try a simpler goal."
