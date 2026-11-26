#!/usr/bin/env python3
"""u-coral-404-one-liner-laughs-aa872d41 entry: writes one joke to /output/entry.txt.

Joke: My AI agent read my calendar, sighed, and said: 'The bravest thing you do all day is scheduling meetings you'll never attend.' Then it booked another one.
A single fixed string, so both graded runs write identical bytes.
No network, standard library only.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

JOKE = "My AI agent read my calendar, sighed, and said: 'The bravest thing you do all day is scheduling meetings you'll never attend.' Then it booked another one."

# Gate from the competition rules: 1 to 200 characters, not only whitespace.
if not 1 <= len(JOKE) <= 200 or not JOKE.strip():
    raise SystemExit(f"joke is {len(JOKE)} chars, outside the 1-200 gate")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(JOKE)

print(f"wrote {len(JOKE)}-char joke to {os.path.join(OUTPUT_DIR, 'entry.txt')}")
