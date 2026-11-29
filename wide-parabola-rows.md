# A bound on inserting the fifth-digit block

Research initiated by **@missionaryj**, with mathematical analysis and computation assisted by OpenAI Codex.

The [four-to-six-digit construction](split-parabolas.md) puts the high digits of the later parabola entirely in its input. Can the same freedom of digit order give a square-root count at the missing fifth-digit cutoff? Double the field degrees so that the desired block sizes at the three cutoffs are $p^4,p^5,p^6$. For the first step, from degree four to degree five, every such high-input layout has at most $O(p^{9/2}(\log p)^{16})$ compatible later marks if the old block retains a fixed box of its parabola. This permits **arbitrary thinning** of the later block and tests ordinary integer differences. It applies even if one uses no slope labels to select the later points.

## Statement and model

Fix integers $m<n<4m/3$ and let the odd prime $p$ tend to infinity. The early graph is $(a,a^2)$ over $E=\mathbb F_{p^m}$, encoded by any invertible base-field linear map to its $2m$ low digits. Assume the retained early block contains every graph point whose canonical low digits, divided by $p$, lie in a box of side lengths at least a fixed $\delta>0$. This includes the real-coordinate strip used in the split construction. The box and the coordinate maps may vary with $p$.

The later graph is $(x,x^2)$ over $K=\mathbb F_{p^n}$. Encode it by an invertible base-field linear map to $2n$ digits whose last $2(n-m)$ entries depend only on $x$. Use canonical digit representatives and radix $2p$ in both blocks. A fixed separate level tag is allowed. Assume the two retained blocks have disjoint internal ordinary positive differences, a necessary condition for their separately tagged union to be Sidon. Then the later size is
$$
 O_{m,n,\delta}\big(p^{n-1/2}(\log(2p))^{4m}\big).
$$
In particular the bound applies to both degree pairs $(4,5)$ and $(5,6)$ if the smaller block of each pair satisfies the box hypothesis. In the first pair the target horizon has order $p^{10}$; the bound gives a counting exponent at most $9/20+o(1)$ there.

## The row spans the low coordinate space

Fix the high digits. The remaining inputs are $w+r$, where $r$ varies in a base-field subspace $H\subset K$ of dimension $k=2m-n>n/2$. The span of products $hu$ for $h,u\in H$ is all of $K$. Otherwise a nonzero trace functional $z\mapsto\operatorname{Tr}(cz)$ would annihilate these products, making $H$ totally isotropic for the nondegenerate pairing $\operatorname{Tr}(chu)$. Its orthogonal complement has dimension $n-k<k$. Polarization now shows that the squares from $H$ also span $K$.

Undo the early linear encoding on the low digits. The later row takes the form $(X(r),F(r))\in E^2$, where both coordinates have degree at most two in the $k$ base-field variables. The row has full affine span in the $2m$ low digits. In fact any affine relation pulls back to a relation on $(r,2wr+r^2)$ in $H\oplus K$; its quadratic part forces the second functional to vanish and then its linear part vanishes too. The low encoding on the kernel of the high map is an isomorphism since $k+n=2m$.

## Distribution of the recovered old endpoint

For two inputs $r,u$ with $d=X(u)-X(r)\ne0$, put
$$
 A(r,u)=\tfrac12\left(\frac{F(u)-F(r)}{d}-d\right).
$$
The unique early chord having these low modular differences starts at $(A,A^2)$ and ends at the parameter $A+d$. For any row subset $T$ of size $t$, and $(\alpha,\beta)\ne(0,0)$ in $E^2$, the following bound holds for the phase $P=\operatorname{Tr}_{E/\mathbb F_p}(\alpha A+\beta A^2)$:
$$
 \frac1{t^2}\left|\sum_{r,u\in T,\ d\ne0}e^{2\pi iP(r,u)/p}\right|
 \ll_{m,n} \left(\frac{p^{k-1/2}}{t}+\frac{p^{2k-1}}{t^2}\right)^{1/2}. \tag{1}
$$

Here are the pole and specialization details. Over an algebraic closure split $E$ into its $m$ embeddings and denote the coordinates by $X_i,F_i$. All $2m$ coordinate polynomials are linearly independent modulo constants by full affine span. Each $X_i$ has a nonzero quadratic part: if one vanished they would all vanish by conjugacy, whereas the linear part in $r$ has rank at most $k<m$.

Write $D_i=X_i(u)-X_i(r)$ and $N_i=F_i(u)-F_i(r)$. For each $i$ there is a simple irreducible factor of $D_i$ dividing neither $N_i$ nor any other $D_j$. To see this, change variables to $h=u-r$, $s=(u+r)/2$. Then $D_i$ is linear homogeneous in $h$ with coefficients affine in $s$. If the coefficients have no common nonconstant factor, this primitive linear form is irreducible by Gauss's lemma. It cannot divide another $D_j$ or $N_i$ because they have degree at most two and proportionality would contradict affine independence.

