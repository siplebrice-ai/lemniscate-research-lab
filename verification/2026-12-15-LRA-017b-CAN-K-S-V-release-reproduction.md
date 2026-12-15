# Independent reproduction of the rational-limit Laurent section
2026-12-15 | LRA-017b-CAN-K-S-V | Evidence: independent execution of pinned release and additional exact-rational fixture; not a general proof or external review.

## Scope and dependencies
Scalar T=sum a_i(t) E^i, E=t d/dt, rational-limit fast Cauchy coefficient names, known order bound N and exact K=nullity(T)+N-deg P. No arbitrary-real canonicalization, canonical discrete support bound or uniform precision-cost claim.

Pinned source files:
- [Core](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/c4b1660e19947e35cbf4652270e69169dd619563/experiments/2026-12-15-LRA-017b-cauchy-section.py), 7276 bytes, Git blob 5f70a2e683fe4eafb96a4f3c5c9e5e9617796cf7, SHA256 43f2c09d5dd2eba597bc1bf891e45ad8bae73bc60b81d9937cc0f6361a5b75fd.
- [Release audit](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/3bf2b8625ff78acbf581df0ec949d4f20c9b695f/experiments/2026-12-15-LRA-017b-CAN-K-S-release-audit.py), 6005 bytes, Git blob 92e07b9490dae368e48f8402c194fc445d9f4d12, SHA256 d67af5ad8c4a9fa21e81687be0b9170edbbee31542368f432d219ecba470a3b4.

Both exact sources were fetched via the GitHub contents interface, transcribed to local files and byte-verified by Git blob and SHA256 hashes before executing the unmodified release audit. With files in the same directory run:
    python 2026-12-15-LRA-017b-CAN-K-S-release-audit.py

Observed result: PASS {'exact containment': 302, 'diameter': 302, 'same certificate': 12, 'same canonical interval': 132, 'nested checks': 18, 'remote certificate': 18, 'remote root': 6, 'boundary correct': 8, 'boundary reading': 8} assertions 788 nested cases 18.
The 18 nested cases are already included in the 788 assertions. Remote resonances at -513, -2199023255553 and -2535301200456458802993406410753 were tested in both present and absent branches.

## Disjoint diagonal test
For T=cE, c a nonzero rational, N=K=1. With g=(7/5)t^(-3)-2/7+(11/13)t^2, the selected section has Sg_n=g_n/(cn) for n≠0, Sg_0=0, and Qg=Rg=-2/7. The proof is termwise diagonal inversion. Let beta=1-1/sqrt(2); bracket beta with L+4 dyadic bisections, L=20,80, and c=1+lo/16 or 1+hi/16. The two coefficient names return their common midpoint through precision L and exact c thereafter. Their error is at most 2^(-L-9), hence both are valid. At output precision four the canonical coefficient is respectively 1 or 17/16, and the algorithm must inspect precision above L. For each c test all lower bounds ell=-3,-5,-12, all forcing approximation biases -1,0,+1 times 2^(-p), coefficients n=-13,-4,-3,-1,0,1,2,4 and S,Q,R at precision nine. A name rejects any query below ell. Check containment and diameter <=2/2^9. 

Re-executed this fixture independently from the exact sources: 1728 containment/diameter assertions plus eight canonical-boundary assertions passed, 1736 total. Maximum coefficient precision observed for L=20: 29 and 31; L=80: 90 and 89. All four certificates were (b,r,rows,cols,bits)=(0,1,(),(),4).

Combined independently executed checks: 2524, no failures. These are bounded tests, not proofs of termination for every input. The irrational rounding cut has no uniform precision bound because rational limits can approach the cut arbitrarily closely. Effective zero-dimensionality is established prior art (Kenny, 2015, https://doi.org/10.2168/LMCS-11(1:11)2015); no originality claim for rounding, root counting, generalized inverses or the abstract computational tools.
