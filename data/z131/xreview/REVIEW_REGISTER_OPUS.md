# Hostile cross-lab review: z131 REGISTER at `bb6b9af85` (Opus 5.5, of Astra work)

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (partial transfer input) is confirmed. STATUS delta: none. No CLAIMED proof, no
major flaw. All required fixes are about form, pins and scope; none changes (1).

Object: `git show bb6b9af85:notes/z131/REGISTER.md` (74 lines, the only file in `a0563abc2..bb6b9af85` belonging to the
REGISTER lane; no scripts or data). Read against INTERSECT `92b2e8b0c` (and its parent `23d29bcd8`), WIDE `a772426e7`
§§2, 7, and Hughes `h.txt` pp. 24–37 (§§4–8: (4.1)–(4.4), Lemmas 25–27, (5.2)–(5.6), (7.1)–(7.2), (8.1)–(8.15)). I also
skimmed the existing INTERSECT reviews (`REVIEW_INTERSECT_OPUS{,C,D,E}.md`), because REGISTER inherits INTERSECT §§2, 4, 5.

## 1. What REGISTER claims, compressed

Compared with INTERSECT (1):
1. **(a) Whole-a dependence.** The edge function F may depend arbitrarily on the whole band product a. §2 does this by
   dropping Hughes's multiplicative ξ (and its σ-randomisation on p. 31) and putting an arbitrary `ξ(a)ξ̄(b)` into the kernel.
2. **(b) Richer local data.** At a hit prime r ∈ 𝓛, F sees the full local datum `(C, k mod r)`. This is equivalent to
   `(m,k,a,h) mod r`, since `m=C/k` and `h=(C+ν)/a`.
3. **(c) A fourth mark, at `C=−ν`.** This mark encodes `r|h`. It forces a **shared** hit on both Cauchy copies, because h
   is common to them. §3 handles this with a common Bernoulli bit `W_r` in a synthetic comparison law. §4 updates the
   constants.

## 2. Line-by-line checks

### 2.1 §2: arbitrary ξ(a) in the unmasked square. Holds.
* **Endpoints.** With σ=1 in (8.3), `f(P,G)=α_{P₁/∏G} β̄_{P₂}`. Pairs of states correspond bijectively to
  (D-list, a, b, m, k, r, s) as on p. 32, independently of σ. So `⟨f, A_ξ f⟩_*` reproduces `Σ ξ(a)ξ̄(b)D(a,b)` exactly.
  The `|σ(D)|²=1` cancellation is no longer needed.
* **Model norm.** Lemma 25 and (5.2)–(5.6) are linear in the scalar entries `A(s,t)`, so they hold for any kernel
  supported on joined pairs with `D|det`.
* **Dirty sectors.** Lemma 27 and (7.1)–(7.2) use only `|A(s,t)|`.
* **Clean sector (the crux).** I checked the text of Lemma 26. After passing to ordered lists, T "keeps the first J
  entries and replaces the last entry": a is the product of the last entries of the column state and b that of the row
  state. At fixed shared entries the block is indexed by `(z,b)` (rows) and `(z′,a)` (columns). Hughes already writes it
  as "bounded multipliers applied on both sides to E₀". Multiplying by `ξ̄(b)` and `ξ(a)` only adds unimodular-or-smaller
  diagonal factors, so the Fourier bound for `E₀` is untouched. `T−T^{enl}` is bounded by an absolute Schur test. The
  pullback `U*TU` assigns the factor correctly, because every ordering pair reaching (s,t) has last entries exactly
  `{aᵢ},{bᵢ}`.
* **Transfer.** In (8.6)–(8.11), path weights are fixed complex functions of the lists and positions, and Lemma 35 only
  counts positions. (8.7) and the shared-prime and `t=0` errors are absolute.
* **Major arcs.** Hughes uses multiplicativity of ξ only in the band-1 extraction after (8.15). WIDE §7 (7) replaces it by
  a mean value of `B_λ^j` and a Markov bound. That needs only `|coef_b| ≪ e^{O(K)}/Y` and the `(j!)^K` representation
  count, both of which hold for arbitrary ξ (also with the `e(νλb/Y)χ_b(b)` factors). `|B_λ|≪1` by (U4). The cancellation
  comes from `N_β` (the twist at p, GRH), which is unchanged. I re-derived that the log-measure in (7) is
  `O(log Y + j(w + K log j)) = o(L/w²)` at INTERSECT's parameters.
* **Plausibility.** Arbitrary ξ is consistent with the structure. The needed statement is an operator-norm bound for the
  Gram matrix `C(a,b)=Σ_h S_a(h)S̄_b(h)`, and the proof bounds that operator, not a multiplicative bilinear form.
* **Assessment.** Correct, with a fair claim of novelty relative to Hughes's statement (Thm 28 assumes multiplicative ξ).

### 2.2 §3: local law and the shared `−ν` hit. Holds; replayed
* **One-point law.** Hand-checked with `P=(Dbm,k′)`, `Q=(Dam′,k)` and `det(P,Q)=Dν(a−b)` (from `mk+ν=ah`,
  `m′k′+ν=bh`). With `P₁Q₂=DbC` we get `P₂Q₁=D[b(C+ν)−aν]`. This gives counts `(r−1)²` or `(r−1)(2r−1)`, and `1/(r+1)`
  when `a≡b`. All as stated.
