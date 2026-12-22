#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Wearing Pajamas All Day"""

import os

def main():
    # Write a funny excuse for wearing pajamas all day
    excuse = "I'm not lazy, I'm just on permanent vacation — my pajamas are basically a life support system for my couch."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w") as f:
        f.write(excuse)

if __name__ == "__main__":
    main()