# A full-clock check of four meeting counts

Run from this folder using C++17, GMP and Python 3.9 or later.

```sh
g++ -std=c++17 -O3 clock.cpp -lgmpxx -lgmp -o clock
./clock >clock.txt
python3 -B clock_check.py
```

To compare the four integers against the earlier file, supply its path as the sole argument of the final command. SHA-256 is taken over the ASCII decimal count with no newline, excluding both labels.

This test counts paths forward one shortcut at a time, through the time of simultaneous contact. It uses the same coefficient inequality on each track from the first through the last step. In particular it requires no block decomposition, choice of phase, transfer quotients, reverse search or prescribed final word. For the two given record vectors the upper coefficient is set to the exact rational value $K=3^{m-1}/2^{M-39}$.

At time $t$, let $\mu$ be the smallest integer with $3^\mu\ge2^t$. Store $i=J_R-\mu$, $j=J_X-\mu$ and the signed integer $H$. Since $9<K<27$, both offsets 0 and 1 are possible within the band and the only further candidate is 2. Test $9\cdot 3^\mu\le K 2^t$ exactly.

For each occupied state solve $lR-rX=H$, where $l=3^{\max(j-i,0)}$ and $r=3^{\max(i-j,0)}$. One coefficient is 1. All solutions are $(R_0,X_0)+k(r,l)$. The values $k=0,1$ represent the two possible parity choices. The program applies the ordinary shortcut to both representatives directly. Negative representative values cause no restriction on the starting integers. Adding $2(r,l)$ preserves parity. On updating the offsets the change in the new displacement cancels exactly, since both terms are scaled by the same power of three. Each branch corresponds to one lift of the initial reference residue by one binary digit, and positive lifts exist.

Reject a move exactly when the new counts lie outside the band or the absolute displacement exceeds the specified cap. An equal-count zero displacement is recorded as a meeting and removed. The test fails if one appears before M. This checks four finite counts at their designated K values. It does not prove a statement over all record lengths.
