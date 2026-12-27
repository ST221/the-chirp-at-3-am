"""Smoke Detector Restaurant Review: pork chops, zero stars.

The critic was silenced with a tea towel. It still has one sound left, and it knows
when to use it.
"""

import os
from pathlib import Path

REVIEW = (
    "Zero stars for the pork chops: charcoal outside, pink inside. He flapped a tea towel "
    "at me until I shut up, so I'm saving my low-battery chirp for 3 a.m."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(REVIEW, encoding="utf-8")
