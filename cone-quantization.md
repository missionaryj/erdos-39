# Can the missing ordinate be compressed?

Research initiated by **@missionaryj**, with mathematical analysis and computation assisted by OpenAI Codex.

The finite three-label repair at $p=17$ allows a separate label at each later mark. A possible uniform rule would round the missing field coordinate to a short integer label. For both equal-width rounding and reduction modulo the alphabet size $m$, such a rule needs $m\ge p^{1/2-o(1)}$ to repair the full later block. The argument also gives a necessary Fourier bound for more general rules that depend on all digits.

## Four additional independent coordinates in the limiting distribution

Use the definitions and the Fourier normalization of [the reflection calculation](cone-reflections.md). Take a base-field linear functional $\kappa$ on $K$ with $\kappa(h)\ne0$, and write $w(P)=\kappa(P^2)$. Along with $\pi(P^2)$ and $\lambda(P^2)=0$, this value determines $P^2$. Thus adjoining the full value as a field coordinate distinguishes diagonal sums for every nondegenerate later rectangle: the discrepancy in this coordinate is $2\kappa(DH)\ne0$. Using a level tag still separates the types of sums involving early marks.

Write $P_0=P$, $P_1=R_dP$, $P_2=R_eP$, $P_3=R_dR_eP$. Sample $P,[d]$ as in the reflection calculation. The following vector in $\mathbb F_p^{22}$ has normalized Fourier coefficients of size $O(p^{-1/2})$ at every nonzero frequency, with an absolute constant:
$$
 \big(S(P_0),S(P_1),S(P_2),w(P_0),w(P_1),w(P_2),w(P_3)\big).
$$

Here is the additional rank calculation needed for that estimate. In the phase, change the hidden coordinates to $w(P_0)$, $w(P_1)-w(P_0)$, $w(P_2)-w(P_0)$ and the mixed increment $w(P_3)-w(P_1)-w(P_2)+w(P_0)$. Use the same base and single-increment coordinates for the visible digits. The map on frequencies is invertible. The old operators $A_0,A_1,A_2$ now correspond to linear combinations of the two $\pi$ components and $\kappa$. A nonzero combination represents a nonscalar multiplication operator: evaluation on $h$ first forces the $\kappa$ coefficient to vanish if the combination is proportional to $\lambda$, and the independence of $\pi$ and $\lambda$ then forces all coefficients to vanish.

The new mixed increment is
$$
 \frac{8\kappa(h)}{Q(d)Q(e)}B(P,d)B(P,e),\qquad e=h/d.
$$
Indeed it is $2\kappa((P_1-P_0)(P_2-P_0))$. This quadratic form vanishes at $d$ and $e$, and its associated bilinear form vanishes on $(d,W)$ and $(e,W)$ for $W=\langle d,e\rangle^\perp$. Therefore all tests in the earlier nonscalarity proof still apply when any $A_i\ne0$, regardless of the mixed-increment coefficient. When all $A_i$ vanish and that coefficient is nonzero, the new form has rank two and cannot be a scalar multiple of $Q$. The purely linear case and the Gauss sum estimate are unchanged. This proves the 22-coordinate bound.

## A necessary bound for correction rules

Choose a fixed box $E$ in the interior of the later slab, with all side lengths positive and less than $1/2$ and with a nonzero $z$ digit throughout. Interpret it by canonical digits divided by $p$. In this box each coordinate's possible ordinary pair sums lie in an interval of length less than $p$. Thus two corner pairs with the same modular sum have the same integer sum before correction. Write $\delta=|E\cap (p^{-1}\mathbb Z)^6|/p^6$, bounded away from zero for large $p$.

Let $a(x,u)$ be any proposed integer label in $[0,m)$ as a function of six visible field digits $x$ and one hidden digit $u$. Only its values on the actual marks matter for repair; the estimate holds for any extension to all seven digits. Define
$$
 A=\max_{0\le k<2m}\sum_{\xi\in\mathbb F_p^7}
 \left|\widehat{1_E(x)\exp(2\pi i k a(x,u)/(2m))}(\xi)\right|,
