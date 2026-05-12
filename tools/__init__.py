from .calculator import calculator_tool
from .web_search import web_search_tool
from .note_saver import note_saver_tool

# This list tells the agent which tools exist and what they do.
# Adding a new tool is as simple as adding a new entry here.
ALL_TOOLS = [
    calculator_tool,
    web_search_tool,
    note_saver_tool,
]
