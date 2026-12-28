# REVIEW_ROUND_OPUSC — independent hostile review of z122 ROUND, round two (§§9–11)

Reviewer: Claude Opus (cross-lab; the author is the Astra lane). This is a review only. I did not touch the work, the master files, other agents or the finish scripts.

**Scope.** The second-round delta `git diff 5625961c3..750d33d82 -- notes/z122/ROUND.md` is the only lane file changed. It contains no lane scripts or data, so there was no author engine to replay. The delta consists of:
* the §0 additions: the R2 result, the label, the review line, the triage line and the F1–F4 screen rows;
* the new §9 (definitions and the three-price theorem);
* the new §10 (its proof);
* the new §11 (the price-3 lift, an example, and the gap).

I took §§1–8 as reviewed in [REVIEW_ROUND_OPUS](REVIEW_ROUND_OPUS.md). I checked only their interface with §§9–11: §3's static exit (6), and Theorem A row 1 as used in §11.

## Verdict on `750d33d82`: **ACCEPT-WITH-FIXES**

I found no mathematical error in §§9–11. The short-rational lemma, the propagation to all prices, the presence and payment characterisation (13), the arithmetic-progression implication, the Jacobi lift at price 3, and the §11 example are all correct. I checked each line, including every exponent margin. A falsification replay found no counterexample to (13) once d is moderately large, even far below the stated margin `(2A)^100`.

The substantive issue is one of **interpretation, not correctness**. Given the margin, the hypothesis "three presences at prices `1+4Hi`" is *equivalent* to "price 1 pays at d with a small key `h | H`". So the bank is a sub-event of its own conclusion. It cannot be a source of payments, and the R2 headline ("forces a payment … even when every donor label fails") should say so (fix F1).

There is **no CLAIMED proof of ES and no major flaw.** The note asserts nothing about ES and labels its gap honestly. **Triage:** NULL for ES. I propose re-tagging R2 from "candidate-level positive criterion" to a rigidity statement, BARRIER-SCOPED for the §8 shared-lattice lane, with at most one FRONTIER §6 line. **STATUS delta: none** (agreed).

## 1. Line-by-line check of §10 (short rational)

Notation as in the note: `D=2A`, `u≡−p`, `v≡−1/p (mod d)` in `(0,d)`, `X=u+bd=4z`, `Y=v+cd`, `XY=(1+ad)²`, `w=(uv−1)/d`.

* **(14)/(15).** Expanding `XY=uv+(cu+bv)d+bcd²` gives (15) exactly. `b,c≥0` holds because `X,Y>0` and `u,v<d`. `bc<(a+1/d)²<D²`. ✓
* **Zero edges.** Two rows with `b=0` give `u | gcd((a_id+1)²,(a_jd+1)²)=g²`, where `g | a_i−a_j`, so `u≤A²`. The case of two rows with `c=0` is symmetric. Otherwise at most one row has `b=0` and at most one has `c=0`, so some row has `b,c≥1`. ✓
* **Orientation, `v>d/(4D²)`.** In the row with `b,c≥1`, if `v≤d/(4D²)` then `cu+bv+w<(2D²+1)v<d`. This forces `bc=a²` and `cu+bv+w=2a`, which AM–GM excludes when `uv>1`. Then `X≤(1+ad)²/v<4D⁴d` gives `b<4D⁴`, and `b≥1` gives `c<D²`. ✓
* **Small coefficients, Γ≠0.** I recomputed the Cramer data:
  * `U=2(Δ₁aΔ₂b−Δ₂aΔ₁b)` and `V=2(Δ₁cΔ₂a−Δ₂cΔ₁a)`;
  * `U′` and `V′` are the same determinants with `Δ(a²−bc)`;
  * the stated bounds hold, and in fact `|Γ|≤8D¹⁸` and `|U|≤8D⁵`;
  * the three coefficients of `(U+dα_i)(V+dβ_i)−Γ²(1+a_id)²` are below `D⁹⁰`. The largest, about `16D⁷⁴`, is `α_iβ_i`.

  Peeling off powers of d gives three exact identities, hence `(U+α_iT)(V+β_iT)=Γ²(1+a_iT)²` in `ℚ[T]`. Both factors then have degree exactly 1 and are multiples of `1+a_iT`, so `ΓX_i=U(1+a_id)`. Finally `z_i/C_i=r/s` together with `z_i | C_i²` gives `r,s | C_i`, so `rs | gcd(C_i,C_j) | a_i−a_j`, and **`rs≤A`** (sharper than stated). ✓
