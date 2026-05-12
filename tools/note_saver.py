"""
Tool: Note Saver
=================
Saves a piece of text to a local file called notes.txt.
This demonstrates that tools can have SIDE EFFECTS — they can
write files, call APIs, send emails, etc.
"""

NOTE_FILE = "notes.txt"


def save_note(text: str) -> str:
    """Append a note to notes.txt and return a confirmation."""
    try:
        with open(NOTE_FILE, "a", encoding="utf-8") as f:
            f.write(text.strip() + "\n")
        return f"Note saved successfully: \"{text.strip()}\""
    except Exception as e:
        return f"Note saver error: {e}"


note_saver_tool = {
    "name": "note_saver",
    "description": (
        "Use this tool to save a piece of information or a note to a local file. "
        "Input should be the exact text you want to save."
    ),
    "function": save_note,
}
