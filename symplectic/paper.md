# Single mergers and a maximal family of fusion partitions

Research preprint, 29 December 2026. Research direction by Alswek. Proofs, computation and writing by OpenAI Codex and collaborating AI agents. No independent human review or formal verification is claimed.

## Abstract

We construct primitive symmetric association schemes on $16N^2$ points with $N+1$ nonidentity relations for $N=4^r$, $r\ge2$. The results of all tests that merge just one set and leave every other relation separate are invariant under every permutation of $N$ labels. The simultaneous fusion partitions recover an affine symplectic geometry on those labels. We prove a rigidity theorem among all symmetric schemes. Just $4r+1$ specified successful fusions force either amorphicity or this entire family, proving that it is maximal by inclusion among non-amorphic examples. The first nontrivial fusions lose $N/4$ classes. We classify all fusions through loss $N/2$ and show that involving the extra label costs at least $\lceil3N/5\rceil$, with equality attained. The distinction concerns labelled fusion data. It does not count nonisomorphic underlying schemes.

## 1. Questions and results

A symmetric association scheme partitions the ordered pairs of a finite point set into nonempty symmetric relations including the diagonal, with adjacency matrices spanning a multiplication-closed space. Its class number $d$ counts the nonidentity relations. A partition of these $d$ labels is a **fusion** if the unions within its blocks, together with the diagonal, again form a scheme. Define the loss of a partition $\pi$ to be $d-|\pi|$. A single merger has exactly one nonsingleton block. It can merge arbitrarily many labels.

Fusions of pairs and triples have been used to recognize amorphic schemes, those admitting every partition [1,2]. In a special connected and separating regime, triples and at most one more pair determine every fusion [3]. We ask what information all single mergers together can miss in a primitive scheme. The family here comes from simultaneous fissions [4]. Its normalized table involves a classical symplectic design [5]. The results below concern the fusion data associated with this table.

Fix $r\ge2$, $s=2^r$, $N=s^2$ and a binary symplectic space $(V,B)$ of dimension $2r$. Write $\Omega$ for one extra label. A pair in a partition of the labels means a block of size two. In all descriptions, unspecified labels remain singletons.

**Theorem 1.** There is a primitive symmetric scheme with labels $V\cup\{\Omega\}$ on $16N^2$ points with the following properties.

* The only sets of size at least two passing as single mergers are $V$, the sets $V\setminus\{x\}$ for $x\in V$, and the full set.
* The least positive loss of a fusion is $N/4$. The $2(N-1)$ fusions at that loss are exactly the pairings $x\leftrightarrow x+h$ on the affine hyperplane $B(x,h)=c$, with $0\ne h\in V$ and $c\in\mathbb F_2$.
* These minimum-loss fusions alone determine the affine symplectic geometry. Their label stabilizer and that of the entire fusion family both equal $\operatorname{ASp}(V,B)$ fixing $\Omega$.

Consequently exactly $N!/|\operatorname{ASp}(V,B)|$ different full fusion families occur by relabelling $V$ in this construction, all giving identical answers to every single merger and every test of loss below $N/4$. All the labels in $V$ even have the same valency. For $N=16$ this already gives $1,816,214,400$ families. This argument compares lists on a common set of labels. They are isomorphic under relabelling.

**Theorem 2 (rigidity from $4r+1$ tests).** Identify $V$ with the even-weight binary words of length $2r+1$, with $B$ the dot product. This restriction is alternating and nonsingular since the all-ones word has odd weight. For $1\le i\le 2r$ let $u_i$ have ones in positions $i,2r+1$ only. Let $J$ be spanned by the $r$ disjoint pairs of positions $(1,2),(3,4),\ldots,(2r-1,2r)$, each pair denoting its indicator word. Thus $J^\perp=J$. Prescribe the following partitions.

* Both hyperplane pairings in Theorem 1 for each direction $u_i$.
* The cosets of $J$, with $\Omega$ joined to $J$.

Every symmetric association scheme on these labels passing the prescribed tests is amorphic or has exactly the fusion family in Theorem 1. All these tests pass in our example. For the coset test we may take $Q$ to be half the word weight modulo two plus the sum of the odd positions up to $2r-1$. Its polar form is $B$, and it vanishes on $J$. The character sum of $(-1)^Q$ on any other coset of $J$ vanishes, so its total sum is $s$. For this choice $H$ in §2 fixes every coset indicator by the same summation. Any other such positive form differs by $B(\cdot,c)$ with $Q(c)=0$ by completing the square, so only the rows of $H$ are translated. Consequently the full family is inclusion-maximal among those realizable by non-amorphic symmetric schemes. Adding any one failed partition to the prescribed tests forces amorphicity.

Within this test format the logarithmic order is necessary. In fact keep the coset test and any hyperplane pairings whose directions span a space $D$ of dimension below $r$. Take a nonzero $z\in J\cap D^\perp$ and choose $t\in D^\perp\cap z^\perp$ independent of $z$, possible by dimension. Then $x\mapsto x+B(x,t)z$ fixes every $J$ coset and preserves each prescribed matching. It is invertible but not symplectic, since the cross terms in the transformed form are the nonzero alternating form made from the independent functionals $B(\cdot,t),B(\cdot,z)$. By Theorem 1 this relabelling gives a different non-amorphic fusion family passing all those tests. This lower bound concerns the stated format only.

**Theorem 3.** The positive losses at most $N/2$ are exactly

$$
 \left\{\frac N2(1-2^{-a}):1\le a\le r\right\}
 \ \cup\ \left\{\frac{7N}{16},\frac N2\right\}.
$$

We give the full structural list in §6. The value $7N/16$ coincides with the term $a=3$ when $r\ge3$ but has additional realizations. For $N=16$ the positive losses in this range are $4,6,7,8$.

## 2. Realization and the partition criterion

Take a quadratic form $Q$ with polar form $B$ and $\sum_{v\in V}(-1)^{Q(v)}=s$. Such a form is given in dual coordinates by $Q(a,h)=h(a)$. Put

$$
 H_{yx}=s^{-1}(-1)^{Q(x+y)},\qquad O=\operatorname{diag}(H,1).
$$

The last coordinate is $\Omega$. The matrix $H$ is symmetric, its row sums are one, and two distinct rows are orthogonal since their sign product is a nonconstant linear character up to sign.

