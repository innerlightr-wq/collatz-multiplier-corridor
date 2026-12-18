# A 50-row certificate for the earliest possible contact

Run `python3 -B timing.py` with Python 3.9 or later. The program uses integer and rational arithmetic, builds its interval table from scratch and checks each inclusion. The option `--rows` adds the 50 rows, each in the order $d,H,\ell,u$. No input files are required. The file `timing.log` records the standard output.

## Statement

Use the shortcut map $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs. From distinct positive starts, count odd inputs $J_R,J_X$ along the two tracks through time $t$ and write $C_i=3^{J_i}/2^t$. Require $1\le C_i\le K$ on both tracks through the first equality of both value and count. Write $K_0=32/3$ and $K_1=3^{11}/2^{14}$.

There is no such contact when $K\le K_0$. For $K_0<K<K_1$, let $n$ be the least positive $l$ admitting an integer $m$ with $1<3^m/2^l\le K/K_0$. This minimum exists by irrationality of $\log_3 2$ and density of the rotation. The contact time is at least $n+34$. Equality forces the profile at time $n-5$ and all 39 subsequent input pairs, as given below. This certificate only treats necessity. The construction showing attainability uses separate prefix witnesses.

## Orientation and sign

Orient the larger start as $R$. At the current time let $R,X$ denote the values, $d=J_X-J_R$, $d_+=\max(d,0)$ and $d_-=\max(-d,0)$. Define
$$
H=3^{d_+}R-3^{d_-}X,\qquad P=\max(C_R,C_X).
$$
Exchanging the tracks sends $(d,H,P)$ to $(-d,-H,P)$. Neither the initial order of the starting integers nor the comparison of $R$ and $X$ alone determines the order of the current coefficients.

Both starts are odd by the lower coefficient constraint. The odd branch outputs 2 modulo 3, and division by two preserves nonzero residues modulo 3. Thus at all positive times both values are units modulo 3, and $3\nmid H$ if $d\ne0$. It follows that $H=0$ is equivalent to counted contact at positive times. Since $K<11$, at positive time we have $3^{|d|}<P<11$ by unique factorization, so $|d|\le2$.

For current input bits $a,b$ put $e=d+b-a$. The partner bit satisfies $b\equiv H+a\pmod 2$. Direct substitution gives
$$
2H'=3^{a+e_+-d_+}H+3^{e_+}a-3^{e_-}b,\qquad
2P'=3^{a+e_+-d_+}P.
$$

In this orientation $H>0$ before first contact. To see this, a negative update from positive $H$ needs $b=1$. If $d\ge-1$ and $a=0$ the right side is at least $H-1$, and for $a=1$ it is at least $3H+1-3$. For $d=-2$ the two expressions are $H-3$ and $3H-8$ respectively. Since the result is even, negativity leaves exactly $(a,H)=(0,1)$ or $(1,2)$. At $d=-2$ the larger multiplier $C_R$ exceeds 9. The next odd input in the second case would push it above $27/2$. In the first case $R=9X+1$ forces the previous input to have been even, requiring a previous coefficient greater than 18. Both exceed the ceiling, and the previous time exists since $d=-2$ cannot occur initially.

## A necessary crossing

We claim that at some time before contact, $P>K_0$ and $(d,H)$ is $(-1,20)$ or $(-1,29)$. Suppose neither occurs. Begin at contact with the open interval $(1,11)$ for $P$ on row $(0,0)$. Every step of the backward calculation reconstructs possible states at **positive** times. From current row $(d,H)$ with interval $(\ell,u)$, try all four preceding input pairs $a,b$. The preceding count difference $e$, scale exponent $k$, displacement $G$, and interval are
$$
e=d+a-b,\quad k=a+d_+-e_+\in\{0,1\},\qquad
G=\frac{2H-3^{d_+}a+3^{d_-}b}{3^k},
$$
$$
\left(\max(3^{|e|},2\ell/3^k),\ \min(11,2u/3^k)\right).
$$
Drop nonintegral or nonpositive $G$, and eliminate $3\mid G$ when $e\ne0$. Under the no-crossing hypothesis truncate the upper endpoint at $K_0$ on the two claimed crossing rows.

