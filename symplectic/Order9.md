# A sharp order bound from one relation graph

Addendum to [Single mergers and a maximal family of fusion partitions](paper.md), §4.4. Research preprint, 29 December 2026. Research direction by Alswek. Argument and writing by OpenAI Codex. No independent human review or formal verification is claimed.

## Statement

Let $N=4^r$ with $r\ge2$. Consider a primitive symmetric association scheme in the non-amorphic alternative of Theorem 2 of the paper. The labels are the $N$ ordinary labels and $\Omega$.

**Proposition.** If even one ordinary relation graph is isomorphic to a Cayley graph on a finite group with a conjugation-invariant connection set, the scheme has at least $16N^2$ points. Equality is attainable with all the graphs on the same abelian group.

Only the graph of that one relation needs this symmetry. The other relations need not be preserved by the group. Here conjugation invariance means the connection set is a union of conjugacy classes. A regular group action on its own does not imply this condition.

## The parity graph

Use the notation of §4.4, so $c=nN$, the order is $c^2$, the valency of an ordinary relation is $a(c-1)$, and all these parameters are integers. Let $S$ be the adjacency matrix of the union of the ordinary relations, and let $A$ denote any one of their adjacency matrices. For distinct points, the entry of $A^2$ is

* $a^2-3a+n$ on the chosen relation,
* $a^2-a+n$ on every other ordinary relation,
* $a^2-a$ on $\Omega$.

Thus for odd $n$, the graph $S$ is recovered from $A$ by joining distinct vertices with an odd number of common neighbours. In particular every edge of $A$ belongs to this parity graph.

**Lemma.** Suppose $n$ is odd and identify the vertices of $A$ with a group $G$ as in the proposition, with inverse-closed connection set $D$. Every subgroup of $G$ of two-power order is independent in $S$.

**Proof.** Left translations preserve $A$, hence also $S$. Suppose the identity is joined in $S$ to a nonidentity element $z$ of two-power order. Choose such a $z$ of largest order. The set

$$
 T_z=\{x\in D:x^{-1}z\in D\}
$$

counts common neighbours in $A$, so has odd cardinality. The map $f(x)=x^{-1}z$ sends $T_z$ into itself because $f^2(x)=z^{-1}xz$ and $D$ is invariant under conjugation. It is injective, and its order on $T_z$ divides twice the order of $z$. Its cycles therefore have lengths that are powers of two. Odd cardinality forces a fixed point $x$. But $x^2=z$, so the order of $x$ is twice that of $z$. As $x\in D$, the identity is joined to $x$ in $S$, contradicting maximality. Taking differences inside a subgroup proves the lemma.

## The spectral contradiction

The only primitive order below $16N^2$ allowed by §4.4 is $9N^2$, with $(n,a)=(3,2)$ or $(-3,-2)$. A Sylow two-subgroup then has order $N^2$. The lemma makes this a lower bound for the independence number of $S$.

On the other hand, summing the ordinary columns of the eigenmatrix in §4.4 gives the degree $k=Na(c-1)$ and the restricted eigenvalues $c-Na$ and $-Na$. If the smallest is $-t$, an independent set of size $b$ has

$$
 0\ge k b^2/c^2 - t(b-b^2/c^2),\qquad b\le c^2t/(k+t).
$$

Indeed decompose its indicator into the constant component and its orthogonal complement in the adjacency quadratic form. Substitution gives

| $(n,a)$ | Degree | Smallest eigenvalue | Upper bound on $b$ |
|---|---|---|---|
| $(3,2)$ | $2N(3N-1)$ | $-2N$ | $3N$ |
| $(-3,-2)$ | $2N(3N+1)$ | $-N$ | $3N^2/(2N+1)$ |

Both bounds are strictly below $N^2$. This excludes both possibilities. The translation construction in §2 gives equality at $16N^2$, as required.

For example, when $N=16$ the subgroup would have size $256$, whereas the integer bounds are $48$ and $23$, respectively.

The general existence question at $9N^2$ is still open here. Any such realization must avoid the stated symmetry on **every** ordinary graph. Even without a group model, a fixed-point-free involution preserving any one ordinary graph must send every point to an $\Omega$ neighbour. Otherwise it acts on an odd set of common neighbours of two interchanged points and has a fixed point.