* **The `C=−ν` mark.** Here `P₂Q₁=−Daν≠0`, so the case is always ordinary. `t=−ν` forces `t′=−ν` because
  `b(t+ν)=a(t′+ν)`. Given the hit, `k=Q₂` and `k′=P₂` are free, which gives `(r−1)²` pairs with k, k′ independent and
  uniform. Mixed hits (`−ν` on one side, `C′≠−ν` on the other) are impossible.
* **Synthetic law.** `P(t=C)=1/r` exactly for every mark, with k uniform. The excluded classes are `b≡a`, plus
  `b(C+ν)=a(C′+ν)` with `C,C′∈marks∪{0}∖{−ν}`. That is at most 26 classes, and none is the whole field, since `C′+ν≠0`.
* **Two-copy mean.** `𝔼_W ξ_W(a)ξ̄_W(b)` equals the synthetic expectation of `F F̄`, because the two copies are
  conditionally independent given W. So `|𝔼H| ≤ 2·TV`. Both laws are products over r, so TV is subadditive. The Schur sum
  gives `2^K Σ_r(r^{-2}+1/(Yr))`, as in INTERSECT (4).
* **Why W is needed.** The remark that independent digits fail at `−ν` is correct: the TV would be about `1/r` per prime,
  and `Σ_𝓛 1/r≍w` does not tend to zero.
* **Brute-force replay** (Python, exact `Fraction` arithmetic, enumeration of all `(P,Q)` of the given determinant):
  * Parameters: ν=3, D=2, a=5, three random marks plus `−ν`.
  * r ∈ {7,11,13,17}, all b: every one-point probability matches the stated formula. On the shared `−ν` hit,
    `(k,k′)` is uniform on `(r−1)²` pairs. Outside the excluded classes `max r²·TV(true, synthetic) = 11.6, 11.5`
    (r=13, 17). At r=7 and 11 every b is excluded. Inside the excluded classes `r·TV ≤ 5.3`.
  * r ∈ {23,29}, three non-excluded b each: `r²·TV = 11.33, 11.25`. This is consistent with `O(1/r²)`.

### 2.3 §4: fixed fields with `C=−ν`, and constants. Holds; replayed
* **Lattice congruences.** Fix the input Q. Write `P=hQ+D(a−b)W` with `det(W,Q)=ν`.
  * Test t: `hQ₁Q₂+(a−b)D(W₁Q₂+C)=DaC`. `Q₂=0` gives no solution. `Q₁≠0` gives a nonzero h-coefficient. If `Q₁=0`, then
    `W₁Q₂=ν`, so at `C=−ν` there is no solution, which is REGISTER's argument "`t′=0` forces `t+ν≠0`". Otherwise a−b is
    fixed.
  * Test t′: `Q₁(hQ₂+D(a−b)W₂)=DaC′` is always a genuine restriction.
  * Brute force over all Q, W with `det(Q,W)=−ν`, r ∈ {7,11,13}, three (D,a) and all nonzero C: every test has at most r
    of the r² pairs. Hence `8^{|J₁|}` (4 marks × 2 sides) is right.
* **Constants.** The per-prime hit bound is ≤16/r, and REGISTER's 24/r is safe. 32ⁱ, 96/r, `L^192` and 192w are
  consistent. `(1+3^{T₁})(192w)^{T₁}/T₁! ≈ L^{−6·10⁶}`. In (8), `(9/1000)^B·exp(4000·96Rw) ≤ L^{−4.7·10⁸R}`.
* **Richer data and §5.** INTERSECT §5 already expanded into the full SL₂ residues at ≤B primes, so seeing k mod r adds no
  modulus or choice cost. "Read only after the hit" is correct for the count in (5).

### 2.4 §1: statement and example. Holds
* **The example.** `mk=u n_s`, `ν=u−s` gives `mk+ν=s n_u`. The marks are:
  * `r|c` ⇔ `t≡−u`;
  * `r|n_u` ⇔ `t≡−ν`;
  * `r|c²+4pg₀` ⇔ two roots;
  * a zero class ⇔ `r|1+64pg₀s²`.

  That is four marks. Exclusion of `1+64pg₀u²` is no longer needed, since it only makes a quadratic root coincide with
  `−ν`, which is harmless. `a|s n_u` with a coprime to s gives `s|h`.
* **Symbols.** The Jacobi symbols at k, at band primes and at observed primes reduce, via reciprocity, to known
  `k mod 4` and residues. The negative remarks are correct: two unobserved primes are not separable, and `(v,v^{-1})` flips
  both signs.

## 3. Stress points and falsifiers

