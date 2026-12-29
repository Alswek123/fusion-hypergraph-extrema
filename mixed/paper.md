# Mixed fusion tests and a characteristic-four construction

Research preprint, 29 December 2026. Research direction by Alswek. Mathematical development, writing and computation by OpenAI Codex and collaborating AI agents. No independent human review or formal verification is claimed.

## Abstract

Which individual fusions of pairs and triples force all fusions of a symmetric association scheme? We give the six inclusion-maximal obstructions for $d\ge5$ nonidentity relations, and the exact tradeoff between the numbers of pair and triple tests. One obstruction requires a family in which every triple through a specified pair fuses and both members of that pair can fuse individually with a third relation. We realize it for all $d$ using an abelian group of exponent four. More generally, we give a necessary and sufficient subspace condition for a family of simultaneous fissions on these groups.

## 1. The classification

A test $S$ merges the nonidentity relations with labels in $S$ into one relation, leaving all others separate. Passing means the result is again an association scheme. A list of tests **forces** amorphicity if every symmetric association scheme passing the list admits every partition of its nonidentity relations as a fusion. The number of points may vary. Let $G$ and $H$ be the full lists of passing pairs and triples. We study containment in the pair $(G,H)$, so additional passing tests are allowed.

The pair graph was studied in [1], and [2] studied the triple hypergraph and asked an extremal question. Our earlier preprint [3] classified the maximal obstructions for triples alone. Here the presence of pairs changes the local argument as well as the list of maximal examples. We will use the similarity and the triple lemmas of [3]. In particular, the present classification is a consequence of those results together with a new case analysis and a realization of the additional obstruction.

Call a system on a vertex set complete when it contains all pairs and triples there. A path system consists of the consecutive pairs and consecutive triples in a linear order. A list is separating if any two labels occur in different sets of tests, that is, there are no twins.

**Theorem 1.** On $d\ge5$ labels, a list of pairs and triples fails to force amorphicity if and only if it is contained, up to relabelling, in one of the following lists. Each list is realized exactly by a non-amorphic symmetric scheme and is maximal by inclusion.

* **A.** A complete system on $d-1$ labels, omitting the last label.
* **B.** All tests using both or neither of two fixed labels.
* **P.** A path system on all labels.
* **D.** Choose three labels forming a set $J$ and a fourth label $x$. Use all pairs on $J$, all triples on $J\cup\{x\}$, and the path system on the complement of $J$ with endpoint $x$.
* **C.** Choose $J=\{i,y,p\}$. Use all pairs on $J$, all triples containing $iy$, and the complete system on the complement of $J$.
* **E.** Two disjoint complete systems of orders $a,b\ge4$ with $a+b=d$.

Only E requires $d\ge8$. In particular the disconnected example with a component of order three can be enlarged to C. In D the short path of order two at $d=5$ supplies just a pair. The result holds also for tests on nonprincipal primitive idempotents.

**Theorem 2.** Write $N=p+2t+1$. The largest number $M(p,t)$ of labels $d\ge5$ on which some $p$ pairs and $t$ triples force amorphicity is

$$
 M(p,t)=
 \begin{cases}
 N & p\ge4 \ \text{or}\ (p,t)=(3,1),\\
 N-1 & \text{otherwise},
 \end{cases}
$$

provided the displayed value is at least five. If it is less than five there is no such list. For instance three pairs and one triple can force on six labels, but three pairs and two triples can force on at most seven.

## 2. From mixed tests to six obstructions

We use a symmetric association scheme in the sense of a partition into nonempty symmetric relations including the diagonal, whose adjacency matrices span a multiplication-closed space. We recall the precise inputs from [3, §§2–4]. For a set $S$ of nonidentity labels write $L(S)$ for the zero-sum vectors supported on $S$. On the zero-sum space the inverse restricted eigenmatrix map $\Psi$ is a similarity to a space on the nonprincipal rows. The diagonal metrics have entries inverse to the valencies and multiplicities respectively. Write $W(S)=\Psi L(S)$. A set passes exactly if $W(S)$ is a partition space, a direct sum of difference spaces on disjoint row blocks. We call a vector $e_a-e_b$ a root. Restricting a partition space to a coordinate set, by imposing zero outside the set, gives a partition space. A passing pair corresponds to a root line. Intersecting passing sets have a passing union.

