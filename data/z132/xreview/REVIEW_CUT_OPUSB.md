# Hostile cross-lab review B of z132 CUT (Opus, of Astra work)

Target: `notes/z132/CUT.md` at `f28d2ba4b` (the only file in `471e59584..f28d2ba4b`; no lane scripts or data exist).
Pins used: [CHARGE](../../../notes/z129/CHARGE.md) §3 at `a0563abc2`, [RANK](../../../notes/z131/RANK.md) §2 and [MICRO](../../../notes/z131/MICRO.md) §§1,2,5 at `f28d2ba4b`.
Reviewer: Opus side agent z132-rcutb, independent of review A. No edits to the note.

**Verdict: ACCEPT-WITH-FIXES.** §1 is correct as stated: I found no mathematical error. The required fixes concern
scope and interfaces. The note's comparison with MICRO misplaces the real gap, and §0 does not say that the hypothesis is
heuristically empty for typical p. **Triage NULL agreed** (pointwise conditional partial transfer). STATUS delta none. No CLAIMED proof.

## 1. What was checked, line by line

**Setup.** The minimization is the same as SIGN/CHARGE §1/MICRO §1 (all T, G|x, u, unrestricted credit).

**Hypothesis consistency.** If ≥⌈l^7⌉ primes `q>32X^.9` divide `F≤9p`, then `0.9 l^8<L`. This holds for large p since
`l=1000 log L`, but needs `log p ≳ 10^38`. The note claims no onset. Each q exceeds `T₀=L^80` (`q>32L^900`) and every
prime factor of P (`P≤X^.1<q`). So `P∏q | F` for any subset, and all q are units mod t.

**Parity, `m≡−1 mod 4g`.** For `4g∈{4,8}` the unit group has exponent 2. All q are `≡−P⁻¹ mod 4g`. The number of q in m
is odd + even (blocks) + 0 or 2 (`q₁q₂`), hence odd. So `m≡P·q≡−1`. For g=2 this gives `8|m+1`, hence `2|H`. ✓

**Sizes.** The initial group has ≥`l^7/2−2` primes with `log q≥0.9l`, so `log H≥0.45l^8−O(l)≥l^8/3`. The total is
≤`l^7/2+O(l^6)` primes with `log q≤l+O(1)`, so `log H≤l^8/2+O(l^7)≤2l^8`. The count `2+⌈l^5⌉⌈2l⌉+l^7/2≤⌈l^7⌉` fits. ✓

**Prime family (3), GRH and linear-sieve scale.**
* As functions of t, the conditions `t≡3 mod 4`, `(−p/t)=1` and `(q₁q₂/t)=−1` are Kronecker characters. This needs
  reciprocity, which the label does not list. The characters have conductors 4, 4p and q₁q₂ or 4q₁q₂.
* Every nontrivial product with a character mod odd `a≤L` is nonprincipal. Every combination other than χ₋₄ alone is
  ramified at p or at q₁. χ₋₄ times a character mod odd a has conductor divisible by 4. So the "independence" claim holds,
  and the main term is `(Li(2T₀)−Li(T₀))/(8φ(a))`.
* The GRH error `O(√T₀ log²(T₀·4a·4p·4q₁q₂))=O(L^42)` per a sums to `O(L^43)` over `a≤L`. The main term is ≍`L^80/l`. ✓
* Sieve: sifting primes are odd `r≤z=l^5`, density `1/(r−1)`, with `g(3)=1/2<1`. This is dimension one with level `D=L`.
  So `s=log L/(5 log l)→∞` and the lower fundamental lemma gives a factor `(1−O(e^{−s}))∏(1−1/(r−1))≍1/log l`.
* `log T₀=0.08l`, so the count is ≫`T₀/(l log l)`. ✓
* The prime 2 is automatic: `t≡3 mod 4` makes `(t−1)/2` odd. Removing t|P costs `O(l)` (P has ≤`0.15l` prime factors). ✓
* **Scale slack:** T₀=L^80 is far more than needed. Any `T₀=L^A` with A>6 works, and z, block length and block count
  could all be smaller (see §3).

