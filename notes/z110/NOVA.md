Result: A blind (unprimed) reconstruction of the ES reduction converges, in every formulation tried, on the tied-modulus divisor event B2; its first-principles reading is a **bit budget**: at a window `m ≡ 3 (4)`, `k = (p+m)/4`, quadratic reciprocity supplies the class bit `(ℓ/m) = (ℓ/p)` about each prime `ℓ | k` (the only information used here; no claim that nothing else can be known about a given factorisation), and a solution is forced as soon as ratios of *other* divisors of `k` cover `ker(Jacobi_m)` (Lemma C, certificate OPC); OPC is not universal (42 of the 20,513 𝔐-primes ≤ 10⁷ have no OPC window `m ≤ 999`). No proof or disproof of ES; nothing CLAIMED.            Label: PROVED (Lemmas A–C, Props 1–3, elementary) + CERTIFIED (§4 census, one Python engine, each hit re-verified as a solution) + Assessment (§§3, 5–6)
Scope: Claimed: the equivalences of Prop. 1–3 for primes `p ≥ 5`; Lemmas A–C for primes `p ≡ 1 (4)` and windows `m ≡ 3 (4)`; the finite census of §4 with the stated engine and range. Not claimed: ES(p) for any new p; eventual positivity or failure of OPC; any barrier theorem (§3 is an Assessment that points to existing barrier theorems); novelty — Prop. 1 is Elsholtz–Tao's parametrisation and coincides with `notes/z84/GEOM_LATTICE.md` Thm 1, Lemmas A–B are `DETERMINISTIC_EXISTENCE.md` Prop 3.4 (Jacobi forcing; T1/Lemma CT), Lemma C/OPC is the symmetric-seed budget-one case of `LONGSHOT_PIGEONHOLE.md` §§1.1–1.2 and `notes/z84/BUDGET_MULTI.md` §2 Thm B(2) and a relative of PC/FC in `notes/z84/SUMPROD_EXPAND.md`, Prop. 2 is the five-slice forest of FRONTIER §3, Prop. 3 is a Richaud–Degert reading already met in `MARKOFF_ES.md`. The blind phase used no repository file; overlaps were found only afterwards.
Review: cross-model pending — data/z110/xreview/REVIEW_NOVA.md (coverage per that report); live reviewer notes of 20:18/20:19 UTC addressed in §7
Triage: NULL (mechanism) / DATA (§4 OPC census)
STATUS delta: none

# NOVA — blind reconstruction, the one-bit budget, and the OPC certificate (z110)

Notation. `p ≥ 5` prime; a solution is `(x,y,z) ∈ ℕ³` with `4/p = 1/x+1/y+1/z`; Type I / II = exactly one / two
denominators divisible by `p`. `(·/·)` is the Jacobi symbol. A *window* is an integer `m ≡ −p (mod 4)`, `m > 0`, with
`k = (p+m)/4`; then `4/p − 1/k = m/(pk)` and `gcd(k,m) = gcd(k,p) = 1` for `k < p`. 𝔐 = {1,121,169,289,361,529} mod 840.

## 1. What the blind phase produced (all PROVED, elementary; replay §8)

**Prop. 1 (normal form).** Type II solutions are exactly `{dab, pdbc, pdac}` with `a+b+pc = 4dabc`; Type I solutions
are exactly `{dbc, dac, pdab}` with `pa+pb+c = 4dabc` (`a,b,c,d ≥ 1`). Hence
* Type II ⟺ ∃ `a,c,d ≥ 1`: `(4acd−1) | (a+pc)`;
* Type I ⟺ ∃ `a,c,d ≥ 1`: `m := 4acd−p > 0` and `m | (c+pa)`.

In both, the complementary divisor is `b`. ("Next multiple" form: Type II ⟺ for some coprime `a,b` the distance
`r = (−p mod 4ab) > 0` from `p` to the next multiple of `4ab` divides `a+b`; Type I ⟺ for some `a,d` some
`r ≡ −p (mod 4ad)`, `r > 0`, divides `4a²d+1`. The Type I table is independent of `p`.)
*Proof.* As in `notes/z84/GEOM_LATTICE.md` Thm 1 (the blind derivation was the same computation: clear denominators,
split off `gcd`s, and use `gcd(ab, a+b) = 1`). For the divisor forms: `b(4acd−1) = a+pc` and `b(4acd−p) = c+pa` are
the two equations solved for `b`. ∎