Every component of $G$ is a path or a clique. If $G$ is complete the scheme is amorphic. A passing triple has either a row triple $L(abc)$ or a matching $L(ab)\oplus L(cd)$ as image. Here and below concatenation denotes a set of distinct labels, with the alphabet local to the argument. The following two facts are [3, Lemmas 3 and 4].

* If two passing triples meet just in $z$ and the pair opposite $z$ in the first does not pass, the pair opposite $z$ in the second consists of twins.
* If two passing triples meet in a nonpassing pair, their images are distinct perfect matchings on the same four rows $X$. The image of their union is $L(X)$.

The twins in the first statement remain twins in the full mixed list. To see this, use the notation of the proof of [3, Lemma 3]. The first triple $T$ has a matching on $X$, the second is $zuv$, and $W(T\cup\{u,v\})=L(X)\oplus L(fg)$ with $W(uv)=L(fg)$. The preimage of $L(X)$ inside this union is characterized by $w_u/k_u=w_v/k_v$, where $k$ denotes valencies. A passing pair $ur$ for $r\in T$ could neither map to $L(fg)$ nor satisfy that equation. If $r$ is outside the union, the image root avoids $X$ by orthogonality to $W(T)$. This contradicts the nonzero pairing of $e_u-e_r$ with $e_z-(k_ue_u+k_ve_v)/(k_u+k_v)$, whose image is in $L(X)$. This excludes every separating pair.

Suppose a non-amorphic scheme is given. If the full list misses a label or has twins we have A or B. Otherwise each connected component has at least three vertices. In the disconnected case, a component of order three gives containment in C by taking it to be $J$. With all components of order at least four we can group them into two parts for E. We now assume connectedness and separation for the full mixed list.

A crossing test cuts a triple $T$ when their intersection is a nonempty proper subset of $T$. It divides $T$ into a singleton and a pair. At least two different cuts occur on each $T$ by separation. If $W(T)$ is a row triple, the pair side of each cut passes. For an intersection of size two use the second fact above or the pair test itself. At a singleton intersection the pairing between the two spaces has rank one and its kernel on $W(T)$ is the image of the opposite pair. Some generating root of the crossing space meets the row triple, necessarily in one row since the spaces have zero intersection. Its kernel on the triple is a root line. Thus $T$ is connected in $G$.

### 2.1. A matching with a crossing pair

Call a matching triple strong if another passing triple meets it in a nonpassing pair. Suppose $T$ is a matching triple that is not strong. At most one pair in $T$ can pass, because different root lines in its image are orthogonal. A cut with nonpassing pair side therefore occurs. It must come from a pair $ip$ crossing $T$ at $i$, by the two facts and the definition of strong.

Write $W(T)=L(ab)\oplus L(cd)$ and $X=\{a,b,c,d\}$. The root for $ip$ must meet both row pairs by the rank-one kernel argument. Take it to be $ac$. Then for $U=T\cup\{p\}$ we have $W(U)=L(X)$. Every cut with nonpassing pair side comes from a bridge between these same row pairs, so its preimage is in $L(U)$ and the outside endpoint must be $p$. There are at most two such bridges since they must be pairwise incident and form a bipartite graph.

If there are two, say for $ip,yp$, the images of $e_i-e_p,e_y-e_p$ have the same coordinate sum on $ab$ since their difference belongs to $W(T)$. Thus their signed scales from $ab$ to $cd$ agree. The bridges meet in one endpoint, so subtraction gives a root line for $iy$. With only one bridge a second cut has passing pair side, necessarily containing $i$. Denote this pair by $iy$ in either case and write $T=iyx$. Then $iy$ is its unique passing pair.

