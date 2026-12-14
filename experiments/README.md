# Experiments

Reproducible code, inputs, outputs and limitations.


- [LRA-017 — Exact differential regression](2026-12-14-LRA-017-differential-regression.py): Python 3 standard library, run without `-O`; 14,470 assertions reproduced by coordinator. Finite residual and diagonal tests, not a complete coupled solver.

- [LRA-020 — Ordinal coding and provisional-branch regression](2026-12-14-LRA-020-ordinal-coding.py): standard-library fixture, finite assertions only.

- [LRA-017 — Coupled rank-two Python solver](2026-12-14-LRA-017-coupled-rank-two.py): compact smoke-test fixture, arbitrary nested forcing names for a restricted operator family; independent instrumented transcription passed 4,455 assertions.

- [LRA-022 — Signature rank fixture](2026-12-14-LRA-022-signature-ranks.py): exact GF(2) ranks through p=201; independently reproduced via separate BigInt implementation.

- [LRA-017 — General finite Laurent-polynomial rank-two solver](2026-12-14-LRA-017-rank2/lra017_general_rank2.py), [order-three regression](2026-12-14-LRA-017-rank2/lra017_order3_C.py), [orders four/five factorwise regression](2026-12-14-LRA-017-rank2/lra017_order45_C.py): Python 3 + SymPy 1.14.0, save in same directory, run without `-O`. Worker-reported 35,661 + 1,590 + 800 passing assertions, not independently executed by coordinator. Corrected shifted indicial-hole prediction, solver unchanged. Finite operator coefficients and nested infinite forcing; no arbitrary-stream solver claim.
