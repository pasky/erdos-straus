# Hostile review: z129 BRIDGE (`notes/z129/BRIDGE.md` at `d4b891c39`)

Reviewer: Claude Opus (side agent z129-rbridgeb), independent cross-lab review of Astra work.
Objects: `git show d4b891c39:notes/z129/BRIDGE.md` (65 lines, §§0–3). Context: `git show 397dfcfb6:notes/z129/RELAY.md`
§§1–7, FRONTIER at `d4b891c39` (§3 WILD3 entry, §4 item 8).
The range `99168bf2a..d4b891c39` adds only `notes/z129/BRIDGE.md` and `notes/z129/SIGN.md`. SIGN is another lane and is
not reviewed here. BRIDGE ships no scripts and no data.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED is confirmed. STATUS delta none is confirmed. No CLAIMED proof of
ES, no major flaw. The theorem is correct as stated, as far as I can check by hand. Every fix is a matter of scope or
attribution; none touches a deduction.

## 1. What is claimed (restated)

Fix a target p ≤ H^B. Donors q range over H consecutive integers. Take the 4-parameter family (1),
`m=4Gdj−1, q=mk−4Gd², C=jk−d, (x,y,z)=(GdC, qGdj, qGCj)` with `Z^.009≤G,d,j≤Z³`, `Z=exp((log H)^β)`. Every
extra condition is dropped. A "reading" is a fixed triple of polynomials `F_i(G,d,j,k,Y)` of degree ≤D and height ≤H^B.
At each tuple it may return any integer roots. A root is *old* if `F_i(·,c)≡0` identically.
**Theorem:** at most `O(H Z^{−c})` donors q admit a tuple at which the reading returns a positive ES triple at p with a
non-old root.

## 2. Line-by-line checks (all by hand unless stated otherwise)

**§1 identity and the inclusion of the RELAY tables.**
* Identity (1) is correct. `qj+d = mkj−4Gd²j+d = m(jk−d)`, so `C=(qj+d)/m=jk−d`. Clearing denominators gives
  `4GdCj = qj+C+d`, and both sides equal `(m+1)jk−4Gd²j`.
  *Replayed:* 20 000 random tuples, exact rationals, 0 failures.
* Ranges. In RELAY §§1,4–7, d=Da with `a∈[Z^.01,Z^.02]` and `D≤U^α`. G is G or Ag with `A≤U^C`. Also `m=sr`,
  `Z<r≤Z²`, `s≤Z^{.002}` (times n≤T, a polynomial in U, in §§5–6).
  Hence `j=(sr+1)/(4Gd) ∈ [Z^{.96−o(1)}, Z^{2.002}]`, and `Z^.009≤G,d,j≤Z³` holds ✓. β=(1+α)/4 matches RELAY's L ✓.
* Terminal h=1 only. That is correct: in RELAY (1), h>1 gives numerator h² in the third slot, which is not an ES solution.
* Tuples per dyadic box. There are ≤8W₁W₂W₃ triples, each with ≤H/m+1 values of k. Since W₁W₂W₃≤Z⁹=H^{o(1)}, this is O(H) ✓.
  There are O(U^{3β}) ≤ O(log³H) boxes ✓.

**§2 line test.**
* *e≥2 (p-adic determinant).*
  * Hensel/implicit-function power series with ℓ-integral coefficients in a class where F_Y is a unit ✓.
  * Divisibility of the determinant by `ℓ^{n(n−1)/2}` ✓ (standard).
  * Archimedean bound. The N-exponents leave a margin `n((e−2)t+1)/4 > 0`, and the decisive saving is the factor
    `4^{n(n−1)/2}` from `ℓ≥4√N` against `H^{O(t e²)}·n!`. That needs t=K log H with K large ✓.
    *Replayed* numerically: the inequality holds for e=2,3,5, log H up to 10⁶, Y-height exponent up to 50, from K=5–20.
  * Each class yields a nonzero Q with deg_Y<e. Q is coprime to the irreducible F, so `Res_Y` is a nonzero polynomial
    of degree ≤(e−1)D+e(t−1) ✓.
  * About O(log H) auxiliary primes in `[4√N,8√N]` suffice, because `|F_Y|≤H^{O(1)}` and `√N≥Z^{.004}≫log H`.
    Chebyshev suffices; PNT is not needed.
  * Points with F_Y=0 lie in O_D(1) x's (discriminant or leading coefficient) ✓.
  * Points where F(x,·)≡0 mod ℓ have F_Y≡0 too, so the count of eℓ classes is right ✓.
  * Total `O(√N log²H)` ✓.
