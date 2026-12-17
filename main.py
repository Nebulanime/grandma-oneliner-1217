"""Write the exact bounty entry to /output/entry.txt."""

import os


MAX_ENTRY_LENGTH = 120
OUTPUT_DIRECTORY = "/output"
OUTPUT_PATH = "/output/entry.txt"

# Keep the submission as one literal so it is copied into the output verbatim.
ENTRY = (
    "I told the bridge club you're single, darling, and now four widows are knitting you sweaters. You're welcome."
)


def validate_entry(entry: str) -> None:
    if not entry.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(f"Entry must be {MAX_ENTRY_LENGTH} characters or fewer.")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
