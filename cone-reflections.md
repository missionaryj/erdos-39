# Repeated sums on the elliptic cone

Research initiated by **@missionaryj**, with mathematical analysis and computation assisted by OpenAI Codex.

The [two-block construction](cone-blocks.md) has an early Sidon curve and a later block on a cone. We count the later block's repeated integer sums, including the effect of taking ordinary representatives of the field digits. For the original interval of allowed first digits, the number of pairs of distinct representations is asymptotic to $p^6/5832$. The same calculation gives a limit for any fixed region of the six digits with boundary of measure zero. We also give a uniform lower bound for repair by deletion and finite certificates that retain every mark by adding a correction digit.

## Reflection orbits

Use an odd prime $p$, $L=\mathbb F_{p^2}$, $K=\mathbb F_{p^4}$, and the maps $\pi:K\to L$ and $\lambda:K\to\mathbb F_p$ from the construction. Thus $B(s,t)=\lambda(st)$ is a nondegenerate symmetric form, $Q(s)=B(s,s)$ has nonsquare determinant, and its cone $C$ has $c=p^3-p(p-1)$ points. The common kernel of $\pi$ and $\lambda$ is $h\mathbb F_p$, with $h$ a nonsquare in $K$. Identify $S(P)=(P,\pi(P^2))$ with the six digits in the original order. A repeated sum is counted once per unordered pair of distinct unordered representations. There are no midpoint collisions because $\pi(D^2)\ne0$ for $D\ne0$.

The parameter points of a repeated sum form a parallelogram. Its two adjacent nonzero sides $D,H$ satisfy $\pi(DH)=0$ by the ordinate equation and $\lambda(DH)=0$ by the four cone equations. Conversely these conditions suffice for a parallelogram on the cone to give a repeated sum. On projective directions the sides therefore pair by $[d]\mapsto[e]=[h/d]$. This involution has no fixed point because every base-field scalar is a square in $K$. Neither side is isotropic. A line in an isotropic direction containing two cone points lies on the cone and passes through its vertex, by Witt index one. The opposite side would then be on the same line.

For $Q(d)Q(e)\ne0$ the orthogonal reflections

$$R_dP=P-2B(P,d)d/Q(d),\qquad R_eP=P-2B(P,e)e/Q(e)$$

commute because $B(d,e)=0$. In direction $d$, the second intersection of the line through $P\in C$ with $C$, when distinct, is $R_dP$. Hence all rectangles for this direction pair are precisely the orbits of size four. The fixed points of a reflection on $C$ form a nondegenerate ternary cone of size $p^2$ (by the quadratic Gauss sum). The common fixed subspace $W=\langle d,e\rangle^\perp$ contributes $b=2p-1$ cone points if its binary form splits and $b=1$ otherwise. The number of rectangles per unordered eligible direction pair is exactly

$$\frac{c-2p^2+b}{4}.$$

There are $p^3+p^2+p+1$ directions in total and $O(p^2)$ ineligible ones, by the cone count and the involution. Summing yields $(1/8+o(1))p^6$ full modular rectangles. In counting via an oriented triple $(P,[d],[e])$, each rectangle occurs eight times.

## Distribution of the digits

Choose $[d]$ uniformly among eligible directions, set $e=h/d$, and choose $P$ independently and uniformly on $C$. Form the following three six-digit vectors over $\mathbb F_p$:

$$X=S(P),\qquad U=S(R_dP)-X,\qquad V=S(R_eP)-X.$$

At every nonzero frequency of the 18 digits, the normalized Fourier coefficient of this distribution is $O(p^{-1/2})$, uniformly in the frequency. Here are the details.

For fixed $d$, the phase is a linear form plus a quadratic form in $P$. Its linear term is

$$l_0(P)-2l_1(d)B(P,d)/Q(d)-2l_2(e)B(P,e)/Q(e),$$

where $l_i$ are the three parameter frequencies. First suppose the ordinate frequencies all vanish. If $l_0\ne0$ and the displayed linear form vanishes identically, the nonzero $B$-dual $v$ of $l_0$ lies in the span of $d,e$. The equation $v=ad+bh/d$ gives at most two roots $d\in K^\times$ per $a,b\in\mathbb F_p$, hence $O(p^2)$ vectors. If $l_0=0$, the two direction covectors are independent. Identical vanishing requires $l_1(d)=l_2(e)=0$, so a nonzero frequency excludes all but $O(p^2)$ directions by a hyperplane count and the involution.

