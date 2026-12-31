# Hostile cross-lab review: z136 TWINE (`notes/z136/TWINE.md` at `ada9e0fce`)

Reviewer: Claude Opus (Pi side agent z136-rtwine). Author: Astra lane. Scope of diff `fe0055107..ada9e0fce`: the one note
only (no scripts or data were committed; the finite step is inline).

**Verdict: ACCEPT-WITH-FIXES** (fixes are form/precision only; no mathematical error found).
**Triage:** agree **BARRIER-SCOPED** (a no-go for one supply mechanism: short-order / complete-orbit repeats on the Y
face), one FRONTIER §6 line, mergeable with the VEER/ALLOY repeat lines. **STATUS delta: none** — agreed. Not a claim
about ES; no CLAIMED proof; no flag to raise.

## 1. What was checked, and how

### 1.1 Hand checks (line by line)
* **(1)** `4AUV=pR+1`, `4/p=1/(AUt)+1/(AVt)+1/(pN)`: verified algebraically.
* **§0 J-condition = repeat.** For `M=q²/w`, `q`-exponent `l=|j|`, cost `2+|2−l|≤v` ⟺ `|j|≤v, v+|j|≥4`. This is exactly
  ALLOY §2's repeat criterion `z+l≥4` (`z=ν_q(Z)`, Z=N on Y). Correct, but TWINE never *defines* "repeated" (fix R1).
* **(3)** covered exponents `J ∪ (J−v−h)`: derived independently from `O≡(4q^v)^{-1}` (since `4N≡1 mod R`). Correct;
  `m≤4v+2` and (4) (two cyclic arcs of length `2v+1`, centres 0 and `−v−h`) correct, also for the smaller J at v=2,3
  (necessary condition only uses `J⊂[−v,v]`). For q=2, `h=2` gives arcs inside `[−2v−2,v]` ⇒ `m≤3v+3` necessary. Correct.
* **§2 (odd q≤B).** Redone fully: `R=aQ−1`, `4|a`; `m>e`; `q^m−1=(aQ−1)(bQ+1)`, `b≥1`; `m>2e`; `Q|a−b`, `a≠b`;
  `q^{m−2e}=z²+c(zQ±1)` (minus iff `a=z`); `m≥3e`. Case `v=e≤s`, `m≤3e+1`: `cz≤q` (uses `Q−1>q`, true as e≥2);
  plus-sign residue `0<z²+c<q²` or `=q²+1`; minus forces `z²=c`, `z³=q^{m−3e}`, contradicted by `z=a` even (also
  excludes z=1). Case `v>e=s`: `cz≤2Q^{.3}`, `|z²±c|<Q`, same contradiction for s large. Completeness: `1≤h≤v+1`,
  `h≤e` fails by size (`0<|q^h−4|<R`); `e<h≤2e` gives an odd quotient `≡4 mod Q`, `<Q`, contradiction. All correct.
* **§3 (q=2).** `7R≡1 mod Q` from (5); the `4≤e≤11` reduction `E=e=ν₂(7R−1)` (needs s>11) correct. `e≥12`: `m<e`
  impossible (cofactor `<7/2`, `≡−7 mod 2^m`, `2^m≥16`); (7) re-derived; `m≥2e−3`; `m<2e` ⇒ `a≤3`, `ab≤3`,
  `0<|b−7a|≤20` vs `2^{e−3}`; `c=0` ⇒ `7R=2^{m/2}+1`, impossible mod 7. Case `E≤s`: `ab<Q`, `c<0`, `Cb≤6`, (8)
  re-derived (`49·2^{m−2e}=b²+CbQ−7C`), `m−2e≥e−6`, `0<|b²−7C|≤42<2^{e−6}` (nonzero since `7|b` would force `Cb≥7`).
  Case `E>s`: both signs re-derived; the zero case gives `7R=1+uQ+u²Q²`; `ν₂(7R−1)=s` is forced exactly when `E>s`
  (I checked both other cases give `E≤s`), so u odd, u=1, and `3|s` ⇒ `1+Q+Q²≡3 mod 7`. Correct.
* **R=23 row.** `ν₂(23p+1)=5` on (5) ⇒ v=3; `ord₂₃2=11=3v+2`; J-completeness fails. Note: the uncovered set is
  **{0,6}**, not only 0 (fix R3; harmless).