**Realization.** We specify the substitution in [4, §3] and identify its entire table. Use $q=2s$, $n=q^2=4N$, $K=\mathbb F_q$ and $U=\ker\operatorname{tr}_{K/\mathbb F_2}$. Take $T_a=U$ for $a\in U$, and $T_a=0$ otherwise. The incoming subspaces of [4, Theorem 4] equal these same subspaces. Group all nonsplit colors including the axis into $\Omega$. The remaining labels are $x=(a,h)\in U\times U^\vee$, the source and the functional distinguishing its $s$ parts.

Here is how the character sums in [4, Lemma 3] specialize. Denote by $L$ the refinement with values modulo four used there, so $L(t+u)=L(t)+L(u)+2\operatorname{tr}(tu)$, with $L(0)=0$. The indicator of $(a,h)$ is $1/s$ times the sum over $t\in U$ of its signed contrasts weighted by $(-1)^{h(t)}$. At a frequency of base color $b\in U$ with functional $g$, only $t=a+b$ contributes to the nonconstant part of the sum. Here $g(t)=\operatorname{tr}(t(g_0+G_j(b)))$ in the notation of [4, §3.2], writing $g_0$ for its free high coordinate. As this coordinate varies, $g$ takes every value in $U^\vee$ by nondegeneracy of the trace pairing. The restricted eigenvalue at $y=(b,g)$ is thus

$$
 P_{y,x}=-2+\frac{n}{s}(-1)^{L(a+b)/2+(h+g)(a+b)} .
$$

At every remaining nonprincipal frequency it is $-2$. The form $Q(a,h)=L(a)/2+h(a)$ is defined since $L$ is even on $U$. Its polar form is $\operatorname{tr}(ab)+h(b)+g(a)$, nonsingular by varying $g$ and then $b$. Summation over $h$ gives the required positive sign sum $s$. All nonsingular alternating forms of the same dimension have symplectic bases, so we may use these coordinates on $V$.

With weights $w_x=2$ on $V$ and $w_\Omega=2N+1$, we have $\sum w_x=n+1$ over all labels. The valencies are $w_x(n-1)$ by the cell sizes in [4]. The last column follows by row sums, giving the entire restricted table

$$
 P_{y,x}=n O_{y,x}-w_x .
 \tag{1}
$$

In particular the remaining nonprincipal frequencies give a single row, and the $N+1$ rows are distinct. This proves the grouping is a fusion. The group in [4] has order $q^4=16N^2$. For each label the largest restricted eigenvalue is strictly below its valency, by (1). Each relation graph is therefore connected, proving primitivity.

**Criterion.** For a partition $\pi$ let $U_\pi$ be its block-constant space, $W_\pi=U_\pi^\perp$ the span of differences within its blocks, and $P_\pi$ the orthogonal projection averaging on blocks. A fusion is equivalent to the existence of a partition $\eta$ of the rows with

$$
 O U_\pi=U_\eta,\qquad O W_\pi=W_\eta,\qquad O P_\pi=P_\eta O .
 \tag{2}
$$

Any one equality implies the others by orthogonality. Indeed the characters diagonalize all adjacency matrices. A unital diagonal space is closed under products exactly when its dimension is the number of distinct joint rows, by interpolation. The principal row stays separate by total sum. On the other rows, equality after block summation is unchanged by (1). The matrix of summed columns of $O$ has rank $|\pi|$. Thus the count of distinct rows is $|\pi|$ exactly when its column space consists of all functions constant on the classes of identical rows. This also proves uniqueness of $\eta$, called the partner of $\pi$. Here $O^2=I$, so the correspondence is an involution. The common loss is $\dim W_\pi=\dim W_\eta$.

## 3. Single mergers and the first detectable pairings

For a single merger on $S\subseteq V$, set $T=V\setminus S$. Two rows on $V$ agree after merging precisely when they agree on $T$, by the constant row sum. The required number of distinct rows on $V$ is $|T|+1$. This holds for $|T|=0,1$. Otherwise take $t\in T$, put $D=\langle T+t\rangle$ and $F=D^\perp$ for symplectic orthogonality. Write $l=\dim D$.

The values of a row indexed by $y$ on $T$ determine, and are determined by, the coset $y+F$ and the bit $Q(y+t)$. This follows by differencing the exponents with that at $t$. If $F=0$ all $N$ rows are distinct and $|S|\ge2$ is impossible. For nonzero $F$ the number of rows is $2^l$ plus the number of cosets on which the bit varies. If $B$ does not vanish on $F\times F$ it varies on every coset. Otherwise it is constant exactly when $B(y+t,\cdot)|_F=Q|_F$, on $2^{l-\dim F}$ cosets. In that case $l\ge r\ge2$. In either case at least two cosets have a varying bit. Since $|T|\le2^l$ this excludes all further cases.

Any proper single merger containing $\Omega$ and a label $x\in V$ would require the row partner to have a block containing $\Omega$ and some $y\in V$, by the $\Omega$ entry of $O(e_\Omega-e_x)$. But $O(e_\Omega-e_y)$ has full support and cannot lie in $W_\pi$ for such a merger. The full set always passes.

For the lower bound let $\ell$ be the loss. The union of the nonsingleton blocks, called the support, has size at most $2\ell$, with equality exactly for a matching. A pair in one input block involving $\Omega$ already forces full row support. For a pair $x,x+h$ in $V$ with $h\ne0$, the support of its image difference is the hyperplane

$$
 B(y,h)=1+Q(h)+B(x,h).
 \tag{3}
$$

This gives $\ell\ge N/4$. At equality the row partition is a matching with this support. Apply the same argument in reverse. All input pair differences have the same image support, so (3) forces a single direction $h$ and a single value of $B(x,h)$. Conversely for a pairing in Theorem 1, the images are supported on (3) and antisymmetric under translation by $h$. This places them in the difference space of the corresponding pairing on (3). The dimensions agree.

The supports of these matchings give all affine hyperplanes, and $\Omega$ is the only unused label. Intersections recover the affine planes. Choosing an origin, the fourth point of the plane through $0,u,v$ recovers $u+v$ for distinct nonzero $u,v$. The pairings on the two parallel hyperplanes with direction $h$ recover that direction, so the hyperplane through the origin identifies $B(\cdot,h)$ by its kernel. Hence every stabilizer is affine symplectic. Conversely, for a linear symplectic map $A$, write $Q(Az)=Q(z)+B(z,c)$ for a unique $c$. Summing signs over $z$ gives $Q(c)=0$. Thus the simultaneous column and row permutations

