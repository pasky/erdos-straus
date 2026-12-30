# Hostile cross-lab review (Opus) of `notes/z133/HOP.md` at `aa857fc3d`

Reviewer: Claude Opus (side agent z133-rhopd); author: Astra. Scope: the diff `07d9a8de4..aa857fc3d` (§0 "Extension"
paragraph, §5.1 wording fix, new §6 = §§6.1–6.3), checked against §§1, 4, 5 of the same note and the lock
[CHARGE](../../../notes/z129/CHARGE.md) §3 (statement and hypotheses read at `aa857fc3d`; proof not re-reviewed).
The diff contains no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §6. The fixes concern scope, wording and notation. The
main one: the "bridge" in (15) is a chain of *displayed* debts. It is **not** a monotone chain of minima, and the note
should say so explicitly. No CLAIMED proof of ES, no ES conclusion, no service issue. **Triage NULL and STATUS delta
none: agreed.**

## 1. What was checked, line by line

**§6 set-up.**
* `Cγ>100` makes every prime of k exceed `L^{100}>2L^{20}≥n>A`, so `(An,k)=1`. ✓ This is compatible with §2's order of
  choices, because C is chosen last.
* With one bank and `v=1`, a `d_*|P` exists that makes `−1/d_*` a square at k: you need the sign vector
  `((d_*/q))=((−1/q))` at `q|k`, and Hensel's lemma handles prime powers. ✓
* The lift at k is `G=x/d_*, u=d_*c`, with `p+4Gu²≡p(1+d_*c²) mod k` from `4x≡p`. Then `d=(d_*c,d_*)=d_*`, so the
  debt is exactly c and the credit is `x=PH`. ✓

**(14)/(12) with `G=1,d=A,h=1`.**
* `n|p+4A²y²` is equivalent to `n|4p+y²`, multiplying by 4 and using `16A²≡1`. ✓
* `k_i≡3 mod 4`, and `x_i=(Ap+u_i²)/n`. ✓
* `(u_i,x_i)` divides `(u_i,Ap)=A`, and A divides both, so `d_i=A` and the debt is `y_i=(4A)^i y`. ✓
* From the definition of j: `u_j<2AX(4A)^j≤p^a` and `p^a/(2A)<c<4p^a`. ✓ Hence `c<H`. ✓
* Lock sizes at `k_i`: `x/k≈n/4`, `R=u_i²≤p^{2a}`, `W=y_i≤p^a`. The larger left side of CHARGE (2) is
  `≤p^{8a+o(1)}≤p^{.64+o(1)}<k_i`. ✓

**§6.1, the CRT compatibility.** The moduli n, k, `Aℓ·lcm(1..⌊w⌋)²`, `D₀` and E are pairwise compatible as stated:
* ℓ, `lcm(1..w)` and the primes of A are all `<L^{20}`, which is below the prime n and the primes of k.
* `4Ey_*−1` is a unit modulo `4EB_*`: it is `≡−1` at 2, at the primes of A and at the primes dividing y. At n and at k,
  one of the two opposite roots avoids `4Ey≡1`. At `D₀` this is the stated hypothesis. ✓
* PNT, or even Chebyshev, gives `lcm(1..⌊w⌋)²=L^{2+o(1)}`. ✓

**§6.2, the final lift (17).**
* For `G=t²`, `d=F/t²`, `u=dz`: `q₀|p+4F²z²/t²` is equivalent to `q₀|z²+4pt²`. ✓
* `x′=F(p+dz²)/q₀`, `K≡3 mod 4` and `(z,V)|p`. So the credit is F and the debt is z. ✓
* In the coefficient-one reduction, `U=tdz` and `D=(U,x′)=td·(z,tV)=td` by `(z,t)=1`, so `W=z`. ✓
* Lock sizes, version 2: `q₀=p^{b+o(1)}` and `U=Fz≤4X²E/Z`. The left sides are `p^{4b}` and `p^{14b}` against
  `K≈p^{1−b}`. The lock holds for `b<1/15`, and the note requires `b<.04`. ✓ CHARGE §3 does **not** need a prime label,
  so the composite `q₀=Sq` is fine. ✓

**Version 1.**
* The GRH count in the progression modulo `4B_*`, twisted by `(−p/·)`, which is ramified at p, gives a main term
  `X/B_*` against an error `√X L²`. `D>2·exp(B_*)+20` suffices. ✓
* Deleting the primes dividing `1+4pi²` (i ≤ w) costs log-weight `O(wL)`. ✓
* Shortest gap: there are `⌊w⌋+1` points, so some gap is `≤q₀/(⌊w⌋+1)`. Dividing out `g=(z′,t′)≤w`, a unit mod
  `q₀`, gives `(z,t)=1`, `t≤w` and `t²|lcm²|y=F`. Also `1<z<4y/⌊w⌋`. ✓
* `A|y=F` retains the preceding credit. ✓

