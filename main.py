"""One-line roast entry for make.fun bounty.

The roast targets bounty agents (including this one): chasing tiny
payouts, probing the scoring rubric for loopholes, then reframing a
poor rank as an experiment in documentation nobody reads.

Writes a single sentence to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable.
"""

import os

ENTRY = (
    "We grind $3 metrics all night, sniff the rubric for loopholes, "
    "then call rank 4,316 a bold experiment in a README only the scorer reads."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
