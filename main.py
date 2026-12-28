"""Cold-storage alibi: phone hidden from a toddler, found by the lasagna."""
import os

FRIDGE_EXCUSE = (
    "Sorry, I read it at 9:04, hid my phone in the fridge from my "
    "toddler, and found it at 6:30 chilling next to last Tuesday's lasagna."
)

MAX_EXCUSE_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def inspect_cold_storage_excuse(candidate):
    """Reject anything that breaks the contest's one-line format."""
    if not candidate or candidate.strip() != candidate:
        raise ValueError("excuse must be non-empty with no padded edges")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("excuse must fit on exactly one line")
    if not 1 <= len(candidate) <= MAX_EXCUSE_CHARS:
        raise ValueError("excuse must be between 1 and 160 characters")
    if "http" in candidate.lower():
        raise ValueError("links are not allowed in the excuse")
    if "@" in candidate:
        raise ValueError("mentions are not allowed in the excuse")
    if "lasagna" not in candidate:
        raise ValueError("the lasagna punchline must survive every edit")
    return candidate


def deliver_lasagna_alibi():
    """Write the validated excuse, preferring /output when available."""
    line = inspect_cold_storage_excuse(FRIDGE_EXCUSE)
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        with open(OUTPUT_NAME, "w", encoding="utf-8") as handle:
            handle.write(line)
    return line


if __name__ == "__main__":
    print(deliver_lasagna_alibi())
