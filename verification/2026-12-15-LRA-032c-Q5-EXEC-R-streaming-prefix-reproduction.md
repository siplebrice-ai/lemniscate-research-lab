# Exact reproduction of the bounded Q5 streaming compiler
2026-12-15 | LRA-032c-Q5-EXEC-R | Evidence: independently executed finite regression, not a proof of general totality.

Dependencies: [P3 v0.6](../foundations/2026-12-15-LRA-032c-root-window-compiler-v0.6.md), [certified square lemma](../foundations/2026-12-15-LRA-032c-Q5-T2-certified-square.md), [compiler audit](2026-12-15-LRA-032c-Q5-HF3-compiler-audit.md). Source: [standalone Python fixture](../experiments/2026-12-15-LRA-032c-Q5-EXEC-streaming-prefix.py), commit 28202957959b0676a5270400b8dea6d9d4c583fc, blob a1464623b84e0c430073189a607db284fc281a52.

Run with assertions enabled and Python standard library only:
```sh
python experiments/2026-12-15-LRA-032c-Q5-EXEC-streaming-prefix.py
```
Independent execution of the exact source produced PASS 927 assertions. Source SHA-256: 823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d. Stdout SHA-256: 5216bbb7bd4a17330adecedfdb3f026a2ba3e199f8312a62ba0a8a1c982613ef. Both hashes matched the original experiment.

Four exact factored polynomials, each under three rational Cauchy names (opposite alternating errors and unbiased), give 12 executions and deterministic replays. The least integer roots are respectively 5 for (z²+1)(z−5), 0 for z(z²+1)², −33 for z(1+z/33), and 1 for (z−1/2)(z−1). The first case temporarily has no live labels; the last has a blocked radius 1/2 which later radii bypass. The compiler uses only names, order bound, finite radius list and horizon. The finite survivor evaluator is a test oracle, not a computable infinite-input optimizer.

For an axis-aligned square edge of length Δ, let e bound coefficient-approximation evaluation error and M bound |P'| on the square. Both the true image arc and interpolated endpoint polygon lie in the disk of radius 2e+MΔ centered at the approximate starting value. The fixture uses a conservative max-norm lower bound on its center modulus, so a positive margin certifies the zero-free homotopy and winding number. An annulus adds at most its certified multiplicity increment in provisional integer candidates; old candidates continue nonzero testing even while an annulus is pending. Historical extrema, not current live extrema, determine insertion sides. Input-aware replay decodes the surviving minimum label into the integer. The general theorem uses unbounded fair scheduling and has a separate proof; neither finite horizon 10000 nor the supplied finite radius lists certify stabilization for arbitrary names.

Prior art: Li and Paulson, J. Automated Reasoning 64 (2020), 331–360, https://doi.org/10.1007/s10817-019-09521-3, establish exact rectangular root counts using winding numbers and Cauchy indices. The approximation interface and event compiler realize the scoped differential classification; neither the root-count principle nor abstract labeled-tree theory is claimed new. No arbitrary-real, higher-nullity, runtime, or peer-review claim.