* **Γ=0.** The three points `(b_i,c_i)` are pairwise distinct: equal points would give equal `X,Y`, hence equal prices. They are collinear. The eliminated relation `2(Δ₂sΔ₁a−Δ₁sΔ₂a)≡0 (d)` has absolute value `≤2D¹⁵<D¹⁷`, so it vanishes and a is affine in s. Then `X(s)Y(s)−(1+a(s)d)²` has degree at most 2 and three roots, so it is identically zero. Since a is nonconstant, the double root of the right side forces `X(s)=κ(1+a(s)d)`. ✓ The note compresses this last step to "Again … constant" (fix F2).
* **One large coefficient.** I checked each of the following:
  * Γ has the stated form, and `Γ²≡UV (d)` follows from `uv≡1` and the Cramer identities.
  * `|U|≤8D⁵` and `|V|≤2Dc₀`.
  * If `b₁≠b₂` then `|Γ|≥c₀−8D⁶≥c₀/2`, so `Γ²−UV>0`.
  * If `b₁=b₂` then `|U|=2b|Δa|≥2b` and `|V|≥2(c₀−D³)≥c₀`, while `Γ²≤b²D⁴<2bc₀≤|UV|`.
  * `d≤D¹¹c₀²` (using `|Γ|≤4D⁴c₀+8D⁶≤8D⁴c₀`), and `uc₀<D²d`, which together give `u<D^{7.5}√d`.

  Multiplying rows 1 and 2 of (15) by u and using `uv≡1` gives `P(u)≡0 (d)`. ✓
  * **Case `j=0`.** P is nonzero because `a₁≠a₂`, and the Cauchy root bound gives `u≤1+4D⁴`. ✓
  * **Case `j≠0`.** `u≥√d/D³` and `|j|≤D¹⁸+o(1)`. A linear P would give `|P(u)|<d`. Next, `J_i(u)=jX_i` and `a_iX_i−b_i(1+a_id)=a_iu−b_i`, so `X_i | (a_iu−b_i)²`. The remainder `R_i` has degree at most 1 with coefficients below `D²⁵`. Then `|R_i(u)|≤D³³√d<d<X_i` gives `R_i(u)=0`, and `u>D⁴⁷` gives `R_i≡0`. Comparing coefficients gives `(a_i/b_i)²=Δc/Δb` (a zero `Δb` would force `Δc=0`, contradicting degree 2). So `J₁/b₁=J₂/b₂`, hence `b₁=b₂`, a contradiction. ✓
* **Propagation (13).** I checked each claim:
  * k and l are nonnegative because `|sX−r|<d` otherwise.
  * `kl<rs(a+1/d)²≤D¹⁴`.
  * `X | (k−ar)²`. This **uses `(X,d)=1`**, which holds because `z | C_a²` and `(C_a,d)=1`. It is not stated (fix F2).
  * `(k−ar)²<D²⁸<d/D⁶<X`, so `k=ar` and `rs | C_a`.
  * The cases `k=0` and `l=0` give exactly the `4z₀` and `1/(4z₀)` forms, and presence is then `ρ(z₀) | C_a`. This subsumes the ordinary-case condition `4z₀ | C_a`, so the h of §9 is consistent.

  In every case `4z≡r/s (mod ad)`, using that `s` and `4z₀` are units mod ad because `(C_a,ad)=1`. That gives the payment criterion, and it holds for non-coprime `(a,d)` too. The converse direction needs no margin. One more unstated point: `r/s` is **unique**, since `|rs′−r′s|≤D¹²<d`, so h and "the one progression" are well defined (fix F2). ✓
