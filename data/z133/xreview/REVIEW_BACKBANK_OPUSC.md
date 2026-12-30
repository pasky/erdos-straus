# Hostile cross-lab review C: z133 BACKBANK §§7–8 (Opus)

Target: `notes/z133/BACKBANK.md` at `aff767eaa`. The diff `b75bf05ae..aff767eaa` touches only the note: there are no
scripts or data to replay. It does three things:
* adds §7 (the almost-all-p exclusion of near-full credit at levels dividing N·small) and §8 (the classification of
  seven-chart successes at long bank periods);
* splits the §0 label and triage;
* removes the dangling `A₀` sentence in §5.2.

Sources read at `aff767eaa`: [WILD_ES](../../../notes/z78/WILD_ES.md) §6 (table, reconstruction and coprimality rules) and
[KIT](../../../notes/z132/KIT.md) §0–§1 (bank definition). I also read the earlier review
[REVIEW_BACKBANK_OPUS](REVIEW_BACKBANK_OPUS.md) (`406fc1a0a`, on `b75bf05ae`, §§1–6). Reviewer: Claude Opus, independent of
the Astra author.

**Verdict: ACCEPT-WITH-FIXES.**
* I found no mathematical error in §7 or §8. Every step was hand-checked, and the §8 case analysis was also
  brute-force-replayed.
* One §0 sentence overstates the scope of §8. I give an explicit counterexample to the sentence as written (not to the
  theorem).
* The §5.2 edit is a sound cleanup.
* **Triage:** NULL for §§1–6, BARRIER-SCOPED for §§7–8 (agreed). **STATUS delta:** none (agreed).
* No CLAIMED proof and no major flaw.

## 1. §7: near-full credit at levels dividing N·(small) is sparse over p (checked line by line)

**Statement.** The statement is uniform over every z with J band primes dividing N, not only the §1 arrivals. It uses no
class mod 64 and no splitting condition. Its consequences follow correctly from (8):
* every credit `Gd` divides x, so it divides p+k;
* `m≡−p (z)` gives `z | p+m`;
* `m≡−1 (z)` gives `z | p+N/m`, since `m(p+N/m) = p(m+1)+64z²` and `(z,p)=1`;
* `d | p+k₂` gives `z/d > E` at k₂.

**Dyads and parameters.**
* For `(X,2X]` meeting `(Z,2Z]` we have `s = σ(1+O(σ⁻⁸))`, hence `.2s⁶log s ≤ .25σ⁶log σ`, so E ≤ D.
* The band `(e^{20s},2e^{20s}]` lies inside `(e^{20σ}/2, 4e^{20σ}]`.
* `n=⌊.5σ⁶⌋ ≤ J`.
* `log B ≈ 10σ⁷ = o(log Z)` and `log D = o(log Z)`.
* `(z,N) = (z,p) = 1` because `z < p`.
* X ≥ exp((log log p)⁸) gives σ ≥ (1−o(1)) log log T. This lower bound is what fixes the exceptional-set exponent. ✓

**The key divisibility.** `m(p+rl) = mp + rN ≡ p(m+r) (mod d)` and `(d,p)=1`, so `d | m+r`. Also `lm = N ≤ 2T+o(T)` gives
`min(l,m) ≤ 2√T`. ✓

**Small l.** The two congruences on p have coprime moduli `d | z` and `lcm(B,l) | N`, with product
`≤ T^{.54+o(1)} = o(T)`. So the count is `≪ T/(d·lcm(B,l))`.
* The d-sum over `(Z/e,2Z/e]` is bounded.
* `Σ_{l≤2√T} 1/lcm(B,l) = Σ (B,l)/(Bl) ≤ B⁻¹ Σ_{a|B} a Σ_{a|l} 1/l ≤ τ(B) log T/B`.
* Summing over e and r gives D². ✓

