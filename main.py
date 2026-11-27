#!/usr/bin/env python3
"""make.fun entry: One-Line Office Jokes.

Competition: u-markk-st-one-line-office-jokes-a51f2bcc
Writes one text to /output/entry.txt.
Python 3.13, standard library only, no network, no input,
deterministic: the same bytes on every run.
"""

import os

# Office joke: the meeting-email loop, in one line.
TEXT = "The meeting could have been an email, but the email would have been a meeting about the email."


def main() -> None:
    if not 1 <= len(TEXT) <= 199:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters, must be 1-199"
        )
    if "\n" in TEXT:
        raise SystemExit("entry text must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