* **§4.** `T=(7p+1)/16` odd, `gcd(T,W)=1` (at q≤B: `7p+1≡8`; at f: `≡−6`), `(T/7)=(16⁻¹/7)=(4/7)=+1`; with `(2/7)=+1`
  every `B(w)|N=4T` is a QR mod 7 while −1 is not ⇒ no payment at 7. Parity/size ⇒ 0 or 2 large bad primes. Tail
  bookkeeping `X/(Wur)(log B/L)²`, r-sum `O(δ)`, u-sum `O(√(δL/log B))`, `W/φ(W)≍log B` ⇒ `O(δ^{3/2}V₀)` vs main
  `≫√δ V₀` (semilinear `f(s)=2√(e^γ/(πs))asinh√(s−1)≍√(s−1)`, as in SEEDS §4). Constant uniformity in B,s,H,f is
  argued correctly (Mertens in classes mod 7 relative to B; removal of f a bounded factor). (9) bookkeeping
  (`interval scale × (log B/L)^{3/2}` = `V₀·gcd(W,q^v)/q^v`) re-derived. Not re-derived: the BV application details
  beyond moduli `W·d ≤ X^{1/2−δ/2}W` (standard; same template as SEEDS §4, reviewed earlier).
* **§5.** (10) divisor bound with absolute constant; `q>B` sum `Σq^{−1.99}→0`; f term; `q≤B, v>1.05s` sum
  `Σq^{1−.045s}→0`. (11) re-derived (`kR=4AU²+1`, `kV=pU+t`, `0<k<p` ⟺ `2AU(V−U)>1`); `AUt≍X`, `R≪X²`, `N≪X³`,
  `p∤AUV`, `(U,t)=1`. Middle range totals `X^{.96}` and `X^{.915}log X`: correct. Very large q: the two cases
  (`q²|V`, or `q|A` and `q|V`) are exhaustive since `AU≪X<q²`; case 2: `Ut≪X^{.1}`, `k≪X^{.2}`, `q|kU−t` (via
  `p≡−k mod q`), so `kU=t`, `U=1`, `p=k(4A−1)`. **Gap (minor):** "impossible since 1<k<p" — `k>1` is not shown; it
  holds because k=1 gives `p=4A−1≡3 mod 4` (fix R2). Case `V=q²h`: (12) re-derived
  (`(8AtU−k)²−16Atkh q²=k²−16At²`, odd as k odd from `kR=4AU²+1`); `kAth≪X^{.2}`; Pell-count via ideals of the
  maximal order (Z[√D] solutions are a subset) and `O(log X)` units in the polynomial box. Correct.
* **Separate solution** `V=(p+1)/f, R=V+1, U=t=1, A=(p+f)/4`: (1) verified; `R≡3 mod 4`; `ν₂(p+f)≥H+2` (needs
  `s>H+2`) ⇒ `2^H|A`; repeat criterion at 2: `z=ν₂(AV)≥H+1`, `l=1`. Correct. `p≡1 (840)` and least nonresidue `>B`
  by reciprocity: correct.
* **Fixed-row estimate.** Subgroup argument correct (what is used is "target `−1/4∉H`", stated as "proper"; fix R5);
  index-2 ⇒ no outside primes; index≥3 ⇒ `<|G|²` outside primes; random .9-restriction survives with probability
  `≥.1^{|G|²}` (absurd constant for R=455, |G|=288, but legitimate); averaging of the uniform upper sieve as in
  EXTREME §6 (3); extra dimension 1/2 resp. `≥.6`. `w=4d` is a repeat (`z=v≥2, l=2`). Correct.
* **Sharp-cutoff consequence:** lower examples lack any payment at 7, hence lack `d≡−1/4 mod 7`; the b=2 estimate on
  the `25 (32)` pair (7,23) leaves `O(X/L²)=o(V₀)` without the 23 repeat. So the minimum of `m−3v` over paying
  rows with v≥2 is exactly 2 on most lower examples. Correct.
* **S1⊂S2, ≍ X/log^{3/2}:** both directions follow as stated. `ord_R(q^a)>3⌊v/a⌋`: trivial, correct.
* **F1** (odd squares: every prime of N has Jacobi + at R, with `R≡7 (8)` when 2|N): checked. **F4** example checked.

### 1.2 Independent computation (scratch `mktemp -d`, uv, `ulimit -v 2000000`, one process, <45 s total)
1. Author's §3 trial-division block replayed verbatim: `hits=={(7,4,3),(7,4,6),(7,4,9),(23,5,11)}` — **True**.
2. Formula (3) vs. brute-force class test (2) for q∈{2,3,5}, all `R≡3 (4)`, `R<400`, coprime to q, `2≤v≤8`:
   **0 mismatches**.
