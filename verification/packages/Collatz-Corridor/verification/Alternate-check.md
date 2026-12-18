# Independent calculation of the 300 to 500 comparison

Run `python3 -B alternate_caps.py` with Python 3.9 or newer. The script uses only the standard library. It needs no external data, archived tables or compiled code. Typical runtime on the development machine was under one minute. Rounded displays have no role in the tests.

For each time use the minimum admissible odd count $\mu$. Let $i,j$ be the count offsets from that minimum. Represent the current values $R,X$ by

$$Z=3^{2-i}R-3^{2-j}X=3^{2-\max(i,j)}H.$$

The exponent 2 suffices since the two count bands have at most three levels. For a single step, write $u,v$ for the new offsets, $a,b$ for the input parities, and $\lambda$ for the increment of the minimum count. Substitution in the shortcut map gives

$$2Z'=3^\lambda Z+3^{2-u}a-3^{2-v}b.$$

Try all four bit pairs, retaining the moves that land on allowed offsets and represent integral positive displacement within the cutoff. At unequal counts require a unit modulo 3. The recurrence forces one partner for each reference bit. Each of the finitely many layer types thus has a sparse transfer that needs at most two entries in each row. A midpoint test followed by exact endpoint and adjacent-count checks certifies each mask.

The script finds a forward-closed set by expanding from the start under both complete blocks until stable. It computes the three column extrema by integer cross products. Terminal weights use the peak column. For the three early records it separately propagates maximum displacement without either cutoff.

To bound a logarithm normalize the argument to $[1,2)$ and square repeatedly, dividing by two whenever the squared number is at least two. The resulting successive bits give the fractional part of its base-two logarithm. Both ends are propagated with directed integer rounding at 700-bit precision. Each of 190 bits must have an unambiguous comparison or the script halts. The resulting exact rational intervals give two bounds on the change of growth rate and the finite offsets. Finally the determinant and error signs certify that the indicated record vectors are adjacent.

This check assumes the timing classification, the prescribed schedule, the forced ending and the interpretation of parity words given in the note. It checks the transfer, interval arithmetic and first crossing for the two specified caps. It supplies no upper bound for the unrestricted rate.
