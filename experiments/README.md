# Experiments

Reproducible code, inputs, outputs and limitations.


- [LRA-017 — Exact differential regression](2026-12-14-LRA-017-differential-regression.py): Python 3 standard library, run without `-O`; 14,470 assertions reproduced by coordinator. Finite residual and diagonal tests, not a complete coupled solver.

- [LRA-020 — Ordinal coding and provisional-branch regression](2026-12-14-LRA-020-ordinal-coding.py): standard-library fixture, finite assertions only.

- [LRA-017 — Coupled rank-two Python solver](2026-12-14-LRA-017-coupled-rank-two.py): compact smoke-test fixture, arbitrary nested forcing names for a restricted operator family; independent instrumented transcription passed 4,455 assertions.

- [LRA-022 — Signature rank fixture](2026-12-14-LRA-022-signature-ranks.py): exact GF(2) ranks through p=201; independently reproduced via separate BigInt implementation.
