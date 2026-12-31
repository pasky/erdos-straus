# REVIEW — SHELTER §5 (+ its §0 claims), hostile cross-lab (Opus), reviewer D

Target: `notes/z136/SHELTER.md` at `412529fb1` (diff `14ddd1f90..412529fb1`: §0 Result/Label sentences and new §5).
Scope of this review: §5 and the §0 claims about it only. §§1–4 (in particular the BP-conditional count (3) of §4) were **assumed**
as separately reviewed; I checked only the interface §5 uses.

**Verdict: ACCEPT-WITH-FIXES** (form/scope fixes; no mathematical gap found in §5). Triage of §5: BARRIER-SCOPED (or NULL);
no STATUS delta. No CLAIMED proof; nothing about ES itself is asserted.

## 1. Line-by-line check of (4)

Setup: R/Z reduced, R odd, R = λ₀M (λ₀ square, M squarefree; M is uniquely the product of primes with odd exponent in R).

* **Reduced numerators.** With w=u/v, terms Ru/(Z(u+v)), Rv/(Z(u+v)). Since (R,Z)=1 and (u,u+v)=1, prime by prime
  gcd(Ru, Z(u+v)) = (R,u+v)(u,Z), so numerators are λu′, λv′ with λ=R/(R,u+v), u′=u/(u,Z), v′=v/(v,Z), (u′,v′)=1. ✔.
  (Note: §4 only displays the *product*; §5 says "in §4 the two reduced numerators are …" — the one-line gcd computation
  should be written in §5; λ need **not** be coprime to u′,v′, the argument does not need it.)
