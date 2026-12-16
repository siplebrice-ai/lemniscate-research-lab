# Exact scheduler reproduction and duplicate-radius starvation

LRA-032c-Q5-EXEC-F-R49 | 2026-12-15. Evidence: independent process reproduction of exact public source; finite regression and direct scheduler counterexample. No originality or external peer-review claim.

## Reproduction

Python 3, standard library, assertions enabled, each script run as a fresh process with python -B. Retrieve the following public files; save under the specified local filenames with exact LF bytes. Independently recovered source was checked against both Git blob IDs and SHA-256 before execution. All three stdout SHA-256 values matched the existing reference outputs.

| Public file | Local filename | Git blob | Assertions passed |
|---|---|---|---:|
| [Base](../experiments/2026-12-15-LRA-032c-Q5-EXEC-streaming-prefix.py) | lra032c_C_Q5_exec.py | a1464623b84e0c430073189a607db284fc281a52 | 927 |
| [Stale-ready](../experiments/2026-12-15-LRA-032c-Q5-EXEC-F-stale-ready.py) | lra032c_C_Q5_exec_f.py | f97828a1769f92616f7ca1c23b78237ee1ebd06f | 995 |
| [Cleanup](../experiments/2026-12-15-LRA-032c-Q5-EXEC-F-R-cleanup.py) | lra032c_C_Q5_exec_fr.py | f6f7fde2711b889dc729a60200c4976b729aa29c | 21 |

Source SHA-256 in table order:
- 823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d
- 7afe21f77884699284e7ffb992911b78474d7c5a7b32aa15f04eb93155b5cee3
- c57c3dde3b4294508b062be75f6477581a451e2e47e003ad48c1bb3fd4f114b7

Stdout SHA-256 in the same order:
- 5216bbb7bd4a17330adecedfdb3f026a2ba3e199f8312a62ba0a8a1c982613ef
- af0be48449b0439bac540cfdaf74abbd4187c058c87f279d69298c6713820ea7
- 9e74d3b1c991741f83b12533a9caa0237c97e321798221208ea3e09da3ff4e5c

Thus 1,943 assertions passed. The [earlier cleanup proof](2026-12-15-LRA-032c-Q5-EXEC-F-R-cleanup-equivalence.md), blob d53e00f9b8b4ecb139476964fbfe0b3dac2469f2, remains unchanged. Its independent-execution-pending status is superseded by this reproduction. That proof does not require ascending or distinct launch radii: couple both deterministic schedulers, keeping equal non-ready state and equal eligible ready entries. Each launch/overwrite and running step is identical; minimum eligible ready selection ignores the purged keys; commitment only shrinks eligibility. This reasoning presumes the same deterministic oracle and no timing/memory-dependent scheduling.

## Counterexample: repeated launch resets progress

For P(z)=z-1 with N=1, use the unbiased Cauchy name and launch spacing one. With radius 3/2 launched once, the certified square is selected at tick 57 and root 1 inserted at tick 61. With the same radius launched at every tick for 100 ticks, no certificate or event occurs. The program overwrites jobs[R] before advancing the old generator; each new generator yields at least once before returning, so endless repeats starve the certification. This is a defect in an unrestricted infinite generalization, not in the stated bounded fixture or the mathematical fair-search theorem.

Reproduce the following nine assertions using the exact base above:

```python
from fractions import Fraction as F
import inspect
import lra032c_C_Q5_exec as b
s=inspect.getsource(b.compile_prefix)
n='                previous,count,pending=R,c,None\n'
assert s.count(n)==1
p=n+'''                for obsolete in list(ready):
                    if obsolete < previous+1:
                        del ready[obsolete]
'''
ns=dict(vars(b));exec(compile(s.replace(n,p),'<clean>','exec'),ns)
for rs in [(F(3,2),),(F(3,2),)*100,(F(7,2),F(3,2),F(5,2),F(7,2))]:
    def run(fn):
        name=b.fixture_name([-1,1],1,0);q=[]
        def traced(p):
            q.append(p);return name(p)
        return fn(traced,1,rs,100,1),q
    a,qa=run(b.compile_prefix);c,qc=run(ns['compile_prefix'])
    assert a==c
    assert qa==qc
    assert sorted(a[2].values())==([] if len(rs)==100 else [1])
    print(len(rs),[(t,str(r)) for t,r,*_ in a[1]],a[0])
```

Observed output:
```
1 [(57, '3/2')] [(61, 'I', 1, 1)]
100 [] []
4 [(46, '5/2'), (68, '7/2')] [(57, 'I', 1, 1)]
```

A sufficient abstract scheduling repair is to enumerate positive half-integer radii once each, dovetail nonobsolete cooperative searches with old-candidate tests, and avoid restarting live certification jobs. For a nonzero finite-degree polynomial only finitely many square boundaries contain a root. If commitments stopped at some finite radius, a larger eligible root-free square would eventually certify by fair search. Its finite pending integer batch must eventually reduce to at most the certified annular multiplicity because false integers are semidecidably nonzero and true integers cannot exceed that budget. Hence a further commitment occurs, contradiction. Thus committed radii are unbounded in the ideal fair construction. This is a proof-level scheduling condition, not an implementation of an infinite optimizer, finite stopping rule, or bounded memory guarantee. The bounded public source is unchanged.

Root counting by argument principle is established mathematics: Li and Paulson, JAR 64 (2020), 331–360, [DOI](https://doi.org/10.1007/s10817-019-09521-3). The finite scheduler counterexample and replay concern implementation correctness, not a new Weihrauch degree.
