"""Write the umbrella's one-line excuse to entry.txt for the make.fun bounty.

The file goes to $MAKEFUN_OUTPUT_DIR (default: /output), UTF-8 encoded,
with no trailing newline.
"""

import os
from pathlib import Path

# The umbrella's excuse for vanishing in the rain. It was chosen by tournament, so keep it verbatim.
# \u2014 is an em dash.
ENTRY_TEXT = (
    "I didn't vanish \u2014 I quit a job where every emergency was mine, "
    "every gust was my fault, and the raincoat got all the credit."
)
MAX_CHARS = 280  # Length limit for the entry, in characters.


def main() -> None:
    # Must be exactly one line. splitlines() catches every line boundary Python
    # recognises (e.g. \u2028, \x85), not just CR and LF, and also rejects a trailing newline.
    if len(ENTRY_TEXT.splitlines()) != 1 or ENTRY_TEXT != ENTRY_TEXT.splitlines()[0]:
        raise ValueError("Entry must be exactly one line")
    if not ENTRY_TEXT.strip():
        raise ValueError("Entry must not be empty")
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise ValueError(f"Entry must not exceed {MAX_CHARS} characters")

    # An unset or empty MAKEFUN_OUTPUT_DIR falls back to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write raw bytes so no newline is appended or translated.
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
