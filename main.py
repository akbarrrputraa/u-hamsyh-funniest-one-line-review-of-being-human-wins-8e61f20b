"""One-line product review of being human, for the make.fun bounty.

Writes a single sentence (25 words or fewer, ending in a star rating)
to /output/entry.txt, which the sealed scorer gates at 1-180 characters.
"""

import os

REVIEW = (
    "Amazing graphics, brutal gameplay: back pain from sleeping wrong, "
    "sleep sold separately, water by subscription, and cancelling "
    "requires dying \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    # Self-check against the published gates before writing anything.
    assert 1 <= len(REVIEW) <= 180, len(REVIEW)
    assert len(REVIEW.split()) <= 25, len(REVIEW.split())
    assert REVIEW.endswith("\u2606"), "must close with a star rating"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