**Prop. 2 (pentagon).** If `u,v,w ≥ 1`, `uvw = p+u+v` and `t = (v+p)/u`, `s = (u+p)/v`, then `t,s ∈ ℤ` and
`(z₁,…,z₅) = (u,v,t,w,s)` satisfy `z₁z₃ = z₂+p`, `z₂z₄ = z₃+1`, `z₃z₅ = pz₄+1`, `z₄z₁ = z₅+1`, `z₅z₂ = z₁+p`: the
exchange relations of the `A₂` cluster pentagon with one frozen coefficient `p`. Equivalently `(t p; w s) ∈ SL₂(ℤ)`
with `t ≡ s ≡ −1 (mod w)`; and the triples correspond to the pairs `(s,u)` with `u | s+1`, `s | p+u` (then `v = (p+u)/s`, `w = (s+1)/u`). The triples
with `4 | w` are the Type II solutions with `c = 1` in Prop. 1 (`(a,b,d) = (u,v,w/4)`); those with `4 | u` are the
Type II solutions with `a = 1` (`(b,c,d) = (vw−1, w, u/4)`). (This is the forest `F_n` of FRONTIER §3; the matrix form
is the Hecke set of `Z60_TRACE.md`. No Type I reading is claimed here.)

**Prop. 3 (Pell / Richaud–Degert form of II₁).** Type II solutions of square-normalised level (`pf+b+d = 4fbd`)
correspond bijectively to triples `(g,n,c)`, `g ≥ 0`, `n ≡ g (2)`, `c | n`, with `p + c = n² − g²`
(`n = b+d`, `g = d−b`, `c = n/f = 4bd−p`). For each, `X = nY−1`, `Y = 2n/c` solves `X² − (p+g²)Y² = 1` (conversely `X = nY−1` in that Pell
equation gives `cY = 2n` with `c = n²−g²−p`; as `n ≡ g (2)` and `p` is odd, `c` is odd, so `Y` is even and `c | n`), i.e.
`ε = −1 + Y(n+√(p+g²))` is a unit of `ℤ[√(p+g²)]`: II₁(p) ≠ ∅ iff some `p+g²` is a narrow Richaud–Degert number
`n² − c`, `c | n`, `n ≡ g (2)`.

## 2. The bit budget (PROVED)

**Lemma A (the reciprocity bit).** Let `p ≡ 1 (4)` be prime, `m ≡ 3 (4)`, `0 < m < 3p`, `k = (p+m)/4`. For every odd
prime `ℓ | k` (necessarily `ℓ ∤ pm`, as `k < p`): `(ℓ/m) = (ℓ/p)`. If `2 | k` then `(2/m) = (2/p)`. Consequently
`(d/m) = (d/p)` for every divisor `d` of `k^∞`, and `(k/m) = (m/p)`.
*Proof.* `m ≡ −p (mod ℓ)`, so `(ℓ/m) = (m/ℓ)(−1)^{(ℓ−1)/2} = (−p/ℓ)(−1/ℓ) = (p/ℓ) = (ℓ/p)`. If `k` is even then
`m = 4k−p ≡ −p (mod 8)`, so `(2/m) = (2/p)` (both symbols depend only on the class mod 8 up to sign). Finally `(k/m) = (4k/m) = (p/m) = (m/p)`. ∎

**Lemma B (prime windows: only the exponent box is missing).** Let `m ≡ 3 (4)` be prime and `G ≤ (ℤ/m)^×` the group
generated by the primes dividing `k`. Then `−1 ∈ G` iff some prime `ℓ | k` has `(ℓ/m) = −1` (iff `(ℓ/p) = −1` by
Lemma A). *Proof.* `(ℤ/m)^×` is cyclic of order `2·odd`, so a subgroup contains `−1` iff it has even order iff it is not
inside the squares. ∎
So at a prime window the *group-theoretic* event is decided by one bit; ES needs the stronger event
`−1 ∈ {a/b : a,b coprime, ab | k}` (exponents bounded by `v_ℓ(k)`). The difference is the capped relaxation of
STATUS §1B (`ES ⟺ e* = 0`).

