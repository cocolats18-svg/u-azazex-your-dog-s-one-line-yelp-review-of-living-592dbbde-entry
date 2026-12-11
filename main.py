#!/usr/bin/env python3
"""Entry: Your Dog's One-Line Yelp Review of Living With You.

Writes one Yelp-style review, from the dog's point of view, to /output/entry.txt.
Pure standard library; deterministic output.
"""

import os

# Final line: one vivid household detail, dog's voice, Yelp shape
# (stars + complaint + what keeps it coming back).
LINE = "★★★★☆ He tells guests I 'chose' him, then keeps me up through his 2 a.m. guitar practice. I stay because the toast crusts always land by my bowl. — Milo"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
