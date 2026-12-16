# Natural collision normalizers need not commute

2026-12-16 | LRA-034-P2-N3-ORDER56. Evidence: explicit counterexample and general elementary proof, independently reconstructed and checked on all 512 binary arrays of the displayed shape. No external review or originality claim. This concerns the choice of normalizing isomorphism, not existence of a normal form or of simultaneous roots.

## Construction

Use two colors of finite pointed sets X,Y. Let E(X,Y) be the real arrays indexed by pairs (a,b), where a and b are unordered size-two multisets of nonanchor labels of X and Y respectively; repetitions are permitted. A pointed map acts contravariantly by substitution of the two pairs and gives zero if either image hits the anchor. The functor vanishes on the all-anchor object and is finite dimensional objectwise.

For a fixed column b, define R to fix repeated rows ii and replace each distinct row ij by

    (RA)_(ij,b) = A_(ij,b) - median(0,A_(ii,b),A_(jj,b)).

Define C by the transposed prescription in the other color. These maps are odd, positively homogeneous, finite PL triangular homeomorphisms: their inverses add the same median because the repeated coordinates have not changed.

R intertwines the original pullbacks with the pullbacks that additionally vanish when distinct labels in the first color collide. If the pair remains distinct, substitution commutes with the formula. If it collapses to a single nonanchor, the three input entries coincide, and median(0,x,x)=x cancels the full coordinate. If it hits the anchor, the distinct-pair entry and at least one repeated entry vanish, and median(0,0,x)=0. Repeated coordinates remain unchanged. The second-color substitution selects entire columns or zero columns; hence it commutes with R even if second-color collisions have already been set to zero. The transposed argument establishes the claim for C. Consequently C∘R and R∘C are both natural PL isomorphisms to the same doubly collision-zero functor.

## Counterexample

On two nonanchor labels per color, order the pairs as 11,22,12. Take

    A = [[0,0,1],[1,1,1],[0,0,0]].

Direct application gives

    C(R(A)) = [[0,0,1],[1,1,0],[0,0,-1]],
    R(C(A)) = [[0,0,1],[1,1,0],[0,0, 0]].

Thus separate valid normalizations are not necessarily commuting operations. This does not contradict simultaneous commuting fractional roots obtained by conjugating an already commuting linear family by ONE chosen common natural isomorphism.

## Independent exact reproduction

Python 3, standard library:

```python
from itertools import product

def R(a):
    b = [list(r) for r in a]
    for j in range(3):
        b[2][j] -= sorted([0,a[0][j],a[1][j]])[1]
    return tuple(map(tuple,b))

def C(a):
    return tuple(zip(*R(tuple(zip(*a)))))

a = ((0,0,1),(1,1,1),(0,0,0))
assert C(R(a)) == ((0,0,1),(1,1,0),(0,0,-1))
assert R(C(a)) == ((0,0,1),(1,1,0),(0,0,0))
noncommuting = 0
for bits in product((0,1),repeat=9):
    a = tuple(tuple(bits[3*i:3*i+3]) for i in range(3))
    noncommuting += C(R(a)) != R(C(a))
assert noncommuting == 96
print("512 binary arrays; 96 noncommuting")
```

Independent enumeration gave 96 noncommuting cases out of 512. The example and proof, rather than the finite enumeration, establish the counterexample. The test does not classify all normalizers.

## Dependencies and scope

See [P2 v0.7](../geometry/2026-12-15-LRA-034-natural-fractional-inversion-v0.7.md) and [the general naturality proof](../geometry/2026-12-16-LRA-034-P2-N3-REF55-naturality-induction.md). Cross-effect decompositions and piecewise-linear interpolation are established methods; see Pirashvili, *Dold-Kan type theorem for Gamma-groups*, DOI 10.1007/s002080000120. No claim that this median example or nonuniqueness is new in the literature. Its purpose is to exclude an invalid shortcut when using the existing normalization theorem.
