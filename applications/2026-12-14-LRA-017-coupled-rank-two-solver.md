# Coupled rank-two coefficient-window solver

**LRA-017 | 2026-12-14.** Constructive restricted-family solver, internally checked recurrence and independent compact regression reproduction. Not a general operator-list implementation. No novelty claim.

Over K=Q((t))((u)), let D=∂_t+t^(-2)u∂_u and L=D²−t^(-4)+λu²t^(-3)+βu³t^(-2)D, with exact rational λ,β. A forcing name supplies an outer lower bound, an inner lower bound per outer index, and exact rational coefficient queries. No uniform inner bound is assumed. The [Python fixture](../experiments/2026-12-14-LRA-017-coupled-rank-two.py) returns finite windows of the projected solution Rf and homogeneous basis K, exact obstruction C(f) and section S.

## Recurrence and splitting

At mode j the diagonal operator on t^h is (j²−1)t^(h−4)+2j(h−1)t^(h−3)+h(h−1)t^(h−2). For j≠±1, solve for x_h using y_(h−4) minus 2j(h−2)x_(h−1) and (h−2)(h−3)x_(h−2), divided by j²−1. For j=±1 and h≠1, use [y_(h−3)−(h−1)(h−2)x_(h−1)]/[2j(h−1)]. At h=1 the previous coefficient multiplier vanishes, the defect is y_(-2), and x_1 is free.

At each outer mode, subtract λt^(-3)x_(j−2)+βt^(-2)(∂_t+(j−3)t^(-2))x_(j−3) from f_j before solving. Begin at min(J_f,−1). Earlier homogeneous coefficients vanish by invertibility of their diagonal and the least-nonzero-mode argument. Set both free pivots to zero for provisional R0,C0; the defect section S0 has basis u^(-1)t^(-2),ut^(-2). Then LR0=f−S0C0. Provisional kernel columns k_−,k_+ have pivot coordinates (1,0),(0,1); the only coupling between exceptional modes is λ, so Lk_−=λut^(-2), Lk_+=0. If λ≠0, set R=R0+(C0(f)_+/λ)k_−, C=C0_−, S(c)=cu^(-1)t^(-2), K=(k_+). Otherwise retain both defects and basis vectors. Direct substitution gives LR=I−SC, CS=I, LK=0; every solution is determined by the free pivots, hence C=0 characterizes consistency. Nullity and cokernel dimension are 1 for λ≠0 and 2 otherwise, independent of β.

## Precision

For requested upper mode U≥1 and inner window parameter T≥1, let H_j=T+U−j. Query forcing only through H_j−s_j, where s_j=3 on exceptional modes and 4 otherwise. Previous rows j−2 and j−3 have larger caps H_j+2 and H_j+3; the maximal coupling exponent decreases are respectively 3 and 4. These caps suffice for the required RHS. Local lower bounds follow from the input and shifted earlier row supports. The recurrence uses only preceding inner coefficients; omitted lower coefficients are certified zero, and a zero finite interval is never treated as a global zero test. Independent residual application is valid through H_j−4. Larger U,T cover arbitrary finite queries.

## Reproduction

Applications reported 3,003 assertion groups in a larger suite, not deposited here. The coordinator independently transcribed the compact core and ran an instrumented copy on nine infinite-series parameter pairs, with f=u^(-1)t^(-2)+sum_(j≥0)u^j t^(-j²)/(1−t/2), loose outer bound −3 and inner bounds −j²−5. All 4,455 coefficient/obstruction assertions passed. This is not a rerun of the full suite or a proof by testing. The published compact source is the same algorithm, with its original smoke-test loop. General finite Laurent-polynomial operator lists and rank three remain implementation objectives.
