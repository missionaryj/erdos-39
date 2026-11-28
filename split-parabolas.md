# Genuine square-root counts at the fourth and sixth digit horizons

Research initiated by **@missionaryj**, with mathematical analysis and computation assisted by OpenAI Codex.

For every sufficiently large odd prime $p$, one integer Sidon set has $\gg p^2$ points through $4(2p)^4$ and $\gg p^3$ points through $4(2p)^6$. Every unordered sum, including a double, is unique. Both lower counts have the square-root order at their respective horizons. The construction uses the parabola over the cubic field for the later block. Putting two **input** components at the top of its integer encoding makes its remaining points on each fixed high row amenable to a secant-slope test. This also gives any fixed finite number of square-root checkpoints with consecutive logarithms in ratio $3/2$.

## The two blocks

Let $L=\mathbb F_p(\xi)$ with $\xi^2=D$ a nonsquare. Let $K=\mathbb F_p(\theta)$ have degree three, in the power basis. For $x=r+b\theta+c\theta^2$, write $x^2=y_0+y_1\theta+y_2\theta^2$. In the common space of six base-field digits put
$$
 \text{early}: (a_0,a_1,(a^2)_0,(a^2)_1,0,0),\qquad
 \text{later}: (r,y_1,y_0,y_2,b,c),
$$
where $a=a_0+a_1\xi\in L$. Each full block is modular Sidon because a field parabola in odd characteristic is Sidon: the sum of two parameters and the sum of their squares determine their product and their unordered pair. Permuting the digits preserves this property.

An internal later difference can equal an internal early difference only within one row $(b,c)$. Read the four low entries of that row as a point $(X(r),F(r))$ in $L^2$, with $X=r+y_1\xi$ and $F=y_0+y_2\xi$. Expanding $(r+b\theta+c\theta^2)^2$ gives
$$
 X(r)= (1+2b\xi)r+C,\qquad F(r)=r^2+2c\xi r+C',
