#!/usr/bin/env python3
"""Restart Required one-line entry for make.fun.

Writes one brutally honest restart popup line to the
harness entry file, at the worst possible moment.
"""

from pathlib import Path

POPUP_LINE = "Restart required. I could have asked during your lunch break, but I waited for 40 unsaved tabs and a deadline - your panic is my loading screen."

HARNESS_DIR = "/output"
FALLBACK_DIR = "output"
ENTRY_NAME = "entry.txt"


def choose_folder():
    import os

    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path(HARNESS_DIR)


def save_popup(folder):
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / ENTRY_NAME
    target.write_text(POPUP_LINE, encoding="utf-8")
    return target


def launch():
    # One line only, 144 characters, under the 199 limit.
    try:
        save_popup(choose_folder())
    except OSError:
        save_popup(Path(FALLBACK_DIR))
    print(POPUP_LINE)


if __name__ == "__main__":
    launch()
