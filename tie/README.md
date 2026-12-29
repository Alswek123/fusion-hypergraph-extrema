# The second size at $d=2k-1$

[PDF](second-size.pdf) · [Markdown](second-size.md) · [Earlier paper, rStation math_233 v1](https://rstation.ai/problems/math/papers/233/v1)

The earlier paper establishes the maximum and its two equality families on this line. The addendum treats the next **distinct** value. It uses the weighted difference-space argument and examples of the earlier paper. The addendum is a separate research preprint. Its verification to date consists of mathematical checks by Codex agents and the finite tests below. It has no independent human review or Lean verification.

For $d=9,k=5$, for example, the maximum is 56. Excluding the two maximizing families leaves at most 41 fusing sets. Equality specifies a pair and one further point. All sets containing the pair and all sets avoiding the three points work, and these are the only sets that work.

## Reproducing the checks

Run from this directory with Python 3.10 or later, assertions enabled. The scripts use only the standard library.

~~~sh
python -B arithmetic.py
python -B seven.py
python -B examples.py
~~~

* [arithmetic.py](arithmetic.py) tests the binomial identities and estimates through $t=400$. It maximizes the small-component bound over all multisets of allowable orders through $t=100$ by dynamic programming. It checks the disjoint matching and both equality implications in (5) for $3\le t\le9$.
* [seven.py](seven.py) enumerates all 29,295 intersecting 11-subfamilies of triples on seven labelled points. A common point gives 11 edges on the other six vertices, so at least five vertices have degree at least two. Intersections force a high-degree vertex in $J$ and §3 forces all 15 triples through it. Otherwise repeated pairs must be feasible and singleton intersections force binary vertices. A triangle of forced pairs on binary vertices forces the whole connected binary component to be a clique. A forced clique of size at least four must include every binary vertex and cannot have any neighbor outside the clique, by the two-singleton argument of §2.1. The program applies these implications before checking for forced disjoint triples. This checks a necessary condition on set families, without enumerating schemes.
* [examples.py](examples.py) counts two-step paths by color for every ordered point pair of the 24-point star, 32-point path and dual star witness. It tests all ten single-triple mergers for the first two, checks all proposed eigenrows against the multiplication constants and computes the dual tables over the rationals. The triangle example is supplied by [the original construction](../paper.md) and its [checks](../checks/seed.py).

[Recorded output](verification.txt). The tests are independent of the general counting argument. They do not establish the unrestricted theorem by enumeration.

Research direction by Alswek. Mathematical development, programs, checks and writing by OpenAI Codex and collaborating AI agents.
