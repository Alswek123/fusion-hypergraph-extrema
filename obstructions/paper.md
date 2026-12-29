# Which triples force an association scheme to be amorphic?

Research preprint, 29 December 2026. Research direction by Alswek. Proofs, code and writing by OpenAI Codex and collaborating AI agents. No independent human review or formal verification is claimed.

## Abstract

We classify the inclusion-maximal families of triples that can all fuse in a non-amorphic symmetric association scheme. For $d\ge5$ nonidentity relations there are five forms, two of which first occur at $d=8$. The classification gives a criterion for an arbitrary prescribed family, including both the sparse and the dense cases. For $d\ge6$ the minimum number of suitably chosen triples that force amorphicity is $\lceil d/2\rceil$. At that size it suffices and is necessary to be connected and to separate the vertices. For a connected separating hypergraph of all fusing triples, the triples and at most one additional pair test determine every simultaneous fusion. The same results hold for triples of nonprincipal primitive idempotents.

## 1. The two extremal questions

Let $[d]$ index the nonidentity relations of a symmetric association scheme. A triple fuses if merging its three relations and leaving the others separate gives an association scheme. A scheme is amorphic if every partition of the nonidentity relations works. Write $H$ for the hypergraph of all fusing triples. Here a symmetric association scheme means a partition into nonempty symmetric relations including the diagonal, whose adjacency matrices span a multiplication-closed space. A prescribed triple family $\mathcal D$ **forces** amorphicity if every such scheme with $\mathcal D\subseteq H$ is amorphic. We allow the underlying point set to vary. All containment statements below concern the same $d$ labels, up to relabelling.

Xiong [1, §5] asks about extremal hypergraphs for this implication after showing that two spanning sunflowers with distinct cores suffice. Our earlier work [4] treats the maximum number of edges. Here we order the obstructions by inclusion. This also gives the opposite extremum, the fewest tests one can choose to force the conclusion.

Write $K^{(3)}_s$ for all triples on an $s$-set, and $P_s$ for the triples $\{i,i+1,i+2\}$ in a linear order of $s$ vertices. Call two vertices twins if they occur in precisely the same edges. Connectivity means connectivity of the graph joining any two vertices that share a triple, with isolated vertices counted.

**Theorem 1.** For $d\ge5$, a family $\mathcal D$ fails to force amorphicity exactly when it is contained in one of the following families.

| Type | Triple family | Range | Size |
|---|---|---|---|
| A | All triples avoiding one vertex | $d\ge5$ | $\binom{d-1}3$ |
| B | All triples using both or neither of a fixed pair | $d\ge5$ | $\binom{d-2}3+d-2$ |
| P | The consecutive triples $P_d$ | $d\ge5$ | $d-2$ |
| D | $K^{(3)}_4$ and $P_{d-3}$ with one common vertex, an endpoint of the path | $d\ge8$ | $d-1$ |
| E | Two disjoint complete triple systems of orders $a,b$ | $a+b=d,\ a,b\ge4$ | $\binom a3+\binom b3$ |

Every listed family occurs as the full hypergraph of a non-amorphic scheme. The list is irredundant, apart from exchanging $a,b$. These are exactly the inclusion-maximal obstructions. The same holds on the idempotent side.

**Theorem 2.** For $d\ge6$ the smallest forcing family has $\lceil d/2\rceil$ edges. Among families of this size, forcing is equivalent to connectivity and absence of twins. The smallest size for $d=5$ is four. For every $d\ge5$, a linear triple family, meaning any two triples meet in at most one point, forces amorphicity exactly when it is connected and has no twins.

For example on six vertices the three triples $123,345,561$ suffice. On eight vertices a connected separating family of four triples already suffices, whereas all seven triples of D can coexist in a non-amorphic scheme.

## 2. Weighted difference spaces

We give the linear algebra to make the structural proof independent of the earlier bounds. Coordinates on the two sides index relations and nonprincipal common eigenspaces. For a set $S$ let $L(S)$ denote the vectors supported there with sum zero. Write $ij$ for the pair $\{i,j\}$ when unambiguous. A root is $e_i-e_j$ with $i\ne j$. A partition space is the span of roots, equivalently a direct sum of $L(B)$ over the blocks of a partition, including singleton blocks. To see this, take the components of the generating graph. A root belongs precisely when its two coordinates lie in one block. Setting certain coordinates to zero preserves the partition-space property by deleting the coordinates from the blocks.

Let $P$ here denote the first eigenmatrix with the principal row and the identity column deleted. Let $v$ be the number of points, $k_i$ the valencies and $m_r$ the nonprincipal multiplicities. Use inner products with diagonal entries $1/k_i$ and $1/m_r$, respectively. The map $u\mapsto uP$ sends the row difference space onto the relation difference space by a similarity. Indeed the row sums are $-1$ and

$$
 P\operatorname{diag}(1/k_i)P^{\mathsf T}
 =v\operatorname{diag}(1/m_r)-J,
$$

where $J$ is the all-ones matrix. This follows by inverting the trace orthogonality identity for the full eigenmatrix $P_0$,

$$
 P_0^{\mathsf T}\operatorname{diag}(1,m_r)P_0
 =v\operatorname{diag}(1,k_i),
$$

and removing the identity contribution. Trace orthogonality follows by taking the traces of products of the adjacency matrices. Let $\Psi$ be the inverse on difference spaces, up to a nonzero common factor. Put

$$
 W(S)=\Psi L(S),\qquad
 \langle\Psi u,\Psi w\rangle_m=\tau\langle u,w\rangle_k,\quad\tau>0 .
