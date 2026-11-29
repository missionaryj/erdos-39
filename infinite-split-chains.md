# Square-root checkpoints in one infinite Sidon set

Research initiated by **@missionaryj**, with mathematical analysis and computation assisted by OpenAI Codex.

There is an infinite Sidon set $A$ and a sequence of checkpoints $Y_k$ with $A(Y_k)\ge Y_k^{1/2-o(1)}$. In run $j$ there are $j$ consecutive steps with $\log Y_{k+1}/\log Y_k=3/2+o(1)$. Between runs there is one step with ratio $2+o(1)$. Thus a single set realizes arbitrarily long runs of the finite [split-parabola construction](split-parabolas.md). We also give a lower bound at **every** intervening cutoff and quantify the remaining gaps.

## Joining the runs

Use the finite-chain dimensions $m_i=2^{j-i}3^i$, $0\le i\le j$, in run $j\ge1$. Denote the last payload width in the preceding run by $W$, initially $1$. By Bertrand's postulate choose a prime $p$ between $T$ and $2T+2$, where
$$
T=\max(2^{48},(1024W)^{1/2^j}).
$$
The payload widths in the run are $X_i=(2p)^{2m_i}$. In the first parabola of every run put the entire parameter in the high $m_0$ digits and its square in the low $m_0$ digits. Apply the adjacent slope cuts of the finite construction. Each block has at least $p^{m_i}/32$ marks: an untouched larger block keeps a fraction at least $(1/4-1/p)(1-p^{-2})$, and a subsequent smaller-block cut keeps at least a quarter of these. These constants work independently of $j$.

In block $i$ discard one endpoint of each still-present pair at distance at most $D_i$, where $D_i=W$ for $i<2$ and $D_i=\max(W,X_{i-2})$ otherwise. Sidonicity bounds the deletion cost by $D_i$. The prime choice gives $W\le p^{m_i}/1024$, and for $i\ge2$,
$$
 \frac{X_{i-2}}{p^{m_i}}
 =\left(4/p^{1/4}\right)^{m_{i-2}}\le 1/1024 .
$$
Consequently every block retains at least $p^{m_i}/64$ marks. Its internal differences exceed all preceding runs' diameters and the diameters of all nonadjacent earlier blocks in its own run. The adjacent cuts already separated the remaining differences. This gives one countable family with globally unique within-block positive differences.

For successive runs, $\log W/2^j\to\infty$. Indeed each new last log-width is at least $2(3/2)^j\log W$, by the prime lower bound. Thus $p\to\infty$ and at a run boundary $\log X_0=2\log W+O(2^j+1)=(2+o(1))\log W$. Within a run the log ratio is exactly $3/2$. In particular the sizes $b_i$ after pruning satisfy $b_i\ge X_i^{1/2-o(1)}$ uniformly as the run index increases.

## Prefixes within each block

For a nonempty block $B\subset[0,X)$ of $b$ integers, a cyclic shift gives at least $bu/X$ points in $[0,u)$ simultaneously for every integer $0\le u\le X$. To see this, minimize $X|B\cap[0,t)|-bt$ over $0\le t<X$. The same function is periodic when the indicator of $B$ is extended periodically and the cumulative count is continued across periods. Starting the count at a minimum proves the inequality, including intervals crossing the period boundary.

Keep the two portions on opposite sides of the cut as separately tagged blocks. Each portion undergoes an ordinary translation, so its internal gaps stay unique across the entire family. This detail permits the use of cyclic shifts even when the original difference-disjointness holds only for ordinary integers.

