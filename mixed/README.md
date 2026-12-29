# Mixed fusion tests and a characteristic-four construction

[Read the 9-page paper](paper.pdf) · [Markdown version](paper.md) · [Pure triple companion](../obstructions/README.md)

**Research preprint, 29 December 2026.** Alswek directed the research. OpenAI Codex and collaborating AI agents developed the argument and wrote the manuscript and programs. The companion's weighted-space argument is used in §2. These results have no independent human review, full Lean verification or rStation decision at the time of this release.

## What is proved

For a symmetric association scheme with $d\ge5$ nonidentity relations, the paper gives six maximal lists of pair and triple tests that can all succeed without forcing every partition to work. A supplied list forces amorphicity exactly when none of these six templates contains it after relabelling. Tests are individual mergers. The theorem allows the order of the underlying point set to vary.

With $p$ pair tests and $t$ triple tests one can force on at most $p+2t+1$ labels. This bound is attained for $p\ge4$ and for $(p,t)=(3,1)$. Otherwise the largest attainable order is one smaller. A value below five means there is no qualifying list in the stated range.

Section 3 constructs the sixth type needed beyond the cases inherited from the triples problem. A signed difference on one color has its Fourier support in a different frequency color. The carry in the abelian group of exponent four makes the sign identity work. Theorem 4 gives a criterion for multiple simultaneous splits. The underlying unsplit packing parameters were known.

## Decide a list

Use Python 3.10 or newer. Count only the nonidentity relations and label them from 1 to $d$. Give each test as two or three comma-separated labels. The two examples print YES and NO respectively.

~~~text
python -B decide.py 6 1,2,3 1,4 2,5 3,6
python -B decide.py 8 1,2,3 1,4 2,5 3,6,7 7,8
~~~

NO comes with a covering template from Theorem 1. A records the omitted label, B the twin pair and P a full order. C lists the fixed pair first, then the third special label. D gives the three interior labels and a path starting at the attachment. E gives the two parts. A certificate concerns containment and need not have exactly the supplied test list.

## Reproducing the checks

Run in this directory with assertions enabled. Only the last program needs NumPy. The recorded run used Python 3.12 and NumPy 2.2.6. See [verification.txt](verification.txt) for the expected output.

~~~text
python -B templates.py
python -B direct.py
python -B spectra.py
~~~

* The enumeration script generates 273,641 labelled maximal templates at orders five through nine. For each type up to relabelling it checks all possible containing templates at the same order. It checks the extremal witnesses, one-test extensions, relabelled sublists and deterministic random inputs. It is a finite check of consequences of the classification.
* The direct calculation tests all ordered pairs of 256 points by counting intermediate vertices, then tests all 307 set partitions across three examples. The five-class examples keep the axis separate or group it with an ordinary color.
* The spectral calculation uses exact integer transforms on base-four digits. It tests all trace-one parameters and 1,000 signed contrasts over fields of orders 4, 8 and 16, accounting for 59,115,520 signed values. It also tests all unsplit sums. In the notation of (1) its determinant convention is the conjugate character for a ring-trace refinement. All tested sums are real by symmetry.

No finite run substitutes for the all-order proof. The paper uses statements about fusions of symmetric association schemes. It does not classify every exact list below the maximal ones or claim uniqueness of the underlying schemes.