$$

**Fusion criterion.** A set $S$ fuses if and only if $W(S)$ is a partition space. More generally the same test applies to the image of the direct sum of the difference spaces of parts in any proposed partition.

Indeed a row root has preimage in the prescribed direct sum exactly when the two rows agree after taking the prescribed column sums. The principal row stays separate by the total sum. If there are $h$ nonidentity parts, the fused matrices together with the identity span dimension $h+1$. In simultaneous diagonal coordinates the unital algebra they generate has dimension the number of distinct rows, by interpolation. Hence the span is an algebra exactly when there are $h$ distinct restricted rows. This says precisely that the row roots available in the image span its full dimension $d-h$.

Intersecting fusing sets have a fusing union, since their spaces add. A connected union of fusing triples therefore fuses. The graph $G$ of fusing pairs is characterized by the root lines mapped to root lines. A connected triple in $G$ fuses. If $G$ is complete the scheme is amorphic by spanning each part with roots.

We record three facts about root lines.

1. A root perpendicular to a given root has disjoint support from it. Hence roots orthogonal to $L(S)$ avoid $S$ when $|S|\ge2$.
2. If at least three fusing pairs are incident to the same vertex, all their other endpoints are pairwise adjacent in $G$. Indeed the image edges share a common row, as they are pairwise incident and a triangle would violate independence. Orienting all outwards, the scales are equal since all pairwise products are the same positive constant. Subtraction gives the claim. Thus any connected component of $G$ with a vertex of degree at least three is a clique, by extending the clique along incident edges.
3. A cycle of length at least four in $G$ gives a clique on its vertices. The image edges form a cycle in the same order by the incidence and disjointness test. The oriented sum of the original cyclic differences is zero. Its image forces the signed scales around the image cycle to coincide, so every chord works. This proves that any connected induced subgraph of $G$ is a path or a clique. We include the graph argument because we will also use it on a proper subset. Compare [2, Theorem 6.3]. A prior public argument [5] addresses the question about components from [2, §8].

The two pair graphs are in fact isomorphic, as observed in [6]. The map on edges preserves incidence in both directions. Corresponding nontrivial components have the same order because their edges span dimension one less than the order. Since a path and a clique of the same order and size must be isomorphic, the claim follows, including the number of isolated vertices.

## 3. What two triples can force

A fusing triple $T$ gives either $W(T)=L(abc)$ on three rows or $W(T)=L(ab)\oplus L(cd)$ on four distinct rows. We refer to the two possibilities as a triple and a matching on the row side. In a matching the only root lines are the two displayed lines.

**Lemma 3 (one common vertex).** Suppose $T,R$ are fusing triples meeting only in $z$. If $T\setminus\{z\}$ does not fuse, then the two vertices of $R\setminus\{z\}$ are twins in the entire fusing-triple hypergraph.

**Proof.** The spaces $W(T),W(R)$ have zero intersection. Their inner-product pairing has rank one, with left kernel $W(T\setminus\{z\})$, since on preimages it is $\tau u_z w_z/k_z$. Opposite nonsingleton blocks meet in at most one row. If $W(T)$ is a row triple, some root of $W(R)$ meets it in one row. The kernel is the root line on the remaining two rows, contrary to the hypothesis.

Thus $W(T)$ is a matching on $X=\{a,b,c,d\}$ with pairs $ab,cd$. Both pairs interact with $W(R)$ since the kernel is not a root line. The rank-one property makes the two nonzero functionals on $W(R)$ proportional. Consequently every nonsingleton block of $W(R)$ meeting one of the pairs meets both. Such a block has size two, since evaluations at distinct coordinates on a zero-sum space of dimension at least two are independent. There is just one such block, since two disjoint bridges would form a four-cycle with $ab,cd$, contradicting zero intersection. Relabel so that

$$
 W(T)=L(ab)\oplus L(cd),\qquad W(R)=L(ac)\oplus L(fg),
 \quad \{f,g\}\cap X=\varnothing.
$$

Write $R=zuv$ and $M=T\cup R$. The right kernel gives $W(uv)=L(fg)$, and $W(M)=L(X)\oplus L(fg)$. By orthogonality,

$$
 \Psi^{-1}L(X)
 =\{w\in L(M):w_u/k_u=w_v/k_v\}
 =L(T)+\operatorname{span}\{e_z-\bar e_{uv}\},
 \quad \bar e_{uv}=\frac{k_ue_u+k_ve_v}{k_u+k_v}.
 \tag{1}
$$

Suppose a fusing triple $S$ contains $u$ but not $v$. There are three cases.

* If $S$ misses $T$, every generating root of $W(S)$ avoids $X$ by orthogonality to $W(T)$. This is impossible by (1), since $e_u-e_r$ for $r\in S\setminus\{u\}$ has nonzero inner product with $e_z-\bar e_{uv}$.
* If $S$ takes two vertices of $T$ then $W(S)\subseteq W(M)$. It cannot contain the root line $L(fg)$, whose preimage uses $v$. All its roots therefore lie in $L(X)$, again impossible by (1).
* Otherwise $S=iur$ with $i\in T$ and $r\notin M$. Restrict $W(S)$ to the six coordinates $X\cup\{f,g\}$ by setting the others to zero. This is a partition space containing $\Psi(e_i-e_u)$. That vector belongs to $W(M)$ and has a nonzero $L(fg)$ component since $e_i-e_u$ is not perpendicular to $L(uv)$. Hence both $f,g$ occur. An internal root on $X$ is impossible since its preimage would be in $L(S)\cap L(M)=L(iu)$ and satisfy (1). A root on $fg$ is impossible as before. Every root in the restriction therefore crosses from $X$ to $\{f,g\}$. There can be no block of size three. Since both $f,g$ occur there are two disjoint crossing pairs, already accounting for the full dimension of $W(S)$.

