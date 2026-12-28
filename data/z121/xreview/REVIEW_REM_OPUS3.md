# Hostile cross-lab review of z121 REM §7 and §7.1 (Opus 5.5)

* **Under review:** `notes/z121/REM.md`.
  * §7, the trap theorem, at author pin `c6caade75` (2026-12-28 02:52 +0100). This is `git diff b774e1d91..c6caade75`,
    35 insertions, §0 untouched. The §7 body is byte-identical at `b786c9e01`.
  * §7.1, the corollary, at author pin `b786c9e01` (2026-12-28 02:57 +0100). This is `git diff 731ef3ae5..b786c9e01`,
    17 insertions.
  * §§1–6 and PIVOT §7 are treated as named inputs, since they have their own Opus reviews. I checked only their interface
    with §7.
* **Reviewer:** Claude Opus 5.5, side agent z121-rrem3, 2026-12-28. Hostile; the author is Astra (other lab).
* **Verdict: ACCEPT-WITH-FIXES.**
  * I found no mathematical error in §7 or §7.1. Every sign, congruence, divisor class and size comparison I traced
    closes.
  * The fixes concern form and scope. §0 is stale. The scaling and the thin family should be said explicitly. One sentence
    is ambiguous, and some notation collides.
  * Neither section is a claim about ES, about eventual ES or about Type II at any prescribed prime. It is a method
    obstruction at a constructed thin family of primes where ★ already holds.

## 1. Exact scope I accept

**The invariant (PROVED, elementary).** Write `r/b=A/B` in lowest terms.
* Row 3 of (12) preserves `r/b` exactly.
* Rows 1 and 2, read as formulas with no size hypothesis and no `m|qQ` restriction, force (15): some `M₀` (equal to m, or
  to `m/K`) divides `Bp+A` with `M₀≡−h mod 4B`, where `h=gcd(A,R)` divides A.
* Re-splitting z, or exchanging the tapes, leaves `(r,b)` and `z*=TB` unchanged, so it cannot alter the ratio.
* This needs no coprimality of r and b (λ>1 is fine).

**The trap theorem (PROVED rel. Linnik, PNT in progressions for L, Siegel–Walfisz, Mertens, the lower linear sieve, and
the internal inputs §1 (2), §1 activation (UNWIND §9), §2 (4) and §5 (12)).** It is **ineffective** because of
Siegel–Walfisz.

There are infinitely many primes `p≡1 (840)` (indeed `p≡1 mod lcm(1..H)` and `p≡−1 mod L`, so ★ holds with modulus
`L≤2H`) that carry a signed literal chain (4) of length `≍log log p` ending at `r=5`, excess 1, `χ(q)=χ(Q)=−1`. At the
bottom:
* **(a)** No sequence of row-formula moves (12) and ratio-preserving moves, at any defects, ever reaches defect 1.
* **(b)** No reset (1) taken at a divisor of the current product reaches 1 along a nonincreasing path. Such a path is in
  fact stationary in `(r,b,qQ)`.
* **(c)** The same holds for paths with all defects `≤H=⌊log log X⌋` in which every output either has a diagonal of
  negative character or has `2W<m`.

**Scaling (not stated in the note; see F2).**
* The bottom data are polylogarithmic: `b=8v≍(log p)^5`, `q≤(log p)^C` with C at least the Linnik exponent times about 21,
  and all primes of Q exceed `(log p)^{C+10}`.
* The family has relative density `(log p)^{−O(1)}` among primes. The trap says nothing about the §2 supply regime
  `q≍p^.49`, nor about the PIVOT §7 or §6 starts, nor about upper chain sites. The note says the last two.

**Corollary §7.1 (PROVED rel. the same inputs, plus PIVOT §7 formula (7) as an identity).** With `t=4` and `q=13f` the
theorem above still holds. Its bottom is the exact output of one strict, signed, first-row reset (PIVOT (7), `δ=13`) from a
predecessor site with `t₀=1, v₀=7`, odd `u₀` (so (13) fails there), `r₀=7w`.

That predecessor is activated **only** in the sense of (11), `p>16r₀²`. Indeed `p>16w₀²` fails, since `w₀≍13p/q≫√p`;
my replay confirms this. So `(s₀,t₀)` is not compulsory given `(u₀,v₀)` alone, and PIVOT's theorem hypotheses are not met
at the predecessor. The note's disclaimer, together with the author's clarification, says exactly this, and I accept the
corollary in that scope.

## 2. What I checked by hand

**The invariant.**
* `b_new=4TB=4z*`.
* Row 3: `R/(4z*)=r/b`.
* Row 1: `z/U=A/B ⇒ B|U ⇒ m≡−1 mod 4B`, and `B(4z+p)≡A+Bp mod m`.
* Row 2: `(A/h)/(BK)` is in lowest terms because `gcd(A/h,R/h)=1`. Then `BK|V ⇒ K|m, M₀≡−h mod 4B`, and
  `BK(4z+p)≡K(Bp+A) mod m`.
