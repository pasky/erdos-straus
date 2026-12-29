# Review D of z128 SMALL (cross-lab hostile, Opus 5.5) — candidate `78d9b4014`

Target: `git show 78d9b4014:notes/z128/SMALL.md` (the whole diff `752b47eba..78d9b4014`, a single 144-line note; there are no
scripts or data). Reviewer: Claude Opus 5.5 (author: Astra research lane). The review is limited to the repository; I made
no edits to the note.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deduction. The required fixes concern labels
and dependencies, the STATUS gate, effectivity wording, comparison completeness and notation. **No CLAIMED ES proof.** The
result concerns the capped relaxation e*(p) only. The note states this correctly.

Triage: **RECORD** (agree). The unconditional rate at primes improves on z85 A/B, z120 P and z127 LEAST in the cap
quantity alone: it goes from `(log₂p)^C` to `log₂p·log₃p`. Relative to Lean-checked Dirichlet GRH (unrefereed), z85 B's
`(log₃p)^C` becomes `log₃p·log₄p`. The support and shift guarantees of the earlier rows are **not** inherited.

## 1. What was checked (coverage)

By hand, line by line: §0 statement and screens, and §§1–7, including every numerical exponent. Points 1–6 are the
priority items; point 7 covers the analytic steps.

1. **Packet algebra (§6 capped).** `y=px(1+w)/k` is integral because `w≡−1 mod k`. Then `1/y+w/y=k/(px)` and
   `1/x+k/(px)=4/p`. Primes of `w` divide x, are odd, and differ from p (`p∤x` since `gcd(k,p)=1`), so
   `v_l(y)=v_l(x)` and `den(y/w)=∏ l^{max(0,v_l(w)−v_l(x))}`. Parity:
   * h is odd, because H=b₀∏l is odd and (t′−1)/2 is odd.
   * At l|G the valuations `h(1+2e)` and `v_l(x)` are both odd.
   * At a `v_i∤G` they are `0` or `2h` against an even `v_l(x)≥2`.
   * b is absent from W₊ because b divides x exactly.

   So `den=r²`, `(r,2p)=1`, `rad r|y` and `cap≤(3h−1)/2`. This matches the e*(n) definition in STATUS §1B and z85 §0.
2. **Simultaneous signs (6), at both q types.**
   * At q: `4x≡p mod k` gives `(x/q)=(p/q)=(q/p)=−1`, and `(G/q)=−(b/q)=(−1/q)`.
   * At t|S: `t<q` and `t≡3 (4)` give `(x/t)=(p/t)=(t/p)=1`, so `(G/t)=(b/t)=−1`. This holds on T by the §3 cut and at
     t′ by the §6 congruences.
   * Then `W₊^h`: Euler's criterion at t with odd cofactor `h/((t−1)/2)`, and `(−1)^h=−1` at q, give `w≡−1 mod k`. This
     needs k squarefree; q, T, t′ and v_i are separated by size (`T<X<t′<q<V`).
3. **§6 t′ congruences.** I checked them for **both** q≡3 and q≡1 (4). The parity rule `(−1)^{|A|}=−(b/q)=(−1/q)` gives
   `a≡(−1/q)≡q mod 4`, hence `qa≡1 (4)` and `t′≡3 (4)` in both cases. Next,
   `(t′/b)=(−p/b)(q/b)(a/b)=1·(b/q)·(−1)^{|A|}=−(−1/q)·(−1/q)=−1`. This uses `b≡1 (4)`, `(p/b)=1` (since b<q),
   `(q/b)=(b/q)` by Jacobi reciprocity, and `(t/b)=(b/t)=−1` on T.
4. **Funded statement (1).** At odd valuation the exponents are −1 or 1, and at even positive valuation 0 or 2, so
   numerator·denominator divides x. The coset `G·(fixed square)·⟨v_i²⟩` hits −1 because `(−G/q)=1`.
5. **§7 bounded-q fallback.** With `k=q`, if x is even then `p+q≡0 (8)`, so q≡7 (8) and `(2/q)=1`. Hence `(G/q)=−1`,
   and `G^{(q−1)/2}` with odd exponent works, with `cap≤(q−3)/4`. The GRH bounded ℓ≡1 (4) case goes via z81 Cor. P (I
   read the statement: a root power of ℓ, cap `≤13(q′−1)/4` with q′≪ℓ^L by effective Linnik). CRTWIND Lemma 4 gives
   `q+2≤√(p+8)`, hence the passage to `U≤log p`.