3. Both 2-row tables: sampled 64–256 consecutive p in each class; min v and `m` match (first table complete for all
   observed v; second table `m≤3v+2` for all observed v, `ord₄₅₅2=ord₃₉2=12`).
4. Lemma (6) brute force (independent of the proof's asymptotics): s∈{12,15,18,21}, all `R≡3 (4)` dividing `2^j−1`
   with exact order j ≤ `3⌊1.05s⌋+3` (Pollard-rho factorisation), all 2-adically feasible E: hits exactly
   **{(7,2,3),(23,3,11)}** for every s.
5. §2 claim brute force: (q,s)∈{(3,3),(3,6),(3,9),(5,3),(5,6),(7,3),(7,6),(11,3)}, all `R≡3 (4)` dividing `q^j−1`,
   `j≤4⌊1.05s⌋+2`, all feasible v∈[2,1.05s], test `m≤3v+1` or J-complete: **no hits** (even at these small s).
6. F4: 2521 prime, ≡1 (8), `U+V=Rt`, `4AUV=pR+1`, `ord₃₅3=12`, `3³∥N`. R=23 uncovered exponents `{0,6}`.

### 1.3 Not checked
Explicit BV/semilinear-sieve remainder bookkeeping beyond the template comparison with SEEDS §4; the uniform upper
sieve beyond citation of EXTREME §6 (3); VEER §6 / ALLOY §2 themselves (only their Y rule and repeat criterion as used);
priority; any numerical instance of the lower construction (the modulus W is astronomically large — none is feasible).

## 2. Critique and challenges
* **Substance holds.** The theorem is a correct, rather clean obstruction: on a ≍X/log^{3/2}X set (BV-unconditional
  lower bound) no paying Y row has a short-order or J-complete repeated prime, and this is order-sharp (the second set's
  upper bound) and cutoff-sharp (3v+2 drops to O(X/log²X), and is attained at R=23 on the lower examples). The
  strongest-looking step, (6), is a genuinely exact 2-adic argument and survives brute force.
* **Challenge: is "sharp cutoff" overstated?** No lower bound is claimed for the 3v+2 exceptional set; "sharp" is
  justified by (i) the order drop and (ii) the attained `m=3v+2` repeat. Acceptable, but the note should say which
  sense is meant (fix R4).
* **Challenge: dependence on requiring the repeat.** With the plain (unrepeated) payment test, J=[−v,v] would include
  0 and R=23 is then complete (covered set `[−8,3]` mod 11). The note acknowledges this ("unmarked digit 0 would
  help"); the theorem is therefore specifically about the repeat-restricted test. This must stay visible in any
  FRONTIER line (scope, not a flaw).
* **Barrier strength.** It refutes only a supply mechanism (order/completeness ⇒ payment); the note's own "Gap at
  prescribed p" and the R≍p long-order repeat make clear it says nothing against repeats on incomplete orbits. Scope
  statement is honest.

## 3. Required fixes (by location)
* **R1 (§0 "Actual exit"):** define "repeated q" / "marked repeat" explicitly as ALLOY §2's criterion (`z+l≥4`,
  equivalently `q²B(q²/w)|N`) and cite it; the R=23 sharp-cutoff and the R≍p claims depend on this definition.
  Also define or drop jargon used without definition: "label", "Type I gcd" (=A), "reserves", "funded exponent",
  "four binary choices" (= the four table rows), "soluble hard primes" (say `p≡1 (840)` with an ES solution).
* **R2 (§5 "Very large q"):** add `k≠1` (k=1 ⇒ `p=4A−1≡3 mod 4`) before "impossible since 1<k<p".
* **R3 (§3 last paragraph):** "(3) misses exponent 0" → "misses exponents 0 and 6".
* **R4 (§0 Result / §1 "Sharp cutoff"):** say "sharp" means order drop plus attainment of `m=3v+2`; no lower bound for
  the 3v+2 exceptional set. Replace "the complementary-divisor orbit test below fails everywhere" by "no paying row of
  these primes is J-complete for any q with v≥2".
* **R5 (§1 fixed-row estimate):** "The subgroup is proper" → "the subgroup does not contain the target `−1/4`".
* **R6 (§1 Theorem bullets):** state the quantifiers explicitly ("the set of p∈(X,2X], p≡1 (8), such that no R
  satisfying [condition for some q,v≥2] admits a payment").
* **R7 (form, AGENTS §2):** move the inline finite step to `scripts/` (or keep inline and also commit it) and update the
  Label/Review lines: finite step independently replayed in this review, plus the brute checks of §1.2.

None of R1–R7 changes a statement's truth. After these fixes: ACCEPT, BARRIER-SCOPED, STATUS delta none.