No pair or triple meeting $T$ only at $i$ or $y$ can pass except the bridges, by the mixed twin observation and the bridge argument. A passing triple meeting $T$ in two labels must contain $iy$ by the choice of $T$. A passing test through $p$ missing $T$ is impossible, since every generating root would avoid $X$ by orthogonality to $W(T)$, whereas the test pairs nontrivially with $ip$. A passing test meeting $U$ in $xp$ would make $W(xp)$ a root line by restriction to $X$. It is orthogonal to $W(iy)$, hence must be the other matching line, impossible since $p$ is outside $T$. These cases give containment in C.

### 2.2. When every matching triple is strong

We detail the changes to [3, §4]. A strong pair of triples $xyi,xyj$ with $xy$ nonpassing gives a block $U=xyij$ mapping to $L(X)$ on four rows. A crossing triple cannot use two labels of $U$ by [3, §4.1], since the singleton-intersection lemma still gives mixed twins. A test meeting $U$ just in $x$ makes $W(U\setminus\{x\})$ a row triple. Indeed some root of that test meets $X$ in one row, so its kernel on $L(X)$ is the row triple on the other three rows. The same argument applies at any other crossing label. Thus the crossing cannot be at $i$ or $j$ since the complementary triple there is a matching.

Connectivity and $d\ge5$ give a crossing, say at $x$. Restriction to the resulting row triple shows that $yi,yj$ pass. A crossing at $y$ would now give two passing pairs in a matching. All crossings therefore use only $x$. The interior $yij$ is connected in $G$, and no pair from $x$ to the interior passes.

For clarity we recall why only one such block can occur. Distinct blocks have disjoint interiors by the attachment rule, since the two defining triples share two labels. Their interior row triples are disjoint by orthogonality. Normalize the masses and similarity as in [3, §4.2]. For each block, deleting $i$ leaves the list connected on the remaining labels, since $xyj$ remains and all exterior tests attach only at $x$. Likewise for $j$. Thus the two deletions still give partition spaces with two parts. In the notation of [3, (2)] one part is $ac$ for $i$ and $ab$ for $j$. Exterior roots avoid the interior rows $a,b,c$. Consequently [3, (3)–(4)] apply unchanged. Each of these sets $D_l$ has a nonzero coefficient $c_l$ satisfying, for distinct deleted labels,

$$
 \frac{m(D_l\cap D_h)}{m(D_l)m(D_h)}=1-\frac1{c_lc_h}.
$$

Two blocks would have all cross products equal to one, forcing coefficients $c,c$ and $1/c,1/c$. The sets within each block meet, requiring both $c^2>1$ and $1/c^2>1$. Moreover [3, §4.3] uses only the two defining triples and the two interior pairs to show that at most one exterior pair can pass through $x$.

With no blocks, every triple is connected in $G$, giving P since a connected clique is excluded. With one block, remove its three interior labels. The remaining tests are connected and every remaining triple is connected in the induced pair graph. That graph must be a path with endpoint $x$ by the exterior degree bound, including the two-vertex case. Hence D contains all tests.

## 3. A family of simultaneous fissions

Here is the construction needed for C. We describe more general fissions since the extra freedom makes the role of the signs transparent. The underlying unsplit family has known parameters, those of a $(q,q)$ Latin packing in $\mathbb Z_4^{2m}$, as in [4, Theorem 5.3]. We make no claim that the underlying packing is new. The aim is to direct the spectral support of each signed difference to a chosen color.

### 3.1. Group and characters

Let $K=\mathbb F_q$ with $q=2^m$ and $m\ge2$, and write $\operatorname{tr}$ for absolute trace. Choose $R$ of trace one. Use the abelian group of pairs $(y,x)$ of vectors in $K^2$ with addition

$$
 (y,x)+(z,w)=(y+z,x+w+\sqrt{yz}),
$$