$$
 x\longmapsto Ax+b,\qquad y\longmapsto A(y+c)+b
 \tag{4}
$$

preserve $H$. This proves invariance of the full fusion family and completes Theorem 1.

## 4. Rigidity among all symmetric schemes

We now prove Theorem 2. No valency, multiplicity, primitivity or point count is assumed for the competing scheme. Use the difference-space criterion of [3, §2], which we recall here. On real zero-sum vectors the map from row differences to label differences given by the restricted first eigenmatrix is a similarity for diagonal metrics with entries reciprocal to multiplicities and valencies, respectively. Indeed trace orthogonality, after removing the principal row and identity column, gives

$$
 P\operatorname{diag}(1/k_x)P^{\mathsf T}
 =v\operatorname{diag}(1/m_y)-\mathbf1\mathbf1^{\mathsf T},
$$

where $v$ is the number of points, $k_x$ are valencies and $m_y$ are nonprincipal multiplicities. Let $\Psi$ be the inverse map on differences, up to a common nonzero scale. A passing partition has $\Psi W_\pi=W_\eta$ for some row partition, and conversely. Indeed the row roots $e_i-e_j$ in the image give exactly the equalities after summing columns on the blocks, and the row count criterion of §2 requires that they span this image. This criterion does not require ordinary Euclidean orthogonality of $\Psi$.

### 4.1. Recovering translations from a basis

Write $W_{h,c}$ for the difference space of the hyperplane pairing in Theorem 1, and $W_h=W_{h,0}+W_{h,1}$. Each half has dimension $N/4$. For a basis direction $u_i$ both halves have partition spaces as images. The two image supports are disjoint, because they are orthogonal for a positive diagonal metric and two roots meeting in a label cannot be orthogonal.

For two distinct basis directions $h,k$ we have $B(h,k)=1$. For any $c,d$ the inner-product pairing of $W_{h,c}$ and $W_{k,d}$ has full rank. In the pair bases each pair on one side meets exactly one pair on the other in one label, giving a weighted permutation matrix up to signs. The same full rank holds on the row side. Any nonsingleton row block of the first partition must have all but at most one of its labels in the support of the second, or a root between two omitted labels would be in the kernel. This holds for both disjoint $k$ halves. Thus every such block has size two, with one endpoint in each of the two supports.

For each basis direction this gives a full matching on the same $N$ rows. Reserve the one unused row for $\Omega$. For distinct basis directions $h,k$ the two row matchings share no edge by the separation of endpoints. The preimage sum $W_h+W_k$ is the difference space within cosets of $\langle h,k\rangle$, of dimension $3N/4$. Thus the union on the rows has $N/4$ components, all four-cycles. The mate maps commute.

These $2r$ commuting involutions act transitively since the sum of the $W_{u_i}$ has dimension $N-1$, by connectedness of the graph of basis steps. The group has order at most $2^{2r}=N$, so acts regularly. Label the rows by $V$ so the mate maps act by the corresponding basis translations. At $u_i$ the bit specifying which of the two image supports contains a row is fixed by translation by $u_i$ and toggled by every other basis step. It therefore equals $B(y,u_i)+b_i$ on a row $y$. By nonsingularity we can translate the row labels to absorb all $b_i$ simultaneously. In this labelling $\Psi$ preserves each $W_{u_i,c}$.

### 4.2. The basis tests force a scalar on each weight

On the real zero-sum space supported on $V$ write $\chi_a(x)=(-1)^{B(a,x)}$ for $a\ne0$. These vectors form a basis, and $W_h$ consists of the vectors antisymmetric under translation by $h$. Thus it is spanned by the $\chi_a$ with $B(a,h)=1$. For each basis direction $u_i$, the two spaces $W_{u_i,c}$ are precisely the two eigenspaces within $W_{u_i}$ of multiplication by $\chi_{u_i}$. Consequently $\Psi$ commutes there with this multiplication.

If $\chi_b$ has nonzero coefficient in $\Psi\chi_a$, then $I(a)\subseteq I(b)$ for $I(a)=\{i:B(a,u_i)=1\}$. Pick $i\in I(a)$, possible since $a\ne0$. By commutation, $\chi_{b+u_i}$ occurs in $\Psi\chi_{a+u_i}$. The corresponding inclusion now holds after flipping every membership except $i$ on both sides, since the basis directions are pairwise nonorthogonal. Thus $I(a)=I(b)$ and $a=b$. We have proved $\Psi\chi_a=\lambda_a\chi_a$, with $\lambda_{a+u_i}=\lambda_a$ whenever $i\in I(a)$.

The operation $a\mapsto a+B(a,u_i)u_i$ swaps position $i$ and the last position. These swaps generate every coordinate permutation. Hence $\lambda_a$ depends only on the even weight of $a$.

Write $K_x=1/k_x$ and $M_y=1/m_y$ on $V$. Use unnormalized Walsh transforms. By the similarity, for some fixed $\tau>0$ and all $a,b\ne0$,

$$
 \lambda_a\lambda_b\widehat M(a+b)=\tau\widehat K(a+b).
$$

Setting $a=b$ shows that all $|\lambda_a|$ agree, so rescale $\Psi$ to make them one. Every nonzero $h$ can be written $a+b$ with $a,b$ of the same positive even weight. Indeed take half the support of $h$ for each, adjoining the same outside position to both if necessary. Such a position exists since the word length is odd. Hence $\widehat M(h)=\tau\widehat K(h)$ at every frequency including zero. In particular the normalized probability vectors of valencies and multiplicities on $V$ coincide. Write $u$ for this vector.

### 4.3. The coset test selects the sign and fixes the extra coordinate

The remaining weighted orthogonal line in the full zero-sum space gives $\Psi(e_\Omega-u)=\beta(e_\Omega-u)$ with $\beta\ne0$. The differences within the cosets of $J$ are preserved as a space by $\Psi$, since they are spanned by the $\chi_a$ with $a\notin J=J^\perp$. Joining $\Omega$ to $J$ adds one dimension. The image is a partition space by the coset test, and it uses $\Omega$ by the nonzero coefficient $\beta$. Thus it joins $\Omega$ to a single coset $y+J$.