One more necessary condition makes the certificate small. If the preceding $P$ exceeds $11/2$, the track with that larger multiplier has just taken the odd branch. Otherwise its multiplier one step earlier would exceed 11. This high state occurs after time one, since both multipliers equal $3/2$ at time one. The following tests apply to the preceding state before deciding its upper endpoint.

- When $e=0$ the two tracks must both have taken the odd branch, forcing $3\mid G$.
- Otherwise order the tracks by decreasing coefficient locally. The value on the higher track is $3^{|e|}$ times the other value plus $w$, where $w=G$ for $e<0$ and $w=-G$ for $e>0$. The odd output implies $w\equiv2\pmod3$.
- If $|e|=2$ the input to that odd branch is $(2(9x+w)-1)/3$ for the lower track's current value $x$. As a positive-time value it must be a unit, requiring $9\nmid 2w-1$.

A failed test truncates the upper endpoint at $11/2$. The equality values $11/2$ and $32/3$ cannot occur as powers of three divided by powers of two. All intervals stay open.

Discard empty intervals and enlarge each destination row by the interval hull of its old and incoming bounds. This enlarges the candidate set and cannot lose a genuine path. The queue terminates at 50 rows. A fresh sweep checks the inclusion of every one of the 70 nonempty predecessor transitions into the destination row. At time one both starts took the odd branch, so $d=0$, $H$ is positive and divisible by 3, and $P=3/2$. All seven rows with those discrete conditions have lower endpoints at least 2. This contradiction proves the necessary crossing. It immediately excludes contact for $K\le K_0$.

## Forward delay and the prefix endpoint

Starting from each crossing, put $p=P\in(32/3,11)$ and $j=0$. Here $d=-1$ and the coefficients are $p,p/3$. At $s$ subsequent steps let $j$ count additional odd inputs on $R$. The new coefficients are $p3^j/2^s$ and $p3^{j+d}/2^s$. A necessary pair of inequalities is
$$
11\cdot3^{\min(j,j+d)}>2^s,\qquad
32\cdot3^{\max(j,j+d)}<33\cdot 2^s.
$$
They even allow a fresh value of $p$ at each time. The lower test in the program multiplies by 3 to handle $j+d=-1$ exactly. Keep the crossing height as an origin label. Try both $a$ choices, force $b$, apply the recurrence and sum the number of histories that reach each common state. Relaxing the sign and unit filters here can only add candidates.

Over 39 layers the 1,604 states counted with layer and origin have a largest layer of 117. No counted contact occurs through step 38. Exactly one input pair of words makes contact at step 39, starting at $H=20$, with 23 and 24 extra odd inputs respectively. Replaying the following chronological words verifies that they give this unique hit.
$$
R:\ 01001(011)^9 0011100,\qquad
X:\ 01010(110)^9 1001101.
$$
The largest and smallest coefficients divided by $p$ over this entire suffix, including its entrance, are 1 and $3/32$. The maximum displacement is 20. For any actual entrance with the given counts and displacement, one must impose the reference parity word by lifting its starting residue. The partner word is then forced by parity. No assertion is made that a preassigned integer will follow it.

At any crossing of $K_0$ at time $t$, with the larger coefficient $3^J/2^t$, one has $1<3^{J+1}/2^{t+5}\le K/K_0$, so $t\ge n-5$. Combining this with the forced delay gives the lower bound $n+34$. Equality forces the requisite type-20 crossing at $n-5$ with counts $(m-1,m-2)$ and $H=20$. The integer $m$ is unique since $K/K_0<3$. Earlier coefficients are below $K_0$, and throughout the final suffix neither coefficient exceeds its peak at this crossing.