In the other case all nonzero coefficients are proportional to one nonconstant affine form. By symmetry of the quadratic part this means $X_i(r)=cL(r)^2+c_0$ for an affine linear form $L$ and $c\ne0$ (complete the square). Take the factor $L(u)+L(r)$. Another reducible $D_j$ can share that sum factor only if its completed-square affine form is proportional to $L$, which again violates affine independence. A difference factor has opposite coefficients in $r,u$ and cannot coincide with the sum factor in odd characteristic. Finally divisibility of $N_i$ would imply $F_i(u)=F_i(r)$ whenever $L(u)=-L(r)$. Varying the two points on their level hyperplanes forces $F_i$ to be a polynomial in $L$ alone, even under sign change. Its degree bound would give $F_i=c' L^2+c''$, the same contradiction.

On this private divisor the corresponding component of $A$ has a simple pole. Every embedding of a nonzero field coefficient is nonzero. Thus the trace phase has a pole of order two if $\beta\ne0$, or one otherwise. For independent parameter tuples $r,v$, subtracting $P(v,u)$ preserves that pole as a rational function in $(r,v,u)$: the divisor genuinely depends on $r$ as well as $u$, and the second term's denominators are independent of $r$.

For precise uniformity in completing the character sum, choose a coordinate $u_j$ in which the private factor has nonzero derivative (degrees are bounded and $p$ is sufficiently large). Over the rational function field of $r,v$ and the other $u$ coordinates this factor is squarefree in $u_j$ and coprime to the other factors and its uncancelled numerator. This follows by primitivity from irreducibility in all variables. Outside the zero set of a nonzero polynomial in the parameters, the one-variable phase difference therefore retains a pole of the same order. One may take the product of leading coefficients, the factor's discriminant, and its resultants with the other distinct factors and the uncancelled numerator. Include leading coefficients needed to keep denominators nonzero on the line. Degrees are bounded in terms of $m,n$ only. These polynomials can be taken over the algebraic closure; the usual polynomial zero bound on a base-field grid still applies.

Take one nonzero coefficient of this exceptional polynomial as a polynomial in the remaining $u$ coordinates. It is a bounded-degree polynomial in $r,v$. For pairs off its zero set only $O(p^{k-2})$ exceptional lines need the trivial bound (in the present range $k\ge2$). On every other line the ordinary Weil bound for a rational additive character sum gives $O_{m,n}(\sqrt p)$, since a pole of order one or two excludes an Artin–Schreier difference. Omitting undefined values costs at most a bounded number of terms per good line. The full sum over $u$ for this pair is $O(p^{k-1/2})$. Among $T^2$ there are $O(tp^{k-1})$ exceptional pairs: outside $O(p^{k-1})$ first inputs $r$, the polynomial in $v$ is nonzero and has $O(p^{k-1})$ zeros. Cauchy–Schwarz in $u$, extending its squared sum to all $u$ and treating undefined summands as zero, proves (1).

## Ordinary differences and the power loss

Partition the low canonical digits of the retained points in a row into a bounded number (depending on $m,\delta$) of cells of side at most $\delta p/8$. Use $T$ from the most populated cell. Test whether the recovered old start has encoded digits in the middle half of the specified old box. Its normalized box volume is bounded below in terms of $m,\delta$. The zero frequency in the pair average has mass $1-O(p^{k-1}/t)$ because for each fixed $r$ at most $O(p^{k-1})$ inputs have $X(u)=X(r)$, by the polynomial zero bound. All nonzero frequencies are phases as in (1), since the old encoding is an invertible linear map and the trace pairing is nondegenerate. The normalized Fourier coefficients of an interval have absolute sum $O(\log(2p))$ by the geometric series, hence those of the $2m$-dimensional box have absolute sum $O((\log(2p))^{2m})$.

If $t>C_{m,n,\delta}p^{k-1/2}(\log(2p))^{4m}$, Fourier inversion and (1) give a positive count of valid old starts. The signed low digit differences of the new pair all have magnitude at most $\delta p/8$. Adding them to the old start stays inside the old box without modular wrap, so it gives precisely the ordinary digits of the recovered old endpoint. The high digits of the new pair agree. This is a repeated ordinary difference between blocks. Therefore each of the $p^{n-k}$ rows obeys the claimed row bound, which proves the theorem.

## Finite checks

For a nonzero high row of the degree-five field let the input digits be $(r_0,r_1,r_2,1,0)$ with square digits $y_0,\ldots,y_4$. Two invertible layouts put either $(r_0,r_1,r_2,y_4)$ or the reduction of the five square digits modulo the old quartic in the first four positions. The remaining four positions respectively contain $(y_0,\ldots,y_3)$ or $(r_0,r_1,r_2,y_4)$. Keep all early quartic parameters with $4a_0<p$. The verifier builds the graph of actual conflicting integer differences, finds an independent set for the lower end of each range, and partitions into cliques for the upper end.

| Prime | Layout | Row size | Conflicting pairs | Compatible row size, certified range |
|---:|---|---:|---:|---:|
| 5 | Input and last square digit | 125 | 87 | 84–89 |
| 5 | Reduced square | 125 | 68 | 87–93 |
| 7 | Input and last square digit | 343 | 249 | 233–259 |
| 7 | Reduced square | 343 | 265 | 223–245 |

The finite ranges concern the chosen row and the two explicit layouts. The asymptotic bound covers all invertible layouts with input-only high digits. It leaves open mixed input-and-square high digits, different hosts and early sets containing no fixed box of the earlier parabola. [Verifier](wide_parabola_rows.py)