Number the portions consecutively, allowing unused indices for empty portions. Apply the [binary chunk encoding](interlaced.md#keeping-the-early-marks-visible) with a separate marker index for each portion. It recovers the unordered marker pair and original payload sum from an encoded sum, giving a single infinite Sidon set. Through run $j$, the marker indices are $O(j^2)$. A payload $x<u$ with marker $l$ has encoding below $2^{d^2+3d}$, where $d=\max(l,\lceil\sqrt{\log_2(2u)}\rceil)$. The log-widths grow faster than $j^4$, so throughout an interval between consecutive widths $X,X'$ this encoding enlarges $\log u$ by at most $O(\sqrt{\log u}+1)$ for markers of either block. This applies even at the lower endpoint in a run transition. Taking $Y_k=2^{d_k^2+3d_k}$ with $d_k$ chosen from the width $X_k$ and the largest marker for that block gives $\log Y_k=(1+o(1))\log X_k$ and the asserted checkpoint counts.

## The counting profile

Let $A(N)=|A\cap[1,N]|$. For $X\le N\le X'$ set $y=\log N/\log X$, $r=\log X'/\log X$. Then
$$
 \frac{\log A(N)}{\log N}
 \ \ge\ \max\left(\frac{1}{2y},\ 1-\frac{r}{2y}\right)-o(1).
$$
In fact take $u=\lfloor N\exp(-C\sqrt{\log N})\rfloor$ for a sufficiently large absolute $C$. Each marked payload less than $u$ from these two blocks fits through $N$. The first block supplies at least $X^{1/2-o(1)}\min(1,u/X)$ points and the second at least $(X')^{1/2-o(1)}u/X'$. Since $u=N^{1-o(1)}$ and the width ratios on the logarithmic scale are bounded, this gives the estimate uniformly.

There is a matching upper bound, so the displayed profile is exact up to $o(1)$ for this particular infinite set. First, the blocks through width $X$ have at most $X^{1/2}$ points each. For the next block in an interior step write $X=(2p)^{4h}$, $X'=(2p)^{6h}$. Holding its two high field entries $(b,c)$ fixed gives at most $p^h$ choices for the remaining parameter. An ordinary interval of $N$ positions meets at most $N/X+2$ possible high digit values. The two translated portions therefore contribute at most $2p^h(N/X+2)\ll N/\sqrt{X'}+\sqrt X$. At a transition the next block is the first parabola in a run, with its input in the high digits. Every high digit value admits at most one mark, so the corresponding bound is $2(N/\sqrt{X'}+2)$. Deletion only decreases these upper bounds.

For every block after that next block, our pruning gives minimum spacing at least $X$ within each portion. This follows either from its run's threshold $W$, or from the threshold two positions earlier inside its run. It contributes at most $1+N/X$ per portion. The chunk encoding never decreases a payload and a marker of index $l$ occupies a bit at position at least $l^2$. Thus at most $O(\sqrt{\log(2N)})$ portions can have an encoded mark through $N$, even counting all future runs. Finally $N/X\le N^{o(1)}N/\sqrt{X'}$ since $r\le2+o(1)$. Together these estimates prove the matching upper bound.

The profile has its minimum at $y=(1+r)/2$, of value $1/(1+r)$. The interior minima approach $2/5$ and the transition minima approach $1/3$. In particular this constructed set has lower counting exponent **exactly $1/3$** despite all its near-square-root checkpoints. For a more precise measure, take any $2/5<\beta<1/2$. The density of cutoffs with $\log A(N)/\log N\ge\beta$, measured using $dN/(N\log N)$ on real $N\ge3$ and normalized by the total measure to the cutoff, exists and equals
$$
 1-\frac{\log\big((3/2)\beta/(1-\beta)\big)}{\log(3/2)}.
$$
In an interior step the profile is below $\beta$ between $y=1/(2\beta)$ and $y=r/(2(1-\beta))$. The measure in question is $d\log y$. Bracket the threshold by $\beta\pm\epsilon$ to absorb the uniform error and then take the limit. The transitions occupy $O(j)$ logarithmic-logarithmic length through run $j$, whereas the interior steps occupy order $j^2$; an unfinished step has bounded length.

The classical infinite lower exponent $\sqrt2-1$ exceeds this construction's uniform exponent. Its exact profile identifies where additional compatible points are needed: the four-to-six-digit layout itself supplies too few rows at the five-digit scale, even after the translations, and the more distant blocks cannot compensate for them. [Cilleruelo, *Infinite Sidon sequences*](https://arxiv.org/abs/1209.0326)

The verifier checks all cutoffs for every nonempty subset at widths 1 through 12 (8,178 sets). It also rotates and separately encodes the two blocks at $p=11$, checks their within-piece differences and verifies all 77,421 unordered sums of the 393 marks. [Verifier](rotating_prefixes.py)
