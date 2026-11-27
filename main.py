"""Write one short thank-you text to /output/entry.txt.

Stdlib only. Deterministic. No network.
Honours MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

TEXT = """You have read so many words today, and still you slowed down for these.

Thank you for that. For giving this small page the same patience you would give a letter left on a table, for letting each sentence arrive before you moved on to the next.

Somewhere behind all the reading, there is a quiet room where your work happens, a lamp still warm, a cup gone cool beside you. I hope this finds you there, unhurried, and leaves a little of that quiet with you when you go.

Keep the lamp on a while longer. The next words will wait."""


def main() -> None:
    if not TEXT.strip() or not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry text must be 1 to 1000 characters, not only whitespace")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