where the product and square root in the last entry are coordinatewise. The carry is symmetric and additive in each argument, so the law is associative and commutative. The inverse is $(y,x+y)$. Doubling sends $(y,x)$ to $(0,y)$, so the group is isomorphic to $\mathbb Z_4^{2m}$, for example by lifting a binary basis of the low coordinates. The order is $q^4$.

Choose a function $L:K\to\mathbb Z/4$ satisfying

$$
 L(0)=0,\qquad L(z+w)=L(z)+L(w)+2\operatorname{tr}(zw).
$$

On a binary basis $b_k$ take diagonal terms $\operatorname{tr}(b_k)$ times the individual bits and add $2\operatorname{tr}(b_kb_l)$ times each bit product for $k<l$. Expansion using binary addition gives the formula since $\operatorname{tr}(b_k^2)=\operatorname{tr}(b_k)$. In particular $L(z)$ has parity $\operatorname{tr}(z)$. Put $B(y,u)=y_1u_2+y_2u_1$ and $\iota=\sqrt{-1}$. The characters indexed by $(u,z)$ are

$$
 \chi_{u,z}(y,x)=
 \iota^{L(y_1u_2)-L(y_2u_1)}
 (-1)^{\operatorname{tr}(B(x,u)+B(y,z))}.
 \tag{1}
$$

The polarization terms cancel the carry by $\operatorname{tr}(\sqrt{ab}\,c)=\operatorname{tr}(abc^2)$. Restriction to $y=0$ distinguishes $u$, and with $u$ fixed the remaining characters distinguish $z$. This is the full character list.

### 3.2. Directions and contrasts

Set $v_i=(1,i),w_i=(0,1)$ for $i\in K$, and $v_\infty=(0,1),w_\infty=(1,0)$. For $y\ne0$ write uniquely

$$
 y=t v_i,\quad x=t(hv_i+f w_i),\qquad t\ne0 .
$$

Use one axis color for $y=0,x\ne0$. The other colors are indexed by $a\in K$, with color $a$ defined by $f=F_i(a)$, where

$$
 \begin{aligned}
 A_i&=(i+R)\sqrt{i},& D_i&=i^2+i+R^2,& F_i(a)&=A_i+aD_i,\\
 A_\infty&=0,&D_\infty&=1,& F_\infty(a)&=a .
 \end{aligned}
$$

Every $D_i$ is nonzero since the finite ones have trace one. Thus all colors occur. Use the same convention on frequencies, writing $u=s v_j,z=s(gv_j+\lambda w_j)$ for $u\ne0$, with frequency color $b$ when $\lambda=F_j(b)$.

On color $a$ define, for $\tau\in\ker\operatorname{tr}$, the signed function supported there with values

$$
 S_{a,\tau}(y,x)=(-1)^{\operatorname{tr}(\tau(h+H_i(a)))},
 \qquad H_i(a)=\sqrt i+a(i+1),\quad H_\infty(a)=0.
$$

Taking inverses changes $h$ by one, so all these functions are symmetric. Write $\widehat S$ for the sum against (1). For $u\ne0$ put $G_j(b)=bj+\sqrt j$ for finite $j$ and $G_\infty(b)=b$.

**Lemma 3.** At nonprincipal frequencies the axis has character sum $q^2\mathbf1_{u=0}-1$. For $\tau=0$ the sum of the color indicator is $q^2\mathbf1_{u\ne0,\,b=a}-q$. For nonzero $\tau$ the sum vanishes for $u=0$ and otherwise is

$$
 \widehat S_{a,\tau}(u,z)=q^2\,\mathbf1_{b=a+\tau}\,
 \iota^{L(\tau)}(-1)^{\operatorname{tr}(\tau(g+G_j(b)))} .
 \tag{2}
$$

In particular the factor $\iota^{L(\tau)}$ is real. At the principal frequency the sums are the sizes $q^2-1$ for the axis, $q(q^2-1)$ for each unsplit color, and zero for nonzero contrasts.