**Small m.**
* `m = jd−r` with `j = (m+r)/d ≤ 3√T`.
* `jd ≥ d > Z/D ≥ 2D ≥ 2r` gives `m ≥ jd/2`, hence `1/m ≤ 2e/(jZ)`.
* The only congruence is `p ≡ −64z²` mod `lcm(B,m) ≤ 2B√T = o(T)`.
* For each `a | B`, `a | jd−r` forces `g=(j,a) | r` and then fixes d mod `a/g`. The count is
  `≤ (D/g)(Zg/(ea)+1) ≤ 2DZ/(ea)`, because `a ≤ B ≤ Z/e` (the note's `≪` is right).
* The weight `a` cancels, giving `2Dτ(B)/(jB)` for each (j,e). Summing j (log T) and e (D) gives the same
  `T D² τ(B) log T/B` as the small-l case. ✓

**Sum over B.**
* `Σ_B τ(B)/B ≤ (2Σ_{band}1/r)ⁿ/n! ≤ Cⁿ/n!`.
* `log n! = (3+o(1))σ⁶ log σ`. Dropping the extra `σ^{−n}` from the band harmonic sum is conservative: the true saving is
  ≈3.5σ⁶ log σ.
* The net is `exp(−(2.5+o(1))σ⁶ log σ)` after D² and `(log T)²`, with O(log T) dyads. This gives the stated
  `T exp(−c(log log T)⁶ log log log T)`, which is `o(T/log T)`, so the exceptional primes are density zero. ✓

**Toy replays** (identities and counting lemmas only; scratch under `mktemp -d`, `ulimit -v 1.5 GB`, under 1 s each):
* `d | m+r` held on 20,000 random (p, z, l | N, r): 0 failures.
* The count bound `#{d,r : a | jd−r} ≤ (D/g)(Zg/(ea)+1)` held by exhaustive count on 3,000 random parameter sets: 0
  failures.
* The lcm-sum bound held for 12 (B,L) pairs: 0 failures.

The asymptotic saving itself is not numerically testable: σ would need to be about log log T.

**Hostile assessment of significance.** §7 is correct, and it is the right pressure test. Read precisely, it shows that any
uniform-in-p completion of BACKBANK by a full −p or −1 hit on a §1-rich integer is **false** for all but
`O(T e^{−c(loglogT)⁶ logloglogT})` primes. The same holds for any credit within a factor E of z at levels
`k/(k,N) ≤ E`. This is stronger than "would overshoot", and it is unconditional.

It does **not** exclude the route on a sparse set of p. ES is already known outside a sparse set (Mordell classes and
almost-all results), so a hypothetical counterexample would lie in such a set. The note's sentence "At a hypothetical
failing prime we make no sparsity inference" says this, but only obliquely (recommended fix S2).

## 2. §8: classification at periods M and 4M (hand-checked, then brute-forced)

**Setup.**
* M is odd, since p+a is odd.
* `(a,M) | (a,p) = 1`, using p prime and a < p.
* `p ≡ −a (M)` and `p ≡ 1 (4)`.
* a ≥ 8, because `a = 4gz² > 4` with g squarefree.

The rows below use the note's notation (u,v for the table's a,b).

**II2 (f = M).**
* `4ucd ≡ 1` turns `p ≡ −4u²d` into `ac ≡ u (M)`. Since `u < M`, `j ≥ 0`.
* j = 0: `4a | M+1` and `b | 4a`. ✓
* j ≥ 1: `ac ≥ jM ≥ 3ucdj` gives `ud ≤ a/3`, so `c > a⁹/(4a/3) > a > |j−u|`. Hence `j = u` and `a = 4u²d`.
* The squarefree kernel of `u²d` is that of d, which is g. Writing `d = gw²` gives `z = uw`, so `gz | ud`. ✓
* Converse: `u=z, d=g, c=(M+1)/b` reconstructs `e = (p+a)/M ≥ 1` and `v = ce−z > 0`. ✓

**I1.**
* `f ≡ a (M)`, `f ≡ 3 (4)`, so j ≥ 1.
* The cofactor satisfies `aq ≡ 1 (M)` with `t ≥ 1` (because a > 1).
* Expanding gives exactly `(4a−djt)M = d(at+j)`, so `M < 4a(a+1)`. ✓

**II1.** `e ≤ M+1` and `e ≡ a (M)` give `e = a ≡ 0 (4)`, which contradicts `e ≡ 3 (4)`. ✓

**I4.**
* `ae = 1+tM` with `t ≥ 1`. From `c(1+tM) = a(u+v) ≤ 2av` we get `ctu < 2a`, and also `(ctu−a)v = au−c`.
* The note omits the **negative** coefficient case. It is trivially impossible: it would need `c > au ≥ a > ctu ≥ c`.
* Positive coefficient: `M < au² < 4a³`.
* Zero coefficient: `t = u = 1` and `a | M+1`, which gives (9). ✓