$$
using normalized Fourier coefficients. A necessary condition to repair the full later block is
$$ m A^4\gg_E \sqrt p . $$

To prove this, compare the reflection distribution to a reference sample with independent uniform $x_0,x_1,x_2\in\mathbb F_p^6$ and independent uniform $u_0,u_1,u_2,u_3\in\mathbb F_p$. In both samples $x_3=x_1+x_2-x_0$. Test the event that every corner is in $E$ and the label sums on the two diagonals agree. Since both sums lie in $[0,2m-2]$, we can test equality modulo $2m$. Its indicator times the four box indicators is an average over $k$ of four functions of the type in the definition of $A$, conjugated on one diagonal. Pullback by linear maps cannot increase the sum of absolute Fourier coefficients, and the norm of a product is at most the product of norms. The difference of the event probabilities is therefore $O(p^{-1/2}A^4)$ by the 22-coordinate bound.

In the reference sample, average each factor over its independent hidden digit to obtain a function $g_k(x)$. For each $k$ the average over the visible parallelogram is $\sum_\xi |\widehat g_k(\xi)|^4$, by Fourier inversion. These averages are nonnegative, and at $k=0$ the zero frequency alone contributes $\delta^4$. The reference probability is consequently at least $\delta^4/(2m)$. A successful repair allows the test to pass only on nonfree orbits, of probability $O(1/p)$. Combining the estimates and using $A\ge\delta$ proves the condition.

## Rounding and residues

For the ordinary representative $0\le u<p$, consider
$$ a(x,u)=\lfloor mu/p\rfloor \quad\text{or}\quad a(x,u)=u\bmod m,\qquad 1\le m\le p.$$
Both rules satisfy $A=O((\log(2p))^8)$, uniformly in $m$. Each of the six box indicators contributes $O(\log(2p))$ in one dimension. For the remaining factor use the geometric-series estimate: on $0\le v<s$, the function $\exp(2\pi i t v)$ has Fourier norm $O(\log(2s))$ on $\mathbb Z/s$ uniformly in real $t$. Indeed the absolute coefficients are bounded by $\min(1,1/(2s\|t-j/s\|))$, and summing by distance gives the logarithm.

For rounding use $\lfloor mu/p\rfloor=(mu-[mu]_p)/p$. The factor with frequency $k/(2m)$ is a product of a real-frequency exponential in $u$ and a real-frequency exponential in $[mu]_p$. Each has Fourier norm $O(\log(2p))$ since the latter is a linear pullback over $\mathbb F_p$. For residues, first expand $\exp(2\pi i k [u]_m/(2m))$ on $\mathbb Z/m$. The sum of absolute coefficients is $O(\log(2m))$, and each lifted character is a real-frequency exponential on the $p$ canonical representatives with norm $O(\log(2p))$. This proves the asserted bound. Either rule must therefore use $m\gg_E \sqrt p/(\log(2p))^{32}$. The estimate also applies to a permuted hidden coordinate $[tu+b]_p$, $t\ne0$, before rounding or reduction.

## An exact finite obstruction for every relabeling of one digit

Use the basis of the verifier and take $u=x_0z_1+x_1z_0$ modulo $p$. This is half the second coordinate of the $\theta$ coefficient of $P^2$, so the corresponding $\kappa$ is nonzero on $h$. If two later pairs have the same ordinary signed difference, with equal hidden values on the first pair and unequal hidden values $r,s$ on the second pair, a correction depending only on $u$ must distinguish $r$ from $s$. Otherwise the equal differences persist. The verifier constructs the graph of all forced inequalities of this form.

At $p=17$ it finds 133 out of the 136 possible edges. At $p=19$ and $p=23$ it finds the complete graphs on all 19 and all 23 hidden values, respectively. At these last two primes any function of this digit alone that repairs every later mark must be injective. The full digit suffices for the later marks by the mixed-increment identity. This finite injectivity test and the asymptotic rounding bound leave open the behavior of arbitrary labels assigned separately to marks. [Verifier](cone_digit_labels.py)