The two endpoints in $X$ must lie in the same pair of $W(T)$, since otherwise the pairing with $W(T)$ has rank two. The other pair of $W(T)$ is then $W(T\setminus\{i\})$. In particular $i\ne z$. Thus $R$ and $S$ meet just at $u$. But in the pairing of $W(S)$ with $W(R)$ the column for $fg$ has two nonzero entries and that for $ac$ has exactly one. This contradicts rank one and proves the lemma. $\square$

**Lemma 4 (two common vertices).** If $xyi,xyj$ fuse but $xy$ does not, their row images are different perfect matchings on the same four rows $X$, and $W(xyij)=L(X)$.

**Proof.** The intersection is the nonroot line $W(xy)$. A row triple on either side is impossible since intersection with it merely restricts the other partition space to its three coordinates. In a matching every nonroot vector has full support on the four rows. This gives the common support, and the two matchings span $L(X)$. $\square$

## 4. The structure of a connected hypergraph without twins

Assume for now that $H$ is connected, has no twins and comes from a non-amorphic scheme. For each triple $T$ of $H$, other triples induce cuts on it. A cut splits $T$ into one vertex and a pair by intersection with another triple. There are at least two distinct cuts on $T$, since otherwise two of its vertices would be twins.

If $W(T)$ is a row triple, every pair side of a cut fuses by Lemmas 3 and 4. Thus $T$ is connected in $G$. If $W(T)$ is a matching, at most one pair inside $T$ fuses, because two such pairs would give perpendicular image roots with nonperpendicular preimages. There is a cut with a nonfusing pair side, and by Lemma 3 it must arise from an intersection of size two. Lemma 4 now applies.

### 4.1. How a four-element set attaches

Suppose $T=xyi$, $R=xyj$ fuse and $xy$ does not. Call $U=\{x,y,i,j\}$ a block for the purposes of this section. We show that it attaches to the rest of $H$ through a single vertex. Let $S$ be a triple meeting $U$ and its exterior. If $|S\cap U|=2$ then

$$
 W(S\cap U)=W(S)\cap L(X)
$$

is a root line by restriction, with $X$ from Lemma 4. There are three possibilities.

* The pair $xy$ is excluded by hypothesis.
* The pair $ij$ gives $S\cap T=\{i\}$ and Lemma 3 would make $xy$ fuse.
* For a mixed pair, say $xi$, the singleton intersection of $S$ and $R$ makes $yj$ fuse. But $xi,yj$ are disjoint and their roots belong to opposite matchings on $X$, so meet in exactly one row. This contradicts orthogonality.

If $S$ takes only one vertex of $U$ it cannot take $i$ or $j$ by Lemma 3. At least one crossing triple exists by connectivity, so interchange $x,y$ if necessary to have one through $x$. Then $yi,yj$ fuse. No crossing triple can use $y$ since that would also make $xi$ fuse inside the matching $W(T)$. All crossings therefore take just $x$. Call $x$ the attachment vertex. The other three vertices form a fusing triple $yij$, by the union of $yi,yj$.

Label the four rows $a,b,c,r$ so that

$$
 \begin{array}{ll}
 W(T)=L(ab)\oplus L(cr), & W(yi)=L(ab),\\
 W(R)=L(ac)\oplus L(br), & W(yj)=L(ac).
 \end{array}
 \tag{2}
$$

In particular $W(yij)=L(abc)$. All triples not contained in $U$ have generating roots avoiding $a,b,c$, by orthogonality to $W(yij)$.

### 4.2. There is at most one such block

For any other block $U'$ the two defining triples must either both lie inside $U$ or both be exterior to it, because they share two vertices. In the first case $U'=U$. Otherwise they can meet $U$ only in $x$. If $x$ belongs to $U'$, it must be the attachment vertex of $U'$ too, since $T$ then crosses $U'$ there. Hence the interiors of distinct blocks are disjoint, as are their three interior rows by orthogonality.

Here we use the metric, in addition to incidence. Normalize the masses on both sides to sum to one, writing $\kappa,m$ for the normalized vectors, and rescale $\Psi$ to an isometry. Define the centered functions

$$
 F_l(s)=\frac{\Psi(e_l-\kappa)(s)}{m_s},\qquad
 \mathbb E_m F_lF_h=\frac{\delta_{lh}}{\kappa_l}-1 .
 \tag{3}
$$

For any $l$ the row roots of $W([d]\setminus\{l\})$ are exactly the differences within the level sets of $F_l$, by testing orthogonality to $\Psi(e_l-\kappa)$. After deleting $i$ and all triples using it, the remaining hypergraph is connected on the remaining vertices. Indeed $R$ still joins $y,j$ to $x$, and the exterior connects to $x$ without using the interior of $U$. The same holds on deleting $j$, with $T$ in place of $R$.

Thus $W([d]\setminus\{i\})$ is a partition space with two blocks. One is exactly $\{a,c\}$, since $R$ supplies $ac,br$ and the exterior avoids $a,b,c$. Likewise $\{a,b\}$ is one of the two blocks for $j$. It follows that $F_i,F_j$ are two-valued, and with $D_i=\{a,c\}$ and $D_j=\{a,b\}$ we may write