**Proof.** The axis formula follows by summing over $x$. For $u=0$ a nonzero contrast sums to zero over $h$. An unsplit color has $q$ choices of $h$ for every $y\ne0$, giving the asserted values. With $u\ne0$ and $\tau=0$, summation over $h$ leaves just $i=j$, where the two arguments of $L$ coincide. The remaining sum is $q$ times the sum over $t\ne0$ of the additive character at $st(F_j(a)+\lambda)$.

For $\tau\ne0$ the sum over $h$ forces $i\ne j$ and $stB(v_i,v_j)=\tau$, leaving one $t$ and a factor $q$ for each such $i$. For finite $i,j$, write $r=i+j$. The arguments of $L$ sum to $\tau$, so by polarization the fourth-root factor is $\iota^{L(\tau)}$ times a sign with exponent $\operatorname{tr}(\tau^2 i/r)=\operatorname{tr}(\tau^2 j/r)$. Extract $q\iota^{L(\tau)}(-1)^{\operatorname{tr}(\tau g)}$. The remaining sign exponent is

$$
 \begin{aligned}
 &\operatorname{tr}\left(\tau^2 i+\tau a(i+1)
       +\frac{\tau(F_i(a)+\lambda)+\tau^2j}{r}\right)\\
 &\hspace{14mm}=\operatorname{tr}\left(\tau a j+
              \frac{\tau(F_j(a+\tau)+\lambda)}{r}\right).
 \end{aligned}
$$

Indeed $D_i+D_j=r^2+r$ and

$$
 \frac{A_i+A_j}{r}=\sqrt r+\sqrt j+\frac{j+R}{\sqrt r}.
$$

Use $\operatorname{tr}(\tau\sqrt z)=\operatorname{tr}(\tau^2 z)$ on each term. For $i=\infty$ and finite $j$ the remaining exponent is $\operatorname{tr}(\tau a j)$, supplying the missing zero in the sum on $1/r$. This yields the factor $q$ exactly at $\lambda=F_j(a+\tau)$. There $\operatorname{tr}(\tau a j)=\operatorname{tr}(\tau G_j(a+\tau))$.

For $j=\infty$ the finite directions have remaining exponent $\operatorname{tr}((\tau^2+\tau a+\tau\lambda)i+\tau a)$. Summing gives the required factor at $\lambda=a+\tau$, since $\operatorname{tr}(\tau a)=\operatorname{tr}(\tau(a+\tau))$. In either infinite-direction computation the possible sign change in $L(\tau)$ does not matter since it is even. This proves (2).

### 3.3. The subspace criterion

For each $a\in K$ choose a binary subspace $T_a\le\ker\operatorname{tr}$. Split its color by the functional $\tau\mapsto\operatorname{tr}(\tau(h+H_i(a)))$ on $T_a$. Nondegeneracy of the trace pairing makes all $|T_a|$ cells nonempty, of equal size. Use these colors of group differences and the unsplit axis as the nonidentity relations.

**Theorem 4.** These relations form a symmetric association scheme if and only if for every $b$ the set

$$
 I_b=\{0\}\cup\{\tau\ne0:\tau\in T_{b+\tau}\}
$$

is itself a binary subspace.

**Proof.** By binary Fourier inversion, the new indicators of color $a$ and the contrasts for $\tau\in T_a$ span the same space. Characters simultaneously diagonalize the translation matrices. The unsplit sums distinguish the principal row, the axis frequencies and each of the $q$ nonaxis frequency colors. Inside $b$, formula (2) distinguishes exactly $2^{\dim\langle I_b\rangle}$ different rows. Indeed each relevant $\tau$ occurs from exactly one source $a=b+\tau$. The fixed signs do not affect equality of rows and $g+G_j(b)$ runs through the field even at one direction and scale.

