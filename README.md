# cipher-claim-audit

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011762.svg)](https://doi.org/10.5281/zenodo.25011762)

Independent statistical audit of claimed historical-cipher decryptions. This first round covers the 45 readings that the [cyphersolver](https://github.com/dbourdeau/cyphersolver) project lists as **"complete, key recovered from ciphertext alone"**. That project invites independent checks.

**Results:** see [`results/AUDIT.md`](results/AUDIT.md).

## Method (`src/audit.py`)
- **Inputs.** For each claim we take two things from the project's own data files: the cipher-token sequence (reading order) and the claimed key (token → plaintext). Extraction was done by reading files only; none of the project's code was run. The extracted files are in `targets/`.
- **T1: value-permutation null.**
  - *Score:* S = mean log P(char) of the decryption under an order-4 character model of the claimed language. The models are trained on public-domain Bibles, with spaces removed.
  - *Null:* the claimed key's *values* (same multiset) are re-assigned to the token types by hill-climbing, on 40 random shufflings of the token order. A genuine key should make the real token order far more language-like than the optimiser can make any shuffled order.
  - *Reported:* z of S_claim against the shuffled optimum.
- **T3: blind re-solve** (letter keys only). Our homophonic simulated-annealing solver ([voynich-testbench `hsolve.c`](https://github.com/Frostbyrne/voynich-testbench)) solves the ciphertext with no key. We report position agreement with the claim.

## Verdicts (rules fixed in `src/report.py` before the full results)
- **CONFIRMED-STAT:** z ≥ 5, and the claim beats all 40 shuffled optima.
- **CONFIRMED-BLIND:** the blind re-solve agrees on at least 80% of positions.
- **INCONCLUSIVE:** neither. **This is never a refutation**, for two reasons:
  1. The models use modern Bible spelling. Genuine early-modern text scores lower, which costs power.
  2. When a key's values are whole words (nomenclators), the shuffled-order optimiser can arrange those words into text the character model likes *more* than any genuine letter. The null is then ill-posed, which shows up as large negative z.

  A word-level, period-spelling model would be needed for those cases.

## Validation
On a synthetic Latin substitution cipher of 600 tokens:
- the genuine key gives z = +37.9 and 100% blind agreement;
- a real key applied to a random token stream gives z = −12.7 and 10% blind agreement.

## Licence and provenance
The code is MIT. The `targets/*.json` files are derived from data files in dbourdeau/cyphersolver (MIT). The source paths are listed in each file. The underlying manuscript transcriptions belong to their respective archives.