* **Necessity.** λu′, λv′ squares, (u′,v′)=1 ⇒ u′v′ square ⇒ u′,v′ squares ⇒ λ square ⇒ λ|λ₀ (v_q(λ) even ≤ v_q(R)).
  Hence M | (R/λ) | u+v. With e=(u,Z), f=(v,Z) coprime, ef|Z; i,j units mod M (q|M, q|i ⇒ q|u, q|u+v ⇒ q|v), e,f units
  (divide Z). e i² ≡ −f j² ⇒ −ef ≡ (ei/j)² mod M. ✔. (The note's "so take g=ef" skips the multiply-by-e step; harmless.)
* **Converse.** r=r₀+Mh. Primes of Z: one class each (incl. q=2: density ½). q|M with q²|R (so q³|R): g(r₀+Mh)²+1 ≡
  (gr₀²+1) + 2gr₀M h mod q², M has exactly one q, root simple since q odd ⇒ exactly one class of h mod q gives q²|·. ✔.
  q|λ₀, q∤M: M unit mod q, ≤2 roots, q≥3 ⇒ room. ✔ q|M with v_q(R)=1: no condition. With r coprime to Z,
  (gr²,Z)=g, so numerators λ₀r², λ₀ and λ=R/M=λ₀ exactly. ✔. Root product λ₀ r.
* **Counting.** Density ∏(1−c_q/q) ≥ 3^{−k} (worst factors ½ at 2|Z, ⅓ at 3|R), inclusion–exclusion error ≤ ∏(1+c_q) ≤ 3^k,
  N=10^{k+1}: 10^{k+1}3^{−k}−3^k = 3^k(10·(10/9)^k −1)>0. ✔. r ≤ M+M(10^{k+1}−1)=M·10^{k+1}, P ≤ λ₀r ≤ R·10^{1+ω(RZ)}. ✔.
  "R odd" is genuinely used (a prime 2 of R outside M could forbid both classes). M=1 case (R square, always feasible) ✔.

**Replay** (`uv`, ulimit 2 GB, one process, <2 s each; script in §4 below, scratch `/tmp/shelterrev.ADvS`):
69 reduced (R,Z) (60 random R odd <200, Z≤300, plus 9 hand cases with square factors: 27/10, 125/6, 9/7, 45/2, 243/14,
175/6, 3/1, 7/2, 11/5). For each: criterion via all g|Z; brute force over all coprime u,v<120 (direct Fraction
reduction, independent of the λu′ formula); exact P by a structured complete search up to the constructed value.
Results: 0 failures. Every criterion-infinite case had no brute split; every finite case: the explicit construction
gives a valid split with cost = λ₀r ≤ R·10^{1+ω}, exact P ≤ construction, brute min never below exact P.

## 2. The "Consequence at a prescribed prime"

* **Faces.** X: 4/p−1/X, X=(p+R)/4, Z=pX; S: first denominator pS, R=4S−1, Z=pS; Y: first denominator pZ, 4/p−1/(pZ)=R/Z,
  Z=(pR+1)/4. All reduced for R<p, R≡3 (4) (checked; matches BYPASS §1 table). ✔.
* **Interface with §4 (3).** m=4, n=p; mX = p+R, p(R+1), p(pR+1) ∈ (p, 4p³] ⇒ H=4p³ admissible; b = p (X) or 1 (S,Y), so
  the b₀≡1 (4) root condition holds; each label gives a distinct X, hence distinct tuples; Y=T^{1−η} ≤ H. Count
  ≪_ε T^{1−η}(4p³)^ε ≤ T^{1−η/2} once ε ≤ δη/7 (T≥p^δ). Constant depends only on ε, so uniform in p,T. ✔.
* **Upper side.** RZ ≤ p³ ⇒ ω ≤ (1+o(1))·3log p/log log p ⇒ 10^{1+ω}=p^{o(1)}=T^{o(1)} (T≥p^δ); valid for **every** finite
  label, p ≥ p₀(δ,η). Elementary. ✔.
* **Nonvacuity.** R prime, R≡3 (4), (p/R)=(R/p)=−1: four-character sum mod 4p, GRH error O(√T log²(pT)) ≪ T/log T at T≥p^δ.
  ✔. g=p divides Z on X and S; (−p/R)=(−1/R)(p/R)=1 ⇒ finite. ✔. Exceptions 2·O(T^{1−η/2}) vs ≫T/log T labels ⇒ proportion→0. ✔.
  Y-face supply correctly not asserted (p∤Z there; g=1 never works since M≡3 (4) has a prime ≡3 (4)).
  GRH is reasonably needed at arbitrary small δ (no unconditional primes mod p at T=p^δ).
* **Consistency with older results.** BYPASS §5 already gives the S-face prime-label upper bound q^{1+o(1)} (one unit
  numerator); (4) is the general converse — the note's comparison is fair. BYPASS §§1–5 lower bounds concern fixed small
  r≤T at selected p (P>ℓ^{1−ε}); no conflict with §5's polynomial-scale regime. §4's own sharpness family
  (4/p=1/X+l/(pX)+r²/(pX)) puts ~Y p^{−o(1)} labels R′=(p+r²)/l ≍ p/l on S with P≤r≤Y — allowed by the O(T^{1−η/2})
  exception budget (Y=p^δ′ ≪ T^{1−η}), so §5's exception term is of the right shape and cannot be removed.
* **Heuristic sanity.** Expected P ≈ R/(τ(Z)²·polylog), i.e. R^{1−o(1)}: consistent with the claim. Numerically the
  subpower losses dominate at accessible p: p=1009, R∈(60,120]: finite 8/7/3 of 15 (X/S/Y), median P/R ≈ 0.03–0.04;
  p=10009, R∈(400,800]: finite 57/48/43 of 100, median P/R ≈ 0.02, dozens with P ≤ √T and R=455 with P=1 (actual ES
  completion) on X and S. Not a falsifier (asymptotic statement with T^{±η} slack and p^{3ε} loss), but there is **no**
  finite evidence for §5's lower side; the note does not claim any, keep it that way.

## 3. Required fixes (by location)

1. **Equation numbering.** Two displays are labelled (3) (§2 line `v_l(J(t))=…`, §4 count). §0 Label "lower prices
   CONDITIONAL on (3)" and §5 "in (3)" are ambiguous. Renumber; cite "§4 (3), hence BP Cor. 1.4".
2. **§0 Result, §5 sentence.** "finite minimum root products are almost always of order the label" is ambiguous between
   "among all labels" (proved, conditional) and "among finite labels" (only shown on X,S, prime labels, GRH; not on Y).
   Replace by the exact statement: for fixed 0<δ,η<1, p ≥ p₀(δ,η), each face and dyad p^δ≤T≤p/2, outside
   O_{δ,η}(T^{1−η/2}) labels R, P(R,Z) is ∞ or in (T^{1−η},T^{1+η}]; upper side elementary for all labels, lower side
   conditional on BP; finite case nonvacuous on X,S under GRH. Also "direct range" collides with the campaign's
   face name "X (direct)" (BYPASS §1, PAYMENT §2) — say "R<p, all three faces".
3. **§5 Consequence quantifiers.** "Take any sufficiently large prime p … and any fixed δ, η": put δ,η first, then
   p ≥ p₀(δ,η) (only the upper side needs it).
4. **§0 Triage / STATUS delta / Review.** Add "§5: BARRIER-SCOPED (square-split price at a prescribed prime), no STATUS
   delta"; update `Review:` once reviews land.

Recommended (non-blocking): write the one-line gcd derivation of the individual reduced numerators λu/(u,Z), λv/(v,Z)
in §5 (§4 states only their product) and the "u′v′ square ⇒ λ square" step; mention that the lower side says nothing
at computable p (median P/R≈0.02 at p≈10⁴).

## 4. Coverage

Checked: (4) both directions and the bound by hand and replay; face formulas and reducedness; the (3)-interface
(m, H, b-condition, distinct tuples, ε choice); upper ω bound; GRH nonvacuity and g=p feasibility; consistency with
BYPASS §§1–5 and §4's sharpness family; labels/scope/quantifiers in §0.
Not checked: §§1–4 (BP input, §2 Jacobi argument, §4 derivation of (3)); BP itself; priority; any asymptotic-scale instance.

Replay script (`/tmp/shelterrev.ADvS/chk.py`, modes `rand` and `face p T`) core:
```
split_cost(R,Z,u,v): reduce Ru/(Z(u+v)), Rv/(Z(u+v)) by Fraction; if both numerators squares return product of roots
crit(R,Z): M = product of odd-exponent primes; first g|Z with −g a unit square mod M (else None)
construct: r0 root of g r0²≡−1 mod M (1 if M=1), first h<10^{k+1} with (r,Z)=1, (R,g r²+1)=M; cost λ0 r
exactP(R,Z,cap): for λ square |R, coprime e,f|Z, i, j with λij≤cap and f j²≡−e i² mod R/λ (square table): min split_cost(R,Z,e i²,f j²)
brute: all coprime u,v<120, min split_cost
```