**Exemptions.**
* `t∤P` is imposed. `t∤q` holds by size.
* q₁ and q₂ are reserved outside the blocks and the initial group, so the sign test does not depend on the residues
  being covered.
* Orientation: `−1±2s` (s²=−p) cannot both vanish mod t, since that forces `s≡0` and `t|p`. If `−1+2s≡0`, then `t|4p+1`,
  and the other orientation is used. ✓
* `t∤H` holds automatically, since otherwise `t|p`.
* `W>1` at both levels: `H/d₀≥exp(l^8/4)` and `b>X`. ✓

**Opposite signs.** `(−1/t)=−1`, `(−p/t)=+1` and `(q₁q₂/t)=−1` are compatible by the independence above.
* Because `(−p/t)=+1`, √(−p) exists, and the class `m≡−1±2√(−p)` gives `16H²≡−4p`, i.e. `t|p+4H²`. ✓
* `(q₁q₂/t)=−1` is exactly what lifts an index-2 stabilizer to all units. ✓

**Progression compatibility.**
* The mod-4g condition on m is automatic for every admissible product, and 4g is coprime to t, so there is no CRT conflict.
* The conditions on t live at the moduli 4, p, q₁q₂ and odd a. These are pairwise coprime apart from the shared factor 4,
  where only `t≡3 mod 4` is imposed. ✓

**Collisions.**
* Even-subset products are distinct, `N=2^{⌈2l⌉−1}=L^{≈1386}/2>T₀²`, and their logs are `≤(2l+1)(l+5)=O(l²)`.
* For A≠B, at most `O(l²)/log T₀=O(l)` primes t>T₀ divide `A−B`. Under uniform t∈S, `E[coll]≤N+O(N²l·l log l/T₀)`.
* Cauchy and Markov give `Pr[r(t)<T₀/l^4]≤T₀/(Nl^4)+O(log l/l²)=o(1)` per block. Averaging over blocks gives a t with
  ≥half the blocks good. No independence across blocks is needed. ✓

**Kneser** (n-fold form, J = stabilizer of the full product set).
* `|S|≥Σ|A_iJ|−(n−1)|J|≥|J|+Σ(|A_i|−|J|)`.
* `t−1=2·(odd part free of primes ≤l^5)`, so any index >2 is >l^5, giving `|J|<2T₀/l^5`.
* With ≥`l^5/2` good blocks, `|S|≥(l^5/2)(T₀/l^4)(1−2/l)≈lT₀/2>t−1`, a contradiction. So the index of J is ≤2.
* The coset completion by the nonresidue q₁q₂ gives every unit. Multiplying by the fixed units P and the initial group
  is a bijection. ✓

**Levels.**
* `4g(p+4H²b²/g)=4gp+(4H)²b²≡F≡0 mod m` because `4H≡1` and `(m,4g)=1`.
* Both k are `≡3 mod 4`: p≡1 mod 8 in all six classes, t and m are 3 mod 4, and for g=2, `2H²b²≡0 mod 8`.
* Both k lie in `(0,p)`.
* `tx₀=p(t+1)/4+H²`, so `d₀|((t+1)/4,H)` (H<p).
* `4mx₁=4Hp+4H²b²/g`, so `x₁=HV` with `mV=p+(H/g)b²` (`(m,H)=1`). Any common prime of V and b divides p, so `(V,b)=1`.
* Hence `D=(Hb/g,HV/g)=H/g`, `W=b` and credit H. Also `g|x₁`, and g is squarefree.
* CHARGE §3 (2): x₀/k₀≍t, R₀=H², W₀≤H, so the left sides are `≪t²H^8`. x₁/k₁≍H, R₁=H²b²/g, W₁=b, so the left sides are
  `≪H^6b^8`. Both are `exp(O(l^8))=p^{o(1)}` against `k=p^{1−o(1)}`.