* **S1. Scale falsifier (missing; the sharpest scope point).** REGISTER now lets F read `k mod r` directly. If 𝓛 were
  allowed to contain primes `r>2N′`, take the `C=−ν` mark: the hit means `r|h`, and `k mod r=k`. Put
  `F=conj(β_k)/|β_k|` on such hits, with α≥0 and γ=1. The sum in (1) is then `≍x/log x` times the proportion of h with a
  prime factor in `(2N′, max𝓛]`. That proportion is positive once `max𝓛>x^c≥2N′`, so (1) **fails**. Hence the upper end
  `exp(L/exp(w^.98))`, and the degree-B transfer constraint `B log max𝓛=o(log x/w²)`, are essential. They are not just
  technical. Inside the stated range, reconstructing k needs about `exp(w^.98)/w²≫B` hits, which is the (8)-controlled
  tail. INTERSECT review C (F5) recommended the same falsifier. For REGISTER it is much more direct and should be stated.
* **S2. Where the twist at p is used.** The masked difference `Σ raw·H` is bounded uniformly in β, because the
  cancellation comes from the centering. The twist at p enters only through the unmasked `Q^{ξ_W}` major arcs. So
  correlation of F with `(−pg/k)` is no threat inside the scale limit. Worth one sentence.
* **S3. Inherited items** from the INTERSECT reviews: `‖A‖=exp(O(K))` per step rather than O(1); the explicit telescoping
  and loop Cauchy. REGISTER changes none of these, but its §4 "unchanged" inherits them.
* **S4. `h/s mod 4` "supplied separately".** This is available only by splitting α into classes mod 4 (β already has a
  fixed class mod d). Formula (1) does not provide it otherwise.

## 4. Required fixes by location

1. **§0 Label.**
   * Pin INTERSECT at `92b2e8b0c`, or say explicitly that REGISTER uses INTERSECT §§1–2 and 4–5, (5) with `8^{|J₁|}`,
     and replaces all of §3's mean argument (4).
   * Harmonise the WIDE pin. REGISTER uses `a772426e7`; INTERSECT uses `643c46606`.
   * State that `INTERSECT.md` and `WIDE.md` are **not in the tree** at `bb6b9af85` (they are on
     `side-agent/z131-intersect` and `-wide`). The relative links are dead until those branches are integrated, and the
     PROVED-relative label inherits their review status.
2. **§0 Review:** point to this file.
3. **§1 (or a new Limit line): add the S1 scale falsifier.** It explains why `max 𝓛` and B are essential once k mod r is
   observable. Optionally add S2.
4. **§1 notation.** "g" is used for four things: the twist `g≤L^{10}` in β, the SL₂ variables `g_r`, `g₀`, and the
   observed subproduct. "k′" is the second copy's k in §3 but an unobserved prime of h/s in §1. "P" is a position but also
   a known factor. Rename the §1 objects (e.g. `𝔤`, `q₁,q₂`, `Π`).
5. **§1, "class mod 4 supplied separately":** say "by splitting α into classes mod 4" (S4).
6. **§3:** state the class count (≤26 = 25 pairs + `b≡a`) and the inside-class bound (TV ≤ total hit probability in
   either law, ≤ 24/r). Optional: give the exact one-point values `(r−1)/(r(r+1))` and `(2r−1)/(r(r+1))`.
7. **§4:** mention inherited S3 (`exp(O(K))` per step, absorbed by `L^{−5·10⁶R}`).

## 5. Coverage

**Checked:**
* all of REGISTER line by line;
* the INTERSECT `23d29bcd8→92b2e8b0c` diff and full text;
* WIDE §§2 and 7;
* Hughes pp. 24–37 as listed above;
* the local law, the synthetic total variation and the fixed-field congruences, by exact brute force at small r.

**Not checked:**
* INTERSECT §§4–5 machinery (frame lift, loop Cauchy, telescoping, arithmetic transfer) beyond REGISTER's constant
  changes. I relied on the four existing INTERSECT reviews.
* WIDE §2 and CORREL parameter checks.
* Hughes §9 and Lemmas 29–35.
* GRH and its Lean check.
* Any downstream use of the example (no consumer in this commit).
* Numerics at realistic scales, which are infeasible since `r≥L^{10⁹}`.

## Appendix: replay (scratch `mktemp -d`, `ulimit -v 1000000`, `timeout 90`, each script under 10 s)

Local-law and TV script (core). The synthetic law draws, at W=1, `t=−ν`; at W=0, t uniform off `−ν`; k uniform; and the
two copies are independent given W.
```python
# true law: all (P1,P2,Q1,Q2) in F_r^4 with P1*Q2-P2*Q1 = D*nu*(a-b);
# t = P1*Q2/(D b), t' = Q1*P2/(D a); obs_a = (t,Q2) if t in marks, obs_b = (t',P2) if t' in marks
# synthetic: W~Bern(1/r) shared; W=1 -> t=-nu, else t uniform off -nu; k uniform unit; copies indep. given W
# report max r^2*TV outside {b=a} ∪ {b(C+nu)=a(C'+nu): C,C' in marks∪{0}, C,C' != -nu}
```
Fixed-field script: for all `(Q,W)` with `Q₁W₂−Q₂W₁=−ν`, set `P=hQ+DδW` and `b=a−δ`, and count `(h,δ)∈F_r²` with
`P₁Q₂=DbC` or `Q₁P₂=DaC`. The maximum is r in every case.
