"""Entry for the make.fun 'Restart Required to Update' one-line popup bounty.

The program writes exactly one line of popup text to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (falling back to /output,
where the grader looks).
"""

import os
from pathlib import Path

ENTRY = (
    "Update ready. Restart now, or snooze me into your 2:00 screen-share "
    "— I've read your calendar, counted 47 tabs, and "
    "'final_v9_REAL.xlsx' is still unsaved. Your move."
)


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the gate rules."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