* *Rational root A/B.*
  * Bézout gives B(x)|R with R≠0 and |R|≤H^{O(1)} ✓.
  * The split into a large prime divisor `>N^{1/4}` versus a divisor v∈[N^{1/4},N^{1/2}] is correct. Primes are
    accumulated one at a time, each ≤N^{1/4} ✓.
  * Local bound `ρ(l^a)/l^a ≤ D l^{−⌈a/D⌉}`. If D+1 roots were distinct mod l^b, b=⌈a/D⌉, Lagrange interpolation would
    lose at most D(b−1)<a powers of l, which contradicts primitivity ✓.
    *Replayed:* 1600 (poly, l, a) cases, including (x−r)^D stress cases, 0 violations.
  * Euler product. log ≪ Σ_{l|R} l^{Dσ−1} ≪ U^{Dσ} = o(log N), because Dσ<β/2<β and log N ≥ .008U^β ✓.
  * Small values contribute ≤D·N^{1/2} ✓.
* *Three polynomials.* If the identity fails, there are ≤3D roots. If it holds, a nonconstant `A_i` gives
  `Σ_{nonconst}1/A_i≡0`, which contradicts positivity at any point ✓. Note that this uses the **single** equation
  `Σ1/Y_i=4/p`, not the solution set S_p. That is exactly why no bound on #S_p is needed. Against p ≤ H^B, #S_p can
  reach `exp(c log H/log log H) ≫ Z^c`. So the naive "one hypersurface per target triple" argument really would fail,
  and the note's emphasis is justified.
* Slot sizes. `X≤3p/4`, `Y≤2pX`, `W≤pXY` ✓. Heights of factors via Kronecker substitution, Gauss and Mignotte ✓.
  Specialized heights stay `H^{O(1)}` since G,d,j≤Z³ and k≤H^B ✓.

**§3 elimination and quantifiers.**
* *A constant output on a k-line comes from one global factor.* Suppose `F_i(G,d,j,·,Y_i)≡0` in k. The product of the
  global irreducible factors vanishes identically, so one factor f vanishes identically in k (ℚ[k] is a domain).
* *Case 1: f depends on k.* Write f=Σ f_r k^r. A common Y-factor of the f_r over ℚ(G,d,j) would lift, by Gauss, to a
  k-free factor of f of positive Y-degree, which contradicts irreducibility. So `Σu_r f_r = R(G,d,j) ≠ 0`, with degree
  O_D(1) via a resultant of f_a with a generic combination. A specialized common root forces R=0, and formal-degree
  Sylvester matrices handle a drop of leading coefficients ✓.
  Schwartz–Zippel then gives `O(W₁W₂W₃/min W)` triples, times `H/(W₁W₂W₃)` values of k, so O(H/min W) ✓.
* *Case 2: f is k-free.* Recurse on G-, d-, then j-lines, which have length ≥W≥Z^{.009}/2>Z^{.008} ✓. Line exceptions
  cost `H W^{−c₁}` ✓.
  At the bottom of the recursion all factors are free of every variable. An integer root of an irreducible f∈ℚ[Y] makes
  f linear, so the root is old ✓.
* *Translated intervals.* Only k is translated (k≈q/m up to H^B/m). §2 explicitly allows `|x|≤H^{O(1)}` and an arbitrary
  start ✓. G,d,j lie in boxes near the origin, and the "count triples × uniform k-count" step is valid ✓.
  The separate "q≤BH" paragraph is redundant but harmless.
* *Quantifiers.* "Any tuple, any root choice" is handled by summing over ≤D³ factor choices per line and globally ✓.
  "Distinct q" is bounded by tuples ✓. p need not be prime ✓.

I found no gap in §§1–3.

## 3. Challenges / debate

1. **Sharpness: the theorem is optimal in form, and "rare favourable donors" are cheap.**
   * Take any known solution (a,b,c) of 4/p. Use the readings `F₁=Y−a+(G−G₀)²+(d−d₀)²+(j−j₀)²`, `F₂=Y−b`, `F₃=Y−c`,
     of degree 2. The first root is **non-old**, yet it succeeds at every k on the fibre (G₀,d₀,j₀). That fibre gives
     `≍H/m ≥ H Z^{−.03}` **distinct** q, since q↔k is a bijection at fixed (G,d,j).
   * Consequences:
     * the unspecified c necessarily satisfies `c ≲ .03` (with `.027` from the bottom dyad);
     * a non-old success carries no information beyond a donor-independent output on a thin algebraic subfamily;
     * §3's closing remark that the upper count "still grows almost linearly" is attained by such vacuous encodings.
   * The note should say this. Otherwise a reader may take the rare transfers left open by the theorem to be a live
     possibility. They are live only for non-algebraic readings or witnesses outside the tables.
2. **The strength depends on RELAY's parameter ranges, not on ES.** The saving is `1/min W` with min W≥Z^{.009}.
   * For donor families with a bounded parameter, the same encoding succeeds on a positive fraction of a box. Examples
     are classical Type II families with fixed d or j.
   * So the barrier says "RELAY's large-parameter tables cannot be read algebraically". It is not a statement about donor
     ES solutions in general. §0's "On the terminal tables behind RELAY §§4–7" is correct, but §0/§3 should state the
     dependence on min(G,d,j)≥Z^{.009} explicitly.
