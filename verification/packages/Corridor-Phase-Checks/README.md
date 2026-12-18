# A check of the phase intervals in the Collatz corridor calculation

Companion to *Earliest Collatz meetings in a shared multiplier corridor*, discussion draft v0.2, Sections 4–5. Prepared 18 December 2026. The scripts work without the earlier archive.

## Finding

One alternative rule reproduces all the disputed decimal values from the retest, including its two sets of record estimates. This is strong evidence for a difference in the phase convention. The retest source and its raw integers are still needed to establish the actual cause. The calculations below also test the general crossing bounds using a shorter comparison column.

## Reproduce it

From the extracted folder with Python 3.9 or later, run the following commands with assertions enabled.

```sh
python3 -B check.py
python3 -B check.py --rebuild
```

The first command checks rational comparisons using the enclosed integers. The second recompiles three independent tasks with g++, C++17 and GMP including the C++ interface. The tasks share the same integer transition engine. Each executable reads no reference data. The Python program compares every resulting integer with the enclosed files. To compare with the v0.2 archive as well, supply the path to its extracted verification folder, for example

```sh
python3 -B check.py --reference ../Collatz-Corridor/verification
```

The optional reference step compares all four full meeting counts, twelve rational extrema and two starting weights. It takes place after the self-contained tests. The flag can be combined with `--rebuild`.

## 1. Where the two phase conventions separate

Let A have length 485 and baseline count 306. Let B have length 1,054 and baseline count 665. Set

$$r=3^{306}/2^{485}<1,\qquad v=3^{665}/2^{1054}>1.$$

At local time $t$ the allowed odd counts $j$ must satisfy $1\le c3^j/2^t\le32/3$ throughout the specified interval $[l,u]$ for the entry multiplier $c$. The test is $l3^j\ge 2^t$ and $u3^{j+1}\le32\cdot2^t$.

**Local rule in the draft.** Use $[1,1/r]$ for B and $[1/r,v/r]$ for A. At the end of each block subtract the baseline odd count from both tracks. The state continues through each cut. The denominator word is $B^k$ and the numerator word is $B^{23}AB^k$, in chronological order.

**Alternative rule used as a diagnostic.** Begin each whole word at elapsed time zero using the A interval $[1/r,v/r]$. Keep that initial interval in the coefficient test throughout each word. Compute the two lengths $1054k$ and $24727+1054k$ with no local block resets. Consequently equal lengths produce equal answers regardless of the nominal block order. This explains how the order test can give equality.

The first difference occurs at $t=480$. In exact arithmetic,

$$\frac{3^{305}}{2^{480}}=\frac{32}{3}r.$$

The upper endpoint $1/r$ of the B interval gives exactly $32/3$. The upper endpoint $v/r$ of the A interval gives $(32/3)v>32/3$. Thus the B rule allows counts 303, 304 and 305. The single A interval allows only 303 and 304. This test uses the raw integer displacement cap throughout.

An inexpensive check uses just the single B denominator. For both cutoffs the local count begins with 168120020585815 and ends in 717323928710786. The single-interval count begins with 168120016935043 and ends in 647904347944739. The complete integers are in `phase.txt`.

## 2. The numerical fingerprint

Write $a_D(k)$ for the numerator count divided by the denominator count at cutoff $D$, each from $s=(0,0,4)$ to $s$. The values below give $10^{15}(a_{500}(k)/a_{300}(k)-1)$, rounded.

| k | Local block intervals | One A interval for each whole word |
| ---: | ---: | ---: |
| 0 | 4.040960248940 | 4.041823383105 |
| 1 | 4.239909138809 | 4.233271767613 |
| 6 | 4.518917451162 | 4.490546075119 |
| 23 | 4.518917451140 | 4.490546075100 |

At $k=1$ the local numerator is $B^{23}AB$ with the extra B on the right. A B prepended on the left gives $B^{24}A$, a different ordered product. For the single-interval experiment the word length alone governs the count.

Using the single-interval values in the earlier linear substitution gives, to six places, 0.585327 and 0.688525 at $k=0$, then 0.649052 and 0.763485 at $k=23$. This reproduces the retest report. Section 5 of the draft instead bounds the logarithm with three log terms using extrema across all contributing states.

## 3. Uniform comparison and a robustness check

For fixed cutoff D let $C=B^{23}A$, $u=B^{23}t$ where $t$ is the shortened A column to the prescribed peak. Replace only the comparison vector by $z_k=B^k e_s$. The scheduled product and both exponents 23 in C and u stay fixed.

The program builds a finite set containing s and closed under A and B by expanding the forward supports until stable. For each of the three columns $Cz_k,Bz_k,u$ it checks exact agreement of the zero entries with $z_k$ on this set. The minimum and maximum ratios to the positive entries of $z_k$ give bounds for $\alpha,\beta,\gamma$ respectively. Nonnegative matrix multiplication preserves these bounds. This proves the same product inequalities as equation (3) with the chosen $z_k$. The auxiliary B steps never enter the physical meeting time.

For a lower comparison divide the minimum at 500 by the maximum at 300. For an upper comparison reverse the extrema. With 1 subtracted, the alpha comparisons give the interval for $x$. The beta and starting-weight-times-gamma comparisons give $y,w$. The test checks all three intervals and uses $t/(1+t)\le\ln(1+t)\le t$ to bound the two record values.

- At $k=6$ the starting ratio resembles the value at 23, while the interval over all states contains zero. The scalar comparison alone cannot certify the crossing.
- At $k=13$ the entire interval for $10^{15}x$ lies between 4.51891745 and 4.51891782. Both bounds for $y$ and $w$ also meet the draft's coarse inequalities. The upper bound for $G(U)$ is below $2/3$ and the lower bound for $G(V)$ exceeds $3/4$.
- At $k=23$ every extremum agrees with v0.2. The corresponding log ratios are approximately 0.6531517187 and 0.7683075587. The retained shares are 52.04% and 46.38%.

These tests show that 13 suffices for this comparison. No minimality claim is made. The identification of the optimal words, timing law and adjacency of the records still use the arguments of the draft.

## 4. A separate check at two actual meeting times

The forward calculation in `clock.cpp` takes the original shortcut-map steps all the way to first joint contact. It uses no A/B bands, reverse search or prescribed ending. See `Clock.md` for the construction. The four integers give

$$\frac{N_{500}(50542)N_{300}(25815)}{N_{300}(50542)N_{500}(25815)}-1\simeq4.5189174511402753\cdot10^{-15}.$$

The direct ratio and the local $k=23$ starting-state comparison are unequal as fractions and differ by less than $10^{-40}$. These finite checks do not settle the unrestricted entropy or the fate of a given Collatz trajectory.

## Output guide

- `phase.txt` lists rule, cutoff, numerator or denominator, k, length, baseline count and exact return count after the initial difference line.
- `clock.txt` lists meeting time, cutoff and full meeting count. Run `python3 -B clock_check.py` to see the decimal integer hashes.
- `columns.txt` lists cutoff, k, column name, reachable and positive counts. Each line then gives three groups for the minimum, maximum and starting state. Each group contains the two count offsets, H, numerator and denominator.
- `comparison.log` includes the optional comparison with the earlier archive. Rounded decimals are for reading. All inequalities in the checker use integer fractions.