**I2.**
* j = 0 or j < 0 are excluded as stated.
* `t ≥ 1`: since c is odd, `au ≠ c`, and `au < c` would give `0 < c−au < f`.
* Then `u(a−tjc) = at+c`, so `uc < 2a²` and `M < 4a⁵+2a³`. ✓

**I3.**
* `ef = a²+4c²d` and `tf = a(aj−4c)`.
* t = 0 makes `a/4 | f | M`, which contradicts `(a,M) = 1`.
* t > 0: `M ≤ 6a⁶`.
* t < 0: `4 | e` (f is odd, `4 | a`), so `4 | t` and `|t| ≥ 4`. Then `jd < a`, and `4a−|t|jd ≥ 4` because both terms are
  multiples of 4. So `cd ≤ (a³+4a²)/4 ≤ a³/2` for a ≥ 4, and `M < a⁷`. ✓

**II3.**
* `e = a+jud` with j ≥ 1.
* `a = 4u²d` gives `ud | e`, hence `ud = 1` and `a = 4`, impossible. **This silently uses the table's reduced-class rule
  `(4ad,e) = 1`** (WILD_ES §6, "Use reduced classes only"), which should be cited (fix S3).
* `te = 4u²d−a > 0`, because `|a−4u²d| < a < e` otherwise.
* `ve = a(j+4u)` and `u(vjd−4a) = a(j−v)`.
* A zero coefficient would need `j²d = 4a` with j and d odd (`e` and `M` are odd), which is impossible.
* Then `ud ≤ 8a²` (the note's 16a² is also fine), and `M ≤ 2064a⁵ < a⁹` for a ≥ 8. ✓

**KIT applicability.**
* `b_i² + 4pg = 4g(p+a)` with `a = 4gz²`, so the odd Pq, coprime to g, divide p+a.
* A product of 21 bank primes `q > X^{1−o(1)}` exceeds `X^{18.9} > a⁹ ≍ X¹⁸`. ✓

**The BACKBANK (1) products.** These have `a = 64z² = 4·(4z)²`, so `b = 16z`, consistent with §2. Since `m ≤ 2048X ≪ a⁹`,
§8 indeed does not apply (correctly stated).

**Brute-force replay** (sympy, `mktemp -d`, `ulimit -v 1.5 GB`, ≈3 s; independent implementation of all seven rows from the
WILD_ES table, including the reduced-class coprimality rules; I1 handled exhaustively by the √-split on f and its cofactor).

* **Validation of the tester** (`a ∈ {8,12,16}`, every prime `p ≡ 1 (4)` below 6000, every divisor `M>1` of p+a; 4,973
  (p,M) tests):
  * every hit was reconstructed into positive ET parameters and checked exactly as `4/p = Σ1/x`: 0 bad;
  * (9) always fired;
  * non-(9) successes occur only at `log_a M ≤ 3.16`, via rows I1, I2, I3, I4, II1, II2 (j ≥ 1) and II3.

  So the tester is sensitive, and the size hypothesis is generous (a⁹ is far from sharp; not an error).
* **The theorem's regime** (`a ∈ {8,12,16,24}`, random smooth odd M > a⁹ with (9) forced, forbidden or free, `p = kM−a`
  prime ≡ 1 (4); 96 (p,M) cases): success ⟺ (9) in every case. The rows were II2 alone or II2+I4. **0 violations.**

## 3. The required fix: §0 overstates §8

§0 (Result/Label §§7–8) reads: "when a long bank product supplies the **entire odd part** of the indicated seven-chart
periods, the available class collapses to the standard one." §8 proves this only for the periods exactly **M or 4M**, and
§8 itself disclaims "additional even powers". The two statements disagree, and the §0 version is **false** under §8's own
hypotheses (p ≡ 1 mod 4). Explicit certificates (II3 with e = M, period 8M, odd part M, M > a⁹, (9) fails):

|a (g,z)|p|M = (p+a)/k|M mod 8|(u,d)|denominators (4/p checked exactly)|
|---|---|---|---|---|---|
|8 (2,1)|4227474397|183803235 = 3·5·7·11²·17·23·37|3|(1,2)|1102819408, 25364846382, 13986422435504090928|
|16 (1,2)|7248958121389|233837358755 = 5·7²·11²·13·23²·31·37|3|(2,1)|1870698870036, 57991664971112, 27121235533241375245600008|

