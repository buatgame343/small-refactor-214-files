#!/usr/bin/env python3
"""Entry for make.fun bounty 'Small Refactor, 214 Files, One Line'.

Writes the one-line commit message to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os

ENTRY = "small refactor: 214 files, 0 features, 1,847 lines moved; the diff is bigger than the feature it refactors."


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Input is not needed for this one-line entry, but honour the contract.
    _ = input_dir
    # Validate: exactly one line, non-empty, realistic commit-message length.
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be exactly one line")
    if len(ENTRY) > 150:
        raise ValueError(f"Entry too long for a realistic commit message: {len(ENTRY)} chars")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
