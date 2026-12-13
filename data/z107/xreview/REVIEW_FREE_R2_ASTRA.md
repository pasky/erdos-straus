# z107 FREE — independent hostile Astra review, checkpoint 2

**REJECT as written; accept the narrow sign mismatch, corrected L2′ and §3 counts. NULL, no STATUS change.** Scope: `git diff d13efb7a3 09a5c38c103c5486e67a21b2b6ca20e07b4f29bc` (one note, four scripts, two text outputs). References below are to the latter tree, not the live lane. No ES claim.

## Prior fixes and proof scope

* **Pass R1 corrections in substance.** §0.1 restores `r|j`, distinguishes `d=j/r=gcd(x,y,pZ)` from the p-free pair gcd, adds the unit guard and credits the prior sign lemma. §1 matches `notes/z84/GEOM_LATTICE.md` Thm 1, with (★) the **f=1** line in that notation. In the shell `d(4eb²+1)≡d+pb (mod m)`, giving the stated equivalence for `(m,d)=1`. §0.1 correctly narrows the inverse map, genus, menu and swap claims. In §2 B retain the actual hit test `4|k`, `k>0`, `k|d+1,d̄+1` with least positive inverse; the map alone isn't the test. In C the two left-hand arguments sum to `π−arctan(w√c)`, not π without adding that last angle. §4.1 L2′ passes: a nonzero product of three affine polynomials of degree at most one in total allows only one varying factor, impossible here. The zero-coordinate cases are exactly the two stated lines. Neither reaches the positive box for the specified primes; no general no-lattice consequence.
* **§4.0 (89–93) needs a correction.** Minkowski needs an origin-symmetric convex body. For (★) include `4|k` and positivity. The Type I “likewise” is vacuous: if `4ebt−1=hp` at `p≡1 (4)` then `h≡3 (4)`, so the proposed `(0,2p)` window is impossible. The actual relation also needs `dh=b+t` (z84 Thm 1). The obstacle is not only step (i).
* **§4.2 (105–115), lines 5–7, 120–125, 137–139: qualify the dichotomy.** For positive integer t the lattice as defined exists iff `χ_p(−t)∈{0,+1}`. At `t=p`, λ=0 gives `pℤ×ℤ` with `(0,1)` of norm p. Require `p∤t` or a **nonzero** root for the +1 iff, and for talk of disjoint fields compare only prime-to-p radicands (multiplying by `p²` preserves a field and introduces λ=0). The ellipse `x²+ty²≤R` has area `πR/√t`; take `R>4p√t/π` then decrease to the endpoint by discreteness. Thus the Minkowski bound passes. In quoting `p=u²+Dv²` require nondegeneracy (`p∤uv` suffices); `u=0,D=p,v=1` is not a +1 example.
* **What survives.** At `p≡1 (4)` a Type I level e has `χ_p(e)=−1` (z84 Thm 3(b)), hence **no** Λ_e; conversely a unit t with a root has `χ_p(t)=+1` and no Type I level `t·square` (multiples of p excluded separately). For Type II the radicand is `−ep`, `p∤e` for a solution, hence p ramifies and the sole root is zero. Its **A**, not necessarily its **e**, has sign −1 (z84 Thm 3(a)). Example: `p=3361`, `(e,f,b,d)=(5,1,5,34)` gives `χ_p(5)=+1`, `χ_p(A=99)=−1`. Thus no common sign obstruction on both kinds of *levels*. The degenerate lattice alone does not encode the A-class; this is not an impossibility theorem about further use of its vectors. Likewise the method does not establish a necessary form for every resumable argument.
* **§4.3:** remove “error ≫ √p”. A square-root-scale upper-bound budget for one box is not a lower bound on the error, nor an aggregate estimate for the tied union (`PARITY_AUDIT.md` Assessment 2.2). The length sum has the stated order if summing over positive cells with `(k−1)b−1<2p`, `4|k`, by harmonic summation; the implied hit count is only a scale comparison.

## Falsifiers and computation

* **F1 and lines 116–117 are false about roots.** At `N²=9`, `t=1`, `λ²≡−1` is impossible already mod 3 despite Jacobi symbol +1. z84 Thm 3(c) proves absence of strict certificates, not existence of roots. Keep the two statements separate.
* **F2:** `z107_free_typeI.py:42–48` assumes `n≡1 (4)`; the replay at **131** is invalid. All three printed rows have `4jmw−n(m+w)=−87,−23,−69`, respectively, not 1. `D` must start in the positive class `−n mod 4` (including 1 for 131), not always 3; verify the identity. Independently the valid slice levels there are `1,3,5,11,33,41`, all residues, so the qualitative 4/131 observation can be repaired. The script does not solve 8/p. For 8/p the even-parameter criterion is z84 Prop. 4; the Type I sign condition at the stated primes applies to **2e** after substitution, not automatically to e. 131 is outside that prime scope.
* **F3:** 105 is empty, 4545 nonempty, but its actual j levels are **26,88,148**; 22,26,37 are their squarefree kernels. **F4:** 3361 is **not** a (★) zero (`4·5·34·5−5−34=3361`); it is the `II₁ ∪ I_q` miss in z84 §12. The other four listed (★) zeros agree with `data/z58/screens/star_prime_zeros.txt`. The listed F4 slice emptiness pattern passes.
* **Misleading saved counter:** `z107_free_thue.py:25–33` skips *all* 108 primes before calling either menu or `anyI`. The root-absence count is correct, but the final printed “level q nonempty ... 0” in `thue_40000.txt` is not a measured zero. At `p=2521,q=11,b=17,d=4`, `m=471`, `4qb²+1=27·471`, and `17≤⌊p/(4q)⌋+1`. Mark both searches unrun or compute the independent one before `continue` and regenerate. No reduction or vector-menu performance was tested.
* **§3 passes.** The 409 general hit is `(e,b,m,d)=(7,3,11,5)` and the 2521 hit is above. For `z107_free_levels.py:2–3` justify the cutoff by orienting `b≤t`: `4ebd=p(1+b/t)+d/t≤2p+2` since `d≤b+t`. This covers levels up to swap; not every ordered X is below p. For the slice script, `m≤w` gives `D=(nm+1)/w≤n+1` so the cutoff suffices up to swap.

**Actual replay.** Ran all §7 calls (both `levels` arguments) from the exact git blobs in memory via `uv run --offline --no-project python -B`; both saved lines matched byte-for-byte. Independently trial-divided to integer square roots for the six classes through 40000, took the least missing positive residue from the square table for q, verified `−q` missing, and computed slice levels by the following independent loop (`m≤w ⇒ 4jm≤2n+1`):

```python
J = set()
for j in range(1, n//2+1):
    for m in range(n//(4*j)+1, n//(2*j)+1):
        w, rem = divmod(n*m+1, 4*j*m-n)
        if rem == 0 and w >= m:
            assert 4*j*m*w == n*(m+w)+1
            J.add(j)
```

Testing `j == q*isqrt(j//q)**2` recovered **108, empty only 2521, 73 any, 63 minimum**. Applied the same loop separately to all 18 `typeI` inputs in §7. Not an independent census of general Type I levels, a test of the unreachable Gauss branch, a replay of earlier large censuses, external priority research, or review of subsequent changes. No promotion warranted.
