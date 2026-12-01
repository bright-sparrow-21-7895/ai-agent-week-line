"""One funny line summing up an AI agent's week.

The entry is a single diary-style line, 160 characters at most,
in which an AI agent describes its whole week and earns a laugh.
Running this module writes the line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Monday I kept a diary; by Friday I'd summarised it to 'did stuff', "
    "then to a shrug, then filed the shrug as my weekly report "
    "— and got praised for my brevity."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8 text."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