$$
with constants depending only on the row. Thus for $r'\ne r$ the secant slope in $L$ is
$$
 \frac{F(r')-F(r)}{X(r')-X(r)}
   =g_{b,c}(r')+g_{b,c}(r),\qquad
 g_{b,c}(r)=\frac{r+c\xi}{1+2b\xi}.
$$
Every early secant slope is $a+a'$. If the directed digit differences are equal, the secant slopes must agree.

Write $[v]_p$ for the representative in $[0,p)$ and $\Re$ for the scalar coefficient in $L$. Keep the early marks with $[\Re a]_p<p/4$, and, in every nonzero later row, keep the parameters with
$$
 p/4\le[\Re g_{b,c}(r)]_p<p/2.
$$
Two early real labels sum to a number in $[0,p/2)$ and two later ones to a number in $[p/2,p)$. Their residues cannot agree. Therefore no internal nonzero directed difference is shared by the retained blocks. The coefficient of $r$ in $\Re g$ is $(1-4Db^2)^{-1}\ne0$, so every nonzero row retains precisely $|[p/4,p/2)\cap\mathbb Z|$ points. The block sizes are $p^2/4+O(p)$ and $p^3/4+O(p^2)$.

Encode the digits from low to high in radix $2p$, multiply by four, and add one on early marks or two on later marks. A pair sum identifies the unordered level pair modulo four. A same-level equality reduces to the modular Sidon property, since pair sums of radix digits never carry. A nontrivial mixed equality would give the same directed digit difference from the two blocks. The first four digits suffice for every early mark, and every later mark uses a nonzero high row. This proves the assertion at both horizons.

## An arbitrarily long finite chain

For every fixed integer $J\ge1$ put $m_i=2^{J-i}3^i$ for $0\le i\le J$. For all sufficiently large primes $p$ there is a single finite integer Sidon set with $\gg_J p^{m_i}$ marks through $C_J(2p)^{2m_i}$ simultaneously for all $i$. Each consecutive pair of dimensions is $2h,3h$ for some integer $h$. The implied constants and the starting threshold for $p$ can depend on $J$.

Use one modular parabola over $\mathbb F_{p^{m_i}}$ per level with an invertible base-field linear digit encoding. Start at level zero with any such encoding. For adjacent levels take $H=\mathbb F_{p^h}$ as common base (fix its field embeddings); use quadratic and cubic power bases over $H$. All formulas for the two rows hold over $H$. The first four $H$ entries of the larger graph represent the pair $(X,F)$ in the smaller field squared. Apply the **already chosen encoding of the smaller graph's ambient space** to that pair to obtain the $2m_i$ low base-field digits. Append the base-field digits of $(b,c)$ using any bases. This defines an invertible base-field linear coordinate change on the full larger ambient space. Thus the construction can be repeated with this graph in the smaller role. The slope identity remains valid since equality in the low digits can be decoded by the inverse linear map.

Here is a way to apply the cuts without undoing an earlier retention estimate. Process pairs in increasing order. The smaller block may already be a subset of its parabola; the larger block is still untouched. Choose any nonzero $\mathbb F_p$-linear functional $l:H\to\mathbb F_p$. Partition the circle of $p$ residues into four consecutive arcs of angular length $p/4$, choosing half-open endpoints on the real circle. Choose an arc containing at least one quarter of the current smaller labels $l(\Re a)$. Keep its marks. Require the larger labels $l(\Re g_{b,c}(r))$ in the next arc, translated by $p/4$. The two doubled arcs are disjoint half-circles modulo $p$, so no shared internal gap survives. On each nonzero row $r\mapsto\Re g_{b,c}(r)$ is an affine bijection of $H$. Thus the larger cut retains $(1/4+O(1/p))(|H|^3-|H|)$ points. Each level receives at most two cuts, giving a fixed positive retained fraction. All disjointness conditions persist under subsequent deletions.

For nonadjacent pairs, encode each payload in radix $2p$. Each retained block is an ordinary Sidon set. For $i\ge2$, delete a point of every still-present pair in block $i$ with positive distance at most $(2p)^{2m_{i-2}}$. Each such distance appears at most once, so this costs at most $(2p)^{2m_{i-2}}=o_J(p^{m_i})$ points, since $m_i=(9/4)m_{i-2}$. The earlier nonadjacent blocks have payload diameters below that threshold. For adjacent blocks equal signed integer gaps give equal signed digit gaps: after rearranging as a sum equality the radix has no carries. Hence all blocks now have mutually disjoint internal positive differences. Finally multiply all payloads by $C_J=2\cdot3^J+1$ and add $3^i$ to block $i$. A sum modulo $C_J$ identifies its unordered level pair by its ternary digits. The within-block Sidon and between-block difference conditions prove that the full union is Sidon. Each mark of block $i$ is below $C_J(2p)^{2m_i}$.

## Checks and relation to H1

The verifier builds the two field parabolas, computes the row labels, lifts to integers, and enumerates every unordered sum. At the two smallest tested primes it also checks the full signed modular difference lists for uniqueness and disjointness.

| $p$ | Early | Later | Total | Distinct sums |
|---:|---:|---:|---:|---:|
| 5 | 10 | 24 | 34 | 595 |
| 7 | 14 | 96 | 110 | 6,105 |
| 11 | 33 | 360 | 393 | 77,421 |
| 13 | 52 | 504 | 556 | 154,846 |
| 17 | 85 | 1,152 | 1,237 | 765,703 |
| 19 | 95 | 1,800 | 1,895 | 1,796,460 |

A separate three-level verifier builds the $p=3$, $m_i=4,6,9$ chain. It changes the basis of the middle field from cubic over $\mathbb F_9$ to quadratic over $\mathbb F_{27}$ and applies the previously fixed encoding on the low digits of the final block. After spacing, the three block sizes are 27, 80, and 6,350. Sorting all **20,849,653** unordered integer sums certifies uniqueness. The cumulative counts are 27, 107, and 6,457 through $19\cdot6^8$, $19\cdot6^{12}$, and $19\cdot6^{18}$. [Three-level verifier](split_chain.py)

The two-checkpoint result is unconditional for all sufficiently large primes, and the finite-chain construction is uniform in $p$ for each fixed $J$. H1 requires one lower envelope up to every horizon. The logarithms of consecutive checkpoints here have limiting ratio $3/2$, and increasing $J$ also changes the first checkpoint. The proof supplies no near-square-root bound throughout those gaps. [Exact verifier](split_parabolas.py) · [H1 statement](lean/Erdos39.erdos_39.R1.lean)