3. **Inputs of a reading.** Readings are polynomial in (G,d,j,k), equivalently in q and its displayed triple.
   * RELAY's internal parameters are **not** inputs: s, r with m=sr, a, g, and the private prime. Using them is
     arithmetic on the donor (a factorization of m), and the family `{s | 4Gdj−1}` is not a box.
   * Menus indexed by A, D, P, T are poly(U), so they are harmless.
   * A menu over s≤Z^{.002} is **not** obviously harmless. It costs a factor of Z^{.002}, while the saving c is tiny and
     unspecified, with c₁ of order β/(8D) times .009.
   * The Scope line "not ... arbitrary arithmetic on a donor" covers this only implicitly.
4. **Menu size.** "Choosing ... the reading from a menu after seeing p" holds only for menus of size ≤Z^{c/2}.
   * Per-q readings trivialize the theorem: `Y−a+(k−k_q)` is non-old and succeeds at q.
   * The full space of degree-D, height-H^B readings has `H^{O(BD⁵)}` elements.
   * §1 says "Multiply by menu size", but §0's Scope is looser than the theorem.
5. **Comparison with prior barriers.** This is a new scoped no-go, not a duplicate.
   * WILD3 Thm C: fixed adaptive tree, adversarial honest replies, allows field operations, gcd, floors and polynomial-root
     predictions, fixed L.
   * BRIDGE: all table solutions and all donors at once, canonical or best selection, but algebraic readings only.
   * So BRIDGE trades adversary strength for method strength. It partially answers the FRONTIER §4 item 8 question
     ("canonical selection, stronger donor properties"), for bounded-degree algebraic readings only.
   * It is not z91 AMPLIFY §8 (two shared slots), as the note says ✓.
   * It is close to the folklore fact that a polynomial map into a finite set is constant. The real content is the
     quantitative, #S_p-free count with heights `H^{O(1)}` on short lines.
6. **Label.** PROVED (elementary) is appropriate. The upper bound does not depend on RELAY's unreviewed supply. Only the
   motivating comparison ("RELAY supplies ... on almost all primes") is relative to RELAY §§4–7 (`Review: none` at
   `397dfcfb6`). §0 already says this. Keep it.
   PNT can be weakened to Chebyshev.

## 4. Required fixes (by location)

* **F1 (§0 Scope + §1 Theorem):** state the menu condition: total menu size ≤Z^{c/2}, c inexplicit and ≤≈.03.
  State also that readings chosen per q are excluded, because they trivialize the theorem.
* **F2 (§0 Scope + §1 "One reading"):** say that readings take only (G,d,j,k) (equivalently q,x,y,z) as input. RELAY's
  s, r, a, g and the private-prime data are not inputs, except through menus of size ≤Z^{c/2}. A,D,P,T menus are
  poly(U) and are fine; a menu over s is not covered.
* **F3 (§3 end, one or two sentences):** add the sharpness example from §3.1 above (non-old success at ≥HZ^{−.03}
  donors via a codim-3 fibre encoding a known p-solution). Note that the strength rests on min(G,d,j)≥Z^{.009}.
* **F4 (§2, e≥2 bullet):** attribute the p-adic determinant method to Bombieri–Pila (1989) and Heath-Brown, *Ann. of
  Math.* 155 (2002). "No priority claim" is fine, but the method needs a citation.
  Optional: replace PNT by Chebyshev in the Label.
* Optional cosmetics:
  * the "q≤BH first" paragraph in §1/§3 can be dropped, since the translated argument covers everything;
  * "O(log³H) dyadic boxes" can read O(U^{3β}).

## 5. Triage and placement

BARRIER-SCOPED. One FRONTIER §6 line, placed or merged next to the WILD3/smaller-input-witness line, if one exists.
Optionally add a parenthetical to FRONTIER §4 item 8's last bullet: "(z129 BRIDGE §§1–3: bounded-degree algebraic
readings of RELAY's full terminal tables transfer at only `O(H e^{−c(log H)^β})` donors unless donor-independent;
sharp in form)". STATUS: none.

## 6. Coverage

* **Checked:** all of §§0–3, line by line, by hand. RELAY §1 and §§4–7 were read for parameter ranges only.
  The RELAY supply proofs (BV/BT/moments) were **not** reviewed; BRIDGE's theorem does not depend on them.
* **Replayed** (one process, `ulimit -v 1000000`, `timeout 90`, scratch `mktemp -d`):
  * identity (1) on 20 000 random tuples;
  * the ρ(l^a) interpolation bound on 1600 cases;
  * numerical feasibility of the determinant inequality.
  All passed.
* **Not checked:** the explicit value of c; the effective-Nullstellensatz degree constant in §3 (standard); SIGN.md.
