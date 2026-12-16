# Reserved-annulus finite regression

2026-12-16 | LRA-032c-P3-N3-MAP58. Companion to [scalar sharp support v0.7](../foundations/2026-12-16-LRA-032c-P3-N3-REL57-scalar-sharp-support-v0.7.md) and [ERR58](../manuscript/2026-12-16-LRA-038-N3-ERR58-post-release-errata.md). Evidence: cross-track exact finite execution, 6,544 assertions reported; coordinator verified repository content, not a fresh execution. No originality claim.

The fixture takes P=(z-1/2)^2(z-2), degree 3 padded to N=4, and tests two alternating rational coefficient error sequences, nonmonotone precision requests, rejection of a boundary root at radius 1/2, exact rational polygon winding counts and nonzero tests. The operator P(E)+t(E^4+1/2) has one integer resonance at 2, and its homogeneous Laurent kernel has dimension one by the triangular recurrence. Counts in the finite gate simulation are obtained from the known factorization, not from a dynamic connection to the certificate procedure. It enumerates false-integer exclusion orders over four radius paths; deletions of false inserted labels are grouped at batch end. It does not test every interleaving or the unbounded scheduler end to end.

Run with Python 3 (standard library, tested by the independent reproducer under 3.13.5), assertions enabled:

    python -B 2026-12-16-LRA-032c-P3-N3-MAP58-reserved-annulus-fixture.py > actual.stdout
    diff 2026-12-16-LRA-032c-P3-N3-MAP58-reserved-annulus-fixture.stdout actual.stdout

Expected output: columns are error phase, radius, root count with multiplicity, mesh segments per side; final line reports 6544 assertions.

Worker-reproduced SHA256 (LF, UTF-8):
- source: 303e4bf86b70fe2e5dccb065d59c4324916ced29314a5a696cd7339283516d62
- expected stdout: 3b7568ab1acfe51eb41734fa08d7b5bfcecb3b508e56ab07faf27e16ecc5de0c

Provenance: lab fixture originally developed in REL56-A and independently transcribed and run in POST57; MAP58 packages the transcription unchanged. The original source author's byte digest is unavailable, so no original-byte identity claim. No third-party code incorporated or new license granted. Li and Paulson, [Evaluating Winding Numbers and Counting Complex Roots Through Cauchy Indices in Isabelle/HOL](https://doi.org/10.1007/s10817-019-09521-3), JAR 64 (2020), 331–360, establish certified root-counting methods; this fixture is not Isabelle-verified and uses rational mesh/polygon winding instead.
