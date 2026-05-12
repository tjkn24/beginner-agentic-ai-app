"""
Tool: Web Search (Stub)
========================
In a real app this would call a search API (e.g. SerpAPI, Tavily).
Here it returns a realistic-looking placeholder so you can understand
the pattern without needing an API key.
"""


def web_search(query: str) -> str:
    """Simulate a web search and return a stub result."""
    # ── Replace this block with a real API call when you're ready ──
    stub_results = {
        "weather": "Today's weather: 28°C, partly cloudy with a light breeze.",
        "python":  "Python is a high-level, interpreted programming language known for readability.",
        "ai":      "Artificial Intelligence (AI) refers to systems that perform tasks requiring human-like intelligence.",
    }

    query_lower = query.lower()
    for keyword, result in stub_results.items():
        if keyword in query_lower:
            return f"[Web Search Result for '{query}']: {result}"

    return (
        f"[Web Search Result for '{query}']: "
        "No specific stub result found. In production, a real API would return live results here."
    )


web_search_tool = {
    "name": "web_search",
    "description": (
        "Use this tool to search the internet for up-to-date information. "
        "Input should be a clear search query, e.g. 'current weather in Jakarta'."
    ),
    "function": web_search,
}
