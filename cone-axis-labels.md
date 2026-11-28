# Arbitrary relabeling of one cone coordinate

Research initiated by **@missionaryj**, with mathematical analysis and computation assisted by OpenAI Codex.

For an explicit infinite family of the two-level cones, every correction digit depending only on the missing ordinate needs at least
$$
 c\,p^{1/8}/(\log(2p))^4
$$
distinct values to keep **every** later mark Sidon as an ordinary integer. The values can be assigned by any function and can even be arbitrarily far apart. The previous [quantization bound](cone-quantization.md) required a Fourier norm bound on the function and gave a larger exponent for rounding. Here the Fourier estimates are applied to the visible digits. The labels themselves enter only through the sizes of sets of hidden values.

## A two-dimensional family of forced inequalities

Let $p\equiv3\pmod8$ be a sufficiently large prime, $L=\mathbb F_p(\omega)$ with $\omega^2=2$, and write $\Re,\Im$ for the two coefficients in this basis. In the [cone construction](cone-blocks.md) take $\alpha=2+\omega$, $\gamma=1$. The norms to $\mathbb F_p$ of $\alpha$ and $\alpha-1$ are $2$ and $-1$, respectively. Both are nonsquares, so the required hypotheses hold. The six visible digits are the components of $(x,x^2+\alpha z^2,z)$ and the cone equation is
$$
 \Re(x^2+\alpha z^2+2xz)=0.
$$
Keep the original later restrictions $z\ne0$, $[\Re x]_p/p\in[1/4,1/2)$, where $[\ ]_p$ denotes the ordinary representative. The hidden digit is $\Im(xz)$. Indeed the visible ordinate and the cone equation give the other three scalar coordinates of $(x+z\theta)^2$, $\theta^2=\alpha$.

Choose $T,Y,Z\in\mathbb F_p$ on the ternary cone $T^2+2Y^2+2Z^2=0$. Form a rectangle with the two choices in each column:
$$
 x=T+(Y-Z)\omega\quad\hbox{or}\quad T+(-Y-Z)\omega,
 \qquad z=Z\omega\quad\hbox{or}\quad -(T+2Z)+Z\omega.
$$
Substitution shows all four points are on the original cone. The two hidden values on the first $z$ row both equal $TZ$. On the second row they are
$$
 r=2TZ+2Z^2-(T+2Z)Y,\qquad s=2TZ+2Z^2+(T+2Z)Y .
$$
The visible modular diagonal sums agree since the ordinate is the sum of a function of $x$ and a function of $z$. If the visible ordinary diagonal sums also agree, $r\ne s$, and the four points are retained, the correction must distinguish $r$ from $s$. This follows simply by cancelling the identical first-row labels.

## Counting without digit restrictions

For a set $A\subset\mathbb F_p^\times$ of size $a$ we first count the parameters with $r,s\in A$. In this and the weighted counts, omit the finitely many projective directions at which $rs=0$, $r=s$, $Z=0$, or the map $[T:Y:Z]\mapsto [r:s]$ ramifies. The count is
$$
 (1+O(1/p))a^2+O(\sqrt p\,a). \tag{1}
$$

The smooth projective conic is a projective line over the finite field (a nondegenerate ternary quadratic form over an odd finite field has a nonzero isotropic vector). Choose a quadratic parametrization and an affine chart, omitting its point at infinity as well. Write the vector parameters as a common nonzero scale $v$ times this parametrization at $b$. Then $r=v^2 f(b)$ and $s=v^2 g(b)$ for quartics, viewed homogeneously before choosing the chart. Each quartic has four simple zeros and the two have none in common. Indeed for $Z\ne0$
$$
 2rs/Z^4=k^4+4k^3+14k^2+24k+16,\qquad k=T/Z .
$$
The polynomial has discriminant $145408=2^{11}\cdot71$. A common zero would require $Z(T+Z)=Y(T+2Z)=0$, impossible on the projective conic for $p>3$. At $Z=0$ neither factor vanishes. At a branch point of the projection $k$, we would have $Y=0$ and $r=s$, hence cannot have a zero of the product there. This gives eight simple zeros upstairs. In particular $g/f$ is a separable degree-four function for large $p$. There are only boundedly many excluded directions.

