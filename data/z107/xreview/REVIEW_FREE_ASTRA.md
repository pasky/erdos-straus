# z107 FREE — independent hostile Astra review, checkpoint 1 only

**REJECT as written; retain NULL / no STATUS delta.** Audited `d13efb7a3967faa863d51f06560d812c3381cfe0`, only `notes/z107/FREE.md` (55 lines). L1 passes on the displayed slice and is prior; the reading as full Type I needs correction. L2 is false. No ES claim. Line numbers below are for that blob.

## Required corrections

**§1 and L1 (16–35): separate the slices and guard the inverse.** All parameters positive integral. For an ordinary Type I solution write the p-free denominators as `x=jm, y=jw`, `(m,w)=1`, and the third as `pZ`. Clearing gives

`r=4jmw−p(m+w)>0`, `rZ=jmw`.

Here `(r,mw)=1` by reduction modulo primes of `mw`, and `p∤r` since `p∤xy`. Thus `r|j`, `d=j/r`, and `(x,y,pZ)=(rdm,rdw,pdmw)`. In particular `d=gcd(x,y,pZ)`, not in general `j=gcd(x,y)`. The note imposes **r=1**, not a normal form for every Type I witness. The general product is `(4jm−p)(4jw−p)=p²+4r²d` with modulus `4rd` (`POINTWISE_SPECTRAL.md` Lemma 2.1, ET `c=r`). At hard `p=1009`, `(253,86020,7890380)` is Type I with `(m,w,r,d)=(1,340,11,23)`. Here `j=253` is squarefree and **a residue**: both 11 and 23 have symbol −1. So L1 cannot quantify over all Type I solutions with that meaning of j. If j means the common gcd of **all three**, the general sign is correct with j=d, but the displayed parametrization/proof does not justify that generality.

At `r=1` the Egyptian identity, equation and product are equivalent, with coprimality automatic. For the **single divisor** converse impose `p∤j` (`c=4j`) first: then `D≡−p (c)` is a unit, so `(p²+c)/D≡−p (c)` too, recovering both positive integers. Without the guard, at hard `p=4201`, `c=12p=50412`, `D=46211=c−p` divides `p²+c=D·383`, but the partner is not in the class and `p|j` precludes the equation. This refutes the fixed-c inverse, not an existential assertion about ES(p). The alternative `D|pm+1`, `D≡−p (4m)` is sound on the slice: `j=(D+p)/(4m)`, `w=(pm+1)/D`.

**L1 proof and priority.** The slice equation directly gives `(p,j)=1` also for composite odd inputs, unlike merely excluding `p|j`. For `j=ts²`, `D=4jm−p=(pm+1)/w>0` is prime to `2j`; each prime `ℓ|D` gives `−4t ≡ (p/s)² mod ℓ` nonzero. Thus `χ(D)=χ(−p)=−(t/p)=1` for the specified primes, while at odd square input `n`, `χ(−n)=−1`. This is T1 for this slice, not a disproof of ordinary ES at squares. In the general product the same calculation with `χ=(−4d/·)` works since `4d|4rd` and `D` is prime to `2rd`. Cite `POINTWISE_SPECTRAL.md` Lemma 2.4, `SYNTHESIS_SPARKS8.md` Lemma 4.1, `GEOMETRY_ES.md` Prop. 5.1 (folklore/BL attribution), or `notes/z84/GEOM_LATTICE.md` Thm 3(b). In `POINTWISE_SIZE.md` §2 the *proof* of CT already uses `(c/p)=−1` with denominators `(ack,bck,pabc)` (there `c=d, k=r`). Stronger than the prime-factor conclusion on the slice, not new relative to the argument.

**L2 (37–39) and A (45): reject uniqueness.** `(k,b,c)=(0,T,−T)` is a second affine line over every field. In fact for a polynomial line, if none of k,b,c vanishes identically, `deg(kbc)=deg(b+c)≤1`, so at most one coordinate varies. Varying k alone is impossible; varying b alone requires `(kc−1)b=c` with c nonzero constant, impossible; likewise c. A zero coordinate gives precisely the two lines. Use polynomial containment (or fields of size >3 for a pointwise test). Neither line mod p lifts to the positive `4|k`, `0<kbc−b−c<2p` box: `p|k` gives `k≥4p`, and `p|b,c` gives `b,c≥p`. This rescues the narrow direct-line screen, **not** a general no-lattice theorem.

