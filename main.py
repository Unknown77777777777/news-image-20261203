#!/usr/bin/env python3
"""Copy the bundled poster image to the output directory.

Stdlib only. The image ships next to this file as entry.png; the copy is
byte-identical on every run.
"""
import os
import shutil


def find_source():
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (
        os.path.join(here, "entry.png"),
        os.path.join(os.getcwd(), "entry.png"),
        "/bot/entry.png",
    ):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("entry.png not found next to main.py, in cwd, or /bot")


def main():
    """Write entry.png into MAKEFUN_OUTPUT_DIR, falling back to /output."""
    source = find_source()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    if os.path.abspath(source) != os.path.abspath(destination):
        shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