* **§9 implication.** Presence at the three donors gives `4h | a_id+1`. Taking differences gives `4h | 4Hd(i−j)`, and since `(h,d)=1`, `h | H`. Hence `4h | td+1`. ✓

## 2. §11 check

* **Jacobi fact.** For `m≡3 (4)` and a prime `q | (m+1)/4`, `(q/m)=+1`: for odd q by reciprocity, since `(m−1)/2` is odd, and for `q=2` via `m≡7 (8)`. So `(4z/m)=1` for every `z | C_m²`. With `p≡1 (4)`, `(−p/m)=−(m/p)`, so a static exit needs `χ_p(m)=−1`. Under the §11 hypotheses `(4z/3)=(−p/3)`, both are nonzero, so the residues are equal and CRT gives payment mod 3d. ✓
* **Example.** With `d≡5 (8)` and prices `≡3 (8)`, `ad≡7 (8)`, so `C_a` is even and `z=2C_a` gives `4z≡2≡−p (d)`. `χ_p(d)=(−2/d)=−1`, and `χ_p(43)=χ_p(83)=χ_p(41)=−1` while `χ_p(3)=+1`. So the donors have `χ_p(ad)=+1` (no exit), and `χ_p(3d)=−1` with `p≡1 (3)` gives payment at 3d. ✓
* **Interface with Theorem A row 1.** `M_J=d·43·83·123` is a single odd fixed modulus `≤p^{1/2−ε}`. `χ_p(M_J)=+1` does not conflict with `χ_p(q_*)=−1`. ✓ Taken as stated from Theorem A.
* **F1 screen.** For n an odd square, `(−n/m)=−1`, so no static payment is possible. The falsifier screen is correct.

## 3. Independent replay (uv, `ulimit -v ≤3 GB`, one process, a few minutes in total; scripts in `/tmp/opusc/`, not committed)

* **`bank.py A dlo dhi`** (smallest-prime-factor sieve and sympy). For every odd d in range, it computes the sets `{4z mod d : z | C_a²}` over all admissible prices `a≤A`, *including prices sharing factors with d*. For every residue present at three or more prices, it tests whether some candidate reduced `r/s≡u (d)` satisfies (13) **exactly**: the presence set over all `a≤A` must equal `{a: 4h | ad+1}`, and *every* present z must satisfy `4zs≡r (mod ad)`, which gives the payment criterion for all p simultaneously.

  | A | d range (odd) | 3-presence residues | failures | largest failing d |
  |---|---|---|---|---|
  | 12 | 3–20 001 | 30 005 | 30 | 2 685 |
  | 12 | 20 001–400 001 | 570 000 | **0** | — |
  | 30 | 3–100 001 | 550 786 | 1 522 | 72 855 |
  | 30 | 100 001–300 001 | 1 100 006 | 2 | 131 019 (≈60^{2.88}) |

  The surviving failures are genuine margin effects, not proof gaps. For example, at `d=131019`, `u=100`, the prices 1 and 21 have `z=25` and the price 29 has `z=4·181²`. Here `X | (k−ar)²` holds with quotient exactly 16, because `(k−ar)²≥X` at this small d. This shows that *some* margin `d≫D^{O(1)}` is necessary. The largest r or s observed was 36.
* **`ex11.py`.**
  * (i) The §11 example at `d∈{13,29,37,53,61,101}` (the mechanism needs no size margin), three primes each, up to `1.45·10⁷`. Presence holds via `z=2C_a`. No divisor `z | C_a²` pays at any donor. I derived from §3 an explicit Type II identity `4/p=1/(us)+1/(puv)+1/(pvw)`, where `z=sw`, `t=C/s`, `v=C/w` and `u=(pt+w)/m`, and it verifies in exact rationals at `m=3d`.
  * (ii) The general §11 implication at all `d≡1 (4)`, `3∤d`, `d<400` and primes `p≡1 (4)`, `p<20000`, with `χ_p(3d)=−1`. Presence at 3 implies payment at 3d in all 3 856 cases.

## 4. Substantive challenge (F1): the bank is equivalent to a small-key exit, not a source

Take `t=1` and assume the margin. By (13) and its margin-free converse:

