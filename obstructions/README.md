# Which triples force an association scheme to be amorphic?

[Paper (PDF)](paper.pdf) · [Markdown](paper.md) · [Recorded checks](verification.txt)

This is a separate research preprint. Our [earlier paper](https://rstation.ai/problems/math/papers/233/v1) counts the most triples possible without amorphicity. Here the input can be **any** family of triples. We prove a criterion for whether those triples force amorphicity, including small families far below the maximum size.

## A six-vertex example

For six nonidentity relations it suffices to know that 123, 345 and 561 each fuse separately. This is the smallest possible number of tests in that case. For any $d\ge6$ the corresponding minimum is $\lceil d/2\rceil$ if the triples are chosen appropriately. Theorem 2 also characterizes every successful choice at that size.

## Run the decision procedure

From this directory, with Python 3.10 or newer and no external dependencies, give the number of nonidentity relations followed by comma-separated triples. Use labels from 1 through $d$ with $d\ge5$.

~~~sh
python -B decide.py 6 1,2,3 3,4,5 5,6,1
python -B decide.py 8 1,2,3 1,2,4 1,3,4 2,3,4 4,5,6 5,6,7 6,7,8
~~~

The first input forces amorphicity. The second fits type D. A negative answer returns an order encoding a non-amorphic example that contains the input. It need not realize exactly the input. The encoding is as follows.

| Code | Family in the returned order |
|---|---|
| A | Omit the first vertex |
| B | Use both or neither of the first two vertices |
| P | Take consecutive triples |
| D | Take all triples on positions 1 to 4 and the consecutive triples on positions 4 through $d$ |
| E | Take all triples internal to either side of the given split |

The function **witness** in [decide.py](decide.py) checks a negative certificate by direct membership. Section 8 proves the algorithm for general inputs.

## Reproduce the finite checks

Keep assertions enabled. Run from this directory.

~~~sh
python -B families.py
python -B schemes.py
~~~

* [families.py](families.py) enumerates all labelled members of the five proposed types for $5\le d\le8$. It checks their counts, incomparability and every one-edge extension. It compares the decision procedure with direct containment in that list on every nonempty input up to the claimed minimum forcing size, for 457,876 inputs in total. This calculation tests consequences of the theorem and does not search all association schemes.
* [schemes.py](schemes.py) counts two-step paths of each ordered pair of colors for every ordered point pair. It tests the resulting structure constants for constancy within merged blocks. This checks instances of all five types. The 64-point B test uses the earlier project's [example](../checks/examples.py). For the eight-class path, three examples with an attached four-set, and their three reversed products, it tests every one of the 4,140 partitions per scheme. It compares each forward partition with the predicted rule and checks the total counts and triple families on the reversed products. These 28,980 tests are separate from the set-family enumeration.

For eight classes, a doubled rectangular grid and a doubled square grid with the same number of subsequent doublings give the same six triples, but admit 112 and 128 fusion partitions respectively. One additional pair test distinguishes the two cases.

## Status and provenance

Alswek directed the research. OpenAI Codex and collaborating AI agents developed the arguments, wrote and tested the programs and prepared the paper. This manuscript has not received independent human review or a Lean verification. The verification files in the earlier paper's Lean directory do not cover the present results.