$$
 F_l=c_l\left(\frac{\mathbf 1_{D_l}}{m(D_l)}-1\right)
 \quad(l=i,j),
$$

where the nonzero coefficients can have either sign. By (3) any two such functions for distinct vertices satisfy

$$
 \frac{m(D_l\cap D_h)}{m(D_l)m(D_h)}
 =1-\frac1{c_l c_h}.
 \tag{4}
$$

If there are two distinct blocks, the four cross products of their two coefficients equal one by disjointness of interior rows. Thus the coefficients in one block are both $c$ and in the other both $1/c$. Within each block the two sets meet in a row of positive mass. Equation (4) would give $c^2>1$ and $1/c^2>1$, which is impossible.

### 4.3. The attachment is an endpoint

Return to arbitrary positive masses and the similarity factor $\tau$. Scale $\Psi$ so that by (2)

$$
 \begin{aligned}
 \Psi(e_y-e_x)&=e_a-e_b-e_c+e_r,\\
 \Psi(e_y-e_i)&=A(e_a-e_b),\\
 \Psi(e_y-e_j)&=B(e_a-e_c).
 \end{aligned}
$$

Indeed the first line spans the intersection of the two matchings. Comparing the three pairwise inner products gives

$$
 \frac{\tau}{k_y}=\frac{AB}{m_a}
 =A\left(\frac1{m_a}+\frac1{m_b}\right)
 =B\left(\frac1{m_a}+\frac1{m_c}\right).
$$

Subtracting $\tau/k_y$ from the squared norm in the first line yields

$$
 0<\frac{\tau}{k_x}=\frac1{m_r}-\frac{m_a}{m_bm_c}<\frac1{m_r}.
 \tag{5}
$$

For any exterior vertex $u$ with $xu$ fusing, the image of $e_u-e_x$ is a scaled root avoiding $a,b,c$. Its inner product with the first line forces its coefficient at $r$ to be $\beta=m_r\tau/k_x\in(0,1)$. Two such roots would have distinct other endpoints by independence. Their inner product would be $\beta^2/m_r$ instead of $\tau/k_x=\beta/m_r$. So there is at most one such neighbor.

### 4.4. Completing the containment proof

If there is no block, every triple of $H$ is connected in $G$ by the cut argument. Then $G$ is connected and must be a path by §2, as a clique is excluded. Hence $H=P_d$.

Otherwise remove $y,i,j$ and retain $x$. The hypergraph induced on the remaining $n=d-3$ vertices is connected and includes at least one triple through $x$. Every remaining triple is connected in $G$, since a matching would yield another block. Consequently the induced pair graph on these vertices is connected. It is a path on $n\ge3$ vertices with endpoint $x$ by §2 and (5). Precisely its consecutive triples fuse there. At $n=3$ the other two vertices are twins, and at $n=4$ the two middle vertices are twins. Thus $n\ge5$. With the triples on $U$ this gives containment in D. The argument does not assume that the fourth triple on $U$ fuses.

If the full hypergraph $H$ has an isolated vertex or twins it is contained in A or B respectively. Otherwise any connected component has at least four vertices since a single triple would give twins. In the disconnected case, grouping the components into two nonempty parts gives containment in E. This proves that the list in Theorem 1 covers every non-amorphic example.

## 5. Sharpness and duality

### 5.1. Incomparability

We first check that no listed family is properly contained in another on the same vertex set. Type A is the only one with an isolated vertex. It has no twins, and contains a complete system on $d-1$ vertices, too large for P, D or E. Type B is connected and spanning. Its size is greater than $d-1$ for $d\ge6$ and is four at $d=5$, excluding containment in P or D.

The remaining families are spanning and twin-free. Indeed each complete component in E has at least four vertices, and in a path of order $s\ge5$ the intervals of incident starts

$$
 [\max(1,i-2),\min(i,s-2)]\quad(1\le i\le s)
$$

are distinct. This also gives separation in D, using the complete part to distinguish its four vertices. Thus none of these three families embeds in A or B. Connectivity excludes containment of P or D in E. Type E has two disjoint complete four-vertex systems, whereas P has none and D has only one. For containment between two examples of E, components must map into components and coverage forces equality of the partitions. Finally D contains a complete four-vertex system, and P cannot embed in D since successive triples of P meet in two vertices and no two triples on opposite sides of D do so. Hence a copy of P would lie on just one side, contrary to coverage.

It now suffices to realize each list of required triples in some non-amorphic scheme. Any extra triple would contradict the containment result and incomparability.

### 5.2. The constructions

We use the following version of the wreath product. Take one copy of an inner scheme on $s$ points for each point of an outer scheme. The matrices of the old nonidentity relations are $I\otimes A_i$, and those between copies are $B_j\otimes J_s$ with $J_s$ all ones. Closure follows by regularity of the $A_i$ and $J_s^2=sJ_s$, since $I\otimes J_s$ is in the span. Fusions within either factor persist. The product of two inner matrices is zero between copies, a convenient test for non-amorphicity if it is positive on an inner relation merged with an outer one.

An amorphic scheme with any prescribed positive number of classes is obtained by taking the affine plane over a sufficiently large prime field and grouping its directions into that many nonempty classes. Two different points receive the class of their joining direction. The line-equivalence matrices $M_l$ including the diagonal satisfy $M_l^2=pM_l$ and $M_l M_h=J$ for distinct directions, where $p$ is the field order. Hence the sums of $M_l-I$ over the groups, with the identity, span an algebra for every grouping. In particular, for any three distinct colors the product of the first two matrices is positive on the third.