> the three donors `1+4Hi` are present ⟺ a static exit at d exists whose ratio datum (`r/s=z/C_1`, or the forms `4z₀`, `1/(4z₀)`) has key `h | H` (in particular `h≤H≤A`).

The direction ⇐ is the computation `4h | (d+1)+4Hid` whenever `4h | d+1` and `h | H`. So the "forced" payment is exactly the small-key subclass of static exits at d, and the donors' presences are partial witnesses of the *same* short rational. Whether a donor label can pay is irrelevant in both directions.

The same holds for `t=3`: the bank is equivalent to a small-key presence at 3, and §11's sign lift needs presence at 3 only, not the bank.

Consequently the §8 shared-lattice idea, sharpened by R2, *reduces* to the following fixed-p problem: find a divisor d of one of the `O(A¹²)` integers `ps+r` with `4h | d+1`. That is the ordinary small-key Type II divisor problem, the B2 charged split again. The note's §11 Gap paragraph almost says this ("requires a genuinely short rational representative … and a particular divisibility"). §0 and §9 should state the equivalence and the resulting rigidity. This is the useful reading: **three or more partial static hits on a huge moving modulus carry no information beyond one short rational**, so banks of shared-factor budgets cannot manufacture supply.

## 5. Required fixes (by location)

* **F1 (substance and framing).**
  * §0 "R2 result" and §9 "Implication before the proof": add the equivalence of §4 above for `t=1` (and the analogue for `t=3`). Say that the forced payment is the small-key static exit at `td`, so the bank is a reformulation and not a source.
  * §0 Scope: add an R2 sentence to that effect.
  * §0 Triage: replace "R2 candidate-level positive criterion only" with "R2 rigidity lemma: BARRIER-SCOPED for the §8 shared-lattice bank (≥3 hits ⟺ one short rational; reduces to the small-key Type II divisor problem), NULL for ES".
* **F2 (proof completeness, §10; all minor and true as stated).**
  * State `(X,d)=1` where `X | (k−ar)²` is derived.
  * Spell out the degree and linear-factor step ("both factors have degree 1 and are multiples of `1+a_iT`, resp. `1+a(s)d`") in both the Γ≠0 and Γ=0 branches.
  * State the uniqueness of `r/s` (`D¹²<d`), on which "h" and "only one progression" depend.
  * Optionally record the sharper `rs≤A` in the small-coefficient case.
* **F3 (form, §10).** Declare §10 notation local. `u,v,w,b,c,D,U,V,P,J,L,s` all clash with §§1–7 (chain variables, ET letters, `P` from §7, `J` the chain length, `L=4T`). In particular rename the polynomial variable t in `P(t)`, `J_i(t)`, which clashes with the price t of §§9 and 11.
* **F4 (minor, §§9 and 11).**
  * "A≥3" is vacuous: three admissible prices need `A≥9`. Harmless, but say so or drop it.
  * In the §11 example, presence at 3 is *immediate* from `z=2C_3` (since `3≡3 (8)`), so neither the three-price theorem nor `d>246^{100}` is needed. The example illustrates the Jacobi lift only.
  * "distinct from 3,5,7,41,43,83": every one of these except 5 is already excluded by `d≡5 (8)`.
* **F5 (§0 Review line).** Replace "R2 §§9 onward: none" with a pointer to this file and its coverage.

## 6. Exact coverage and what was not checked

* **Checked:** every deduction and numeric margin of §§9–11 by hand, as listed in §1–§2; the §0 R2 label, scope, triage and F1–F4 screen rows; and the computer replays of §3.
* **Not checked:**
  * Theorem A itself and its use in §11 (embedding into signed chains), taken from the first review.
  * The Dirichlet and CRT existence of the example primes beyond the explicit instances found.
  * Any priority or literature search for the three-price rigidity lemma. It is close in spirit to Elsholtz–Tao Type II small-key counting, and no novelty is claimed.
  * The numerical tests run far below the stated margin `(2A)^{100}`, so they are falsification probes, not certificates of the theorem.
  * Earlier sections §§1–8 were not re-reviewed.
