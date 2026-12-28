"""Sorry I'm Late.

A late-reply excuse: the reply existed, it just never got sent.
"""

import os
import sys

ENTRY = "Sorry, I read this at 2pm, composed a perfect reply in my head, and forgot the crucial step of sending it."
MAX_LENGTH = 160


def validate(text):
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    if "@" in text:
        raise ValueError("entry must not contain an @ mention")
    # It has to read as an apology about replying, not about arriving.
    lowered = text.lower()
    if not lowered.startswith("sorry") or "reply" not in lowered:
        raise ValueError("entry must open with an apology and mention the reply")
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    output_path = argv[0] if argv else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