* CHARGE's form `p=kt−4R` holds with t=m at k₁. Its proof needs no condition on that t (only `x≡−R mod k`, k odd). ✓
* In addition, CHARGE §3 implies that **every** minimizer at k₁ has credit `g·b′·(H/g)`, a multiple of H. The note could
  state this.

**Remark on MICRO §5.** For g=1, 4|b: `m|F`, m odd, gives `m|F/4=N_b` with `z=b/4` and `4gz=b`. So `m≡−1 mod b` gives
debt one. ✓ The remark holds equally for g=2, 8|b (`N_b=F/8`).

**Screens.** F1 is correct: at an odd square p=n², `(−p/t)=(−1/t)=−1` for every t≡3 mod 4. F2–F4 are accurate. p is held
fixed throughout. ✓

## 2. Replays (scratch `mktemp -d` `/tmp/cutrev.Yu5O8y`, uv+sympy offline, `ulimit -v 2e6`, each run <2 s)

**A. `replay_levels.py`** (sha256 prefix `16a21ecd8f1bd9ee`).
* Construction: random g∈{1,2}, P∈{1,11,…,23}, m=P·(odd number of primes 11..59) with `Pq≡−1 mod 4g` for every q,
  b∈[2,6], and t∈{11,…,83}. p is chosen by CRT (`p≡−b²/(4g) mod m`, `p≡−4H² mod t`, Mordell class mod 840) above the
  threshold where CHARGE (2) holds at both levels.
* Asserted at every instance: all §1 identities (`m|F`, both k integral, 3 mod 4 and in (0,p), `tx₀` identity, `x₁=HV`,
  `(V,b)=1`, `d₀|(t+1)/4`, `D₁=H/g`).
* Brute force at each level: the unrestricted minimum over all G|x, d|x/G and debts h≤W, both types.
* Results:
  * identities on 1,058 instances;
  * after discarding 118 with W₀=1, 940 instances (1,880 locked minima), 0 failures;
  * every check confirmed min = claimed W, all minimizers Type II with `Gu²=R`, the displayed credit present, and every
    k₁-minimizer credit ≡0 mod H.
  * Coverage includes 401 instances with d₀>1, 326 with g=2 and 51 with composite m.
* The single "failure" in an earlier run had W₀=1. This is excluded by `W>1` in CHARGE §3, and cannot occur in the lemma.

**B. `replay_cover.py`** (`2db2b2d81ce4cf76`).
* Covering mechanism, 12 primes t∈[2027,2963] with t≡3 mod 4 and (t−1)/2 prime: five blocks of 8 random primes near
  10⁶ gave even-product set sizes 88–128. The product set had stabilizer index 1, and with q₁q₂ it covered all t−1 units
  in 12/12 cases.
* Falsifier 1: drop the sieve on t−1 (t=2011, 3|t−1) and use cube residues. The product set stays in the index-3
  subgroup (670 of 2010), and a nonresidue does not repair it. This shows why the sieve in (3) is necessary.
* Falsifier 2: all q squares and no q₁q₂ leaves exactly the 1,013 squares.
* Toy sizes do not test the asymptotic inequalities.

**Not checked:**
* the external inputs (GRH, the explicit GRH error, the fundamental lemma constants, Kneser);
* any numerical test at asymptotic scale;
* any onset;
* priority;
* the MICRO internals beyond §§1,2,5 statements.

## 3. Critique and required fixes

**R1 (§0 and final paragraph, interface with MICRO; required).** The note says (1) is "about distinct q at one fixed P,
unlike MICRO §2". This puts the gap in the wrong place.

(a) The fixed-P restriction is **cosmetic**. The proof uses only `X^.9<q≤64X`, q>P and the common class mod 4g. Suppose
there are Q distinct q, each with its own odd `P_q|F`, `P_q≤X^.1` and `P_q q≡−1 mod 4g`. Pigeonhole on q mod 4g gives at
least Q/φ(4g)≥Q/4 primes in one class. Fixing any one of their P's then satisfies (1) with the dyad condition replaced by
the size range.

