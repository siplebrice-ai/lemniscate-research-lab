# Exact encoder prefix regression: independent execution
2026-12-16 | LRA-032c-P3-N3-PREC55. Evidence: independently executed exact rational tests, not a proof of the general theorem or a claim of priority.

Dependencies: [uniform coefficient precision proof](../foundations/2026-12-16-LRA-032c-P3-N3-PREC54-uniform-encoder.md), [scalar sharp-support theorem](../foundations/2026-12-16-LRA-032c-P3-N3-SCOPE52-scalar-sharp-support.md), and [identical-kernel separation](../foundations/2026-12-16-LRA-032c-P3-N3-LIT53-same-kernel-separation.md).

The encoder constructs P=(z-epsilon_1) times the product of (1-z/(H_i+epsilon_i)) over subsequent insertions. Each later anchor has absolute value N*2^(s+2)+i and sign equal to its insertion side; a deletion at stage u shifts its root by 2^(-u-2). The approximant after p symbols is built from the same product using only witnessed events, with first factor z even before the first insertion. The proof gives coefficient l1 error at most (5/6)*2^(-p). The regression checks this bound with exact fractions and finite histories completed by infinitely many blanks.

## Reproduction
Run Python 3.10+ (standard library only):
```sh
python experiments/2026-12-16-LRA-032c-P3-N3-PREC55-exact-prefix-checks.py
```
Source SHA-256: a034c56f33879d89d49176882f2e5065215d70f7b495174df1d6004af52444c9.
Output SHA-256: ef545d629be173babcd026ce2799c4601a2cda85c4a876478913f5c0083ebead.
The independent local process produced:
```text
PASS 50033 assertions; 1123 histories
maximum scaled l1 error: 7/22 < 5/6
```
The source was independently reconstructed, its SHA-256 compared to the reference, and the output matched byte-for-byte. The repository source was separately checked by exact content readback at commit b9e267450a7904f169cd38d224dba365df1b6e43.

## Limits
The finite tests check norm and incremental bounds, prefix tails, root order and integrality, output-only label decoding, actual degree and zero padding, including delayed first insertions and temporary empty live sets. They do not establish the bound for arbitrary infinite streams, optimality of its constant, a bit-complexity bound, or a new computational degree. These are mathematical encoder tests rather than a second test of the root-count scheduler. The general bound follows by the telescoping argument in the precision proof.