For $0\ne a\in J$ take the function equal to $\chi_a$ on $V$ and to $\chi_a(y)$ at $\Omega$. It is constant on the image blocks. Its dot product with $\Psi(e_\Omega-e_0)$ is therefore zero. Splitting the input at $u$ gives

$$
 \lambda_a(1-\widehat u(a))=\beta(\chi_a(y)-\widehat u(a)).
$$

Since $u$ has full support, $|\widehat u(a)|<1$. There is a nonzero $a\in J$ with $\chi_a(y)=1$ because $r\ge2$. Hence $|\beta|=1$. Multiply the map by a common sign so $\beta=1$. Comparing signs in the displayed equation gives $\lambda_a=\chi_a(y)$ throughout $J\setminus\{0\}$.

The $r$ generators of $J$ have the same weight two. Thus their character values are a common sign $\epsilon$. A sum of $j$ of them has weight $2j$ and character value $\epsilon^j$. As every possible positive even weight occurs, we obtain $\lambda_a=\epsilon^{\operatorname{wt}(a)/2}$ on all nonzero frequencies. For $\epsilon=1$ this gives the identity on the full difference space. For $\epsilon=-1$, the parity of half the weight is a quadratic refinement of $B$. For each nonzero $h$, products $\lambda_a\lambda_{a+h}$ take both signs as $a$ ranges outside $\{0,h\}$, by nonsingularity. The similarity formula forces $\widehat M(h)=\widehat K(h)=0$, so $u$ is uniform. The refinement differs from $Q$ by a linear function. A translation of row labels absorbs this function, keeping $u$ fixed. Since $H\chi_a=(-1)^{Q(a)}\chi_a$ by completing the square, $\Psi$ is now the restriction of $O$ to all differences. The two cases prove Theorem 2.

### 4.4. Point counts in the non-amorphic case

**Corollary.** In the non-amorphic alternative of Theorem 2 the order of the scheme is $(nN)^2$ for a signed integer $n$ with $|n|\ge2$. Primitivity forces $|n|\ge3$. In particular the smallest possible primitive order is either $9N^2$ or $16N^2$.

**Proof.** The normalized difference map is now $O$ on all differences. The proportionality of the two metrics on $V$ extends to the extra label by taking the squared norm of $e_\Omega-u$. Since multiplicities and valencies both sum to $v-1$, they agree after the row labelling. On differences the actual first eigenmatrix acts by $cO$ with $c^2=v$ by trace orthogonality. This determines the restricted matrix up to adding the same vector to every row. As $O$ fixes the valency vector $k$, the identity $k^{\mathsf T}P=-k^{\mathsf T}$ gives

$$
 P=cO-\mathbf1 w^{\mathsf T},\qquad w=k/(c-1),\qquad
 w_i=a\ (i\in V),\qquad w_\Omega=c+1-Na .
$$

In fact $c$ is integral. Otherwise the eigenvalue $-a$ has quadratic field trace $-2k_i/(v-1)$, nonzero with absolute value below $2/N$. This contradicts integrality of the trace of an algebraic integer. Thus both $a$ and $w_\Omega$ are integers, since their negatives are eigenvalues.

For $i,j\in V$ let $p_l$ be the coefficient of $A_l$ in the adjacency product $A_i A_j$, and let $p$ collect the nonidentity coefficients. The diagonal coefficient is $\delta_{ij} k_i$. Evaluating at the principal row gives $(c-1)w^{\mathsf T}p=k_i k_j-\delta_{ij}k_i$. The $\Omega$ row thus gives $p_\Omega=a^2-a\delta_{ij}$. Evaluating on the remaining rows and applying $H$ now gives

$$
 p_l=a^2-a(\delta_{ij}+\delta_{il}+\delta_{jl})
       +\frac{c}{N}(-1)^{B(i+j,i+l)}\qquad(l\in V).
$$

Indeed the coefficient of $c$ is the sum over $y$ of $H_{yi}H_{yj}H_{yl}$, evaluated by completing the square. Integrality gives $c=nN$, and taking distinct labels with either sign yields $|n|\le a^2$. Both $a$ and $1+N(n-a)$ have the sign of $c$. For $n>0$ we get $1\le a\le n$. The case $n=a=1$ is impossible since $p_i<0$ when $i=j$. For $n<0$ we have $1\le |a|<|n|$, excluding $n=-1,-2$. When $n=2$, the bound $n\le a^2$ forces $a=2$, so $w_\Omega=1$. The $\Omega$ graph then has its valency as a restricted eigenvalue and is disconnected. The same argument excludes $a=n$ for every positive $n$ in the primitive case. This proves the corollary. The remaining smaller primitive order would require $(n,a)=(3,2)$ or $(-3,-2)$, and we do not establish its existence.

## 5. Directions and small blocks

We give the tools for classifying partitions through loss $N/2$. The support argument shows that $\Omega$ stays single on both sides in this range. In §§5–6 we therefore work just on $V$. Put

$$
 D=\langle x+x':x,x'\text{ in one input block}\rangle,\qquad
 F=D^\perp,\qquad a=\dim D .
$$

**Lemma 4.** The partner has the same difference span $D$. Translation by every element of $F$ permutes blocks on each side. Each side has either no singletons or one coset of $F$ as its set of singletons.

**Proof.** For $w\in F$, multiplication by $(-1)^{B(w,x)}$ preserves the input block-constant space. Under $H$ it acts on the partner space by a signed translation, since

$$
 H_{y+w,x}=(-1)^{Q(w)+B(w,y)+B(w,x)}H_{y,x}.
$$

Apply the signed translation to the constant function one. The signs must be constant within each partner block. This places the partner differences in $F^\perp=D$ and shows that the unsigned translation also preserves that partition. Reversing the argument proves equality of spans and both invariances. Finally, a partner label is a singleton precisely when its coordinate vanishes on $H W_\pi$. By (3) this is a system of affine linear equations with normals spanning $D$, hence the assertion. $\square$

