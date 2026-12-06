# Methodology and experimental boundaries

## Symmetry and its relaxation
- Orbit search: use an order-five coordinate permutation to construct compatible groups of words, reaching 642. Order-five orbit search was inspired by other contemporaneous work, not asserted here to be a novel mathematical technique.
- Selective relaxation: enumerate all C(32,15) = 565,722,720 candidate words and check their compatibility with the 642 seed. The experiment identified five individually compatible additions; their conflict graph was a 5-cycle, so two could coexist. The two added words are 458C67C9 and 5B5E2341.
- Exhaustive verification: the saved 644 certificate can be checked directly, independently of the stochastic construction process.
- The bounded exchange searches did not establish global optimality.
- Recombination via bipartite matching, larger cyclic symmetry, and neighboring self-orthogonal code experiments were also explored; those bounded searches did not improve the relevant incumbent.
- The 646 extension was generated in Claude from the 644 seed. The original search implementation is not supplied here; the actual certificate and verifier establish its mathematical validity without relying on that implementation.

## Interpretations
A representation that makes a search tractable can also eliminate useful solutions. Relaxing a temporary construction constraint can enlarge the feasible search space while preserving the actual mathematical conditions. The adaptive search mechanism is the object of investigation, not merely the latest code size.

These findings do not establish that the methodology is universally superior. Novelty, correctness, reproducibility of generation, and publication priority are separate questions. The certificate verifier addresses correctness. The search details describe reported and recorded experiments; reproducing the stochastic discovery itself requires the original full research archive and compatible hardware. No proof of optimality is claimed.
