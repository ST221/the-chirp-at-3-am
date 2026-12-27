"""Smoke Detector Restaurant Review: pork chops, zero stars.

The critic was silenced with a tea towel. It still has one sound left, and it knows
when to use it.
"""

import os
import sys
from pathlib import Path

LIMIT = 180
COURSES = ("Zero stars", "pork chops", "tea towel", "chirp")  # verdict, dish, insult, revenge

REVIEW = (
    "Zero stars for the pork chops: charcoal outside, pink inside. He flapped a tea towel "
    "at me until I shut up, so I'm saving my low-battery chirp for 3 a.m."
)


def send_back(review):
    """Return the reason the review cannot be printed, or None."""
    if not 1 <= len(review) <= LIMIT:
        return f"{len(review)} characters, the limit is {LIMIT}"
    if review.splitlines() != [review.strip()]:
        return "a review is one line without space around it"
    served = [review.find(course) for course in COURSES]
    if -1 in served or served != sorted(served):
        return "verdict, dish, insult and revenge are served in that order"
    if not review.endswith("3 a.m."):
        return "the hour is the threat, so it comes last"
    return None


def main():
    reason = send_back(REVIEW)
    if reason:
        sys.exit(reason)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(REVIEW.encode("utf-8"))
    print(REVIEW)
    print(f"the smoke detector, {len(REVIEW)}/{LIMIT}")


if __name__ == "__main__":
    main()