A unital space of diagonal matrices is an algebra exactly when its dimension equals the number of distinct joint rows, by interpolation. Here the dimension is $2+\sum_a|T_a|=2+\sum_b|I_b|$ by counting each nonzero contrast once. The row count is $2+\sum_b|\langle I_b\rangle|$, proving the assertion.

For example we may take any directed graph within each trace class having indegree and outdegree at most one, with no loops. For an edge $a\to b$ use $T_a=\{0,b+a\}$, and use the zero subspace at vertices with no outgoing edge. The incoming sets automatically satisfy the criterion. The theorem also allows splitting one source into arbitrarily many cells by increasing $m$.

### 3.4. Realizing C

Take just one edge $0\to\tau$ with nonzero $\tau$ of trace zero. Call the halves of color zero $i,y$ and call the target $p$. The remaining $q-1$ colors including the axis are ordinary. Normalize restricted rows by adding $q/2,q/2,q$ on the three special colors, $q$ on each other field color and $1$ on the axis, then dividing by $q^2$. These operations preserve equality after any prescribed block sums. The three special rows become

$$
 (1/2,1/2,0),\qquad(1/2,-1/2,1),\qquad(-1/2,1/2,1)
$$

with other entries zero. The ordinary rows are coordinate units. This follows by taking half the sum and half the difference of the unsplit and signed columns. Group the ordinary colors arbitrarily into $d-3$ nonempty groups, where $5\le d\le q+2$. The same row description holds with one unit per group, so this is still a scheme.

All pairs on $i,y,p$ pass, since each merger leaves exactly two distinct special rows. Merging $i,y$ leaves just coordinate units, hence every subsequent fusion passes. All tests on ordinary labels pass as well. Merging $p$ with a single ordinary label fails, as the three special rows and the ordinary units all stay distinct. Thus the example is non-amorphic and contains C. Taking the least power of two $q\ge d-2$ uses fewer than $16(d-2)^4$ points.

The axis left by itself gives an imprimitive scheme. We may also take $q\ge d-1$ and merge the axis with an ordinary field color first. Then every relation graph is connected. Indeed each ordinary group has weight $w\ge q$ in the normalization, valency $w(q^2-1)$ and largest restricted eigenvalue at most $q^2-w$. On the special colors the corresponding strict inequalities follow from the three displayed rows. Thus each valency is a simple eigenvalue, giving primitivity.

The same three normalized rows occur in a four-class example of negative Latin square type [5, §6.1]. The construction here works with positive sign and arbitrarily many ordinary colors. The different signed entries in [6, §8.4] do not give the two extra passing pairs used here.

## 4. Sharpness and duality

For the remaining lists we use the realizations from [3, §5.2], specifying the needed pairs. An affine plane with its directions grouped into any prescribed number of nonempty classes gives an amorphic inner or outer factor. A wreath product replaces each point of the outer factor by a copy of the inner factor, using the outer colors between copies. Tests within either factor persist.

* For A use an inner factor of $d-1$ colors and one outer color. For E use factors with $a,b$ colors. A product of two distinct inner colors is positive on a third inner color and zero between copies, precluding arbitrary mergers.
* For B use the examples from [2, §5] and [5, §5.2] with sufficiently large admissible field order. The required pairs follow also from [6, Theorem 2]. Alternatively, in the compression argument of [3, §5.3] the distinguished pair maps to a single row pair and each ordinary difference maps to a scaled ordinary root by orthogonal lifting.
* For P start with a two-point scheme, repeatedly doubling the number of points with one new color between copies. Consecutive intervals pass by grouping doubling steps. The square of the second color is positive on the first and zero on the third.
* For D start with the three perfect matchings of the Klein four-group and double repeatedly. Each pair of matchings passes. At the first doubling all four triples pass because the retained graph is a perfect matching or complete bipartite. The three matching matrices multiply in pairs to the third, ruling out amorphicity. Subsequent doubling gives the required path starting with the first doubling color.