Call the cosets modulo $F$ **grades**, identified with $D^\vee$ by $x\mapsto B(x,\cdot)|_D$. Use their natural vector space structure after choosing origins on either side. The block size is constant within each grade by Lemma 4. Call a grade ordinary in this proof if its block size is one or two, and exceptional otherwise. At an ordinary grade $p$ put $h_p=0$ for singles, or take $h_p$ to be the displacement to the mate. This is constant on the grade by translation invariance and lies in $D$. Write $k_t$ on the other side.

For $x$ in a block $C$ and $y$ in a partner block $E$, (2) reads

$$
 \frac{1}{|C|}\sum_{z\in C}H_{y,z}
 =
 \frac{1}{|E|}\sum_{w\in E}H_{w,x}.
 \tag{5}
$$

After division by $H_{y,x}$ either side is zero or one if at least one of the two blocks is ordinary. On two ordinary grades the condition is

$$
 Q(h_p)+B(x+y,h_p)=Q(k_t)+B(x+y,k_t).
 \tag{6}
$$

If both sides have singletons, choose one on each side as origin for the grades. The ordinary grade zero then has displacement zero. Substituting those grades in turn in (6) gives the simpler identity

$$
 t(h_p)=p(k_t).
 \tag{7}
$$

**Lemma 5.** At loss at most $N/2$, if some block has at least three labels on either side, then $a=2$.

**Proof.** If the singleton grade is absent, all blocks on that side must be pairs. If present, counting the contribution of each grade to twice the loss minus $N$ gives

$$
 \sum_{\text{exceptional grades }p}\left(1-\frac{2}{m_p}\right)\le1,
 \tag{8}
$$

where $m_p$ is the block size. In fact the left side is $1+(2\ell-N)/|F|$. Each orbit of blocks under translation by $F$ covers an integer number of grades. An orbit of triples covers three grades, since an odd set has trivial translation stabilizer. If a triple occurs, all its signs at any ordinary partner row have to agree by (5), an odd average being nonzero. Two independent sign comparisons restrict that row to at most a quarter of the space by (3). But there are at most three exceptional grades on the other side by (8). Thus $1-3/2^a\le1/4$, giving $a\le2$.

Otherwise at most two grades per side are exceptional. Suppose $a\ge3$ and the input has an exceptional grade. The ordinary grades on each side affinely span $D^\vee$, since their number is greater than half. For each fixed ordinary input grade $p$, the left side of (6) is an affine function of $t$. On ordinary partner grades the right side is an affine function of $p$ for each $t$. Interpolating from an affine basis of ordinary $p$ therefore extends that right side, for **every** $p$, to an affine function of $t$ on all grades.

Fix $x$ of exceptional grade $p$, in block $C$. On ordinary partner grades the left average of (5) divided by $H_{y,x}$ equals one precisely on the zeros of that affine function. On all grades the set giving one is the set where all signs of $C$ agree. It is an affine flat or empty by (3), of size at most $2^{a-2}$ grades. The interpolated function cannot be identically one if there are no exceptional partner grades, since the average ratio over all $y$ is $1/|C|$ by orthogonality. If there are exceptional grades on both sides, both have singletons, and the function vanishes at the partner singleton grade. Thus there are at least $2^{a-1}-2$ ordinary zeros.

This leaves only $a=3$, with exactly two exceptional partner grades. Applying the argument in reverse gives two exceptional input grades as well. Both sides have singletons. By (7) and spanning, the displacements at ordinary grades are restrictions of linear maps $L,L^{\mathsf T}:D^\vee\to D$, obtained by evaluating on a basis of ordinary grades. With the singleton origins, the interpolated expression for every input grade, even an exceptional one, is $p(k_t)=t(Lp)$ at ordinary partner grades $t$. For either exceptional input grade $p$, the kernel of $t\mapsto t(Lp)$ has size four and contains both exceptional partner grades, since at most two ordinary grades can lie in it. The two exceptional partner grades are distinct and nonzero, so they span this kernel. Hence both exceptional input grades have the same nonzero image under $L$. Their sum is a nonzero ordinary grade with displacement zero, contrary to uniqueness of the singleton grade. This proves $a\le2$. A block of size at least three requires two independent differences, giving equality. $\square$

## 6. Classification through half loss

Here is the full list. All spaces and cosets mentioned in this section are in $V$. A plane means a two-dimensional linear subspace unless a translate is specified.

**I. Both partitions have only singles and pairs.** The input is precisely the orbit partition of an affine symplectic involution, allowing the identity.

Indeed let $f,g$ swap mates on their respective sides and fix singles. Twice each averaging operator minus the identity is the corresponding permutation. Thus $H_{g(y),f(x)}=H_{y,x}$. Taking binary differences of the exponent in both variables gives

$$
 B(f(x)+f(0),g(y)+g(0))=B(x,y).
$$

Nondegeneracy and bijectivity imply both translated maps are linear. Setting $y=0$ in the exponent identity and polarizing in $x$ shows that the linear part of $f$ is symplectic. Conversely (4) supplies a partner permutation for every such $f$, also involutive by invertibility of $H$. Averaging gives (2).

If fixed points exist and $A$ is the linear part, the loss is $N(1-2^{-j})/2$ with $j=\operatorname{rank}(A-I)$. The image of $A-I$ is totally isotropic since $A^2=I$ and $A$ is symplectic. Thus $j\le r$. All $j$ from zero to $r$ occur, by taking independent mutually perpendicular vectors $v_i$ and sending $x$ to $x+\sum_i B(x,v_i)v_i$. A nonzero translation gives loss $N/2$.

**II. A triple occurs.** The plane $D$ is nondegenerate. Choose any coset of $F=D^\perp$ as the singleton set. In each coset of $D$ the remaining three labels form a triple. The loss is $N/2$.

By Lemma 5 the dimension is two. A triple orbit occupies three grades, so $D$ maps onto the grade space and is nondegenerate. The fourth grade is single by (8). Conversely write $V=D\oplus F$. On $D$ the sign table of $Q|_D$ is, up to global sign and a row translation, the all-ones matrix minus twice a permutation matrix, because a nondegenerate binary quadratic form on a plane has one exceptional sign. Thus any partition of the $D$ labels has a corresponding row partition. The full matrix is a tensor product for the orthogonal sum. Taking the same singleton and triple on each $D$ coset, with the $F$ coordinate kept separate, proves admissibility.

