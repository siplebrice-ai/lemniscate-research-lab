# Independent reproduction and exact Cauchy precision boundary

2026-12-15 | LRA-032c-Q5-EXEC-X-R. Evidence: independent execution of exact source and analytical proof; bounded finite experiments, not an infinite-input optimizer. Depends on [P3 v0.6](../foundations/2026-12-15-LRA-032c-root-window-compiler-v0.6.md), [far-root obstruction](2026-12-15-LRA-032c-Q5-EXEC-X-far-root-obstruction.md), and pinned source below.

Let P_0(z)=z, P_H(z)=z+z^2/H with H a positive integer. For the Laurent equation T=P(E)+t, N=2 and E=t d/dt, the recurrence P(n)x_n+x_(n-1)=0 yields nullity one in both cases: a first integer zero frees a parameter, each subsequent zero kills the previous free parameter and introduces a new one. The sharp bounds are 0 and -H, respectively. At precision p write e=2^(-p). A rational leading-coefficient approximation q can serve both inputs exactly when q is in [-e,e] intersect [1/H-e,1/H+e]. Such a common q exists iff H>=2^(p-1); the fixed zero reply q=0 is legal iff H>=2^p. The maximal positive zero-coefficient reply q=e attains the first threshold. Equality is permitted. Through precision M these conditions hold simultaneously at all earlier precisions because the error intervals widen. For M>=2, H at either threshold or one above it can share every earlier fixed reply but not the corresponding reply at M+1. Extend the shared prefix by exact perturbed coefficients. An adaptive deterministic finite transcript cannot distinguish these inputs when every requested p<=M. A forced distinct reply at M+1 does not guarantee discovery of a far root or any uniform horizon.

## Reproduction instructions
Fetch [base compiler](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/28202957959b0676a5270400b8dea6d9d4c583fc/experiments/2026-12-15-LRA-032c-Q5-EXEC-streaming-prefix.py) as lra032c_C_Q5_exec.py and [stress harness](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/bd06456ac6718d54a23e14c316f8f45f39454fa4/experiments/2026-12-15-LRA-032c-Q5-EXEC-X-stress.py) as lra032c_C_Q5_exec_x.py; save the [boundary harness](../experiments/2026-12-15-LRA-032c-Q5-EXEC-X-R-boundary.py) as lra032c_C_Q5_exec_x_r_boundary.py. LF, final newline, standard-library Python, assertions enabled. Run the latter two scripts separately. Independently reproduced exact hashes and output, not merely reported counts:

| Artifact | SHA256 |
|---|---|
| Base | 823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d |
| Stress | d27b1f77992356a3408a52b28b1032b8acf8da93d6b4a35e0ad42717e76ce98c |
| Stress stdout (1000 assertions passed) | 13f39ef29a9fa457b55302dd6df40c5a06c837ea622534d48860adb1477599f2 |
| Boundary | 771570e001d3da23cb576899304b8c5881b3b887b74080497b09ee4ee0586acd |
| Boundary stdout (136 assertions passed) | 4152b679af2d084a08faf643b020e2f734f068bc51f2b2ab5b74df03de7757fc |

| Horizon | Observed M | Zero-reply H threshold | Positive-bias H threshold |
|---:|---:|---:|---:|
| 256 | 7 | 128 | 64 |
| 512 | 11 | 2048 | 1024 |
| 1024 | 15 | 32768 | 16384 |
| 2000 | 22 | 4194304 | 2097152 |

All eight base traces inserted only 0 at tick 126. The test rejects threshold-1 and confirms identical ordered query traces and complete return tuples for threshold and threshold+1 (16 perturbed runs). Source bytes were independently reconstructed and verified by SHA256 before execution; stdout hashes match the earlier recorded run. These 1136 assertions are finite evidence. Li and Paulson, [JAR 64 (2020), 331–360](https://doi.org/10.1007/s10817-019-09521-3), establish prior rectangular root counting; interval overlap itself is elementary. No novelty, runtime guarantee, infinite solver or external certification is asserted.
