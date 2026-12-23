#!/usr/bin/env python3
"""Write the washing machine's one-line sock excuse to entry.txt.

The excuse is assembled from three beats the machine insists on keeping
in order: the confession (which sock, and how it arrived), the grievance
(how many Sundays this has happened), and the refusal that ends the line.
"""

import os
from pathlib import Path

MAX_CHARS = 160


def assemble_excuse():
    confession = "I ate the ankle sock knotted to a bra strap"
    grievance = "for the third Sunday straight"
    refusal = "I spin laundry, I do not do couples therapy."
    return f"{confession} {grievance}; {refusal}"


def enforce_gate(line):
    """Refuse anything that is not one clean first-person line."""
    if len(line) == 0:
        raise ValueError("the excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on exactly one line")
    if not line.startswith("I "):
        raise ValueError("the machine speaks for itself, in first person")
    if line.startswith(('"', "'")) or line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    if line != line.strip():
        raise ValueError("no stray whitespace around the excuse")
    return line


def main():
    excuse = enforce_gate(assemble_excuse())
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Exactly the one line: no title, no quotes, no trailing newline.
    (output_dir / "entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