To see incomparability, P has a connected triangle-free pair graph, whereas each other pair graph has a triangle and exactly two components. Between two of the latter lists, containment forces the same partition into components. Their sizes distinguish the types except for C and D, and B at $d=5$. In D the crossing triples take any of the three pairs from the three-label component with a fixed external label. In C they take just one fixed pair with every external label. They cannot contain each other, including when the components of size three are interchanged. At $d=5$ the crossing triples of B take both labels of the smaller component, reversing the pattern. Within a type all lists of the same component sizes have equal cardinality. This proves maximality and exact realization using the upper bound.

The upper proof also works for the inverse similarity. All examples except possibly B are abelian translation schemes, so Fourier duality realizes their lists on the idempotent side by [3, §5.3]. For B the compressed pair and all ordinary labels correspond on the two sides, so the same argument there transports both the pairs and triples. This proves Theorem 1.

## 5. The exact tradeoff

Call a list linear if distinct tests meet in at most one label. The classification gives a simple test for a connected, separating, linear list. It fails to force exactly if all tests are intervals in one order, or there are labels $i,y,g,x$ with the following tests.

* There is a triple $iyx$ and a pair $ig$, and possibly also $yg$.
* Apart from these, all tests avoid $i,y,g$.

Indeed A, B and E are excluded. In D one must use a crossing triple to connect the two sides. It uses two interior labels and the endpoint. No other triple on the four labels can occur by linearity. The third interior label must be attached by one or both available pairs, giving the displayed pattern. In C the same reasoning applies since two crossing triples would share a pair, as would the interior triple and a crossing triple. Conversely C contains this pattern with arbitrary tests on the remaining labels. The interval case is P.

**Upper bounds.** A forcing list is separating and connected. The first assertion follows from B. For the second, use A for a missing vertex, B for a two-label component, C for a three-label component, and E otherwise. The bipartite incidence graph has $d+p+t$ vertices and $2p+3t$ edges, so $d\le N$. At equality it is a tree and the list is linear. Remove the relation leaves. Every triple still has degree at least two by separation, and the degrees of surviving relation vertices have not changed. Hence all leaves are pair tests. There must be at least two, since $d\ge5$ requires more than one test.

With two leaves the remaining tree is a path. Consecutive tests share one vertex, each triple has one private label, and each terminal pair has one private label. Insert the private triple labels between their shared vertices and the terminal labels at the ends. This realizes all tests as intervals. This excludes equality for $p\le2$.

Let $p=3,t\ge2$. If there are three leaves, all pairs are leaves and there is exactly one vertex of degree three. At least one arm from it to a leaf contains a degree-two triple since there are at least two triples. The final triple of that arm and the terminal pair give precisely the displayed pattern with $y,g$ private. Thus C excludes equality.

**Constructions.** For pure triples take the loose cycle on $t\ge3$ edges, formed by adding a private label to each edge of an ordinary cycle. It is connected, linear and separating. A cycle in the incidence graph excludes the interval case, since the leftmost test on a cycle would have to meet two others in distinct labels, but can only meet later intervals at its right endpoint.

For $1\le p\le3$ and $t\ge2$ start with a cycle on $t+1$ vertices, keep one edge as a pair and enlarge each other edge by one private label. Add $p-1$ new pair leaves at the same cycle vertex not incident to the first pair. Both endpoints of the first pair occur in distinct triples, and the additional pairs attach at a vertex already in two triples. Thus the displayed pattern is absent. The connected linear list is separating and has an incidence cycle. These constructions give $N-1$.

For $p=3,t=1$ attach one pair leaf at each vertex of a triple. No two tests share more than one label and the triple has no private vertex. It cannot be an interval with three other intervals meeting it separately at all three positions. For $p\ge4,t\ge1$ enlarge every edge of a path of length $t$ by a private label. Attach $p-2$ pair leaves to the first path vertex and extend the last by a two-edge path of pairs. No exceptional pattern occurs. The first vertex belongs to at least three tests, impossible for linear intervals. Both constructions are connected and separating. For $p\ge4,t=0$ use a star. These give $N$, completing Theorem 2.