(b) The **real mismatches** with MICRO are:
* the threshold, ⌈l^7⌉ here against `Q_b>l^.053` on MICRO's failure branch of (M);
* the polynomial: MICRO's F uses g a bounded **odd prime** from a large fixed list (MICRO §§1–2), while CUT uses g∈{1,2}.
  The parity trick needs `(Z/4g)^*` of exponent 2, so it extends at most to g∈{3,6}, not to MICRO's g.

**Required:** state in §0 Scope and in the closing paragraph that CUT's hypothesis is neither implied by failure of (M)
nor posed on MICRO's F, so it closes no branch of MICRO §5.

**R2 (§0; required).** Add an Assessment sentence that (1) is heuristically empty for typical p.
* The Poisson model gives a probability at one b of about `(c/l)^{l^7}/(l^7)!`.
* There are at most `2X^{1.1}` choices of (b,g,P).
* So the expected number of instances is `exp(−(8−o(1))l^7 log l)→0`.
* Instances exist for CRT-constructed p (rel. GRH-type APs for moduli `exp(O(l^8))=p^{o(1)}`).

"Not a claim that such concentrations occur" is true but understated.

**R3 (§0 Result or after the lemma; required).**
* Calibrate the drop. The ratio `(H/d₀)/b=exp(Θ((log log p)^8))` exceeds every power of b only because b is
  polylogarithmic.
* In absolute terms it is far smaller than CHARGE §4's unconditional `exp(c log p/log log p)` drop. CHARGE §4's
  recipient debt, however, is `p^{.05}`.
* Say "debt ratio", and "minimum debt ≥" rather than "costs".

**R4 (§1 after the proof; recommended Assessment).** The mechanism needs many q.
* Covering all units mod t needs `2^{#q}≥t−1`.
* GRH-counting a sign-prescribed family needs `T₀≥L^{4+ε}`.
* So any variant of this averaging over t needs ≫`log L≍l` distinct q. The regime `l^.053<Q_b≪l` is out of reach
  intrinsically, not just at these parameters.
* The note's exponents (T₀=L^80, z=l^5, ⌈l^7⌉) are unoptimised. Roughly `l^{3+ε}` primes would do, and ≍l is a lower
  limit for this method.
* A FRONTIER §6 merge into the MICRO (M) line is optional (METHOD-scoped).

**R5 (label; minor).**
* Add quadratic reciprocity (needed to make `(−p/t)` and `(q₁q₂/t)` characters in t), partial summation,
  Cauchy–Schwarz and Markov.
* Cite Kneser in its n-fold stabilizer form.

**R6 (lemma statement; minor).**
* Replace "there are two Type II minimizers" by "the unrestricted minimum debts at k₀, k₁ are exactly H/d₀ and b, attained
  by the displayed Type II lifts; every k₁-minimizer has credit divisible by H".
* Quantify the "o(1)" fraction of bad blocks as `O(log l/l²)`.
* Note that the MICRO §5 remark also holds for g=2, 8|b.

**Falsifiers that survive:** dropping the sieve on t−1, dropping the q₁q₂ nonresidue, an even total number of q,
g∉{1,2,3,6}, t|P, or orientation `−1±2s≡0` each break a specific step. All are handled in the note (B replays the first two).

## 4. Summary

The deductions in §1 are sound at the stated generality. GRH, sieve scale, exemptions, signs and compatibilities have
been verified, and there are 940 brute-forced toy locks with 0 failures. Label PROVED rel. stated inputs (+ reciprocity)
is appropriate **for the conditional lemma**. The value is low: its hypothesis is heuristically void for typical p, is
not on MICRO's polynomial, and lies far above MICRO's open multiplicity regime, which this method cannot reach.
Triage NULL. Fixes R1–R3 before export.