For an ordinate frequency $\mu_i:L\to\mathbb F_p$, let $A_i\in K$ satisfy $\mu_i(\pi(T))=\lambda(A_iT)$ for all $T$. Existence and uniqueness follow from nondegeneracy of $B$. Any nonzero $A_i$ lies outside $\mathbb F_p$ because $\lambda$ is nonzero on $\ker\pi$. Regard $A_i$ as a multiplication operator. The quadratic term is $B(P,MP)$ with

$$M=A_0+(R_d A_1 R_d-A_1)+(R_e A_2 R_e-A_2).$$

If any $A_i$ is nonzero, $M$ can be scalar for only $O(p^2)$ directions. To see this for $A_0\ne0$, evaluate the quadratic term on $d$ and $e$, each an eigenvector of both reflections. Scalarity forces

$$B(A_0d,d)Q(e)-B(A_0e,e)Q(d)=0.$$

Over the algebraic closure split $K$ into four embedding coordinates. Write $\lambda(T)=\sum_i c_iT_i$, with every $c_i\ne0$ by the trace pairing. In the displayed Laurent polynomial the coefficient of $d_i^2/d_j^2$ for $i\ne j$ is $c_ic_jh_j^2((A_0)_i-(A_0)_j)$. Some coefficient is nonzero since $A_0$ is nonscalar. Clearing denominators with $N(d)^2$ gives a nonzero polynomial of bounded degree in the four base-field coordinates, since the change to embedding coordinates is invertible. Its zero set has $O(p^3)$ vectors, or $O(p^2)$ directions.

If $A_0=0$, evaluation on $d$ shows any scalar $M$ must be zero. For $w\in W$ we have $B(Md,w)=-2B(A_1d,w)$. Thus $A_1\ne0$ forces $A_1d\in\langle d,e\rangle$, or $(A_1-a)d^2=bh$ for some base-field scalars $a,b$. Since $A_1-a\ne0$, there are at most $2p^2$ vectors $d$. The argument with $e$ treats $A_2\ne0$.

Finally insert $p^{-1}\sum_t \exp(2\pi i tQ(P)/p)$ to sum the phase over $C$. If $M$ is nonscalar, $M+tI$ has full rank except for at most four $t$, and always has rank at least one. A four-variable quadratic Gauss sum of rank $r$, with any linear term, has absolute value at most $p^{4-r/2}$. The cone sum is therefore $O(p^{5/2})$. For a nonzero purely linear phase the $t=0$ term vanishes and all other terms have rank four, giving $O(p^2)$. Divide by $c$ and include the $O(1/p)$ exceptional direction probability to obtain the claimed bound.

Consequently the canonical representatives of $(X,U,V)$, divided by $p$, converge in distribution to Haar measure on the 18-dimensional torus. This follows first for trigonometric polynomials and then for regions with boundary of measure zero. The same is true for the three corners $(X,X+U,X+V)$ because the coordinate change preserves Haar measure. Discarding orbits of size less than four costs $O(1/p)$ of samples. Discarding corners with $z=0$ also costs $O(1/p)$, since the reflections permute $C$ and there are at most $p^2$ such corners in $C$.

## Counting ordinary equalities

Let $E\subset[0,1)^6$ be a fixed region with boundary of measure zero. Retain the points whose normalized digit vector lies in $E$. In radix $2p$, ordinary sums agree precisely when each corresponding pair of canonical digit sums agrees. Given three corners $x,y,z$, the required fourth corner as a real vector is $y+z-x$. Its residue already gives the fourth modular corner. Requiring the real vector to lie in $E$ enforces both the region restriction and ordinary equality. The set tested in the triple integral has boundary of measure zero, by Fubini and the boundary assumption. It follows that the number of ordinary repeated sums, counted as above, is

$$\left(\frac18\int_{\mathbb R^6}(1_E*1_E)(t)^2\,dt+o(1)\right)p^6,$$

with $1_E$ extended by zero. For the modular count use torus convolution. The ordinary integral is at least $|E|^4/64$ by Cauchy–Schwarz, since the convolution has integral $|E|^2$ and support in $[0,2]^6$. Thus every fixed positive-volume region with negligible boundary retains repeats.

There is also a shrinking-box consequence. Any digit box with all six side lengths $p^{1-o(1)}$ in digit units contains $p^{6-o(1)}$ ordinary rectangles. Restrict the start to the middle quarter of each interval and both increments to positive intervals of length, say, one eighth of that interval. All four corners then stay in the box without wrap. The main probability in these 18 intervals is $p^{-o(1)}$. The normalized Fourier coefficients of each interval have sum of absolute values $O(\log p)$ by the geometric-series formula. Fourier inversion thus gives error $O(p^{-1/2}\log^{18}p)$, and discarding nonfree or excluded $z=0$ corners still costs only $O(1/p)$.

