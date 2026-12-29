# The second size of a fusion hypergraph when the two maxima agree

Research draft, 29 December 2026. This note continues [P, *Sharp bounds for fusion hypergraphs of non-amorphic association schemes*, version 1](https://rstation.ai/problems/math/papers/233/v1). We use its results with their original numbering. The new arguments below have not been refereed or checked in Lean.

## Result

Call a scheme amorphic if every partition of its nonidentity relations gives a fusion scheme. In a symmetric non-amorphic association scheme with $d$ nonidentity relations, let $H_k$ be the family of $k$-sets of relations which can be fused while all other relations are left separate. Write $f=|H_k|$. Let

$$
 k=t+1,\qquad d=2k-1=2t+1,\qquad t\ge2 .
$$

The maximum $N$ is attained in two ways, taking all sets avoiding a point or taking all sets which use both or neither of a given pair [P, Theorem 1]. We determine the next **distinct** size.

**Theorem.** If $f<N$, then $f\le C$, where

$$
 \begin{aligned}
 N&=\binom{2k-2}{k}=\binom{2t}{t-1},\\
 C&=\binom{2k-3}{k-2}+\binom{2k-4}{k}
   =\binom{2t-1}{t}+\binom{2t-2}{t-3}
   =N-\binom{2t-2}{t-2}.
 \end{aligned}
$$

This bound is attained for every $k$. For $k\ge4$, equality holds precisely when there are distinct $x,y,g$ with

$$
 H_k=\left\{S\in\binom{[d]}k:\{x,y\}\subseteq S
 \ \text{or}\ S\cap\{x,y,g\}=\varnothing\right\}.
 \tag{1}
$$

Here and below a binomial coefficient is zero outside its natural range. For $k=3$ there are exactly three equality families up to relabelling, listed in §6. The same conclusions hold for merging nonprincipal primitive idempotents. Uniqueness refers to the hypergraph up to relabelling.

| $d$ | $k$ | $N$ | $C$ | $N-C$ |
|---:|---:|---:|---:|---:|
| 5 | 3 | 4 | 3 | 1 |
| 7 | 4 | 15 | 11 | 4 |
| 9 | 5 | 56 | 41 | 15 |
| 11 | 6 | 210 | 154 | 56 |
| 13 | 7 | 792 | 582 | 210 |

The examples for (1) are in [P, Theorem 8]. At $k=3$ the upper bound follows from integrality. Assume $t\ge3$ in §§1–5. We show that the equality family must contain two edges meeting in a single point. The intersecting condition by itself gives no such gap. Taking subfamilies of a star realizes every smaller size for an abstract intersecting family of complements.

## 1. Two edges meeting in a single point

Let $L(S)$ be the zero-sum space supported on $S$. A root is a difference of two distinct coordinate vectors. A partition space is a space spanned by roots, equivalently a direct sum of $L(D)$ over the blocks $D$ of a partition. Setting any coordinates to zero restricts it to another partition space. We use the inverse eigenmatrix similarity $\Psi$ of [P, §2] from the relation difference space to the row difference space, with positive masses on both sides. The criterion is that $S$ fuses exactly when $W(S)=\Psi L(S)$ is a partition space. Fusing sets with nonempty intersection have a fusing union.

Take edges $S,T$ meeting only in $i$. Write $A=S\setminus\{i\}$ and $B=T\setminus\{i\}$. Since $S\cup T=[d]$, $W(S)+W(T)$ is the full difference space on the $d$ rows. There are no inactive blocks in the terminology of [P, §3.1], since such a block would stay separate in the join of the two partitions. Several active blocks on one side would force the other side to consist of a single active block of size two, contradicting its dimension $k-1\ge2$. We are therefore in §3.2 of [P].

The coefficient at the common row $c$ of $\Psi(e_i-e_j)$ is constant on each of $A,B$. If the two constants differ, [P, §§3.2–3.3] forces every edge to contain $i$, and gives

$$
 \tfrac12\binom{2k-2}{k-1}+1
 =\binom{2k-3}{k-2}+1\le C.
$$

This is strict for $k\ge5$. For $k=4$, a mixed edge uses a singleton on one of the two sides. On each side at most one singleton can occur, since all the nonempty projections on that side intersect by [P, §3.3]. Thus at most $2+2\binom32=8<11$ edges occur.

For equal coefficients use the scaling of [P, §3.5]. The anchor $i$ maps to $e_c$ and the other indices have mutually orthogonal sum-one columns off row $c$. The column map agrees with the similarity on differences. Call a column a unit if it is a coordinate vector. Remove the unit columns and their rows, including the anchor. The remaining $b$ columns live on exactly $b$ rows and are independent. All nonnegative columns there have disjoint supports of size at least two. Thus at least $\lceil b/2\rceil$ columns are negative, meaning they have a negative entry.

For every edge, its chosen nonunit indices form an admissible set in the sense of [P, Lemma 4], by the projection of §3.2 and removal of units. The empty and full sets are admissible. No singleton is admissible. No directional difference of two admissible sets can consist of a single negative column.

If $b=0$ the scheme is amorphic, and $b=1$ is impossible. If $b=2$ each edge contains both nonunits or neither. Conversely every such set fuses, since the difference map on the two columns is supported on their two rows and has full rank there, while all other columns are units on distinct rows. This gives $N$.

With at least three negative columns, fix three and the anchor. As in [P, §3.5], at most one completion of each outside choice is possible. Indeed two choices of the same size differ on the three marks in subsets whose sizes differ by at most one, so one directional difference is a singleton mark. Putting $m=2k-5$, the count is at most

$$
 \sum_{j=0}^4\binom m{k-j}=C-\binom m{k-3}<C.
$$

We take binomial coefficients outside their natural range to be zero. Only two negative columns $z,w$ and $b=3$ or $4$ remain.

* For $b=3$ the only possible nonunit selections are the empty set, $\{z,w\}$ and the full set. Indeed omitting a single negative is forbidden by comparison with the full set. These patterns give precisely the candidate list (1) with $x=z,y=w$ and $g$ the remaining nonunit. Thus equality requires the entire list.
* For $b=4$ denote the other two columns by $g,h$. They cannot form an admissible pair. Their supports are disjoint and each has size two, so the span of $e_c-u_g,e_c-u_h$ contains no root. A mixed pair such as $\{z,g\}$ excludes $\{z,w\}$ by the directional difference rule. Two different mixed pairs sharing their negative cannot coexist, since their union would omit just one negative. Two sharing their nonnegative cannot coexist by the directional difference rule. Therefore at most two pairs are admissible. An admissible triple must contain both negatives, and a mixed pair excludes the triple obtained from it by adding the other negative. Hence the total number of admissible pairs and triples is at most three.

In the last case put $n=2k-5=d-4$. Since $\binom n{k-2}=\binom n{k-3}$, the edge count is at most

$$
 \binom nk+3\binom n{k-2}+\binom n{k-4}
 =C-\binom n{k-1}< C.
$$

Here $n$ counts the units, including the anchor. This completes the case of a one-point intersection. $\square$

## 2. The complementary family

Assume henceforth that no two edges meet in a single point and that

$$
 C\le f<N. \tag{2}
$$

We will derive a contradiction. Call a proper subset $T$ feasible if its complement fuses. The family $\mathcal F$ of all feasible $t$-sets is intersecting, since disjoint complements give two edges covering $[d]$. Feasible sets of size at most $t$ are closed under intersection because their complements meet. Call $i$ binary if $\{i\}$ is feasible. Let $J$ be the graph of feasible pairs and $J_0$ its subgraph induced by the binary vertices. Every vertex of degree at least two in $J$ is binary.

### 2.1. Binary components

For clarity, we recall the facts of [P, §5.1] that we need. Normalize the relation and row masses $\kappa,m$ to probability vectors, use the inner products with diagonal entries $1/\kappa_i,1/m_r$ respectively, and rescale $\Psi$ to an isometry. The functions

$$
 F_i(r)=\frac{\Psi(e_i-\kappa)(r)}{m_r}
$$

are centered and satisfy

$$
 \mathbb E_m F_iF_j=\frac{\delta_{ij}}{\kappa_i}-1 . \tag{3}
$$

A proper subcollection is linearly independent. Feasibility of $T$ is equivalent to the $F_i$, $i\in T$, having exactly $|T|+1$ joint values. Indeed the row roots in $W([d]\setminus T)$ are exactly the differences within joint value classes, by isometry. Thus binary vertices have two-valued functions.

For binary columns an edge means that one of the four sign patterns is absent. A mixed sign pattern cannot be missing since nested positive sets would give positive covariance. Missing positive-positive and missing negative-negative edges cannot meet since then the positive sets of the two other endpoints would be nested. Orient each nontrivial component of $J_0$ by a common sign change so adjacent positive sets are disjoint. Within it put

$$
 F_i=c_i\left(\frac{\mathbf 1_{D_i}}{m(D_i)}-1\right),\qquad
 \frac{m(D_i\cap D_j)}{m(D_i)m(D_j)}
 =1-\frac1{c_i c_j}\quad(i\ne j),
 \tag{4}
$$

with $D_i$ the positive set and $c_i>0$. Pair products are at least one with equality on edges. A coefficient one propagates to the entire component, giving a clique. Otherwise at most one coefficient is below one, and it is on every edge. Thus each component is a clique or a star. This argument works for any subcollection with Gram matrix (3) in which any two functions are linearly independent.

A clique of size $s\ge3$ has coefficients one and disjoint supports of masses $\kappa_i$. A proper clique of this kind leaves a row uncovered, so on $n$ rows at least $2s-n+1$ of its supports are singletons. Every subset of the clique with nonempty complement is feasible by counting joint values. In a system with all $n$ indices and $n$ rows a clique of size $n-1\ge3$ has only singleton supports. The last column is $-1$ on those rows by (3) and is determined on the remaining row by centering. All differences then map to roots up to a common factor and every proper subset is feasible. The same conclusion holds for a clique of size $n$.

Orient all functions together as for a specified clique of size at least three, and put $U_i=1+F_i$. Distinct $U_i$ are orthogonal, with mean one. A single singleton support in the clique forces every other binary column to join it, since $F_j=-1$ there for each other $j$. With two singleton supports, no nonbinary column can be adjacent to a clique vertex $i$. Indeed an outsider's $U_j$ has mean zero on each clique support. Off $D_i$ it takes zero at another singleton support but has integral one there in total, so it varies. Feasibility of $ij$ gives just three joint values, forcing $U_j$ to be constant, hence zero, on $D_i$ and to take two values outside, including zero. This makes $j$ binary.

### 2.2. A matching including its equality cases

**Lemma 1.** Under (2) at least one of the following holds.

* All vertices are binary.
* $J$ has a universal vertex.
* For some pair $p,q$, every $t$-set through $p,q$ belongs to $\mathcal F$.

**Proof.** Suppose $x$ is nonbinary. If it is unused then pairing complementary sets on the other $2t$ vertices gives $f\le\binom{2t-1}t<C$. By intersection, all members through $x$ contain some fixed $y\ne x$.

If $xy$ is infeasible, these members also share a third point $z$. There are at most $\binom{2t-2}{t-3}$ of them, and at most $\binom{2t-1}t$ members avoiding $x$. Equality is necessary in both counts. All $t$-sets through $xyz$ occur and on the remaining ground set $[d]\setminus\{x\}$ exactly one member of each complementary pair occurs. A set avoiding $x,y,z$ is disjoint from some extension of $xyz$, so cannot occur. Thus every $t$-set through $yz$ occurs.

Assume now $xy$ is feasible but $y$ is not universal. Choose $z\ne x,y$ with $yz$ infeasible. All members containing $yz$, if any, have a common third point $w$. The other members split into pairs of candidates as follows. Let $A=[d]\setminus\{x,y,z\}$. Match

$$
 \begin{aligned}
 \{x,y\}\cup V &\quad\longleftrightarrow\quad A\setminus V
 &&(V\subseteq A,\ |V|=t-2),\\
 \{y\}\cup U &\quad\longleftrightarrow\quad \{z\}\cup(A\setminus U)
 &&(U\subseteq A,\ |U|=t-1).
 \end{aligned} \tag{5}
$$

Because $x$ forces $y$, these lists exhaust the candidates avoiding at least one of $y,z$. At most one member of each pair occurs. There are $\binom{2t-1}{t-1}$ pairs. Again equality is necessary, so every extension of $yzw$ occurs and each matched pair supplies one member.

If $w=x$, every right side in the first line is disjoint from an extension of $xyz$. Thus every $t$-set through $xy$ occurs. If $w\in A$, the same argument forces the first left side whenever $w\in V$. Given $U$ containing $w$, choose $V\subset U$ of size $t-2$ containing $w$. The second right side is disjoint from the first left side for that $V$, forcing the second left side. Together with all extensions of $yzw$ this gives every $t$-set through $yw$. $\square$

## 3. Ruling out a complete family through a pair

We give the short argument for $t\ge4$ and treat $t=3$ using a restriction of the similarity.

**Restriction at a high-degree vertex.** Suppose $y$ has at least $2t-1$ neighbors in $J$. Write $U=[d]\setminus\{y\}$. The partition space $W(U)$ has two blocks because $y$ is binary. Each neighbor $j$ gives the partition subspace $W(U\setminus\{j\})$ of codimension one in it. This refines exactly one block by splitting it in two. The normal in $W(U)$ is supported on the split block. On the relation side the corresponding normals are

$$
 e_j-\bar e_U,\qquad
 \bar e_U=\frac{\sum_{i\in U}\kappa_i e_i}{\sum_{i\in U}\kappa_i}.
$$

Distinct normals have negative inner product, so the split block is the same for all neighbors. Any $2t-1$ of these normals are independent, by inspecting the omitted coordinate first. Hence that block $D$ has size $2t$ and $W(U)=L(D)$. The restricted similarity gives a full system on $2t$ points. Its feasible sets are exactly those which become feasible on adjoining $y$, since roots in $L(D)$ cannot touch the extra singleton.

We need one numerical consequence at $t=3$. On six indices there are at most seven feasible pairs unless every proper set is feasible for the restricted similarity. Indeed if every binary clique has size at most three, each binary component contributes at most its order in edges, and each nonbinary vertex has degree at most one. A clique of five or six gives the full system by §2.1. For a largest clique of four, at least three singleton supports force all binary vertices into the clique and exclude any edge to an outsider, by §2.1 again. Only the six clique edges and possibly the remaining pair can occur. Thus on seven indices a vertex of degree at least five lies in at most seven feasible triples under (2), since a full restricted system would already give $N=15$ triples.

**Lemma 2.** The third case of Lemma 1 is impossible under (2).

**Proof.** Suppose all $t$-sets through $p,q$ occur. Set $V=[d]\setminus\{p,q\}$ of size $2t-1$. Every $k$-subset of $V$ fuses. Every member of $\mathcal F$ meets $\{p,q\}$, since a member avoiding both would miss an extension of $pq$. At least one $k$-edge uses exactly one of $p,q$, since $\binom{2t-1}k<C$.

First suppose $t\ge4$. Every pair of $V$ fuses. Indeed, descend from level $k$ using [P, Lemma 5], which says a nonfusing set has at most two fusing one-point extensions. At every step there are at least $|V|-k+1=t-1\ge3$ available extensions. By the star argument of [P, §4.1], after relabelling rows and scaling we have $\Psi(e_i-e_j)=e_i-e_j$ on $V$. This normalization only requires $|V|\ge4$, since three or more independent pairwise incident row edges form a star and their scale factors coincide by comparing inner products.

Take a mixed edge $Y\cup\{p\}$ with $Y\subset V$, interchanging $p,q$ if necessary. For $i\in V$ write $\Psi(e_i-e_p)=e_i-u$. The vector $u$ has sum one and its entries on $V$ are proportional to the row masses, by testing against $e_j-e_l$ with $i,j,l$ distinct in $V$. At least two elements of $V$ are omitted. Every generating root of $W(Y\cup\{p\})$ is orthogonal to the difference of two omitted elements, so avoids them. Consequently $u$ vanishes on $V$. Set to zero all coordinates of $Y$ except a chosen $i$. The partition space restricts to the line of $e_i-u$, so $u$ must be a coordinate vector. All pairs in $V\cup\{p\}$ now fuse, giving at least $N$ edges, a contradiction.

Now suppose $t=3$. The five triples $pqu$ for $u\in V$ are joined by at least six triples using just one of $p,q$. Write these latter triples as $pij$ or $qij$, giving simple graphs $A_p,A_q$ on $V$. The pair $pq$ is feasible by intersecting two distinct triples $pqu$. For every endpoint $i$ of $A_p$, the pair $pi$ is feasible by intersecting $pij$ with $pqi$. Thus if $A_p$ has at least three edges and at least four endpoints, $p$ has degree at least five in $J$ and lies in at least eight triples. This contradicts the high-degree bound. The same holds for $q$. Both graphs must therefore be triangles. They have the same support, since every edge of one meets every edge of the other. The three support vertices and $p,q$ are binary since each has degree at least two. The edges from each support vertex to both $p,q$, together with $pq$, force a clique component of $J_0$ by §2.1. Its support triple is feasible and misses $pqu$ for $u$ outside that support. This contradicts intersection. $\square$

## 4. Two graphs for counting deletions

By Lemmas 1 and 2 we may suppose that all vertices are binary or $J$ has a universal vertex. A clique component of $J_0$ has order at most $t$. Otherwise a proper component of size at least $t+1$ has at least two singleton supports, so contains all binary vertices and has no nonbinary neighbor by §2.1. This is impossible in either case, since a universal vertex is itself binary. A full clique would give every set.

For $T\in\mathcal F$ define the bad indices and their count by

$$
 B_T=\{i\in T:T\setminus\{i\}\text{ is infeasible}\},
 \qquad q_T=|B_T|.
$$

Every set between $B_T$ and $T$ is feasible, by intersecting the good deletions or using $T$ itself. If $q_T=0$ then $T$ fills a clique component of $J_0$. Since $\mathcal F$ is intersecting there is at most one such $T$.

### 4.1. Locating a center

We assign each $T$ with $q_T=1,2$ a vertex $y\in B_T$ adjacent in $J$ to all of $T\setminus\{y\}$.

* If $J$ has a universal vertex, use that same $y$ for every $T$. Indeed if $y\notin B_T$ then $T\setminus\{y\}$ is feasible, including when it equals $T$. Each of its vertices $i$ is binary by intersection with $yi$. It contains an edge, given by $B_T$ if $q_T=2$, or by adding any other vertex there to $B_T$ if $q_T=1$. This gives a binary triangle with $y$, so all of $T$ lies in a binary clique, contradicting $q_T>0$.
* Otherwise all vertices are binary. For $q_T=1$ the sole bad index joins the rest. For $q_T=2$ write $B_T=\{b,c\}$. The pair $bc$ and every $bcj$ with $j\in T\setminus B_T$ are feasible. If $j$ joined neither endpoint, both pairs $bj,cj$ would have four joint patterns. Orient $b,c$ so their positive sets are disjoint. Then $F_j$ varies on both positive sets. There is also a row outside both sets, giving at least five joint values for $bcj$, a contradiction. Thus $J[T]$ is connected. Its component cannot be a clique since $q_T>0$. Choose its star center $y$. It lies in $B_T$, since the only bad vertex in the first case has degree at least two, and every edge in the second case uses the center.

Hence there is either a fixed center or a collection of centers of disjoint stars of $J$.

### 4.2. The graph at a center

On the neighbors of $y$ form a graph $K_y$ by joining $i,j$ when $yij$ is feasible. Each neighbor $i$ splits just one of the two value classes of $F_y$ into two. Remove the projection onto $F_y$ by putting

$$
 G_i=F_i+\frac{\kappa_y}{1-\kappa_y} F_y,\qquad
 \mathbb E_m G_iG_j=\frac{\delta_{ij}}{\kappa_i}-\frac1{1-\kappa_y}
 \quad (i,j\ne y).
$$

Each $G_i$ is centered on both classes. For neighbors it is supported on the split class, so by the strictly negative cross products all neighbors split the same class $D$. On $D$ with its conditional probability measure, the functions

$$
 A_i=\sqrt{m(D)(1-\kappa_y)}\,G_i|_D
$$

for neighbors are binary and satisfy (3) with $\kappa'_i=\kappa_i/(1-\kappa_y)$. Each pair is linearly independent since $\kappa'_i+\kappa'_j<1$. The other class adds one joint value distinguished by $F_y$. Thus $ij$ is an edge of $K_y$ just when $A_i,A_j$ have three joint values. By §2.1, each component of $K_y$ is a clique or a star.

A clique of order at least $2t-1$ in $K_y$ is impossible. Apply the high-degree restriction of §3. In the full system on $2t$ points each neighbor is binary and the edges of $K_y$ are precisely the feasible pairs on those vertices. Such a clique forces the entire restricted system to fuse by §2.1, giving all $N$ members through $y$.

If $q_T=1$, then $T\setminus\{y\}$ is a clique in $K_y$. If $q_T=2$, the other bad index joins all remaining vertices of $T\setminus\{y\}$ in $K_y$. Assign $T$ to the component containing these $t-1$ vertices. Write $h$ for its order. Summed over all used components at all chosen centers,

$$
 h\ge t-1,\qquad \sum h\le 2t.
 \tag{6}
$$

Indeed the neighbor sets of distinct chosen centers are disjoint and omit the centers themselves.

## 5. Counting the distinct faces

Call a deletion a face, and write $D_0=\binom{2t+1}{t-1}$ for the total number of possible faces. Every bad face occurs just once, because two distinct extensions in $\mathcal F$ would have that face as their feasible intersection. Count all bad faces. Count also the distinct good faces of members with $q_T=1,2$. Each of these retained good faces contains its center and $t-2\ge1$ vertices of its assigned component in $K_y$. Different components at one center therefore give disjoint lists of faces. Distinct centers occur only in disjoint components of $J$, so their lists are disjoint too.

In each used component let $a,b$ count the assigned members with $q_T=1,2$ respectively, and let $s$ count their distinct good faces. Counting at least three bad faces for every remaining member except the possible single member with $q_T=0$, we get

$$
 3f\le D_0+3+\sum (2a+b-s). \tag{7}
$$

The constant three allows us to discard every good face of that exceptional member. A retained face in a group of order $h$ has at most $r=h-t+2$ extensions there. Hence

$$
 \begin{aligned}
 s&\ge\frac{(t-1)a+(t-2)b}{r},\\
 2a+b-s&\le \left(2-\frac{t-1}{r}\right)a
            +\left(1-\frac{t-2}{r}\right)b\\
 &\le g(h):=\max\left\{0,2-\frac{t-1}{h-t+2}\right\}\binom h{t-1}.
 \end{aligned}
$$

The first coefficient dominates the second by $1-1/r\ge0$, and $a+b\le\binom h{t-1}$. Put

$$
 G=g(2t-2)=\frac{t+1}{t-1}\binom{2t-2}{t-2},
 \qquad S=\frac4{t+2}\binom{2t-1}{t-2}.
$$

**Small components.** If all $h\le2t-2$, the sum in (7) is at most $G$. Indeed $g$ is nondecreasing and $g(h)>0$ requires $h>(3t-5)/2$. For $t\ge5$ at most one term is positive by (6). For $t=4$ two positive terms require $4+4$, giving $2g(4)=4<25=G$. For $t=3$, $g(2),g(3),g(4)$ are $0,3,8$, and the total order is at most six.

**Large component.** If some $h\ge2t-1$, this is the only used component and it must be a star by §4.2. For $t\ge4$ we have $a=0$ since $t-1\ge3$. Each assigned member uses the star center, so $b\le\binom{h-1}{t-2}$. Thus

$$
 2a+b-s\le\max\left\{0,1-\frac{t-2}{h-t+2}\right\}\binom{h-1}{t-2}\le S.
$$

For $t=3$ both deletions other than the deletion of $y$ are good since $y$ is adjacent to both other vertices by §4.1. Thus $b=0$, and the $a$ assigned triples correspond to $a$ edges of this star, using $a+1$ endpoints. Hence $2a-s=a-1\le h-2\le4=S$.

Finally Pascal's identity gives

$$
 3C-D_0=G+S. \tag{8}
$$

For example, put $e=\binom{2t-2}{t-2}$. Then $G=2\binom{2t-2}{t-1}-e$ and $S=\binom{2t-1}{t-2}-\binom{2t-1}{t-3}$. Expanding $D_0$ twice gives $3C-D_0-S=2\binom{2t-1}{t-1}-3e=G$. Both $G$ and $S$ exceed three for every $t\ge3$. Indeed $G\ge e\ge4$ and $\binom{2t-1}{t-2}\ge2t-1\ge t+2$. By (7),

$$
 3f\le D_0+3+\max\{G,S\}<3C,
$$

contradicting (2). This proves the strict inequality in the intersecting branch and completes the proof of the size and rigidity assertions. $\square$

## 6. The exceptional level of triples on five indices

Here $N=4$ and $C=3$. For $f=3$ form the graph of the three complementary pairs. Up to relabelling there are precisely three possibilities, all realizable.

* A triangle, with two unused indices. This is (1).
* A star with three leaves, with one unused index.
* A path of three edges, with one unused index.

Indeed three pairwise intersecting edges form a star or a triangle. Otherwise the two disjoint complementary pairs come from $S,T$ in §1. With unequal coefficients, all triples use $i$. A third triple has to use one index on each side, so its complementary edge joins the two disjoint pairs to a path. With equal coefficients each side is admissible, and with two positions per side it has either two units or none. Zero or two nonunits overall gives the full or maximum case, respectively. With four nonunits, an edge must select on each side either both or neither by [P, §3.2 and Lemma 4]. This allows only $S,T$.

The triangle occurs by [P, Theorem 8]. For the path use the iterated wreath product of five copies of the two-point complete graph as in [van Dam, Koolen and Xiong, Example 3](https://arxiv.org/pdf/2404.00567#page=3). Equivalently, on binary words of length five color pairs by their first differing coordinate. In the order of successive doubling from the innermost level to the outermost, the five restricted eigenrows are

$$
 \begin{pmatrix}
 -1&0&0&0&0\\
 1&-2&0&0&0\\
 1&2&-4&0&0\\
 1&2&4&-8&0\\
 1&2&4&8&-16
 \end{pmatrix}.
$$

A complementary pair works exactly when its two columns have three distinct joint values, since the merged triple sum is determined by these columns and the constant row sum. These pairs are $12,15,45$.

For the star start on a $2\times3$ grid. Use relations $A,B,C'$ for same row, same column, and both coordinates different, on distinct points. Their matrices are $I_2\otimes K_3$, $K_2\otimes I_3$, $K_2\otimes K_3$, where $K_n$ is the adjacency matrix of the complete graph. Together with the identity their span is closed under products by $K_n^2=(n-1)I_n+(n-2)K_n$. Double the grid and use relation $D$ between the copies. Double again and use relation $y$ between the two larger copies. At each step every old adjacency matrix becomes block diagonal with two identical blocks. Multiplication of the new complete bipartite adjacency matrix by an old matrix scales it by the old valency, and its square is a multiple of the within-copy all-ones matrix. This proves closure, also justifying the repeated doubling above.

In column order $A,B,C',D,y$ the restricted eigenrows on these 24 points are

$$
 \begin{pmatrix}
 2&1&2&6&-12\\
 2&1&2&-6&0\\
 2&-1&-2&0&0\\
 -1&1&-1&0&0\\
 -1&-1&1&0&0
 \end{pmatrix}.
$$

The first two rows arise from differences between the two copies at each step, the other three from the grid eigenspaces. The complementary pairs passing the three-value test are exactly $Ay,By,Dy$.

## 7. Consequences and scope

The upper bounds and equality arguments apply on interchanging the weighted similarity and its inverse as in [P, §9]. Sharpness for (1) follows there as well. Here are direct witnesses for the other two patterns at $d=5$. Write $P$ for the restricted eigenmatrix, $k_i$ for the valencies and $m_j$ for the multiplicities. By eigenmatrix orthogonality the dual test uses $Q_{ij}=m_jP_{ji}/k_i$ in place of $P_{ij}$. The path example has $k=(1,2,4,8,16)$ and $m=(16,8,4,2,1)$, so $Q$ is its displayed matrix with both orders reversed.

For a dual star, replace each cell of the $2\times3$ grid by four points grouped into two pairs. Within a cell the first two relations are same pair and different pairs on distinct points. Between cells lift $B,A,C'$ in that order to complete bipartite graphs between the corresponding four-point fibers. This is a scheme by the same block multiplication as in §6, since each lifted matrix is a grid matrix tensored with the all-ones matrix of order four. The first three restricted eigenspaces come from the grid and the last two from within the fibers. Thus

$$
 P=\begin{pmatrix}
 1&2&4&-4&-4\\
 1&2&-4&8&-8\\
 1&2&-4&-4&4\\
 1&-2&0&0&0\\
 -1&0&0&0&0
 \end{pmatrix},
 \qquad
 \begin{aligned}
 k&=(1,2,4,8,8),\\
 m&=(2,1,2,6,12).
 \end{aligned}
$$

This gives exactly the star matrix of §6 as $Q$.

Together with [P, Theorems 1 and 7], this gives the second distinct attainable size for every $3\le k\le d-2$. In particular, if $d=2k-1$ and $k\ge4$, attaining the second size determines every level $3\le s\le d$ by [P, Theorem 6]. The full family through the distinguished pair forces the same pattern (1) at each such level. The alternative with both or neither would have given $N$ at the original level. The classification of all inclusion-maximal obstructions remains a separate problem.

**Finite checks.** The accompanying scripts check the small examples by multiplication and test the arithmetic and matching steps. On seven labelled indices there are 29,295 intersecting families of eleven triples. Of these, 9,555 have a common point and force a full family through it by §3. For the others, the pair and clique implications of §2.1 force disjoint feasible triples. The proofs above do not depend on these finite tests.

**Provenance.** Alswek directed the research. OpenAI Codex and collaborating AI agents developed the arguments, prepared the examples and ran the finite checks. This note is separate from the earlier reviewed version. No independent human verification or priority determination is claimed.