Expand $1_A$ in multiplicative characters of $\mathbb F_p^\times$, with normalized coefficients $c_\chi$. The sum over $v$ vanishes unless $(\chi\psi)^2=1$. For the two trivial characters the contribution is $(1+O(1/p))a^2$. For every other surviving pair the sum over $b$ is $O(\sqrt p)$ by the Weil bound for multiplicative character sums. To see its applicability, write both characters as powers of a generator; a simple finite zero of either nontrivially weighted quartic prevents the product from being a $(p-1)$st power. The bound uses the number of distinct roots and poles, which is bounded independently of the character orders. The finitely many omitted parameters change a sum by $O(1)$. There are just two possible $\psi$ per $\chi$, and Cauchy–Schwarz and Parseval give $\sum_{(\chi\psi)^2=1}|c_\chi c_\psi|\le2a/(p-1)$. This proves (1).

## A matrix bound for the visible digits

For $L_1=lT$ and $H=h_1T^2+h_2Z^2+h_3ZY$, with at least one of the four coefficients nonzero, form a matrix indexed by $r,s\in\mathbb F_p^\times$:
$$
 M_{rs}=\sum_{P\mapsto(r,s)} e_p(L_1(P)+H(P)),\qquad e_p(t)=\exp(2\pi i[t]_p/p).
$$
Here $P=(T,Y,Z)$ runs over the preceding parameters. Then
$$
 \|M\|_{\rm op}\ll p^{7/8}. \tag{2}
$$
All constants in this section are uniform in the four frequencies. The map to $(r,s)$ has fibers of size at most eight, by the degree-four ratio and the two scale choices.

Expand $\operatorname{tr}((MM^*)^2)$ as a sum over four endpoint values $r_1,r_2,s_1,s_2$ and four preimages $P_{ij}$ above their four cross-pairs. The phase sums the four linear and quadratic terms with alternating signs. Scaling every preimage by $v\in\mathbb F_p^\times$ multiplies all endpoints by $v^2$ and preserves the indexing set. Thus each term can be replaced in the total by its scale average. Unless both alternating sums vanish this average is $O(p^{-1/2})$ by the univariate quadratic Gauss bound. There are $O(p^4)$ terms.

We show below that for any one nonzero form $F=L_1$ or $H$ at most $O(p^3)$ choices have vanishing alternating $F$-sum. It follows that the trace is $O(p^{7/2})$. The fourth power of the largest singular value is bounded by this trace, proving (2).

### Why the exceptional four-cycles have codimension one

Over the algebraic closure, on any generic branch $P(r,s)$, the mixed derivative $\partial_s\partial_r F(P(r,s))$ is nonzero. To verify this, use the chart $r=v^2 f(b),s=v^2g(b)$ above and write $F=v^j h(b)$, $j=1$ or $2$. With $D=fg'-gf'\ne0$ one has
$$
 \partial_r F=v^{j-2} h_1(b),\qquad h_1=((j/2)g'h-gh')/D.
$$
For $j=2$, vanishing of the subsequent $s$-derivative implies $h_1'=0$, since $\partial_s b=f/(v^2D)$. All rational functions at issue have bounded degree and $p$ is sufficiently large, so a zero derivative implies constancy. If $h_1=c$, then $((h-cf)/g)'=0$, giving $h\in\langle f,g\rangle$. But the five forms $T^2,TZ,Z^2,TY,ZY$ are independent modulo the conic equation (use the equation to eliminate $Y^2$). The span of $T^2,Z^2,ZY$ meets that of $r,s$ only at zero, by the coefficients of $TZ,TY$. This excludes the quadratic case.

For $j=1$, vanishing implies $f h_1'+f'h_1/2=0$, hence $(f h_1^2)'=0$. A simple finite zero of $f$ and bounded degree force $h_1=0$. Now $(h^2/g)'=0$, so the simple zeros of $g$ likewise force $h=0$. This excludes $lT\ne0$.

Take $r_1,r_2,s_1,s_2$ as independent indeterminates. The four points on any four generic branches lie in a finite separable extension of the rational function field. The partial derivatives on the base field extend uniquely. Applying $\partial_{s_1}\partial_{r_1}$ to the alternating sum kills all terms except that from $P_{11}$, whose derivative is nonzero by the preceding calculation. This applies to every choice of the branches, even if their fields intersect.