In the original slab, one digit lies in $[1/4,1/2)$ and the other five are unrestricted. For an interval of length $s$ the real convolution energy is $2s^3/3$ by integration of the squared triangular function. The interval of length $1/4$ has the same torus energy, while an unrestricted digit has torus energy one. With $n=(1/4+o(1))p^3$ later points, the resulting counts are

$$\text{modular: }(1/768+o(1))p^6,\qquad \text{ordinary: }(1/5832+o(1))p^6=(2/729+o(1))n^2.$$

## Repair by deletion

Let the four later marks of each ordinary repeated sum form a hyperedge. A given pair of marks is a side of at most one rectangle, by the bound of two on ordered nonzero difference multiplicity. It is a diagonal in at most three others, by the four-representations bound. Hence every pair belongs to at most four edges. Each rectangle containing a fixed mark uses two distinct incident sides there, and neither can be reused. The maximum vertex degree is at most $(n-1)/2$. Dividing the ordinary count by this degree shows that breaking all repeats requires deleting at least $(4/729-o(1))n$ later marks if their digit encodings are unchanged.

One can always retain $\gg p^2(\log p)^{1/3}$ later marks as well as the whole early block in the original level-tagged encoding. Here are details of the logarithmic improvement over independent thinning with one deletion per surviving edge. Sample later vertices with probability $s=n^{-1/3+\epsilon}$, $\epsilon=1/30$. There are $O(n^2)$ edges and $O(n^2)$ pairs of edges meeting in two or more vertices, by the pair bound. The expected number of surviving such pairs is $O(n^2s^5)=o(ns)$. A loose cycle of length $j=3,4$ has distinct intersection vertices and precisely $3j$ vertices in its union. There are $O(n^j)$ choices, since consecutive intersection vertices specify at most four possibilities for each edge. The expected number of surviving cycles is $O(n^{3j\epsilon})=o(ns)$.

By concentration of the sampled vertex count and Markov's inequality there is a sample with $\gg ns$ vertices, $O(n^2s^4)$ edges and $o(ns)$ of these overlaps and cycles. Delete one vertex from each such obstruction. The result is linear and has no Berge cycle of length at most four: in a linear hypergraph a shortest cycle of length three or four must be loose, since a further intersection gives a shorter cycle. By removing vertices of degree exceeding a sufficiently large constant times $n^{3\epsilon}$, keep $\gg ns$ vertices and bound the maximum degree by $D=O(n^{3\epsilon})$ (take an upper bound of this order). The independent-set theorem for uncrowded four-uniform hypergraphs gives $\gg ns(\log D/D)^{1/3}\gg n^{2/3}(\log n)^{1/3}$ surviving vertices in an independent set. All mixed sums stay unique by the original construction. [Ajtai, Komlós, Pintz, Spencer and Szemerédi, *Extremal uncrowded hypergraphs*](https://doi.org/10.1016/0097-3165(82)90049-8)

## Finite repairs by a correction digit

A different finite repair keeps every mark. For a six-digit row $v$, take the integer $1+\sum_{i=0}^5 v_i(2p)^i+a_v(2p)^6$. The early label is zero. The file below specifies every later label in the order generated by `blocks(p)`. The verifier enumerates every unordered sum including doubles, across the entire union. The number of distinct integers through $(2p)^4$ is the full early count. The upper horizon is $(1+\max a_v)(2p)^6$.

| $p$ | Early marks | Later marks | Number of label values available | Distinct corrected sums |
|---:|---:|---:|---:|---:|
| 7 | 14 | 82 | 2 | 4,656 |
| 11 | 33 | 327 | 2 | 64,980 |
| 13 | 52 | 465 | 3 | 133,903 |
| 17 | 85 | 1,084 | 3 | 683,865 |

At $p=17$, direct enumeration finds 2,366,976 repeated sums on the full modular cone, 21,217 after the later restriction, and 2,764 after also enforcing ordinary digit equality. The reflection formula agrees with a separate exhaustive count on the full cone for $p=5,7,11$. Run `python3 cone_rectangles.py` to reproduce the counts and verify the correction certificates. [Verifier](cone_rectangles.py) · [Finite labels](data/cone-corrections.json)

For this scheme to attain the square-root exponent uniformly at the two given horizons, it would suffice to have labels in an alphabet of $p^{o(1)}$ consecutive integers for every sufficiently large prime. A single largest label class would then give an ordinary Sidon subset of $p^{3-o(1)}$ later marks. The certificates give no asymptotic bound on the alphabet. H1 additionally requires simultaneous lower counts between and beyond these horizons.
