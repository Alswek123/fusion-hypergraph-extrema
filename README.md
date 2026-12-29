# Sharp bounds for fusion hypergraphs of non-amorphic association schemes

[Read the paper (PDF)](paper.pdf) · [Markdown version](paper.md) · [Reproducibility checks](#reproducing-the-checks) · [中文摘要](#中文摘要)

**Research preprint, 29 December 2026.** This repository contains a proposed answer to the maximum-edge interpretation of [Yanzhen Xiong's question in §5](https://arxiv.org/pdf/2604.27360#page=10). The paper treats symmetric association schemes. It does not attempt to classify every obstruction maximal under inclusion.

**Follow-up.** The [rStation paper, version 1](https://rstation.ai/problems/math/papers/233/v1) leaves the next distinct size open when $d=2k-1$. The [addendum (PDF)](tie/second-size.pdf) gives a proof for that case. See also the [Markdown text](tie/second-size.md) and [finite checks](tie/README.md). The addendum has not undergone rStation review, independent human review or Lean verification.

**Which triples suffice?** The separate [classification paper](obstructions/paper.pdf) · [Markdown](obstructions/paper.md) · [decision program](obstructions/README.md) treats arbitrary prescribed families. It gives five forms of inclusion-maximal obstructions. For $d\ge6$, as few as $\lceil d/2\rceil$ suitably chosen triples suffice. It also recovers all simultaneous fusions in the connected twin-free case using the triples and at most one pair test. This is new work outside the earlier paper's review and Lean coverage.

**Mixed tests.** The [mixed classification](mixed/paper.pdf) · [Markdown](mixed/paper.md) · [decision program and verification](mixed/README.md) gives the six maximal obstructions for combined pair and triple tests. The paper proves an exact test-count tradeoff and gives a construction on abelian groups of exponent four. These follow-up results are outside the scope of the earlier review and Lean work.

**Simultaneous fusions.** The [symplectic preprint](symplectic/paper.pdf) · [Markdown](symplectic/paper.md) · [examples and checks](symplectic/README.md) shows how much all single mergers can miss. For $N=4^r$, $r\ge2$, on $N+1$ labels, success on $4r+1$ specified partitions forces either amorphicity or exactly one prescribed family of fusions. This gives an inclusion-maximal non-amorphic family. See §9 for nine tests on seventeen labels. This paper has no independent human review or Lean verification.

## Results

For a scheme with $d$ nonidentity relations, $H_k$ consists of the sets of $k$ relations which can be merged while leaving the others separate. A scheme is amorphic when every partition works. Among non-amorphic schemes, three families control the largest sizes for $3\le k\le d-2$.

| Family | Allowed sets | Size |
|---|---|---|
| A | Avoid a specified index | $\binom{d-1}{k}$ |
| B | Take both or neither of a specified pair | $\binom{d-2}{k}+\binom{d-2}{k-2}$ |
| C | Take the pair, or avoid both members and a specified third index | $\binom{d-2}{k-2}+\binom{d-3}{k}$ |

| Range | Maximum | Next distinct value |
|---|---|---|
| $d\ge 2k$ | A | B |
| $d=2k-1$ | A and B tie | [C](tie/second-size.md), with two extra equality types for $k=3$ |
| $d<2k-1$ | B | Larger of A and C, with both allowed at a tie |

For $(d,k)=(5,3)$, the second size is three. The three complementary pairs form a triangle, a star or a path. For all other parameters only the indicated families attain these sizes up to relabeling. For example, when $d=9$ and $k=6$, the maximum is **42**. The next distinct value is **36** from C, while A gives **28**.

* [Theorems 1 and 2](paper.pdf#page=1) give the first extremum, the sharp bound without isolated vertices and the partition rule for B.
* [Theorem 6](paper.pdf#page=11) starts with just the sets through a pair and classifies the possible fusion structures.
* [Theorem 7](paper.pdf#page=13) gives the second value throughout the complementary range.
* [Theorem 8](paper.pdf#page=17) constructs C in every class count $d\ge5$. For sufficiently large $d$ there are exponentially many pairwise nonisomorphic primitive examples with the same eigenmatrices on quadratically many vertices.
* [Corollary 9](paper.pdf#page=21) gives the dual bounds for primitive idempotents.

## Reproducing the checks

Run from the repository root with Python 3.10 or later and assertions enabled. The first three scripts use only the standard library. The fourth uses NumPy and a larger in-memory transform.

~~~sh
python -B checks/seed.py
python -B checks/second.py
python -B checks/examples.py
python -B checks/lift.py
~~~

* [seed.py](checks/seed.py) verifies the finite input to §8.2 with integer arithmetic. It checks both marginal counts, the Walsh spectrum and all 16,777,216 ordered decompositions for the 4,096-point seed. After separating the two axes it checks all 203 partitions of six colors.
* [second.py](checks/second.py) tests the §7 identities and strict inequalities on 28,310 parameter pairs and enumerates deletion incidences in 108 model families.
* [examples.py](checks/examples.py) computes intersection numbers for examples of A and B, enumerates small deletion models and checks the exterior estimates in §4.
* [lift.py](checks/lift.py) reconstructs the seed with different arithmetic. For the first determinant lift, on $4096^2$ points, it compares 50,331,648 character sums and checks all 65 directions. It also tests the partition rule through nine colors. The argument for arbitrary dimension and the isomorphism count in §8 are mathematical proofs.

See [the recorded runs](checks/verification.txt). Finite test ranges are not substitutes for the general proofs.

### Lean coverage

Use Lean 4.19.0 and a matching, prebuilt Mathlib checkout including its dependencies. Supply the actual Lean executable and the Mathlib project directory in place of the two sample paths.

~~~sh
python -B lean/verify.py --lean /path/to/lean-4.19.0/bin/lean --mathlib /path/to/mathlib4
~~~

The [verifier](lean/verify.py) checks source digests, builds in a temporary directory, compiles a client, audits 29 named theorems and replays safe local declarations against imported dependencies. [Recorded output](lean/verification.txt) reports 127 safe declarations and 141 skipped compiler auxiliaries. The allowed axioms are `propext`, `Classical.choice` and `Quot.sound`.

| Entry point | Scope |
|---|---|
| [Marks36.marks_strict](lean/Marks36.lean) | The strict counting branch in §3.5 under the combinatorial hypotheses on marks and admissible choices |
| [F36Glue.glue_univ](lean/F36Glue.lean) | The gluing step in §4.3 assuming every deletion has one of the two local models |

The source names retain their development revision numbers. Neither module derives the combinatorial hypotheses from association schemes. **There is no end-to-end Lean proof of the paper.**

## 中文摘要

在一个有 $d$ 个非恒等关系的对称结合方案里，每次只合并其中 $k$ 个关系，其余保持不变。如果并非所有分划都能融合，最多有多少种这样的合并方法？

原稿与[补篇](tie/second-size.pdf)合起来，给出 $3\le k\le d-2$ 时的最大值、次大值和等号构型。补篇处理 $d=2k-1$ 时两种最大构型并列的情形。此时次大值由 C 达到，$k\ge4$ 时构型在重标号意义下唯一。补篇尚未经过 rStation 评审、独立人工审阅或 Lean 验证。例如 $d=9,k=6$ 时，最多有 42 种。排除最大构型后，次大值是 36，达到它的构型允许选中指定的一对，或同时避开这对和指定的第三个关系。

第 8 节给出了第三类构型的显式构造。第 9 节给出了本原幂等元的对偶结论。本文回答原问题按边数取极值的版本。[后续独立稿](obstructions/paper.pdf)进一步给出按包含关系极大的五类障碍，并附[判定程序](obstructions/README.md)。当 $d\ge6$ 时，适当选择 $\lceil d/2\rceil$ 个三元组就足够，且不能更少。这份新稿尚未经过独立人工审阅或 Lean 验证。

## Research disclosure

Alswek directed the research. OpenAI Codex and collaborating AI agents developed the arguments, implemented the calculations and partial formalizations, carried out internal checks and wrote the manuscript. This preprint has not had independent human review. The repository makes no claim of peer review or priority.

[SHA-256 checksums](SHA256SUMS) cover the paper, sources, verification records and this guide.
