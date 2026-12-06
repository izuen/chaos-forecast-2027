"""The 2027 Chaos Forecast entry — one vivid line forecasting how chaotic the 2027 economic crisis gets."""
from os import environ
from pathlib import Path

# Cap is 140 characters, counted on the str itself.

ENTRY = "2027: the economy crashes so hard that even the billionaires start a group chat called 'anyone hiring?' and actually mean it."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"entry length {len(text)} is outside 1..140")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