**Lemma C (one opaque prime, OPC).** Let `p ≡ 1 (4)`, `m ≡ 3 (4)`, `k = (p+m)/4 < p`. Suppose a prime `ℓ | k` has
`(ℓ/m) = −1`, and with `L = k/ℓ^{v_ℓ(k)}` the ratio set `R(L) = {a/b mod m : gcd(a,b) = 1, ab | L}` contains
`ker J_m := {x ∈ (ℤ/m)^× : (x/m) = +1}`. Then `p` has a Type II solution with least denominator `k`. If `(m/p) = −1`
such an `ℓ` exists automatically ("strict OPC").
*Proof.* `(−1/m) = −1`, so `−ℓ^{−1} ∈ ker J_m`; pick coprime `a′,b′`, `a′b′ | L`, `a′/b′ ≡ −ℓ^{−1}`. Then
`a = ℓa′`, `b = b′` are coprime, `ab | k`, `m | a+b`; with `a+b = mf`:
`4/p = 1/k + 1/(pkf/a) + 1/(pkf/b)`. If `(m/p) = −1` then `(k/m) = −1` by Lemma A, so some prime of `k` has symbol
`−1`. ∎

**Remark (Mordell's classes in one line).** Every prime `p ≡ 1 (4)` outside 𝔐 has an OPC window `m ∈ {3, 7, 15}`:
`m = 3` if `p ≡ 2 (3)` (strict) or `p ≡ 5 (8)` (`ℓ = 2`; `ker J₃ = {1}`); `m = 7` if `p ≡ 1 (8)`, `(p/7) = −1`
(`2 | k`, `ker J₇ = {1,2,4}`); `m = 15` if `p ≡ 1 (8)`, `(p/5) = −1` (`4 | k`, `ker J₁₅ = ⟨2⟩`). In both strict cases the
opaque prime is odd because `(2/7) = (2/15) = 1`. This is the classical covering, not a new result; it calibrates OPC.

**What the budget says.** A certificate that knows a divisor `L` of `k` and one bit about each remaining prime needs
`|R(L)| ≥ φ(m)/2`. But `|R(L)| ≤ ∏(2v_q(L)+1) = L^{o(1)}`, while prescribing `L | k` confines `m` to the single class
`−p (mod 4L)`. That is not a lower bound `m ≥ L` (the least positive residue can be small, and is small exactly when
`p+m` carries the divisor `4L` for a small `m`), only the statement that `L` and `m` cannot be chosen independently of
`p`: for `L` prescribed in advance, a window `m ≤ M` in that class exists only for `p` in at most `M` of the `4L`
residue classes mod `4L`. In this certificate game the missing class information at the remaining primes is B2
(Assessment; the theorems are `LONGSHOT_PIGEONHOLE.md` Thm 2.2 and `BUDGET_MULTI.md` Thms B, C, E, not this note). The classical identities are the cases where the budget closes: `m = 3` (nothing
missing), `m = 7` with `2 | k`, `m = 11` with `16 | k` or `9 | k`, …; all need `(m/p) = −1`, so at a prime with least
non-residue `n_p` the first usable strict window is `m ≥ n_p`.

## 3. Screening of the blind ideas (Assessment; each line names the existing barrier)

| blind idea | verdict | where it is already closed |
|---|---|---|
| P1 parity / Zagier involution on `{uvw = p+u+v}` (the `u ↔ v` reflection has the single fixed point `(1,1,p+2)`, so the unrestricted count is odd) | dead | FRONTIER §3 M5 row, `Z62_PARITY.md` Lemma P0/P5; T1 forces the congruence to see `χ_p` |
| P2 explicit ideal classes as carriers (`[A,2s,2A]`, `p = 2A²−s²`, order 4) | dead | the class is in the non-principal genus only if `A ≡ 3 (4)` (fails at 1201 = 2·25²−7², reviewer note); "`B | A+1` is a property of a basis, not of a class", GEOM_LATTICE K6, FRONTIER §4 item 9 |
| P3 covered set of the `p`-free Type I/II progression table vs squares, descent "uncovered ⟹ square" | dead | sterile points / finite procedures (STATUS §1D), composite zeros (FRONTIER §4 item 14) |
| P4 Pell orbits making `p+4b²d` a square or factored (`p = X²−dZ²`; Prop. 3) | dead | `GAUSSIAN_PELL_MENU.md`, `MARKOFF_ES.md` (RD subfamily); one orbit has `Σ τ(X_n²)/X_n < ∞` expected hits |
| splitting laws as class forcing (norm forms of `ℚ(ζ_n)^+`, Lucas–Lehmer/Zsigmondy primitive divisors: every prime factor `≡ ±1 (mod n)`) | dead for general `p` | they confine prime factors to a *subgroup* and cannot exclude the trivial factorisation; ES integers are `≡ p` or `≡ 1`, not `≡ −1`; FRONTIER §4 items 9, 16 |
| "second bit": windows with `m = m₁m₂`, `m₁ ≡ c² (mod k)` (`k = (c²m₂+p)/(4+tm₂)`, `m₁ = (4c²−tp)/(4+tm₂)`), where also `(ℓ/m₁) = +1` for all `ℓ | k` | no gain | it only selects the windows in which one more quadratic character is trivial; quadratic characters are the 2-torsion layer (FRONTIER §4 item 9, `TWO_POWER_LADDER`) |
| induction on `p` through the dual window `4x = p+m` | dead | the transported class is `+e`, the signed (wrong-sign) class; FRONTIER §4 item 11 |
| relaxing `a/b ≡ −1` to `−a/b ≡ □` | is ES^□ | FRONTIER §4 item 12 (relaxation without transport) |

Every row ends at the same place for the same reason (§2): one bit is free, the class is not.

## 4. OPC census (CERTIFIED: one Python engine; every hit re-verified as an exact solution)

`scripts/z110_nova_opc.py PMAX 999 M` tests, for each 𝔐-prime `p ≤ PMAX`, the windows `m = 3,7,…,999`
(`m ≤ (p+4)/3`).

| range | 𝔐-primes | with an OPC window | with a strict OPC window |
|---|---|---|---|
| `p ≤ 10⁵` | 273 | 267 | 259 |
| `p ≤ 10⁶` | 2370 | 2353 | 2282 |
| `p ≤ 10⁷` | 20513 | 20471 | 20161 |

The 42 𝔐-primes ≤ 10⁷ without an OPC window (`data/z110/nova/opc_M_1e7.txt`; first 18481, last 9935641) include all four
PC misses 87481, 944329, 1915201, 5410441 of `SUMPROD_EXPAND` §5 (an observation; no implication between the two
certificates is claimed); each has a Type II solution at a small window (least window between 11 and 63). So the reciprocity bit
plus *exact* coverage of `ker J_m` is not what makes the small windows succeed at these primes: the hits there use
ratio sets that miss part of `ker J_m` but contain the one needed class — the lottery.
All-primes run (`… 10000000 999 all`, `data/z110/nova/opc_all_1e7.txt`): among the 332,180 primes `p ≡ 1 (4)`, `p ≤ 10⁷`,
exactly the same 42 primes have no OPC window `m ≤ 999` (classes 1, 121, 169, 361, 529 mod 840: 17, 8, 6, 8, 3), in line
with the Remark of §2; 327,418 have a strict one.

## 5. Falsifier table (F1–F4, `data/z58/screens/`)

| screen | status |
|---|---|
| F1 odd squares | Lemma A at `n = N²` (gcd(m,N) = 1) gives `(ℓ/m) = (n/ℓ) = +1` for every prime `ℓ | k`, so OPC (strict or not) never fires and `(m/n) = +1` always; replayed for odd `N ≤ 301`, `m ≤ 199` (§8). The step that is false at squares is "some prime of `k` has `(ℓ/m) = −1`". |
| F2 numerator 8 | Lemma C is numerator-uniform as an implication (window `m = Mk−p`), which is harmless because no positivity is claimed: at `8/131`, `8/241`, `8/11`, `8/17` no window satisfies its hypothesis (replayed, §8). Nothing here distinguishes 4 from 8. |
| F3 composites | all statements are for primes; none is transported to composite `n` (4545, Z₇ not engaged). |
| F4 hard primes | §4 is run on 𝔐 and on all `p ≡ 1 (4)`. OPC is a full Type II certificate, not the `c = 1` line: none of the 14 (★)-zero primes, nor 193, 2521, 3361, 66529, is an OPC miss (1724209 has only the non-strict window 7). OPC fails at 42 𝔐-primes ≤ 10⁷, all soluble. |
| FRONTIER §4 | 1: F1 above. 2–3: F2. 4: **not broken** — the modulus `m` is tied to `k`. 5: `p` fixed throughout; no averages. 6–7: no asymptotic claimed. 8: OPC is a factorisation-shape test at growing windows; no forcing. 9: exactly one quadratic bit is used, as item 9 predicts. 10–19: not engaged. |

## 6. Assessment, limitations, next step

* The blind phase rediscovered the campaign's reduction and its crux without input from the repository; this is one
  more independent arrival at B2, not evidence of anything new. No idea of §3 survives its screen.
* Limitations: §4 is a single-engine census with a window cap 999 (a prime listed as an OPC miss could have an OPC
  window `m > 999`; none is expected since `|R(L)| ≥ φ(m)/2` would need `≥ 3^{ω}`-many ratios); Lemmas A–C are
  elementary and almost certainly known in the cited forms.
* Viable next step: none identified on this line. A new input would have to deliver `≈ log₂ φ(m)` bits of the residue
  class of an unknown prime factor of `(p+m)/4` — beyond reciprocity (one bit) and beyond subgroup confinement — or
  avoid divisor classes altogether. Recommendation: retire P1–P4 and the OPC census (DATA only).

## 7. Reviewer notes addressed

* Type I is stated with `m = 4acd−p > 0` (Prop. 1); in the converse, `p` is cancelled only against `4acd−1`, `m`, or
  `k < p`, all prime to `p`.
* "`(d/p) = −1` necessary" in the first live file was wrong as written for Type II and is corrected as follows
  (`p ≡ 1 (4)`). **Type II:** the witness modulus `A = 4acd−1` has `(A/p) = −1`; the scale `d` of Prop. 1 is
  unconstrained (`p = 1009`, `(a,c,d) = (3,1,1)`). **Type I:** it is the *scale* `d` of Prop. 1 (the level `e` of
  GEOM_LATTICE (I.b)) that has `(d/p) = −1`; neither the window `m = 4acd−p` nor the Elsholtz–Tao quantity `(a+b)/c`
  need be a non-residue (`p = 1009`, `(a,b,c,d) = (1,344,23,11)`: `m = 3`, `(a+b)/c = 15`, both residues;
  `(11/1009) = −1`). Proof for odd `d` prime to `p`: `bm = c+pa` gives `m | 4a²d+1`, so `(−d/m) = 1`,
  `(d/m) = (−1/m) = −1`, and `(d/m) = (m/d)(−1)^{(d−1)/2} = (−p/d)(−1/d) = (d/p)` (cf. `Z69_TWIST.md` §2.2).
* In ideal language the relevant integer is the index (norm) of the ideal, and the genus statement needs `p ≡ 1 (4)`.
* `[25,14,50]` at `p = 1201` represents only `1 mod 4` among odd values: P2 withdrawn (§3).

## 8. Replay

```
uv run --offline --no-project python scripts/z110_nova_check.py 300      # Props 1-3, Lemmas A-C, F1, F2; < 5 s
uv run --offline --no-project python scripts/z110_nova_opc.py 10000000 999 M > data/z110/nova/opc_M_1e7.txt   # §4; < 1 min
```
`z110_nova_check.py` exits non-zero on any mismatch: complete brute-force solution sets of each type for all primes
`5 ≤ p < 300` equal the parametrised sets of Prop. 1 (1559 solutions); the divisor and next-multiple forms agree with
existence; Prop. 2 on all triples `uvw = p+u+v`; Prop. 3 including the Pell identity; Lemma A on all
`p < 4000`, `m < 200`; Lemma B at prime `m`; Lemma C by constructing the solution; the Remark of §2 for `p < 20000`;
F1 and F2 of §5. `z110_nova_opc.py` asserts at every OPC hit that `−1` lies in the full ratio set of `k` (an exact
Type II solution at `x = k`), and determines the least Type II window of every listed prime exhaustively.