* **A and E.** For A take $d-1$ inner colors and two copies with one outer color, as in [2, Example 2]. For E take amorphic factors of $a,b$ colors. The product test just given excludes amorphicity by merging the third inner color with an outer color while leaving the first two separate.
* **B.** Use the non-amorphic family described in [1, §5] from the Brouwer-Pasechnik construction in [3, §5.2]. It has the required triples for every $d\ge5$, choosing a sufficiently large admissible field order among the infinitely many in [3, §5.2].
* **P.** Start from the two-point scheme and repeatedly take two copies with one new outer color, as in [2, Example 3]. Consecutive colors fuse in pairs. Indeed two consecutive doubling steps may be combined into one step with four copies and a single outer color. This gives all consecutive triples. With colors numbered from inside out, the square of the second adjacency matrix is positive on the first color and zero on the third. Merging the first and third colors while leaving the second separate fails.
* **D.** Start instead from the thin scheme on the Klein four-group. The three colors are the three nonzero differences, giving three perfect matchings. All their pairs fuse, since the remaining matching and its complement off the diagonal give a scheme. Double once to get the fourth color between copies. Every triple of the first four colors fuses. Indeed retaining just the fourth color leaves a complete bipartite graph, and retaining any one old color leaves a perfect matching. Each graph with its off-diagonal complement gives a scheme. Continue doubling. Colors $4,\ldots,d$ give the consecutive triples by the argument for P. Two distinct original matching matrices multiply to the third, so the product test excludes amorphicity.

### 5.3. The dual statement

For a proposed merging of nonprincipal primitive idempotents one uses the inverse similarity, since the partition spaces on the two sides must correspond under the same map. Thus the upper classification works unchanged. Completeness of the pair graph on one side implies it on the other by the bijection of root lines.

All the displayed constructions except possibly B may be taken to be translation schemes on finite abelian groups. For the affine examples use the additive group of the plane, and for the wreath construction use a direct product of the groups. The Fourier dual of a symmetric abelian translation scheme realizes its triple family on the idempotent side. In detail, the transforms of the difference-class indicators span all functions constant on the joint character classes, by simultaneous diagonalization and dimension. Since Fourier transform exchanges convolution and pointwise multiplication up to normalization, the character classes form a symmetric translation scheme. Fourier inversion identifies the allowed mergers of the latter's primitive idempotents with the original relation mergers.