Here b = 8, and (9) would need M ≡ 7 (8). Both p are ≡ 5 (8).

**Mechanism.** In II3 with e = M and `ud = 2^s`, the congruence mod M forces `a = 4u²d`. The remaining condition is
`M ≡ −p−a (mod 2^{s+2})`, which is not `M ≡ −1 (mod b)` when `p ≢ 1 (8)`.

**Hard primes.** For hard primes (all six 840-classes are ≡ 1 mod 8), this family does collapse to (9). A random search at
periods 8M, 16M and 32M with p ≡ 1 (8) and M ≢ −1 (b) (75 cases) found no success. That is evidence only, and no proof of
the 2-power extension is given.

**Fix F1 (§0 §§7–8 Result line):** replace "supplies the entire odd part of the indicated seven-chart periods" with "is the
entire period M (II2) or 4M (the other six rows)". Optionally add: "periods 2^k M with k ≥ 3 are not covered and admit
non-standard classes for p ≡ 5 mod 8 (II3, e = M)".

## 4. Other fixes (non-blocking unless noted)

* **S1 (§7 statement).** Say "J distinct primes in `(e^{20s},2e^{20s}]`, no class or splitting condition". Note that the
  proof uses only ⌊s⁶/2⌋ of them, so the statement holds with that weaker richness and covers more than §1's arrivals.
* **S2 (§7 closing paragraph, and §0).** Replace "would overshoot" with the precise falsification: "any target asserting,
  at every large hard p, a §1-rich z with a full −p or −1 hit (or credit ≥ z/E at k/(k,N) ≤ E) is false outside
  `O(T e^{−c(loglogT)⁶logloglogT})` p ≤ 2T". Then state the limit: this does not exclude such hits on a sparse set of p,
  which is where any ES counterexample must lie anyway.
* **S3 (§8 II3).** Cite the WILD_ES reduced-class rule `(4ad,e) = 1` at the "hence ud = 1" step.
* **S4 (§8 I4).** Add the one-line exclusion of the negative coefficient.
* **S5 (screens).** The F1–F4 table addresses §§1–6 only. Add a line for §§7–8:
  * §7 is an upper bound over p and makes no prediction;
  * §8 uses p prime only for `(a,M) = 1`, and the class (9) is a Jacobi-obstructed square class (ET);
  * neither makes a prediction at 4545, 8/131 or 409.
* **Carry-over (required at the integrating export, not re-adjudicated here).** Fixes R1 (split the label: the partial
  transfer needs Dirichlet GRH only) and R2 (B-coverage is payment-inert) of REVIEW_BACKBANK_OPUS (`406fc1a0a`) are **not
  applied** at `aff767eaa`. The `s^20` vs `s^18` cosmetic issue in §1/§3 also persists. `Review: none` should list this
  review and the earlier one.

## 5. Labels, scope and triage

* **§§7–8 PROVED, elementary.** The label is correct.
  * §7 uses only CRT counting, divisor sums and Stirling, with no GRH.
  * §8 uses only the ET seven-row table of WILD_ES §6, taken as given.
* **Triage.** NULL for §§1–6. §§7–8 are BARRIER-SCOPED, each as one FRONTIER §6 line:
  * §7: "full exit on BACKBANK-rich N at levels dividing N·X^{o(1)} fails for almost all p (unconditional)". Merge it with
    the BACKBANK Limit line.
  * §8: "at long bank periods M, 4M only the standard class M ≡ −1 mod 4gz succeeds".
* **STATUS delta:** none.

## 6. Coverage and what was NOT checked

**Checked:**
* §7 and §8 line by line;
* the §0 additions;
* the §5.2 deletion (the dangling A₀ was unused, and the φ((A,a)) accounting and the "exactly φ(a) characters" sentence
  remain).

**Not checked:**
* §§1–6 beyond that edit (see REVIEW_BACKBANK_OPUS, which covers `b75bf05ae`);
* the completeness of the WILD_ES/Elsholtz–Tao seven-row parametrization, which was assumed;
* KIT's bank construction, beyond the divisibility `Pq | p+a`;
* the analytic inputs;
* any effective constant c in §7.

The computations are toy-scale (M up to ~10¹³ in §8). They test case logic, not asymptotics, and do not test the
2-power-period extension for hard primes beyond 75 random cases.