6. **Comparison and priority within the repo.**
   * z85 Lemma S needs `X^{.5+γ}` synchronized primes with `log h≪(log X)^C`. The §1 description is accurate.
   * z85 A/B, z120 P and z127 LEAST rows: the rate comparison is correct.
   * z82 CAP_CONST Q (Chowla-conditional `(log U log₂U)²`): beaten in rate, with different support.
   * The rate `log U·log₂U` **attains** the scoped z80 BEYOND_34 §12 / FRONTIER barrier ("full QB support forces
     `log L ≫ log U·log₂U`"). So the result is rate-optimal for that method class, consistent with §7's wording.
   * No other z128 note exists at this candidate, so there is no in-wave priority conflict.
7. **Analytic steps.**
   * §2 supply: binomial count `≥U^{200}`, `log D₀=O(Z)`, pigeonhole over `b₀`, `U^{200}/O(Z²)≥U^{55}`.
   * Exceptional conductor: omitting one odd prime of q₁ prevents `q₁|4d`. Conductor 8 never divides 4d, and conductor 4
     is not exceptional for large D₀. This is a valid alternative to BANK's favourable-sign restriction, which would fail
     here because the class `t≡1 mod d` has ψ=+1.
   * §3 second moment `O(B₁²N+X⁴N²)` and the count of exceptional pairs.
   * §4: the sieve size `|P|≫V/(U³log U)`. For (3), the q-twist `φ²` has odd order >1 at q≡3 (4), so it is nonreal and
     has no exceptional zero. Moduli satisfy `log(4dq)=O(U)=o(√log V)`, there are `exp(O(log²U))` terms, and the
     Bonferroni tail is `(O(log₂U))^j/j!`. Coverage: `E|(1+χ)/2|²=(1+Re Eχ)/2`, and `(.51)^{10U}·q→0`.
   * §5.1: `|F|>V²`, `ΣC_v≪U²Z`, `Pr(C_v>U⁹/V)≪U^{−3}log U`, Markov and union over 20U steps. The arc count
     `(v−1)(4U^{−12}+1/M)<V/U⁹`, and the per-block contribution `U^{−34}` gives `U^{42}/2·U^{−34}=U⁸/2`.
   * §5.2: `φ(m₀)2^{i−1}·2^{−100U}` against `V/|P|`. Summed over blocks and steps this is o(1).
   * §6 Fourier: `1/(2φ(m₀)φ(D))≥exp(−O(U⁴))≫exp(−U⁸)`. The data are fixed in the right order (T, then v's, then a,
     then t′, then d, then the subset).

**Independent replay** (scratch `/tmp/smallrev.zlMZMn/toy.py`, sha256 `b7a508a2…bfd24c`, pure Python under
`uv run --offline --no-project`, `ulimit -v 2000000`, under 90 s):
* (a) 529 random instances of the §6 t′ lemma (Jacobi symbols, random q<400 and b=rs<200², random a meeting the parity and
  `(a/b)` rules, CRT-solved t′): **0 failures** of `t′≡3 (4)`, `(t′/b)=(b/t′)=−1`.
* (b) Toy packets at 64 primes `p≡1 (8)` in `[10⁵,4·10⁶]` with q≥30. Each uses an actual switch b, a cut donor list, a
  random S with k≡3 (8) and b exact in x. In all 64 the signs (6) held.
* (c) In 12 of the 64 the toy adjusters (squares of primes of x, standing in for v_i) reached `W₊≡−1 mod q`. In all 12,
  `w=W₊^h≡−1 mod k` and the valuation parity held.
* (d) 11 of these 12 were verified with exact `Fraction` arithmetic: `4/p=1/x+1/y+1/z`, `den z=r²` with
  `(r,2p)=1`, `rad r|y`, and the cap equal to the valuation prediction.

**Not checked:**
* the Gallagher (G)/Landau–Page input itself, or H4 Lemma 7b;
* the constants in BANK (2) beyond matching shapes;
* the linear-sieve and BV details beyond their standard form;
* the Lean-checked GRH provenance (taken as the repo's z84 LIT_SCOUT §2 label);
* LLS Cor. 1.1;
* external priority;
* any numerical onset;
* toy checks of §§2–5, which are asymptotic only.

## 2. Challenges raised and their resolution

* **Is the q-coverage independent of G?** Yes. Every v_i divides x via D|x, and G is the unknown odd-valuation kernel.
  Coverage of all squares mod q makes the choice of G irrelevant. ✔
* **Could v_i, t′ or b's primes collide with k's primes?** No, by size separation (`t′∈(X,q)`, `b∈(X⁵,2X⁵]²`, `v>q`), and
  `t′` is a unit mod b² by construction. ✔
* **Does §5 also handle characters with arbitrary m₀ twists, and the case "the high-order component is followed by
  quadratic ones"?** Yes. Squaring kills later order-≤2 components, and the old part is constant on F. §5.2 counts
  `φ(m₀)2^{i−1}` old patterns. ✔
* **Is (3) at q≡3 (4) unconditional?** Yes. The twists are nonreal, so Siegel is not needed. At q≡1 (4) the twist φ² can
  be the real Legendre symbol mod q, which is why the note uses GRH there. ✔ This is also why the GRH input is used only in
  §§3–4 for ℓ≡1 (4). The bookkeeping is correct.
* **Is the claimed rate too good, given that it beats a Chowla-conditional rate?** No. The mechanisms differ: there the
  root is 1 or a prime power, here the root support is unrestricted. The rate equals the z80 τ(h) barrier for synchronized
  subset methods, which is the natural lower limit, so it is not suspicious. ✔
* **Effectivity.** BV (Siegel–Walfisz) enters §4, and the "q sufficiently large" threshold is ineffective. The bounded-q
  fallback cap depends on that threshold, so the implied constant in the p-scale bound is **ineffective as written**. The
  note says only "No effective onset". See fix F3.

## 3. Required fixes (by location)

* **F1 (§0 Label).** List the internal dependencies explicitly:
  * z127 BANK §3 lower bound (2), as adapted in §2 with prime omission instead of the sign restriction;
  * CRTWIND Lemma 4 (q<p);
  * z81 CAP_ZERO Cor. P (rel. effective Linnik) for the bounded ℓ≡1 (4) GRH case;
  * LLS Cor. 1.1 (under GRH), currently only mentioned in prose.
* **F2 (§0 STATUS delta, gate).**
  * Do not "add" a §1B row. This is the same quantity e*(p) as the z85/z120/z127 item, so **merge** the new rate into
    that item and **replace** the superseded cap rates.
  * Keep z85 A for composite n, and for root 1 or a prime power.
  * Keep z120 P for ≤3 root primes with polynomial shift.
  * Keep z127 for the shift `≤p^{θ+ε}`.
  * Keep z85 B GRH for the polylog shift. SMALL's GRH shift is only `p^{o(1)}`.
  * State the p-scale form explicitly:
    * for all primes p, `log(1+e*(p)) ≪ log₂p·log₃p`, since e*=0 for p≢1 (8);
    * rel. Lean-checked Dirichlet GRH (unrefereed), `≪ log₃p·log₄p`.
  * Mark it "cross-review owed" until the review set is complete.
  * Respect the cap of 6 lines per item: compress the older z85/z120 text.
* **F3 (§0 Label/Scope).** Replace "No effective onset" with "ineffective as written (BV/Siegel–Walfisz in §4, and the
  large-q threshold feeds the bounded-q fallback)". Alternatively, replace BV by Page-effective inputs at these tiny
  moduli, but only if this is checked.
* **F4 (§2, (G) error normalisation).** The bound `(B+1)exp(−B)` silently sets Gallagher's κ_G and C_G to 1. Write it as
  in z85 S or BANK (2): `O(e^{−B/κ_G} + (B/κ_G)e^{−B})` after extracting the exceptional term. Also state why `q₁|4d` is
  impossible after the omission (the odd part of q₁ must divide d; 8∤4d; χ₄ is not exceptional).
* **F5 (§6).** Spell out the line `(t′/b)=(−p/b)(q/b)(a/b)` with the four sign facts listed in §1.3 above. The printed
  `(p/b)(q/b)(a/b)` is correct in value but drops `(−1/b)` and the inverses without comment.
* **F6 (notation).** Several symbols are reused or clash:
  * D is the dyad in §2 but `∏v_i` in §§5–6;
  * D₀ (§2) vs D₀′ (§5);
  * B is Gallagher's ratio, beside b, B₁ and b₀;
  * z is the sieve scale, beside the coordinate z.

  Rename at least the §2 dyad and D₀′.
* **F7 (§7 comparison).**
  * Add that the rate attains the scoped z80 BEYOND_34 §12 / FRONTIER synchronized-subset barrier. This is method-class
    optimality, not a lower bound on e*.
  * Name CAP_INTERPOLATION Thm 4.2(b), `e*(p)≤exp(O(√(log₂p log₃p)))`, as the stronger **Dedekind-GRH-conditional**
    benchmark at the p-scale (outside Lean-checked Dirichlet GRH). Then no reader takes the unconditional rate as the
    best known under any hypothesis.
* **F8 (§6, minor).** The cap bound can be stated as `≤(3h−1)/2`. Update "Review: none" after the reviews.

None of F1–F8 changes the theorem.

## 4. Bottom line

The construction is a coherent and, as far as I can check by hand, correct reduction of z85's dense-supply/dispersion
route to a sparse supply. The key ideas are:
* a switch b that divides x exactly and flips the Legendre sign at every donor;
* correction primes v_i>q whose squares cover the squares mod q;
* one fibre in the old modulus at each new correction prime, giving the large-sieve-free equidistribution (4).

The weakest links are inherited analytic inputs ((G) via BANK/H4 Lemma 7b, and BV) that I did not re-derive. The
mathematics is ACCEPT; the master-file promotion should wait for F1–F3.
