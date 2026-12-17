#!/usr/bin/env python3
"""Just One More Dependency: emits the single excuse line."""
import os

EXCUSE = (
    "I only need one more dependency: the one that deletes the other 412. "
    "It brings 3 of its own, but that is a problem for future me, who is "
    "also technically a dependency."
)


def emit_line() -> None:
    assert len(EXCUSE) <= 200  # gate: at most 200 characters
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    emit_line()