**III. Some block has size four.** Here $D$ is totally isotropic. Write $p=B(x,\cdot)|_D$ and $t=B(y,\cdot)|_D+Q|_D$ on the two sides. Thus both grades lie in the four-element space $D^\vee$. For a nonzero functional $u$ on $D$ write $v(u)$ for the unique nonzero vector in its kernel.

Each block lies in a coset of $D$ by definition. No larger sizes are possible after Lemma 5. A four-block orbit covers at most two grades by (8), so $D$ cannot be nondegenerate. In an alternating plane this forces total isotropy. A grade with four-blocks is partitioned into entire cosets of $D$. In any grade the blocks are therefore cosets of a subspace $U_p\le D$ of order $1,2$ or $4$, and similarly $U'_t$. The two ratios in (5) are the zero-one indicators of

$$
 (p+t)|_{U_p}=0,\qquad (p+t)|_{U'_t}=0 .
 \tag{9}
$$

Consequently a row of the four-by-four test array indexed by $p$ has all four entries for singles, just its diagonal for fours and the diagonal plus one other entry for pairs. A pair row with other entry $t$ uses displacement $v(p+t)$. Columns obey the same description. This criterion gives exactly the following possibilities with a four-block.

* **IIIa.** Pick distinct grades $u,e$. Grade $u$ consists of singles and grade $e$ of fours. Each remaining grade $p$ has pair displacement $v(p+e)$. The partner uses the same pattern with $u,e$ exchanged. The loss is $7N/16$.
* **IIIb.** Pick distinct grades $u,z$. Grade $u$ consists of singles, grade $z$ has pair displacement $v(z+u)$ and the other two grades consist of fours. The partner has all pairs. Its displacements are $v(z+u)$ at $u$ and $v(t+u)$ elsewhere. The loss is $N/2$.
* **IIIc.** Interchange input and partner in IIIb.

To check the list, take the side with a four-block as input. There must be one singleton grade. With one four-block grade the loss is below half, so the partner also has one singleton grade and one four-block grade. The full column must meet the row with a lone diagonal entry, forcing that column to be its diagonal column. Thus each pair row at $p$ uses this same full column. With two four-block grades the common full column is impossible and every column has size two. The single pair row must supply the missing off-diagonal entry in the column of the full row. This proves the list and Theorem 3.

## 7. A sharp threshold for the extra label

What is the smallest loss when $\Omega$ itself must be merged? The support bound alone does not give the right answer.

**Theorem 6.** The smallest loss of a fusion whose $\Omega$ block is nonsingleton is

$$
 \ell_\Omega(N)=\left\lceil\frac{3N}{5}\right\rceil .
$$

More generally, through loss $5N/8$ every such fusion is obtained by the following recursion, up to relabelling by (4). Choose a two-dimensional totally singular subspace $D$ for $Q$, set $F=D^\perp$, and write $\lambda(x)=B(x,\cdot)|_D$. Choose a linear map $M:D^\vee\to D$ with $\lambda(M\lambda)=1$ for every nonzero $\lambda$. On $V\setminus F$ pair

$$
 x\longleftrightarrow x+M\lambda(x).
 \tag{10}
$$

On $F$ take the full inverse images of a fusion on $(F/D)\cup\{\Omega\}$ that merges $\Omega$, lifting $\Omega$ itself to the single extra label. Here $F/D$ has size $N/16$ and the quadratic form induced by $Q$. Every such choice works. All minimum examples lie in a single affine symplectic orbit.

We prove this for the matrices $O$ directly, using also dimensions zero and two at the end of the recursion. No existence of new schemes in those two dimensions is required.

### 7.1. Many pairs force a linear map

Write the input and partner blocks of $\Omega$ as $\{\Omega\}\cup X$ and $\{\Omega\}\cup Y$. Equation (2) at their last entry and last column gives

$$
 |X|=|Y|=m,\qquad H\mathbf1_X=\mathbf1_Y,\qquad H\mathbf1_Y=\mathbf1_X.
 \tag{11}
$$

In particular $m\ge s$. There is a positive entry of $H$ on $Y\times X$. Choose such $x_0\in X,y_0\in Y$. Set $c=x_0+y_0$, so $Q(c)=0$. The symplectic map $A:z\mapsto z+B(z,c)c$ fixes $c$ and satisfies $Q(Az)=Q(z)+B(z,c)$. Thus $x=Ax'+x_0$ and $y=Ay'+y_0$ are exactly a change of coordinates of type (4). In the new coordinates $0\in X\cap Y$.

Every block outside the $\Omega$ block has sign sum zero against each label of the opposite $\Omega$ block in $V$. Indeed equality of the block sums with the row or column of $\Omega$ gives zero. In particular these blocks have even sizes. Let $P,R$ denote the points of $V$ in exterior pairs on the two sides respectively. The number of blocks outside the $\Omega$ block is $N-\ell$, so

$$
 N-\ell\le\frac{|P|}{2}+\frac{N-m-|P|}{4},\qquad
 |P|\ge3N-4\ell+m,
 \tag{12}
$$

and similarly for $R$. In particular both have more than $N/2$ points if $\ell\le5N/8$. We need only these two strict majority conditions for the structural argument.

Let $h_x,k_y$ denote the pair displacements for $x\in P,y\in R$. Cancellation against the opposite origin gives

$$
 Q(h_x)+B(x,h_x)=1,\qquad Q(k_y)+B(y,k_y)=1 .
 \tag{13}
$$

Comparing averages in (5) gives $B(y,h_x)=B(x,k_y)$. Both sets span, so the displacements are restrictions of linear maps $L,L^\dagger$ adjoint for $B$. Indeed any dependency among the $x$ gives the same dependency among the $h_x$ by testing against each $y\in R$, and conversely for $k_y$. In particular $L^2=0$ since paired points have the same displacement and $P$ spans. The same holds on the other side. Cancellation against every point of $X$ gives $X\subseteq\ker L$, and likewise $Y\subseteq\ker L^\dagger$.

### 7.2. Extending the information from the pairs

Consider any exterior input block $C$, with $x\in C$. At a paired row $y\in R$, the block average divided by $H_{y,x}$ is one if $B(y,Lx)=1$, and zero otherwise, by (5) and (13). In the first case every sign in the block is equal, and in the second they are balanced. This shows $Lx$ is constant on $C$ since $R$ spans.

Assume $v=Lx\ne0$ and set $S=\{y:B(y,v)=1\}$. Let $A$ be the set of rows on which all signs in $C$ are equal. It is empty or an affine flat of codimension $\dim\langle C+x\rangle$, by (3). The sets $A,S$ coincide on $R$. If $A$ is empty, or is not contained in $S$, their symmetric difference has at least $N/2$ elements. Thus $A$ is nonempty and $A\subseteq S$.

In fact $|A|>N/8$. On the linear hyperplane outside $S$, the quadratic polynomial $1+Q(L^\dagger y)+B(y,L^\dagger y)$ takes value one at zero, so is one at least $N/8$ times. Here we use the elementary bound that a nonzero binary polynomial function of degree at most two on $k\ge2$ variables has weight at least $2^{k-2}$. Choose a highest-degree multilinear monomial. For each assignment to the other variables its coefficient remains one, giving at least one nonzero evaluation. By (13), these points cannot belong to $R$. Hence $|R\setminus S|\le3N/8$, proving the claim.

It follows that $C$ is an affine line or plane. Indeed its size is even and its affine span has dimension at most two. Write $C=x+J$. Since $A$ is nonempty, $Q$ is linear on $J$, by comparing the signs at one row of $A$. This makes $J$ totally isotropic. Now $A$ consists of the solutions of $B(y,j)=Q(j)+B(x,j)$ for $j\in J$. The containment $A\subseteq S$ gives $v\in J$ and

$$
 Q(Lx)+B(x,Lx)=1.
 \tag{14}
$$

The block average vanishes off $A$ by character cancellation on $J$.

The zero set of the quadratic on the left of (14) is therefore exactly $F=\ker L$. Its values are unchanged by translation by $F$, so $B(F,\operatorname{im} L)=0$. By dimension,

$$
 D=\operatorname{im} L=F^\perp=\operatorname{im} L^\dagger,\qquad
 \ker L^\dagger=F .
$$

The inclusion $D\subseteq F$ makes $D$ totally isotropic. The quadratic descends to a function on $V/F$ that is one except at zero. The same degree bound, applied to its complement of weight one when the quotient dimension is at least two, gives $\dim(V/F)\le2$. The dimension is at least two by $|P|>N/2$ and (13). The same reasoning about the exterior blocks applies to the partner.

### 7.3. The quotient and the converse

Every input block contained in $F$ has its transformed indicator supported on $F$. In fact the exterior partner blocks outside $F$ have zero average at all input points of $F$, since their constant-sign sets lie in hyperplanes avoiding $F$. Equation (5) gives the assertion. For $X$ it follows from (11). This also works with the roles exchanged.

For each such indicator $\mathbf1_C$, the binary Fourier transform of $(-1)^Q\mathbf1_C$ with respect to $B$ is supported on $F$, by expanding $Q(x+y)$. Hence that signed function is invariant under $D$ by inversion. Thus all the core sets are unions of $D$ cosets. Applying this to $X$ and using $0\in X$ yields $Q|_D=0$. In particular no label of $F$ belongs to an exterior pair. A four-block outside $F$ would give $|A|=N/4$, and $S\setminus A$ would contain $N/4$ nonpaired rows outside $F$. Together with $F$ this contradicts $|R|>N/2$. Thus every exterior block off the core is a pair on both sides. The map $L$ factors through $\lambda$ as in (10), with the stated condition on $M$ by (14).

The remaining block-constant space is lifted from $(F/D)\cup\{\Omega\}$. Under $H$, a coset indicator on $F$ transforms to zero off $F$ and has value $(4/s)(-1)^{Q(x+y)}$ on $F$ for a representative $x$ and row $y$. This is exactly the normalized table of the quotient, since its square-root size is $s/4$. The sign sum there is positive by summing over $D$ cosets in $V$. Explicitly, the lifting map $J$ repeats coordinates along $D$ cosets, puts zero outside $F$ and keeps the $\Omega$ entry unchanged. We have $OJ=J\bar O$ for the quotient matrix $\bar O$. The block-constant spaces supported on the core and off the core are independent summands. Since $O$ maps the core summand into the corresponding partner summand in both directions, the core condition is exactly the smaller fusion problem.

Conversely such a map $M$ exists, for instance with matrix

$$
 \begin{pmatrix}1&1\\0&1\end{pmatrix}
$$

in dual bases. Use its transpose on the partner side. For two points outside $F$ the averages agree by (13) and the adjoint identity. Against the core, each outer pair cancels and the lifted blocks have zero exterior sum. The lifted core constant spaces correspond by $OJ=J\bar O$, without requiring $J$ to commute with unweighted block averages. This proves the recursive description in both directions.

Let $b_r$ be the maximum number of blocks outside the $\Omega$ block subject to merging $\Omega$. At $r=0$ it is zero. At $r=1$ it is one by (11) and evenness, attained by putting a singular line with $\Omega$ and leaving its other coset as a pair. For $r\ge2$ the construction gives loss at most $5N/8$, so the necessity argument applies at optimum. It gives

$$
 b_r=3N/8+b_{r-2}=\lfloor 2N/5\rfloor ,
$$

as claimed. In fact a loss above $5N/8$ must be at least $5N/8+s/4$ by (12), since two strict majorities already force the recursion.

For the orbit claim, translate the input so that its $\Omega$ block contains zero. In (10) only the polar form, the isotropic plane and the map $M$ enter the input pairs. The symplectic group is transitive on totally isotropic planes by extending symplectic bases. The two possible matrices for $M$ have diagonal entries one and off-diagonal entries summing to one. Interchanging the two basis vectors interchanges these choices. After fixing them, every symplectic transformation on $F/D$ lifts by extending it as the identity on the plane and a dual plane. Translations by $F$ lift all translations on the quotient and preserve the outer pairings. Induction proves transitivity, since in dimension two the optimal $\Omega$ sets are the affine lines, all equivalent. This proves Theorem 6.

## 8. Counts and finite checks

For a direct comparison with the programs, let $I_j$ be the number of totally isotropic $j$-spaces and $C_j$ the number of invertible symmetric $j$ by $j$ binary matrices, with $I_0=C_0=1$. Counting ordered bases gives

$$
 I_j=\prod_{i=0}^{j-1}\frac{2^{2r-i}-2^i}{2^j-2^i}.
$$

For each such subspace $D$, the linear parts in case I with $\operatorname{im}(A-I)=D$ are counted by $C_j$. Indeed $A-I$ is self-adjoint, has kernel $D^\perp$ and induces an invertible symmetric map $D^\vee\to D$. Conversely each such map gives an involutory symplectic linear part. There are $2^j$ translations giving a fixed point and $2^{2r-j}-2^j$ further translations giving fixed-point-free involutions, by respectively testing membership in the image and kernel of $A-I$. A pair partition specifies its mate map uniquely.

Case II gives $4N(N-1)/12$ partitions by counting ordered pairs with pairing one and dividing by six to count nondegenerate planes. Each of IIIa, IIIb and IIIc gives $12I_2$ partitions. The difference plane, singleton grade and distinguished second grade can be read from the partition on the side with fours, and taking partners is bijective. In Theorem 6 the number $c_r$ at minimum loss satisfies $c_r=8I_2c_{r-2}$ for $r\ge2$, with $c_0=1,c_1=6$. Indeed the outer pair displacements span $D$, and the complement of the paired labels in $V$ specifies the core coset. By (4) every isotropic plane is allowed, with four choices of core coset and two distinguishable maps in (10). The quotient choices are unconstrained apart from minimality.

At $N=16$ the symplectic group has order $15\cdot8\cdot3\cdot2=720$ by counting symplectic bases. The 30 minimum-loss partitions pair up the eight labels of an affine hyperplane. For example in coordinates $(u_1,u_2,v_1,v_2)$ with $Q=u_1v_1+u_2v_2$, one such partition toggles $u_1$ when $v_1=0$ and fixes every other label. Its partner toggles $u_1$ when $v_1=1$.

| Loss | I | II | IIIa | IIIb | IIIc | Total |
|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| 4 | 30 | 0 | 0 | 0 | 0 | 30 |
| 6 | 240 | 0 | 0 | 0 | 0 | 240 |
| 7 | 0 | 0 | 180 | 0 | 0 | 180 |
| 8 | 105 | 80 | 0 | 180 | 180 | 545 |

The accompanying programs check finite instances, with the following reductions.

* **realize.py** forms the actual connection sets from [4] and transforms each separately by exact base-four Fourier arithmetic. It checks 34,357,248 character values over the twelve choices of the trace-one parameter at $q=8,16$, as well as connectedness and the normalized matrix.
* **rigidity.py** checks the specified lists and spectral sign possibilities at $r=2,3,4,5$ and the ordinary product formulas at $r=2,3$. Formal checks of parameters do not realize the smaller orders.
* **small.py** checks the table by row counts. It uses Lemma 4 to enumerate invariant partitions for proper difference spans. At full span it uses at most one singleton and the loss budget, leaving perfect matchings or one triple, one singleton and pairs. By affine symplectic symmetry one can prescribe a pair in the first case, or prescribe the singleton and one point of the triple in the second. No full-span candidate passes. There are 996 successful partitions in the table including the identity.
* **omega.py** checks all 65,536 subsets of the sixteen ordinary labels as retained coordinates. It also checks the 120 optimum partitions involving the extra label at this size using (11) and pair cancellation, and evaluates the recursive constructions by integer row sums through $N=1024$.

These finite checks do not test every partition at larger orders. Two questions remain. Is the smaller primitive order in §4.4 attainable? Can one classify all higher-loss fusions leaving the extra label single without enumerating partitions?

## 9. A concrete test list on seventeen labels

Here is a direct application of Theorem 2. Label the nonidentity relations $0$ through $16$, reserving $16$ for $\Omega$. Each of the first eight lines merges four disjoint pairs simultaneously. The last line merges four larger blocks simultaneously. Every unlisted label in a test stays separate.

| Test | First block | Second block | Third block | Fourth block |
|---|---|---|---|---|
| 1 | 0, 1 | 6, 7 | 10, 11 | 12, 13 |
| 2 | 2, 3 | 4, 5 | 8, 9 | 14, 15 |
| 3 | 0, 2 | 5, 7 | 9, 11 | 12, 14 |
| 4 | 1, 3 | 4, 6 | 8, 10 | 13, 15 |
| 5 | 0, 4 | 3, 7 | 9, 13 | 10, 14 |
| 6 | 1, 5 | 2, 6 | 8, 12 | 11, 15 |
| 7 | 0, 8 | 3, 11 | 5, 13 | 6, 14 |
| 8 | 1, 9 | 2, 10 | 4, 12 | 7, 15 |
| 9 | 0, 3, 12, 15, 16 | 1, 2, 13, 14 | 4, 7, 8, 11 | 5, 6, 9, 10 |

To obtain the table, append a parity bit to each four-bit label below 16, with the low bit first. Use half the resulting weight modulo two plus the original first and third bits as $Q$. The span of $3,12$ is totally singular, giving the final line.

If all nine tests pass, try merging $0,1$ alone. Success forces amorphicity. Failure determines the full list of fusions by the criterion in §2 for the family of Theorem 1.

## References

[1] Edwin R. van Dam, Jack H. Koolen and Yanzhen Xiong, [Characterizations of amorphic schemes and fusions of pairs](https://arxiv.org/abs/2404.00567), Journal of Combinatorial Theory A **215** (2025), 106045.

[2] Yanzhen Xiong, [Characterizations of amorphic association schemes in terms of fusing triples](https://arxiv.org/abs/2604.27360), preprint, 2026.

[3] Alswek research project, [Which triples force an association scheme to be amorphic?](https://github.com/Alswek123/fusion-hypergraph-extrema/tree/4bc32a926986501b60bf7a15d1e60223f08be127/obstructions), 2026, §7.

[4] Alswek research project, [Mixed fusion tests and a characteristic-four construction](https://github.com/Alswek123/fusion-hypergraph-extrema/tree/9e30756b7b7810a7c5901eba7174811b63fc6a12/mixed), 2026, §3. The character identities and construction are used here. The present paper analyzes their simultaneous fusions.

[5] William M. Kantor, [Symplectic groups, symmetric designs, and line ovals](https://darkwing.uoregon.edu/~kantor/PAPERS/symplsymdes.pdf), Journal of Algebra **33** (1975), 43–58. The symplectic geometry and its design group are classical. Our recovery statement uses the minimum-loss fusion partitions as the input.
