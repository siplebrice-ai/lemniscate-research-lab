# Provenance and proof-scope companion

2026-12-16 | LRA-038-N4-GATE73. Evidence: internal independent mathematical checks; exact source reconstruction and digest verification; worker-reported byte-identical execution of the two source variants. No external refereeing or priority claim. Supplements, without replacing, the linked drafts.

## 1. P1 decoder artifact provenance

Dependency: [REPRO72](2026-12-16-LRA-011-P1-N4-REPRO72-metadata-and-decoder.md), pinned commit 6b15db9596a820c4472d0ce03cc6e38278f34acf. The original source digest discrepancy is resolved by one LF blank line. Both variants have ASCII UTF-8, LF line endings and a final LF. No executable statement changes. The original and deposited source are distinct artifacts; the precise cause of the formatting change is unknown.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Deposited Python fence | 5303 | 05cb92df5554a55f03997f8fea14a180d51901f1f9d8463604c09d97143d0b9f |
| Original reconstructed by restoring blank line | 5304 | f4bbd75c090179073384b9cbbccf9ddcb6f178835957729e7dca265d2c6636dc |
| Expected stdout fence | 238 | d3f6c2137dc4c0c206b9465f38315033e25376fd9b9b71507f2e868644f0a850 |

Exact reproduction instructions (save the pinned Markdown as REPRO72.md, preserving LF):

```python
from pathlib import Path
from hashlib import sha256
import subprocess, sys
s = Path("REPRO72.md").read_bytes()
p = s.split(b"```python\n", 1)[1].split(b"```", 1)[0]
log = s.split(b"```text\n", 1)[1].split(b"```", 1)[0]
needle = b"    return z\ndef name(r, terms, B, slack):"
assert p.count(needle) == 1
q = p.replace(needle, b"    return z\n\ndef name(r, terms, B, slack):", 1)
for x, length, digest in [
    (p, 5303, "05cb92df5554a55f03997f8fea14a180d51901f1f9d8463604c09d97143d0b9f"),
    (q, 5304, "f4bbd75c090179073384b9cbbccf9ddcb6f178835957729e7dca265d2c6636dc"),
    (log, 238, "d3f6c2137dc4c0c206b9465f38315033e25376fd9b9b71507f2e868644f0a850"),
]:
    assert len(x) == length and sha256(x).hexdigest() == digest
for name, x in [("deposited.py", p), ("restored.py", q)]:
    Path(name).write_bytes(x)
    assert subprocess.check_output([sys.executable, "-I", "-B", name]) == log
print("PASS provenance and stdout")
```

The coordinator separately recalculated all three digests directly from the pinned repository text (including the single-LF reconstruction). Both versions were executed by the independent implementation reviewer with identical stdout; the combined script above is a reproduction recipe, not an additional independently executed regression. Retain the original count of 156 finite coefficient comparisons, not twice that count as independent evidence. These checks are not a proof of the universal decoder.

## 2. P2 fold bound: exact dependence on the singleton map

Dependency: [REG66](../geometry/2026-12-16-LRA-034-P2-N4-REG66-repeated-pair-regularity.md), Sections 1–5. Fix a nonzero finite-dimensional Euclidean space V and one natural family of repeated-pair homeomorphisms on all finite pointed sets, in the unweighted Euclidean product norms. Let f=F_1 and let K_n* be the least global two-point inverse 1/3-Hölder constant. Put q=n(n-1)/2. For n>=1,
```
K_n* >= sqrt(n+q) n^(-1/6) K_1*.
```
Indeed the fold onto one nonanchor label pulls x,y back to n+q identical coordinates. Naturality sends them to n copies of f(x),f(y) respectively and q zeros. Taking the ratio of the two distances with the output distance to the power 1/3, then taking the supremum over x!=y, proves the claim. No oddness is needed. For the explicit cubic f(x)=||x||^2 x, K_1*=4^(1/3) by the radial inequality and opposite-vector equality. At n=2 this gives K_2*>=sqrt(6), not equality. At n=0 the optimal nonnegative constant is zero. Local smoothness obstruction applies only at n>=2, by natural isometric zero-padding of the two-label object; the singleton may be identity. A pointwise inverse bound at zero and a two-point bound are distinct: for the cubic singleton the former has constant one. The asymptotic lower order n^(5/6) is for one fixed family, not variable weights or a uniform prefactor across families. The radial estimate is classical (Byström, 2005, https://emis.de/ft/20445). No new originality assertion follows.

## 3. P3 infinite productivity and implementation boundaries

Dependencies: [scalar v0.7](../foundations/2026-12-16-LRA-032c-P3-N3-REL57-scalar-sharp-support-v0.7.md), [ERR58](../manuscript/2026-12-16-LRA-038-N3-ERR58-post-release-errata.md), [SCOPE63](2026-12-16-LRA-032c-P3-N4-SCOPE63-scalar-reproducibility.md). Fix a degree bound N>=1, nonzero indicial polynomial P with rational coefficients given by fast Cauchy names, and the nullity-one operator promise. The reserved-annulus upper reduction must remain productive for arbitrary legal names, not just exact coefficient fixtures.

An explicit fair round launches a new half-integer radius, advances all eligible launched boundary tests by one precision/mesh candidate, and advances reserved and live pointwise nonzero tests. Each round has finite work. Root-free boundaries eventually certify by the uniform approximation margin and derivative bound; finitely many boundaries can contain roots. A reserved annulus with root-count increment v=C-c waits until the uncertified integer set U has size at most v. All genuine integer roots remain uncertified, their count is at most v, and every false candidate eventually certifies. Thus each reservation finishes. Freeze its insertion batch, cache certificates, emit events one at a time and commit even if the batch is empty. The cumulative number of insertions is at most the telescoping sum of increments, hence at most deg P<=N. Consequently finite deletion queues cannot be starved indefinitely by insertion priority. If radii remained bounded there would be a last commitment, but some larger root-free boundary would eventually certify and force another. Thus every integer resonance is covered, true roots survive and false insertions are eventually deleted. This is an infinite mathematical argument under the stated fairness rules, not an inference from finite experiments.

Two exact negative controls:
* P(z)=(2z-1)(z-2), T=P(E): a scheduler blocking on the first radius 1/2 stalls forever on a boundary root, although the integer root 2 gives nullity one.
* P(z)=z-2, T=P(E): at the first radius 1/2 the root count is zero, and the sole integer candidate 0 is eventually certified nonzero. A scheduler refusing to commit an empty batch never advances.

Neither refutes the actual fair algorithm. Classical rectangular root counting is established; see Li and Paulson (2020), https://doi.org/10.1007/s10817-019-09521-3. The specific Cauchy-name certificate and historical insertion accounting are not a formal Isabelle verification. The final typeset Abramov–Barkatou–Khmelnov comparison remains outstanding. The three canonical mathematical drafts are unchanged.