## 6. A polynomial decision procedure

The accompanying program **decide.py** accepts any list as in Theorem 1. First handle a missing label, twins or disconnected components as in §2. For C and D, try every three-set $J$. Tests crossing $J$ must all be triples using two of its labels. A fixed inside pair suffices for C. A fixed outside label $x$ allows D precisely when the remaining exterior tests fit a path with endpoint $x$. The exterior is connected since all contact with $J$ is at $x$. Thus for both D and P we need only test connected instances for a path order.

Here are details of a direct ordering algorithm. Up to three labels use exhaustive search. Otherwise discard for now all tests properly contained in others. In any valid order the remaining maximal tests have strictly increasing right endpoints when sorted by left endpoint. Their intersection graph is connected since the list spans and is connected. Pick an intersecting pair and put the second to the right, using reflection if necessary. For any maximal test $e$ with one neighbor already oriented relative to it, any other neighbor is on the same side exactly when their intersections with $e$ are nested. Indeed on one side they are prefixes or suffixes, and on opposite sides they are a proper prefix and a proper suffix. Thus a traversal determines every start position up to translation. For a right neighbor $g$ the difference of starts is $|e\setminus g|$. Reject the wrong span.

Match labels to positions by their incidence signatures in the maximal tests. Equal signatures must form an interval, since a maximal interval entering strictly between equal signatures and leaving before their next occurrence would be contained in another maximal interval. Also a class has at most two positions. A class of three would fill an entire triple with no intersection with the rest. Reject violations of these conditions. The discarded tests are pairs. A pair across two distinct classes forces the touching end of each, and a pair within a class works automatically. A required endpoint imposes the same sort of constraint, allowing final reflection. Fill the remaining positions arbitrarily within each class and check the entire list. The algorithm uses polynomially many set operations and returns a containing obstruction whenever one exists.

For example, on eight labels the tests $123,14,25,367,78$ fit C with fixed pair $67$ and third label $8$. On six labels $123,14,25,36$ force by Theorem 2 and its construction.

## 7. Verification and references

The script **spectra.py** checks the unsplit spectra and the signed contrasts by an independent integer Fourier transform. The script **direct.py** tests the concrete group at $q=4$ by multiplication of adjacency matrices, including all set partitions after one split. The script **templates.py** enumerates all 273,641 labelled templates from five to nine labels, checks for containments using representatives and symmetry, verifies extremal witnesses, and compares the decision code with finite tests. The proofs above do not depend on finite enumeration.

[1] Edwin R. van Dam, Jack H. Koolen and Yanzhen Xiong, [Characterizations of amorphic schemes and fusions of pairs](https://arxiv.org/abs/2404.00567), Journal of Combinatorial Theory A **215** (2025), 106045.

[2] Yanzhen Xiong, [Characterizations of amorphic association schemes in terms of fusing triples](https://arxiv.org/pdf/2604.27360#page=10), §5.

[3] [Which triples force an association scheme to be amorphic?](https://github.com/Alswek123/fusion-hypergraph-extrema/tree/4bc32a926986501b60bf7a15d1e60223f08be127/obstructions), companion preprint and programs. The present paper uses its weighted-space framework and local lemmas.

[4] Jonathan Jedwab and Shuxing Li, [Packings of partial difference sets](https://www.sfu.ca/~jed/Papers/Jedwab%20Li.%20PDS%20packings.%202021.pdf#page=23), Combinatorial Theory **1** (2021), Theorem 5.3.

[5] Edwin R. van Dam, Jack H. Koolen and Yanzhen Xiong, [Almost amorphic association schemes](https://arxiv.org/abs/2604.06538), §§5–6.

[6] [Sharp bounds for fusion hypergraphs of non-amorphic association schemes](https://rstation.ai/problems/math/papers/233/v1), rStation math_233, version 1. The new mixed classification and signed construction are outside the scope of the earlier review.