* I re-derived (12) for general (not necessarily coprime) r,b: `(ij−rb)m=rb(R+1)−bRi−rj`, then `(Ri−r)(i−r)=0`, and i=0
  is excluded because r is odd. Since `r=5λ≡1 (4)` forces λ odd, the parity step survives for λ>1.

**The bottom data.**
* CRT compatibility: `−1 mod 8M` and `−5 mod 4v⁴` agree mod 4. v is odd since `(M−1)/3≡1 mod 4`.
* Integrality: `w=(q+5)/(4v)`, and `w` is odd since `q+5≡4 mod 32`. Also `w≡−1 mod 5` (since `q≡1, v≡1 mod 5`),
  `u=(2p+w)/q` is integral because `4v(2p+w)≡0 mod q`, and u is odd.
* `qQ=8vp+5`, `M|s`, `2Mw<q` because `M≪v`.
* Signs: `χ(q)=−(w/5)=−1` by (2), and `χ(Q)=χ(q)(5/p)=−1`.
* Excess: `⌈w/5⌉·5−w=1`.
* ★: `4/p=1/(kn)+1/(knp)+1/(np)`, with `n=(L+1)/4` and `k=(p+1)/L`.

**The (15) classes at the bottom** (`h∈{1,5}`, modulus `4B=32v`).
* q is excluded mod 32 and mod v.
* Q is excluded because `Q+1=4uv` with u odd, and because `−5≢−1 mod 4v`.
* 1 and qQ are excluded because they are 1 mod 4.
* For proper divisors there are 4+4 classes. Q mod 32v is fixed because `Qq≡8vp+5`, and `p≡1 (4)` fixes it mod 32v.

**The sieve inputs.** These primes do not divide Q:
* primes ℓ≤H (`8v+5≡5`, and `≡3 mod 5`);
* L (`≡5`);
* primes of v (`5`);
* 5 (`≡1`);
* q (by the lift).

The sieve density is `1/(ℓ−1)`, of dimension 1. The level `Y⁴` gives `s=4`, so `f(4)>0`. The Siegel–Walfisz remainder
over `d≤Y⁴` is fine. The exclusion is `≪(X/F)(1/Y+log X/b)+√(bX)`, against `X/(φ(F) log X log Y)`. It is negligible
because `b≍(log X)^5≫(log X)^2 log log X`.

**The induction.**
* The threshold is `5λ·bλ(5λ+bλH)≪v²H⁴≍(log X)^{10+o(1)}`, which is below `q≳(log X)^{20}` and below Y.
* For small m with `m|λ≤H/5`: `p≡1 mod m` gives `W≥m−T≥(3m−1)/4>m/2`. The signs are positive because
  `(m/p)=(p/m)=1`, `(R/p)=1` and `m·m'≡R mod p`.

**§7.1.**
* Purpose and compatibility of each congruence on v.
  * `v≡7 mod 169` with `p≡1 mod 169` gives `bp+5≡117`, hence `13∥`.
  * `v≡1 mod L` keeps `L∤w`. This is needed because `(L/p)=−1`, and with `L|v` the factor `v³|w` would spoil `χ(w)=1`.
  * `v≡2 mod 7` gives `bp+5≡37≡2 mod 7`.
* Further congruences:
  * `f≡11 mod 16`, so `u₀=(f+1)/28` is odd;
  * `w≡3 mod 4` and `u≡1 mod 4`;
  * at L, `bp+5≡−11`.
* The added non-proper divisors `f, 13Q` (`13f≡−5`, `13Q≡−13 mod 4v`) and the 16 proper classes.
* The small alternative `m|13λ`: `m≤13H/5<3H`, and for λ=1 neither 1 nor 13 is 3 mod 4.
* The predecessor:
  * `4w₀=13u+w` and `r₀=7w=q₀Q₀−28p`;
  * `χ(q₀)=χ(f)χ(7w)=−1`;
  * `5<r₀<4w₀`;
  * `v₀δ=91|q₀`, `13Q₀≡−1 mod 16`;
  * (7) gives `(q',u',t',w')=(q,u,4,w)`, `B=⌈q/(4w)⌉=v` (since `q=4vw−5`), `R=5`, `z=r₀U/b₀=SW`.

## 3. What I replayed by machine

These are one-engine EVIDENCE, sympy 1.14, run with `uv run --offline --no-project`, `ulimit -v 1.5 GB` and one process.
The scripts are in `/tmp/remx`, uncommitted as instructed.
1. **The (12)/(15) interface (`rows.py`, `rows2.py`).** For about 6000 random `(p,r,b)` I took `b,r` with common factors
   λ∈{1,3,5,9}, every `m|bp+r` that is 3 mod 4, every `R≤29`, and every `z|UV` with `4z≡−p mod m`. That is 46 074 valid
   resets, 2 680 of them with `m>rb(r+bR)`. There were 0 non-row large resets, 0 row-1/row-2 outputs violating (15), and
   0 row-3 outputs changing the ratio.
