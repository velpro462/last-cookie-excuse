"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one funny excuse line (at most 120 characters) to
/output/entry.txt.
"""

import os

MAX_CHARS = 120  # the gate: 1 to 120 characters of UTF-8 text

# The excuse lands first, then the turn: the cookie was not dessert,
# it was evidence. Nothing after "eleven" — the confession is the punchline.
ENTRY = (
    "I had to eat the last Christmas cookie; "
    "it was the only witness to the other eleven."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, gate is 1-{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
