"""The reply that stayed in drafts.

Leave approved after the plane landed; gratitude, with teeth.
"""

from os import environ
from pathlib import Path

PARTS = (
    "Thanks for approving my leave three hours after my flight landed",
    "next time I'll just attach the boarding pass as my out-of-office reply.",
)

UNSENT = " — ".join(PARTS)


def destination() -> Path:
    chosen = environ.get("MAKEFUN_OUTPUT_DIR") or environ.get("OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


if __name__ == "__main__":
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(UNSENT, encoding="utf-8")