**Type II (21,46): (★) only; inverse map further loses the boundary.** The product/divisor equivalence for (★) is correct since −1 is self-inverse. It is not full Type II, nor equivalent to the Type I slice: at hard `p=5569`, `(j,m,w)=(17,82,65237)` works, and `(1394,205p,6970p)` is Type II, but (★) is empty. With least positive inverse, row B gives precisely `b,c≥2` in (★), as in `Z60_DYNAMICS.md` Lemmas 1, 1′: both factors are then below p (`p−(kb−1)=(c−1)(kb−1)−b>0` and symmetrically), whereas `b=1` gives `kc−1=p+c`. At hard `p=92401` even existential equivalence fails: the only (★) triples up to swap are `(k,b,c)=(48,1,1966),(984,1,94)`; the inverse scan gives none.

**C/E (47,49): weaken “only genus constraint” and “no algebraic obstruction”.** The product expands to `−D+(pm+1)√−c` and the angle identity is correct on the slice (positive arguments, sum of the first two in `(0,π)`). For `p∤c` the norm translation works: in `ℤ[√−c]` the quotient by `(D,p+√−c)` is `ℤ/D`, and the norm primes are away from `2c`. Compare `notes/z84/GEOM_LATTICE.md` Thm 2 for Type I; `Z60_RAYCLASS.md` Lemma 1 and `COMPOSITION_ES.md` Prop. 5.1 are Type II analogues. L1 clears **one specified character**, not necessarily the real-character shadow of the actual divisors. At `p=1009`, `j=t=34`, `(34/p)=−1`, but `p²+136=1018217` is prime, so both divisors are 1 mod 4, while `−p≡3 mod 4`. Even the real character mod 4 distinguishes them. If only unrestricted splitting compatibility is intended, say so explicitly. BM nonemptiness on the ambient variety does not imply the absence of all algebraic obstructions on the slices. Report only that none ruling out a prime was found.

## Remaining screen and replay scope

* A: the small-value implication is exact. With `(k,b)` fixed the real interval has length `2p/(kb−1)<p`; the congruence gives a coset of `pℤ` when `p∤kb−1` (otherwise impossible in this box since `b<p`). Count parameter cells, not `≍p log p` distinct one-dimensional lattices. The menu theorem in `GAUSSIAN_PELL_MENU.md` is for specified finite polynomial inputs, not arbitrary conversions from `pt=x²+jy²`; keep the dichotomy heuristic. The listed roots hold on 𝔐, not all from `p≡1 (24)` alone.
* D: swap fixes `b=c=u`, `u(ku−2)=p`; at the specified primes only `u=1,k=p+2` works, and likewise at odd prime squares (test `u=1,q,q²` at `q²`). The set is finite (`(b−1)(c−1)≤p+1` for `b,c≥2`, boundary by divisibility). The fixed point is outside `4|k`, so the complement is **always odd**, not merely of unknown parity. `Z62_PARITY.md` P0 is consistent with the assessment. Escape literal pipes in the Markdown table. Lines 4,51–55: selection and F1–F4 are not supplied yet; no review credit for them.
* Independent checks: exact fractions and substitution for the displayed witnesses; trial division through integer square root for `1009,4201,5569,92401,1018217`; Euler powers mod 1009 for `11,23,253,34` gave `−1,−1,+1,−1`. Exhausted the two small (★) cases by the following bounds (`c≥1 ⇒ (k−1)b≤p+1`), plus separate least-inverse enumeration at 92401. Replay in `uv run --offline --no-project python`:

```python
for p in (5569, 92401):
    print([(k,b,(p+b)//(k*b-1)) for b in range(1,(p+1)//3+1)
           for k in range(4,(p+1)//b+2,4)
           if (p+b)%(k*b-1)==0 and b<=(p+b)//(k*b-1)])
p=92401
print([d for d in range(2,p-1) if (k:=(d*pow(d,-1,p)-1)//p)%4==0
       and (d+1)%k==0 and (pow(d,-1,p)+1)%k==0])
```

No scripts or data in the assigned commit. Repository priority comparison only, not external priority, a re-audit of cited general theorems, z106 overlap, later FREE revisions, or a full falsifier-panel run. No promotion warranted.