For B we include the argument so that no assumption on translation is needed. Let $Z=xy$ be the distinguished pair. It must fuse. Otherwise two of the at least three extensions would give matchings on the four rows supporting $W(Z)$ by Lemma 4. A third extension would have to use the same rows, but the three triple spaces together span dimension four. Write $W(Z)=L(Z')$ for a row pair $Z'$. Compress each pair to one coordinate, summing its entries. The induced map on the quotients is a weighted similarity, since the minimum-norm lift of a fixed sum uses entries proportional to the masses. Each compressed coordinate has mass the sum of its two old masses.

All pairs through the compressed relation coordinate fuse in the quotient, by the triples through $Z$. There are at least three such pairs. By the star argument of §2 the quotient map is a scaled coordinate bijection on differences. In this bijection the compressed coordinate must correspond to the compressed row coordinate. Otherwise an ordinary vertex mapping there belongs to a fusing triple of three ordinary vertices. Its image is spanned by roots perpendicular to $L(Z')$, so all avoid $Z'$, impossible on passing to the quotient. Consequently every ordinary triple maps to the corresponding row triple. A triple through $Z$ maps to the corresponding row triple through $Z'$ since its space contains the entire kernel $L(Z')$ of the row compression. The inverse map thus realizes B as required. This completes Theorem 1. $\square$

## 6. The fewest prescribed triples

**Proof of Theorem 2.** A forcing family must cover all vertices and separate every pair, by A and B. It must also be connected, since otherwise its components have order at least four and E applies.

Conversely, a connected twin-free linear family cannot lie in P. Its first selected interval would have two vertices in no other selected interval. Nor can it lie in D since at most one selected triple can lie on the complete four-vertex side, leaving two interior vertices indistinguishable or some uncovered. This proves the linear criterion.

Let $m$ be the number of triples in a connected twin-free family and $l$ the number of vertices occurring just once. Since each triple contains at most one such vertex, $l\le m$. Counting incidences yields

$$
 3m\ge l+2(d-l)\ge 2d-m,\qquad m\ge\lceil d/2\rceil.
$$

For $d\ge6$ equality in this last bound excludes both P and D. Indeed if a connected spanning subfamily of P is given by $m$ starts in increasing order, they run from $1$ to $d-2$ with gaps one or two. Separation of the first two vertices requires start $2$, and separation of the next two requires start $3$. At the other end $d-3,d-4$ are likewise required. For $d\ge6$ at least three distinct gaps have size one. Hence $d\le3+2(m-1)-3=2m-2$.

For D the path part has order $n=d-3\ge5$, with the attachment at its first vertex. It must be covered by a connected subfamily of $q$ path triples, since the only connection to the complete side is through the attachment. Separating the last three vertices again forces the last two gaps to be one. Thus $n\le2q-1$. At least two more triples are needed on the complete side to cover and distinguish its three interior vertices. Hence $d\le2m-2$ here as well. These inequalities contradict $m=\lceil d/2\rceil$.

For attainment, take a cycle on $m$ auxiliary vertices if $d=2m$. If $d=2m-1\ge7$, add one chord to that cycle. Make a new vertex for each graph edge. At every graph vertex form a triple from its incident edges, adding a new private vertex when its degree is two. The resulting vertex count is $2m$ or $2m-1$ respectively. The triples are connected, linear and separating, since their nonsingleton incidence signatures are the distinct pairs of endpoints in a simple graph. They therefore force amorphicity.

On five vertices three distinct triples covering and separating the vertices would give five distinct nonempty incidence signatures on three labels with total weight nine. Without a signature of size three at least two singletons and at most three pairs give total weight at most eight. With the size-three signature there must be two pairs and two singletons. Each label occurs three times, so the singleton labels are the two endpoints of the path formed by the two pairs. This is $P_5$ up to labelling, which does not force. Adding any fourth triple to $P_5$ does force by Theorem 1. $\square$

**Corollary 5.** For even $d=2m\ge6$ the minimum forcing families are exactly the cycle construction above, up to relabelling. Indeed $l=m$ and every remaining vertex has degree two. The degree-two signatures give a simple two-regular graph on the $m$ triples, necessarily a single cycle by connectivity.

For odd $d=2m-1\ge7$ there is also a short description of all minimum families. In the incidence graph put the $m$ triples on the left and the $d$ vertices on the right, then delete the degree-one right vertices. The remaining graph is connected and bipartite with minimum degree two. The total excess of degrees over two is

$$
 2(3m-l)-2(m+d-l)=2.
$$

Hence either one vertex has degree four or two vertices have degree three. Following the degree-two chains shows that the graph consists of two cycles meeting at one vertex, two disjoint cycles joined by a path, or three internally disjoint paths between a pair of vertices. Conversely take any such simple bipartite graph with $m$ left vertices, left degrees at most three and pairwise distinct neighborhoods on the right. Add a private right leaf to each left vertex of degree two. The degree sum above gives exactly $2m-1$ right vertices. Their neighborhoods remain distinct. The left triples are also distinct, since any repetition would require two degree-three left vertices with the same three neighbors, which would all have degree two and equal neighborhoods. Theorem 2 now gives every minimum family.

**Corollary 6.** The number of labelled inclusion-maximal obstructions is

$$
 d+\binom d2+\frac{d!}{2}
 +\mathbf1_{d\ge8}\frac{d!}{6}
 +\frac12\sum_{a=4}^{d-4}\binom da .
$$

The choices for A, B and E are immediate, with the distinguished pair in B identified by its twins. In P the graph on triples joining those that meet in two vertices is an ordinary path. Reversing it is possible, and fixing every triple fixes each vertex by separation. In D the unique complete four-vertex system and the attachment are determined. The path has a distinguished end, so only the three interior vertices may be permuted.

## 7. What the triples recover about simultaneous fusions

A stronger statement is available when $H$ itself is connected and twin-free. In D write $U=\{x,y,i,j\}$ for the complete part with attachment $x$. Denote by $\mathrm D^-$ the family obtained by dropping $xij$, retaining $xyi,xyj,yij$ and the entire path. All choices of a missing triple containing $x$ are equivalent.

**Theorem 7.** Let $d\ge5$. If a non-amorphic scheme has connected twin-free $H$, then its exact triple family is P, D or $\mathrm D^-$, with the latter two requiring $d\ge8$. All occur. The full fusion partitions are as follows.

* For P, they are exactly the partitions into intervals of the path.
* For D or $\mathrm D^-$, take any interval partition of the path and any allowed partition of $U$. Unite the two parts containing $x$ and leave all other parts alone. This gives all fusion partitions without duplication.
* On $U$ one may take the discrete partition or a single nonsingleton part. The latter may be $U$, any of the given triples in $U$, or $yi,yj$. Also $ij$ is always allowed for D, and either possibility for $ij$ occurs for $\mathrm D^-$.

Consequently every individual fusion of three or more relations is determined by the triples in these cases. For $\mathrm D^-$ only the one pair test remains to recover all simultaneous fusions. All claims also apply after interchanging the relation and the idempotent sides.

**Proof.** The exact alternatives for $H$ follow already from §4. In the one-block case the only undecided triple is $xij$. We first prove the rule for any path component on which all consecutive pairs fuse and there is no chord. List its vertices as $z_0,\ldots,z_L$. The corresponding row edges also form a path $s_0,\ldots,s_L$ in order, by preservation of incidence and disjointness. Write

$$
 \Psi(e_{z_h}-e_{z_{h-1}})
 =\lambda_h(e_{s_{h-1}}-e_{s_h})\qquad(1\le h\le L).
 \tag{6}
$$

Consecutive scales have positive product by the scalar product of consecutive roots. They may be taken positive by a common sign change. At interior vertices put $p_h=\tau/k_{z_h}=\lambda_h\lambda_{h+1}/m_{s_h}$ for $1\le h<L$. Comparing squared norms in (6) with $p_{h-1}+p_h$ gives

$$
 \frac{\lambda_h-\lambda_{h-1}}{m_{s_{h-1}}}
 =\frac{\lambda_{h+1}-\lambda_h}{m_{s_h}}
 \qquad(2\le h<L).
 \tag{7}
$$

Neighboring scales are unequal since equality would give a chord. Thus the scales are strictly monotone for $L\ge2$. For $j<h$ the image of $e_{z_h}-e_{z_j}$ is supported on the whole row interval $[j,h]$. Its two endpoint coefficients have opposite signs, and the interior coefficients are successive differences, all of the same sign. Thus exactly one coefficient has the minority sign when the interval has more than two points. In a partition space containing this vector the whole interval must be in a single part, since no proper nonempty subset of the support has sum zero. Pulling back its consecutive roots forces the whole original interval into a single part. Conversely intervals work by spanning with consecutive roots. This proves the path rule, with identical interval boundaries on rows.

In the one-block case let $z_0=x$ and $s_0=r$ in the notation (2). The row path starts there by §4.3. Its other rows lie outside $X$. Indeed exterior path pairs not using $x$ are perpendicular to $L(U)$, and the first pair avoids $a,b,c$. Scale as in §4.3, so $\lambda_1=\beta\in(0,1)$. The norm of the first path edge gives

$$
 \frac{\lambda_2-\lambda_1}{m_{s_1}}
 =\frac{\lambda_1-1}{m_r}<0
$$

by $\tau/k_x=\beta/m_r$. In particular $1>\lambda_1>\cdots>\lambda_L>0$.

We check the partitions restricted to $U$. Here $A=1+m_a/m_c$ and $B=1+m_a/m_b$ by §4.3, both greater than one. In the order $a,b,c,r$ the three differences with $x$ have images

$$
 \begin{aligned}
 \Psi(e_y-e_x)&=(1,-1,-1,1),\\
 \Psi(e_i-e_x)&=(1-A,A-1,-1,1),\\
 \Psi(e_j-e_x)&=(1-B,-1,B-1,1).
 \end{aligned}
 \tag{8}
$$

These all have full support, so no pair through $x$ fuses. The pair $ij$ fuses exactly when $A=B$, with row pair $bc$. If $xij$ fuses, its intersection with $yij$ gives that pair by restriction to $abc$. Its row partition must be the matching $bc,ar$ by full support. In (8) this is equivalent to $A=B=2$. In particular $ij$ works for D.

A two-pair partition on $U$ would have to give a matching by (8). For $xy\mid ij$ the root image of $ij$, if present, would be $bc$, on which the first line of (8) has nonzero sum. Even if $ij$ is not known to fuse, its image would have to be a root line, since it lies in the matching and avoids $r$. For $xi\mid yj$ the root $ac$ is present and the second line has nonzero sum there. The last case is symmetric. This gives the stated list on $U$.

It remains to exclude further ways to combine the two partitions. For any fusion, intersecting its two corresponding spaces with $L(U)$ and $L(X)$ gives corresponding partition spaces, since $\Psi L(U)=L(X)$ and setting coordinates to zero restricts partitions. The same holds for the two path spaces. In particular both path restrictions have the same intervals, even if some of their parts also contain vertices off the path.

Suppose a part on the row side contains $\alpha\in\{a,b,c\}$ and $s_l$ in a path interval other than the one containing $r$. Consider the preimage of the root between them,

$$
 \Psi^{-1}(e_\alpha-e_{s_l})
 =v_\alpha+\sum_{h=1}^l\frac{e_{z_h}-e_{z_{h-1}}}{\lambda_h},
 \qquad v_\alpha=\Psi^{-1}(e_\alpha-e_r).
 \tag{9}
$$

From (8),

$$
 \begin{aligned}
 v_a&=e_x-e_y+(e_y-e_i)/A+(e_y-e_j)/B,\\
 v_b&=e_x-e_y+(e_y-e_j)/B,\\
 v_c&=e_x-e_y+(e_y-e_i)/A.
 \end{aligned}
$$

Every coefficient of (9) on the first path interval is negative. At $x$ it is $1-1/\lambda_1$, and at intervening vertices it is $1/\lambda_h-1/\lambda_{h+1}$. The positive path endpoint is in another part. For the part of $x$ to have sum zero, the only possibility is $\alpha=a$ with $y$ in the part of $x$, since only $v_a$ can have a positive interior coefficient and it can only be at $y$. But then the first line of (8) belongs to the row partition space. Its nonzero entry at $a$ forces another row of $X$ into the part of $a$. That row cannot be $r$, so $b$ or $c$ is also joined to $s_l$, just excluded.

Thus on rows the partition is obtained by uniting the two parts at the shared vertex $r$. The space of such a partition is the sum of its two restricted spaces. Pulling back gives just the same operation on relations at $x$. Conversely this sum construction works for every two allowed partitions. For a single nonsingleton part of size at least three, the optional pair $ij$ cannot contribute to an enlargement since it does not contain $x$.

For $\mathrm D^-$ use as inner scheme a grid of order $2\times3$ or $3\times3$. The relations $i,j,y$ mean same row, same column and both coordinates different, respectively, on distinct points. This is the direct product of two complete-graph schemes. Add $x$ by doubling and continue doubling for the path. Retaining $i$ or $j$ at the first doubling gives a union of equal cliques, so $xyj$ and $xyi$ fuse, as does $yij$. Retaining $y$ gives two disconnected copies of a connected noncomplete graph, so $xij$ fails. Indeed two points in distinct copies have no common neighbor but some nonadjacent points in one copy do. This failure persists under further doublings by restriction to the original copies. The pair $ij$ works in the square grid only among these two examples. Before doubling the graph of $y$ on the $2\times3$ grid is a six-cycle, whereas on the $3\times3$ grid every adjacent pair has one common neighbor and every nonadjacent pair has two. Both the success and the failure of an inner merger persist since the matrices are repeated diagonally.

These required triples form a connected twin-free family for $d\ge8$. To see that there are no extras, in the graph of triples joined when they share a pair, the three prescribed triples on $U$ form a triangle. This is impossible in P and forces the four-vertex set in D or $\mathrm D^-$ to be $U$. Its missing triple cannot occur. The containment result now gives equality by the edge count. The constructions again use abelian translation schemes, providing dual attainment. $\square$

**Corollary 8.** In the connected twin-free cases the numbers of fusion partitions, counting the discrete and indiscrete ones, are

$$
 2^{d-1}\quad\text{for P},\qquad
 9\cdot2^{d-4}\quad\text{for D},\qquad
 7\cdot2^{d-4}\ \text{or}\ 8\cdot2^{d-4}\quad\text{for }\mathrm D^- .
$$

Indeed the numbers of choices on the four-vertex set are $1+1+4+3$ and $1+1+3+(2\text{ or }3)$, and a path of order $d-3$ has $2^{d-4}$ interval partitions.

**Corollary 9.** For P the idempotent triple family is isomorphic to P. For either D or $\mathrm D^-$ it consists of a single triple disjoint from $P_{d-3}$. Thus the two triple families need not even have the same connectivity.

Indeed a row triple has a preimage partition of dimension two. For the partitions listed in Theorem 7 two separate pairs must both be fusing pairs, so map to two disjoint root lines by orthogonality. A path triple maps to its corresponding path triple. On $U$, the triple $yij$ maps to $abc$, whereas all triples containing $x$ that fuse give matchings by (2) and (8). This exhausts the possibilities.

For comparison the two pair graphs are isomorphic. In P both are paths, and in the other cases the path of order $d-3$ is accompanied by a triangle or a three-vertex path on the three interior vertices according as $ij$ fuses or not. The two grid examples show that the triples need not determine the pairs, and comparing the square grid with D shows that the pairs need not determine the triples.

## 8. Deciding the implication without enumerating orders

The characterization admits an elementary polynomial-time implementation. First check for an isolated vertex, twins or disconnectedness. These give A, B or E directly, in that order. In what remains there is no need to test more than $d-1$ input triples, since a larger connected twin-free family already forces by Theorem 1.

For containment in P, a proposed order gives a start coordinate to each input triple. The graph on triples joining intersecting triples must be connected. On each edge the absolute difference of starts is three minus the intersection size. Fix one start at zero and choose the positive direction to the first neighbor. Propagate along the graph. When assigning a new neighbor of an assigned triple, use any previously assigned neighbor of the latter as a reference. The two possible positions give different intersections with that reference. One is at distance zero or one from it, and the other is at distance at least two. Thus at most one choice works. Translation and reflection are the only initial freedoms.

Require all assigned starts to be distinct, with span $d-3$ after translating the minimum to zero. Form the intervals of length three at these starts. The multisets of incidence signatures of the actual vertices and the interval positions must agree, and any matching of these signatures gives the desired order. If a specified vertex must be an endpoint, match it to a compatible endpoint first and reverse the order if necessary. These final tests check every membership even if there are repeated signatures in a subproblem.

For D there must be at least two triples on the four-vertex side to cover and distinguish its three interior vertices. Their union gives all four vertices. Try the union of each pair of triples meeting in two vertices. All triples outside the proposed four-set must together meet that set in precisely one vertex. Apply the path test to them on the remaining vertices together with that one vertex as a prescribed endpoint. Success gives a witness for D. Failure in all cases certifies forcing. The supplementary program **decide.py** implements this test.

## 9. Scope and references

The containment arguments use only a positive weighted similarity and the partition-space criterion. Realizability here refers to symmetric association schemes with no prescribed order. The proof does not classify all schemes realizing a given hypergraph, or all exact hypergraphs below the maximal ones. A subfamily of an obstruction may require additional triples in every realizing scheme.

The program **families.py** checks the predicted antichain and tests 457,876 prescribed families through the claimed minimum sizes on five to eight vertices, using the candidate list for containment. It also checks the decision procedure against this enumeration, on the maximal examples and on every one-edge extension of them. This tests the combinatorial consequences of the classification. The independent program **schemes.py** counts two-step paths on concrete schemes. It compares the proposed partition rules against direct multiplication and checks the counts on reversed products. Seven schemes of class eight give 28,980 partition tests. The general proofs do not rely on these finite calculations.

[1] Yanzhen Xiong, *Characterizations of amorphic association schemes in terms of fusing triples*, 2026. [Question in §5](https://arxiv.org/pdf/2604.27360#page=10).

[2] Edwin R. van Dam, Jack H. Koolen and Yanzhen Xiong, *Characterizations of amorphic schemes and fusions of pairs*, Journal of Combinatorial Theory, Series A **215** (2025), 106045. [Preprint](https://arxiv.org/abs/2404.00567).

[3] Edwin van Dam, Jack H. Koolen and Yanzhen Xiong, *Almost amorphic association schemes*, 2026. [Construction in §5.2](https://arxiv.org/pdf/2604.06538#page=7).

[4] *Sharp bounds for fusion hypergraphs of non-amorphic association schemes*. [rStation math_233, version 1](https://rstation.ai/problems/math/papers/233/v1). See also the [addendum on the second size](https://github.com/Alswek123/fusion-hypergraph-extrema/tree/605f0b7e2955c8934d81e08881489930f2dc5909/tie). The present manuscript treats a different order on obstructions and has not been reviewed there.

[5] ProbXiv, [discussion of the component question from van Dam, Koolen and Xiong](https://probxiv.com/problems/characterizations-of-amorphic-schemes-and-fusions-of-pairs-2), model-generated argument, 17 August 2026.

[6] ProbXiv, [discussion of isomorphism of the two pair graphs](https://probxiv.com/problems/characterizations-of-amorphic-schemes-and-fusions-of-pairs), model-generated argument, 17 August 2026.
