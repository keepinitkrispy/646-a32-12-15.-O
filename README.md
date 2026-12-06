# A(32,12,15) ≥ 646 — adaptive search and symmetry relaxation

**December 5, 2026 (US Eastern time).** Research by keepinitkrispy in collaboration with ChatGPT and Claude.

This repository contains explicit certificates for binary constant-weight codes of length 32, weight 15, and minimum Hamming distance 12. The largest certificate establishes the lower bound **A(32,12,15) ≥ 646**. This is not a proof of optimality or a claim of confirmed worldwide publication priority.

## Results

| Construction | Size | Minimum distance | Pairs checked | Attribution |
|---|---:|---:|---:|---|
| [642](certificates/a32.12.15.642.hex) | 642 | 12 | 205,761 | ChatGPT-assisted orbit search |
| [644](certificates/a32.12.15.644.hex) | 644 | 12 | 207,046 | ChatGPT-assisted symmetry relaxation |
| [646](certificates/a32.12.15.646.txt) | 646 | 12 | 208,335 | Claude-assisted improvement of the 644, independently checked by ChatGPT |

All words have weight 15 and are distinct. The 646 certificate was independently checked after its original file was recovered; its SHA-256 matches Claude's previously reported prefix.

## Reproduce the mathematical verification

Python 3.10+; no external dependencies:

```sh
python3 verify.py
python3 verify.py certificates/a32.12.15.646.txt --size 646
```

Each hexadecimal word represents a 32-bit binary vector. The verifier checks every pair directly using XOR and population count. The 646 original file includes the optional `$BASE=16` header.

### Certificate fingerprints (SHA-256)

```
dec6988a7c022e9b2db27095052bde2440eae09d94dbc04570c007b4985d068e  a32.12.15.642.hex
ea56a0c2ef9e4494f5c9e0c75c560e2ae41355caef32cf644ef1f426101ccb42  a32.12.15.644.hex
5f0cbb5e2e69a360fece9b69d9bdd5d04216d751bb741909bb531dd4aac9e64e  a32.12.15.646.txt
```

The 646 distance distribution is 55,658 pairs at distance 12; 108,147 at 16; 43,598 at 20; and 932 at 24.

## Research method

The objective was to maximize the construction size, rather than stop after beating a particular published number.

The 642 construction used order-five coordinate rotation orbits, inspired by contemporaneous reports of orbit-based improvements. A subsequent full weight-15 candidate scan found five individually compatible additional words. Their mutual conflict graph was a 5-cycle. Two could be added simultaneously, yielding 644. In this case a symmetry constraint was useful for generating a construction but obstructed its extension.

Claude subsequently reported a local search starting from the 644 certificate. The recovered 646 retains 604 words, removes 40, and adds 42. Every pair of the 646 has distance divisible by four, unlike a general constant-weight code. Appending a 1 to every word therefore gives mutually orthogonal vectors over GF(2): the original intersections have odd cardinality.

The methodological hypothesis is that temporary search constraints, representations, and search operators should be selected, combined, and revised according to their observed usefulness while preserving the actual objective. This experiment is an example, not a controlled demonstration of general superiority of Collaborative Causal Intelligence (CCI).

See [research notes](research/METHOD.md) for additional experiment details and limitations. The 644 certificate was submitted to Andries Brouwer for consideration; acceptance and worldwide priority are not yet established. Background: [tables of constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html).