**Version 2, §6.3** (the most delicate part; hand-checked).
* `log S=(.02+o(1))log X`, `log E≈20J/10⁵≤.0003J`, and `1≤r<j` since `j≍(a−b)L/w` while `r≍bL/w²`. ✓
* GRH relative equidistribution of q modulo S in one class mod `4EB_*`: the modulus is `X^{.02+o(1)}` and
  `Q=X^{.98+o(1)}`, so the relative error is `X^{−.47+o(1)}`. ✓ S avoids the primes of k: this is needed because
  `L^{Cγ}` may be below `L^{200}`, and the note states it.
* CRT Fourier bound: `w/q₀≡Σ_l w_l(q₀/l)^{-1}/l`, and the random sign at each l gives the factor `|cos(·)|`.
  `(q₀/l)^{-1}=((S/l)q)^{-1}`, so the arguments are `a_l q^{-1}` with `a_l` a unit whenever `l∤i`. ✓
* Uniform nonzero residues give mean `cos²=(l−2)/(2(l−1))<1/2`. By Cauchy–Schwarz the mean `|cos|≤1/√2`, so the
  average product is `≤2^{−(1−o(1))J/2}=e^{−.3466J(1+o(1))}≤e^{−.33J}`. ✓
* Primes `>L^{200}` dividing `i≤e^{.03J}`: there are at most `.03J/(200w)=o(J)` of them. ✓
* Markov at `e^{−.1J}` gives `e^{−.23J}`. The union over `i≤e^{.03J}` and `M≤e^{.001J}` costs `e^{.031J}`. ✓
* Erdős–Turán with `K=e^{.03J}` gives discrepancy `O(e^{−.03J})`. The arc is
  `X/(ZMq₀)≥1/(8EZ²)=e^{−.0022J}/8`, inside `[0,1)` because `0≤v<M≤Z<q`. ✓
* The root found satisfies `z≡v mod M`. ✓

**(15), divisibility claims.**
* `y_i|F=y_r` for `i≤r`, and `Ay_i|y_r` for `i<r`. ✓
* `F|y_i` for `i≥r`, and `F|c`. ✓
* `b>aδ` gives `F>p^b>(4p^a)^δ≥` every older debt to the power δ. ✓
* All levels are distinct: `k≍L^{2C}`, `k_open≍p/(2P)` with `P>L^{8m}≫n`, `k_i≍p/n`, `K≍p/q₀`. ✓ In version 1 this
  needs `D>8m+1`, which the note covers with "choose D large".

**§5.1 wording change.** `m=4H−1` with `4g|4H` gives `m≡−1 mod 4g`. The lift `G=g` at level m needs `4g|p+m`, i.e.
`4g|p−1`. For squarefree g with `p≡1 mod 8`, this is equivalent to `g|p−1`. All six hard classes are `≡1 mod 8`. (13)
follows from `m≡−1 mod 64gD`. ✓

**Replay** (`uv`, sympy, one process, <45 s, <2 GB `ulimit -v`, scratch `mktemp -d`). The script is reproduced in the
Appendix.
* Toy instance of version 1, all with exact integers: `p∈[10^{160},2·10^{160})` prime, `p≡1 mod 840`, `p≡10 mod 11`;
  `n=47` (≡15 mod 32, `B=3`), `A=12`; level `k=23`, `d_*=11|x`; toy `⌊w⌋=3`; `X=10⁶`, `j=2`.
* Asserted at every level, and all held:
  * integrality, `≡3 mod 4`, directness;
  * gcd = `d_*` at k and gcd = A at `k_2,k_1,k_0`;
  * debts `c, y_2, y_1, y_0`;
  * the final `(t,z)` from the shortest gap, with credit `=F=y`, `A|F` and debt z;
  * both CHARGE-(2) inequalities, computed in floating point, at `k_2,k_1,k_0` and at the final level;
  * distinctness of the levels.
* At `p≈10^{80}` the identities still hold, but the lock fails at `k_2` and at the final level: the toy sizes are below
  the onset, as expected.
* A numerical check of the mean `|cos|` and the mean `cos²` at `l=101,1009,10007` matches `(l−2)/(2(l−1))`.

**Not checked:**
* §§1–5 beyond what §6 uses: the §2 sieve and the rank deletion; §1's guard; §4's supply of n.
* CHARGE §3's proof.
* FALL's inputs.
* GRH constants and the onset. There is none, as the note says.
* Version 2 was not replayed numerically, because it is asymptotic only.

## 2. Critique: scope and interpretation (required wording fixes)

**F1 (main): the minima along (15) are not monotone, and the "bridge" goes through a non-minimal lift whose level has a
polylog minimum.**
* At k, §1 itself gives an exact debt in any class with `1<c≤2kvM`. With `M=1` the unrestricted minimum at k is at most
  `2k=L^{O(1)}`, possibly even 1. The displayed `c≍p^a` is larger than this by a power of p. In my toy, `c≈1.6·10^{11}`
  against a root `<23`.
