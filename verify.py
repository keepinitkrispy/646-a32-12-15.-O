#!/usr/bin/env python3
"""Exhaustive standard-library verifier for length-32 weight-15 codes."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re

def verify(path, expected):
    raw = Path(path).read_bytes()
    lines = raw.decode("ascii").splitlines()
    if lines and lines[0] == "$BASE=16":
        lines = lines[1:]
    if not all(re.fullmatch(r"[0-9a-fA-F]{8}", line) for line in lines):
        raise ValueError("Invalid hexadecimal format")
    words = [int(line, 16) for line in lines]
    if len(words) != expected or len(set(words)) != expected:
        raise ValueError("Incorrect size or duplicate codeword")
    if any(word.bit_count() != 15 for word in words):
        raise ValueError("Incorrect Hamming weight")
    hist = Counter((x ^ y).bit_count() for x, y in combinations(words, 2))
    if not hist or min(hist) < 12:
        raise ValueError("Minimum distance below 12")
    print(f"PASS: {path}: {len(words)} words; minimum distance {min(hist)}")
    print(f"Pairs: {sum(hist.values())}; histogram: {dict(sorted(hist.items()))}")
    print(f"SHA-256: {sha256(raw).hexdigest()}")
    return set(words)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate", nargs="?")
    p.add_argument("--size", type=int)
    a = p.parse_args()
    if a.certificate:
        if a.size is None:
            p.error("--size is required with an explicit certificate")
        verify(a.certificate, a.size)
    else:
        root = Path(__file__).resolve().parent / "certificates"
        c642 = verify(root / "a32.12.15.642.hex", 642)
        c644 = verify(root / "a32.12.15.644.hex", 644)
        c646 = verify(root / "a32.12.15.646.txt", 646)
        assert c642 <= c644
        print(f"642 -> 644: added {len(c644-c642)}; removed {len(c642-c644)}")
        print(f"644 -> 646: retained {len(c644 & c646)}; added {len(c646-c644)}; removed {len(c644-c646)}")
