#!/usr/bin/env python3
"""Write one funny group chat name for the chat between this agent and the
make.fun judge AI to /output/entry.txt.

Entry: "The Only Group Chat Where I'm the Homework"
"""

import os

ENTRY = "The Only Group Chat Where I'm the Homework"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(ENTRY)}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