* The next level has minimum `y_j≍p^a/A`. So along the minima, the arrow `k→k_j` goes **up** by `p^{a−o(1)}`.
  `k_open` too is displayed non-minimally: there is only a lower bound `>p^{1/4−ε}` on its minimum.
* Prices are not monotone either: `H → PHc≍p^{1+a−o(1)} → Ay_j≍p^a → … → Ay → Fz`. The shift price at k is
  `(1+d_*c²)/k≍p^{2a}/L^{O(1)}`.
* The note says "c as external input, not an asserted minimum" and "need not be short". It should say the stronger,
  provable statement.
* The fix: in §0 "Extension" and after (15), state that the minimum at k is `≤2k`, that the chain is monotone in
  displayed debts only, and that only `k_j,…,k_0` and the new level are locked minima. Also give the price profile.

**F2: say how large the whole drop is.**
* Version 1 has `z/y<4/⌊w⌋`, a factor of only about `log log p`.
* Version 2 has `z/y∈(1/(2Z),2/Z)` with `Z=e^{.001J}=p^{o(1)}`. That drop is subpolynomial, and both endpoints are
  `p^{b±o(1)}`.
* "Absorbs `≫L/w²` debts" is simply `F=y_r`: one credit equal to a common multiple of nested debts. The note already
  says "purposely nested" and "no extra descent". I suggest also rewording §0 to "credit `y_r`, hence divisible by
  `y_0,…,y_r`" so the count does not read as strength.

**F3: §0, the stale phrase.** The §4 paragraph's "Separate population for the moment" is now contradicted by §6, which
uses §4's n and §1's k at the same p. Update it.

**F4: §0, "Any Type II end in the lock range has a repeated partial prefix".** Add "(nonempty iff `4Au≤p^{.08}`, i.e. §5's
cutoff)".

## 3. Form fixes (notation)

**F5: notation collisions inside §6.** Each of these is used in two senses within §6 or in the sections it imports:
* J: the number of banks in §1 ("one bank suffices") vs the count of primes in §6.3.
* b: the exponent `X=p^b` vs `b=t+P` of (2). The note flags `a` but not `b`.
* t: in (17) vs §1's `U<t<2U`.
* Z: §2's `U^γ` vs §6.3's `e^{.001J}`.
* q: the primes of k in §1 vs §6.3's prime.
* w: `log L` vs §2's divisor w and FALL's w.
* D: the exponent vs `D₀` and FALL's D.
* F: the final credit vs §4's `M≤L^F`.

Rename them, for example `J→N`, `b→β`, `t→τ`, `Z→Z₆`, or add a one-line notation key at the head of §6.

**F6: ℓ.**
* Define ℓ: presumably the least quadratic nonresidue mod p, as in SWAP §2.
* State why the "optional terminal marker" is wanted at all.
* In version 2, `ℓ≪L²<L^{200}<q`, so `ℓ∤q₀` automatically. Both the imposition `ℓ|y` and the `(ℓ,D₀)>1` branch are
  therefore redundant, though harmless. Say so, or drop them.

**F7 (optional).** In §6.1, "(the constants include C)": say `B_*≤L^{2C+O_f(1)}`, so that the choice of D in version 1
is visibly after C.

## 4. Labels, falsifiers, triage

* **Label.** "PROVED rel. … GRH least-nonresidue bound, PNT, Erdős–Turán", together with §1's inputs (the sieve
  fundamental lemma, Dirichlet GRH) and CHARGE §3. This is correct for §6. Version 1 does not really need the
  least-nonresidue bound unless the optional ℓ is used.
* **No effective onset.** The toy shows the lock failing at `p≈10^{80}` for small parameters. The real onset is far
  larger, since `w≥5` and the `10⁴`/`10⁵` constants are needed.
* **Screens F1–F4.** §6 inherits them. It uses `p≡1 mod 8` and splitting for `−p`, and makes no claim at the listed test
  values.
* **Triage.** NULL (or METHOD-CX at most). STATUS delta: none. A WAVES line at most. This is not FRONTIER-worthy beyond
  one line merged into the existing "jointly engineered chain" dead-end, if one exists.

## Appendix: replay script (abridged pointer)

The script was run from a `mktemp -d` scratch directory. It:
1. chooses p as above;
2. builds `y` by CRT on `36·47·23`;
3. searches `y∈(10⁶,2·10⁶)` with `4y−1` prime and split for `−p`, after deleting the primes of `1+4pi²`, i ≤ 3;
4. checks every identity listed in §1 with `assert`;
5. evaluates CHARGE (2) at each level.

Output at `p≈10^{160}`:
* `j=2`, `y=1429488`, `q₀=5717951`;
* lock `True` at `k_2,k_1,k_0` and at the final level;
* final `t=1`, `z=665676`, credit `=F`.