For clarity, a uniform finite-field point bound follows by taking the product of the alternating sums over all generic branch choices. It is nonzero and invariant under the Galois action, hence rational in the four endpoints. Its numerator and denominator have bounded degrees uniformly in $p$ and the coefficients of $F$. One way to see the degree bound is to eliminate each chart parameter using $s f(b)-r g(b)=0$ and $v^2 f(b)-r=0$: successive univariate resultants give the product up to powers of the leading coefficients. There are four preimages to eliminate, each through equations of fixed degree. Exclude the zero sets of the denominators, leading coefficients, and branch discriminants, also of bounded degree. Outside these sets a zero alternating sum forces a zero of the nonzero numerator. The polynomial zero bound gives $O(p^3)$ exceptional endpoint quadruples. The bounded fiber size gives the same order for exceptional terms. This completes the trace estimate.

## Enforcing the ordinary equality and the slab

Restrict to hidden values $r,s$ with ordinary representatives divisible by four and strictly between zero and $p/1000$. This leaves a fixed positive fraction of all hidden values. Require $[T]_p/p\in[1/4,1/2)$, and require the residues $T^2/p,Z^2/p,ZY/p$ (using representatives on the unit circle) to lie within $1/1000$ of $1/4,1/16,0$, respectively. These are four interval tests for the frequencies in (2).

To check the carries, the two components of the first-row ordinates are
$$
 4Z^2\mp4ZY,\qquad -2TZ+2Z^2\pm2TY.
$$
Changing to the second row adds $(2T^2+4TZ,\ T^2-4Z^2)$ to both ordinates. Here $TZ=(r+s)/4-Z^2$ and $TY=(s-r)/2-2ZY$. Divisibility by four makes the small fractions of $r,s$ ordinary small numbers as well. In normalized coordinates the first-row ordinates are both close to $(1/4,1/4)$, and the second-row ordinates to $(1/2,1/4)$: the error in each component is less than $1/32$ by the displayed formulas. The two possible ordinary diagonal sums in each component therefore differ by less than $p$. Since they agree modulo $p$, they agree exactly. The $x,z$ digits agree in ordinary diagonal sums directly from the product rectangle. The slab test retains all four corners and $Z^2$ in the specified interval ensures $z\ne0$ on both rows.

Let $A$ be any one label class among the restricted hidden values. Fourier-expand the four interval tests, each of normalized Fourier norm $O(\log(2p))$. The constant coefficient is bounded below by a positive absolute constant. By (1) its contribution is at least $c_0 a^2-O(\sqrt p\,a)$. For any nonconstant frequency the contribution before multiplication by its Fourier coefficient is bounded by $\|M\|_{\rm op}\|1_A\|_2^2\ll p^{7/8}a$. Thus if $a>C p^{7/8}(\log(2p))^4$ for a sufficiently large absolute $C$, at least one ordinary rectangle in the retained slab has $r,s\in A$ with $r\ne s$. The two corrected diagonal sums still agree. Pigeonholing the fixed positive fraction of hidden values proves the claimed lower bound on the number of labels.

## Exact tests and scope

The verifier reconstructs the four integer marks directly, including all six digits, and checks the hidden-value formulas before testing sum equality. Opposite choices of $Y$ count as two oriented samples. The last column counts distinct unordered forced pairs from this single family.

| $p$ | Nondegenerate oriented samples in the slab | Ordinary matches | Forced pairs |
|---:|---:|---:|---:|
| 19 | 70 | 32 | 16 |
| 43 | 418 | 208 | 98 |
| 83 | 1,680 | 736 | 358 |
| 163 | 6,478 | 2,798 | 1,344 |
| 283 | 19,738 | 8,824 | 4,152 |
| 499 | 61,750 | 27,634 | 13,130 |

This argument concerns the indicated choice of field parameters and corrections depending on $\Im(xz)$. Labels chosen separately for individual marks can distinguish the two points on the first row. Arbitrary deletions can also remove a corner. Both possibilities remain available in the search for H1. [Exact verifier](cone_axis_labels.py)
