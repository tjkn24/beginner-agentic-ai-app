"""
LLM (Language Model) Abstraction
==================================
This module handles all communication with the AI model.
Keeping it in its own file means you can swap OpenAI for any other
model (Ollama, Anthropic, Gemini) by changing only this file.

For this beginner app we use OpenAI's chat completion API.
Set your key in the environment:  export OPENAI_API_KEY="sk-..."
"""

import os
import json


def call_llm(messages: list[dict], tools: list[dict] | None = None) -> dict:
    """
    Send a conversation to the LLM and return its response.

    Parameters
    ----------
    messages : list of {role, content} dicts — the conversation so far
    tools    : optional list of tool schemas the LLM may call

    Returns
    -------
    dict with keys:
        content   – the LLM's text reply (may be None if it called a tool)
        tool_call – dict {name, arguments} if the LLM wants to use a tool, else None
    """
    try:
        from openai import OpenAI  # imported here so the file loads without the package
    except ImportError:
        raise ImportError(
            "openai package not found. Install it with:  pip install openai"
        )

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY environment variable is not set.\n"
            "Export it before running:  export OPENAI_API_KEY='sk-...'"
        )

    client = OpenAI(api_key=api_key)

    # Convert our simple tool dicts into the OpenAI function-calling schema
    openai_tools = None
    if tools:
        openai_tools = [
            {
                "type": "function",
                "function": {
                    "name": t["name"],
                    "description": t["description"],
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "input": {
                                "type": "string",
                                "description": "The input to the tool",
                            }
                        },
                        "required": ["input"],
                    },
                },
            }
            for t in tools
        ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",         # cheap and fast — good for learning
        messages=messages,
        tools=openai_tools,
        tool_choice="auto",          # let the model decide when to use tools
    )

    message = response.choices[0].message

    # Did the model decide to call a tool?
    if message.tool_calls:
        tc = message.tool_calls[0]
        args = json.loads(tc.function.arguments)
        return {
            "content": None,
            "tool_call": {
                "name": tc.function.name,
                "arguments": args.get("input", ""),
                "raw_id": tc.id,
            },
        }

    # Plain text reply
    return {"content": message.content, "tool_call": None}
