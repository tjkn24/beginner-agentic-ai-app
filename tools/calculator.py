"""
Tool: Calculator
================
A tool the agent can call to do maths safely.
'eval()' is used here for simplicity — in production, use a proper math parser.
"""


def calculator(expression: str) -> str:
    """Evaluate a basic math expression and return the result as a string."""
    try:
        # Only allow safe characters (digits, operators, spaces, parentheses, dots)
        allowed = set("0123456789+-*/()., ")
        if not all(c in allowed for c in expression):
            return "Error: expression contains unsafe characters."
        result = eval(expression)  # noqa: S307  (safe after whitelist check above)
        return f"The result of '{expression}' is {result}"
    except Exception as e:
        return f"Calculator error: {e}"


# ── Tool descriptor ──────────────────────────────────────────────────────────
# Every tool is a plain dict with three keys:
#   name        – a short identifier the LLM will reference
#   description – plain-English description so the LLM knows WHEN to use it
#   function    – the actual Python callable
calculator_tool = {
    "name": "calculator",
    "description": (
        "Use this tool to evaluate mathematical expressions. "
        "Input should be a valid math expression like '2 + 2' or '(10 * 5) / 2'."
    ),
    "function": calculator,
}
