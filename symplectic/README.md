# Single mergers and a maximal family of fusion partitions

[Preprint (PDF)](paper.pdf) · [Markdown](paper.md) · [Nine tests on seventeen labels](paper.md#9-a-concrete-test-list-on-seventeen-labels)

## What can the tests tell us?

A single merger groups one set of relations and leaves the rest separate. Even the complete list of single mergers can miss information that becomes visible when several blocks are merged simultaneously.

For $N=4^r$ with $r\ge2$, we construct a primitive symmetric association scheme on $16N^2$ points with $N+1$ nonidentity relations. All permutations of the $N$ ordinary labels preserve the single-merger answers. In contrast, the first nontrivial simultaneous fusions recover the affine symplectic geometry of the labels. At $N=16$ this gives 1,816,214,400 different labelled lists by relabelling one example. They are mutually isomorphic.

**Rigidity.** For any symmetric scheme on the same labels, if all $4r+1$ prescribed partitions are fusions, then either every partition is a fusion or the entire family agrees exactly with the example. This proves maximality under inclusion among non-amorphic fusion families. After these successes, one pair test distinguishes the two possibilities. The theorem makes no such prediction when a prescribed test fails. The lower bound of $r$ independent directions concerns tests of the specified form only.

**Thresholds.** Loss is the number of labels minus the number of blocks. The paper classifies all fusions through loss $N/2$. The minimum positive loss is $N/4$. The minimum when the extra label must be merged is $\lceil 3N/5\rceil$.

**[Order addendum](Order9.md).** If even one ordinary relation graph has a Cayley representation with a conjugation-invariant connection set, the minimum primitive order is exactly $16N^2$. Whether $9N^2$ is attainable in general remains open here.

## Reproduce the finite checks

Run from this directory with Python 3.10 or later and NumPy. The recorded outputs used Python 3.12 and NumPy 2.2.6. Keep assertions enabled.

~~~sh
python -B rigidity.py --show 2
python -B rigidity.py
python -B realize.py
python -B small.py
python -B omega.py
~~~

The first command prints the example in §9. For the other commands the expected outputs are [rigidity.txt](rigidity.txt), [realize.txt](realize.txt), [small.txt](small.txt) and [omega.txt](omega.txt).

| Program | Scope |
|---|---|
| [rigidity.py](rigidity.py) | Tests the specified partitions by integer sums and enumerates weight signs compatible with a character on $J$ for $r=2,3,4,5$. Checks formal product parameters for $r=2,3$. |
| [realize.py](realize.py) | Builds connection sets directly and checks 34,357,248 character sums over twelve choices at $q=8,16$. |
| [small.py](small.py) | Finds 996 partitions including the identity at $N=16$ through loss eight, using the reductions in §8. |
| [omega.py](omega.py) | Checks 65,536 complements, 120 optimum partitions involving the extra label at $N=16$, and recursive examples through $N=1024$. |

The programs check finite instances. The general arguments are in the paper. The construction uses the character identities from the [mixed-tests paper](../mixed/paper.md).

Research preprint, 29 December 2026. Research direction by Alswek. Proofs, computations and writing by OpenAI Codex and collaborating AI agents. This paper has no independent human review or Lean verification. Reviews or formal checks of earlier work in this repository do not cover this paper.