2. **A toy §7 instance (`trap7.py`, `trap7b.py`)** with parameters `M=4, H=8, L=11, v=231=3·7·11, t=2`.
   * The data: `q=102506267551`, and `p=112138513823611420066539585241`, a prime that is 1 mod 840 and −1 mod 11.
     `Q=1152544259·1754077310497`, with all primes above the λ=1 threshold `8.5·10⁷`. The bottom and the j=1 site of (4)
     satisfy all site conditions, including `p>200v²q²`.
   * Signs and classes: `χ(q)=χ(Q)=−1`, no divisor of `qQ` lies in the classes `−1,−5 mod 32v`, and ★ was verified.
   * Exhaustive enumeration of all (1)-resets at divisors of `qQ` with `R≤45` finds exactly 2. Both are `R=5` row-3
     outputs at `m=q` and `m=Q`, with the ratio preserved. No R=1 reset exists.
   * This instance uses toy H and M, not the asymptotic recipe. The λ>1 branch of (c) was not exercised: no row-3 output
     with R=25 or 45 exists here.
3. **A toy §7.1 instance (`trap71.py`)** with toy "3H"=12, `L=19, M=4, v=2463351`, a 32-digit prime f, and an 81-digit
   prime p.
   * Bottom conditions: all (4) conditions hold at j=0,1. `13∥bp+5`, `u≡1 (4)` and `w≡3 (4)`.
   * Signs: `χ(q)=χ(Q)=χ(f)=−1` and `χ(w)=χ(7)=χ(13)=1`.
   * All eight non-proper divisors avoid (15).
   * The predecessor identities and the exact landing of PIVOT (7) at `(u,v,s,4,w,5)` hold.
   * At the predecessor, `p>16r₀²` holds and `p>16w₀²` **fails**, as stated.
   * Q (about 10⁵⁰) was not factored, so the proper-divisor classes were not tested here.

**Not checked independently:** the Siegel–Walfisz/sieve asymptotics beyond the inequality bookkeeping; the asymptotic
existence for the real parameter recipe; §§1–6 and PIVOT §7 beyond the interface identities above.

## 4. Required fixes (form and scope only)

* **F1 (§0, both pins).** §0 is stale. It describes only §§2–3: its Result, Label (no Linnik, Siegel–Walfisz, Mertens or
  sieve) and Review lines predate §§4–7.1. This was already flagged for §§4–6 by REVIEW_REM_OPUS2.
  * Add a Result clause for the §7 trap and the §7.1 corollary in the scope of §1 above.
  * Add the analytic inputs, and the fact that the theorem is ineffective (no onset, via Siegel–Walfisz).
  * Triage: BARRIER-SCOPED / METHOD-CX, one FRONTIER §6 line merged with the REM/PIVOT fixed-product reset line. STATUS
    delta: none.
* **F2 (§7, after the "does not cover" paragraph).** State the scaling explicitly:
  * the bottoms have `b≍(log p)^5` and `q≤(log p)^{O(1)}`;
  * the family is a thin set (relative density `(log p)^{−O(1)}`) where ★ already pays at `L≤2H`;
  * the trap is not shown typical, nor forced at hard primes, nor relevant to the `q≍p^.49` regime of §2.

  Also state the uncovered case: (1)-resets at divisors of the current product that leave the H budget (where (12) is no
  longer exhaustive) and then return.
* **F3 (§7, the second bullet).** Change "This includes signed §4 resets without a cutoff on m" to "This includes signed
  §4 resets **at divisors of the current product, with defects ≤H**, without a cutoff on m."
* **F4 (§7, the second bullet).** Say that the nonincreasing case is stationary. Row 3 with `R=r=5` returns the same
  `(r,b,qQ)`, so the claim is a one-step statement that no divisor of `qQ` pays. This keeps the claim from reading as a
  dynamic result.
* **F5 (§7, notation).**
  * `h` collides with §1's `h=(r−1)/4`.
  * `A,B` collide with the B exponent and with (14)'s B. The proof's `4b` should read `4B` (they are equal here).
  * `F, L, C, Y` are reused from §§3–4, and §3.2 was just renamed to `Y`.

  Rename h (e.g. to g) at minimum, and add a "notation local to §7" line.
* **F6 (the §7 theorem label).** Add the internal inputs §1 (2), §2 (4) and §5 (12) next to "§1 activation".
* **F7 (§7.1).**
  * State explicitly that `p≡−1 mod L` is kept, so that ★ holds.
  * Note that the progression is now a union of classes (the square condition at the primes of w), so the sieve is run
    per class.
  * Add one sentence that `p>16w₀²` fails at the predecessor (`w₀≍p/q`), so only (11) activation holds there.
