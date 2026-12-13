#!/usr/bin/env python3
"""Entry for the wallet's one-line Yelp review bounty.

One review, written by the wallet about its owner. Running this
script prints that review and saves it as output.txt in the folder
pointed to by MAKEFUN_OUTPUT_DIR (or the current folder when the
variable is not set). Standard library only, no network, and the
bytes produced are identical on every run.
"""

import os

# The review itself, star rating included. Wording is final.
REVIEW = (
    "★☆☆☆☆ Great ambience, terrible management — he panic-sells me at "
    "3 a.m., then buys the same coin back at breakfast."
)


def output_path():
    """Locate output.txt for this invocation."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(folder, "output.txt")


def save_review(path, text):
    """Write the review with a trailing newline, creating folders."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as sink:
        sink.write(text + "\n")
    os.chmod(path, 0o644)


def validate(text):
    """A Yelp review here means one line that opens with its stars."""
    if "\n" in text or not text.startswith("★"):
        raise ValueError("review must be one line starting with a rating")
    return text


def main():
    save_review(output_path(), validate(REVIEW))
    print(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
