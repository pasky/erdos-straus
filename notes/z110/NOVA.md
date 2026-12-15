Result: A blind (unprimed) reconstruction of the ES reduction converges, in every formulation tried, on the tied-modulus divisor event B2; its first-principles reading is a **bit budget**: at a window `m ≡ 3 (4)`, `k = (p+m)/4`, quadratic reciprocity supplies the class bit `(ℓ/m) = (ℓ/p)` about each prime `ℓ | k` (the only information used here; no claim that nothing else can be known about a given factorisation), and, given a prime `ℓ | k` with `(ℓ/m) = −1`, a solution is forced as soon as ratios of divisors of the `ℓ`-free part of `k` cover `ker(Jacobi_m)` (Lemma C, certificate OPC); OPC with windows `m ≤ 999` is not universal (42 of the 20,513 𝔐-primes ≤ 10⁷ have none). No proof or disproof of ES; nothing CLAIMED.            Label: PROVED (Lemmas A–E, Props 1–3, elementary) + CERTIFIED (§4 census, one Python engine, each hit re-verified as a solution; §9 Remark H panel) + Assessment (§§3, 5–6, 9)
Scope: Claimed: the equivalences of Prop. 1–3 for primes `p ≥ 5`; Lemmas A–C for primes `p ≡ 1 (4)` and windows `m ≡ 3 (4)`; Lemmas D–E of §9 as stated; Remark H of §9 on its 27 listed inputs only (22 searched, 5 witness-only); the finite census of §4 with the stated engine and range. Not claimed: ES(p) for any new p; eventual positivity or failure of OPC; any barrier theorem (§3 is an Assessment that points to existing barrier theorems); novelty — Prop. 1 is Elsholtz–Tao's parametrisation and coincides with `notes/z84/GEOM_LATTICE.md` Thm 1, the prime-`m`, `m < p`, `(p/m) = −1` case of Lemmas A–B is `DETERMINISTIC_EXISTENCE.md` Prop 3.4 and the general symbol identity is in `LONGSHOT_PIGEONHOLE.md` §1.2 (T1/Lemma CT), Lemma C/OPC is the symmetric-seed budget-one case of `LONGSHOT_PIGEONHOLE.md` §§1.1–1.2 and `notes/z84/BUDGET_MULTI.md` §2 Thm B(2) and a relative of PC/FC in `notes/z84/SUMPROD_EXPAND.md`, Prop. 2 is the five-slice forest of FRONTIER §3 (`Z60_TRACE.md` treats the `4 | w` slice in matrix form), Prop. 3 is a Richaud–Degert reading (`MARKOFF_ES.md` has an analogous but different RD subfamily). The blind phase used no repository file; overlaps were found only afterwards.
Review: cross-model — data/z110/xreview/REVIEW_NOVA.md (coverage per report); live reviewer notes addressed in §7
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
exchange relations of the `A₂` cluster pentagon with one frozen coefficient `p`. Equivalently `(t p; w s) ∈ SL₂(ℤ)` with positive entries
and `t ≡ s ≡ −1 (mod w)`; and the triples correspond to the pairs of positive integers `(s,u)` with `u | s+1`, `s | p+u` (then `v = (p+u)/s`, `w = (s+1)/u`). The triples
with `4 | w` are the Type II solutions with `c = 1` in Prop. 1 (`(a,b,d) = (u,v,w/4)`); those with `4 | u` are the
Type II solutions with `a = 1` (`(b,c,d) = (vw−1, w, u/4)`). (This is the forest `F_n` of FRONTIER §3; `Z60_TRACE.md` has the matrix form of the `4 | w` slice. No Type I reading is claimed.)

**Prop. 3 (Pell / Richaud–Degert form of II₁).** Type II solutions of square-normalised level (`pf+b+d = 4fbd`)
correspond bijectively (taking `b ≤ d`) to triples `(g,n,c)`, `g ≥ 0`, `n > 0`, `c > 0`, `n ≡ g (2)`, `c | n`, with `p + c = n² − g²`
(`n = b+d`, `g = d−b`, `c = n/f = 4bd−p`). For each, `X = nY−1`, `Y = 2n/c` solves `X² − (p+g²)Y² = 1` (conversely `X = nY−1` with `Y > 0` in that Pell
equation gives `cY = 2n` with `c = n²−g²−p`; as `n ≡ g (2)` and `p` is odd, `c` is odd, so `Y` is even and `c | n`), i.e.
`ε = −1 + Y(n+√(p+g²))` is a unit of `ℤ[√(p+g²)]`: II₁(p) ≠ ∅ iff some `p+g²` is a narrow Richaud–Degert number
`n² − c`, `c | n`, `n ≡ g (2)`.

## 2. The bit budget (PROVED)

**Lemma A (the reciprocity bit).** Let `p ≡ 1 (4)` be prime, `m ≡ 3 (4)`, `0 < m < 3p` (so `p ∤ m` and `k < p`), `k = (p+m)/4`. For every odd
prime `ℓ | k` (necessarily `ℓ ∤ pm`): `(ℓ/m) = (ℓ/p)`. If `2 | k` then `(2/m) = (2/p)`. Consequently
`(d/m) = (d/p)` for every divisor `d` of `k^∞`, and `(k/m) = (m/p)`.
*Proof.* `m ≡ −p (mod ℓ)`, so `(ℓ/m) = (m/ℓ)(−1)^{(ℓ−1)/2} = (−p/ℓ)(−1/ℓ) = (p/ℓ) = (ℓ/p)`. If `k` is even then
`m = 4k−p ≡ −p (mod 8)`, so `(2/m) = (2/p)` (both symbols depend only on the class mod 8 up to sign). Finally `(k/m) = (4k/m) = (p/m) = (m/p)`. ∎

**Lemma B (prime windows: only the exponent box is missing).** Let `m ≡ 3 (4)` be prime and `G ≤ (ℤ/m)^×` the group
generated by the primes dividing `k`. Then `−1 ∈ G` iff some prime `ℓ | k` has `(ℓ/m) = −1` (iff `(ℓ/p) = −1` by
Lemma A). *Proof.* `(ℤ/m)^×` is cyclic of order `2·odd`, so a subgroup contains `−1` iff it has even order iff it is not
inside the squares. ∎
So at a prime window membership of `−1` in the *unbounded* generated group is decided by one symbol; a **Type II**
solution with least denominator `k` needs the stronger event `−1 ∈ R(k) = {a/b : a,b coprime, ab | k}` (a Type I
solution at the same `k` is a different event: `p = 37`, `m = 11`, `k = 12`, `4/37 = 1/12+1/42+1/1036`). Lemma B is not a statement
about the capped relaxation of STATUS §1B and gives no necessary condition for ES at `p` beyond the fixed window.

**Lemma C (one opaque prime, OPC).** Let `p ≡ 1 (4)`, `m ≡ 3 (4)`, `k = (p+m)/4 < p`. Suppose a prime `ℓ | k` has
`(ℓ/m) = −1`, and with `L = k/ℓ^{v_ℓ(k)}` the ratio set `R(L) = {a/b mod m : gcd(a,b) = 1, ab | L}` contains
`ker J_m := {x ∈ (ℤ/m)^× : (x/m) = +1}`. Then `p` has a Type II solution with least denominator `k`. If `(m/p) = −1`
a prime `ℓ | k` with `(ℓ/m) = −1` exists automatically; the coverage hypothesis for it is still required ("strict OPC"
= OPC at a window with `(m/p) = −1`).
*Proof.* `(−1/m) = −1`, so `−ℓ^{−1} ∈ ker J_m`; pick coprime `a′,b′`, `a′b′ | L`, `a′/b′ ≡ −ℓ^{−1}`. Then
`a = ℓa′`, `b = b′` are coprime, `ab | k`, `m | a+b`; with `a+b = mf`:
`4/p = 1/k + 1/(pkf/a) + 1/(pkf/b)`. If `(m/p) = −1` then `(k/m) = −1` by Lemma A, so some prime of `k` has symbol
`−1`. ∎

**Remark (calibration on the classical classes; PROVED).** OPC holds at `m = 3` if `p ≡ 2 (3)` (strict), or `p ≡ 5 (8)`
(`ℓ = 2`), or `p ≡ 2 (5)` (`ℓ = 5 | k`, `(5/3) = −1`); here `ker J₃ = {1}`. OPC holds at `m = 7` if `p ≡ 1 (8)` (so
`2 | k`, `(2/7) = 1`, `ker J₇ = {1,2,4} ⊆ R(L)`) and either `(p/7) = −1` (strict) or `p ≡ 3 (5)` (`ℓ = 5 | k`,
`(5/7) = −1`). Hence every prime `p ≡ 1 (4)` outside 𝔐 has an OPC window in `{3, 7}` (𝔐 is exactly `p ≡ 1 (24)`,
`(p/5) = (p/7) = 1`). This is the classical covering, not a new result; it calibrates OPC and explains why the census
misses of §4 all lie in 𝔐. (OPC can of course hold at these windows for primes of 𝔐 as well.)

**What the budget says (Assessment).** Consider the game in which a divisor `L` of `k` is known and one further prime
`ℓ` is known only through `(ℓ/m) = −1`, with no other promise. A hit *using `ℓ` exactly once* (`a = ℓa′`, `b = b′`, `a′b′ | L`) is
guaranteed for every class of `ℓ` with symbol `−1` iff `R(L) ⊇ ker J_m`, which needs `∏_q (2v_q(L)+1) ≥ φ(m)/2`
(if `R(L)` already contains `−1` there is a hit without `ℓ`, e.g. `m = 7`, `L = 13`; the formal games with a
non-hitting seed are those of `BUDGET_MULTI.md`). Prescribing `L | k` confines `m` to the single class
`−p (mod 4L)`; this is not a lower bound `m ≥ L`, only the statement that `L` and `m` cannot be chosen independently of
`p` (for `L` prescribed in advance, a window `m ≤ M` in that class exists only for `p` in at most `M` of the `4L` residue
classes mod `4L`). The theorems about such games are `LONGSHOT_PIGEONHOLE.md` Thm 2.2 and `notes/z84/BUDGET_MULTI.md`
Thms B, C, E, not this note; nothing here bounds what other arguments may know about the remaining primes.
Examples where the game closes: `m = 3`; `m = 7` with `2 | k`; `m = 11` with `9 | k` (`(3/11) = 1`, `⟨3⟩ = ker J₁₁`).
The strict versions need `(m/p) = −1`, so at a prime with least non-residue `n_p` the first strict window has
`m ≥ n_p`.

## 3. Screening of the blind ideas (Assessment: "closest existing entry", not a proof that the idea is impossible)

| blind idea | outcome here | closest existing entry |
|---|---|---|
| P1 parity / Zagier involution on `{uvw = p+u+v}` (the `u ↔ v` reflection has the single fixed point `(1,1,p+2)`, so the unrestricted count is odd) | no second involution found | FRONTIER §3 M5 row; `Z62_PARITY.md` Lemma P0; odd parity of `T_p` is recorded in the FRONTIER §7 digests (Lemma P5 as quoted there) |
| P2 explicit ideal classes as carriers (`[A,2s,2A]`, `p = 2A²−s²`, order 4) | withdrawn | the class is in the non-principal genus only if `A ≡ 3 (4)` (fails at 1201 = 2·25²−7², reviewer note); "`B | A+1` is a property of a basis, not of a class", GEOM_LATTICE K6, FRONTIER §4 item 9 |
| P3 descent "not covered by the full `p`-free Type I/II progression table ⟹ square" | no descent found; nothing proved against one | finite sub-tables cannot cover (STATUS §1D); the composite zeros of FRONTIER §4 item 14 are zeros of restricted lines, not of the full table |
| P4 Pell orbits making `p+4b²d` a square (`p = X²−dZ²`); Prop. 3 | no forcing found | `GAUSSIAN_PELL_MENU.md` (Gaussian and negative-Pell menus only); heuristically one orbit has `Σ τ(X_n²)/X_n < ∞` expected hits |
| splitting laws as class forcing (e.g. primitive prime divisors `ℓ ∤ n` of Lucas terms `U_n`: `ℓ ≡ ±1 (mod n)`) | not applicable to a general `p` as far as I can see | they confine prime factors to a subgroup and are consistent with the trivial factorisation; FRONTIER §4 items 9, 16 |
| windows with `m = m₁m₂`, `m₁ ≡ c² (mod k)` (`k = (c²m₂+p)/(4+tm₂)`, `m₁ = (4c²−tp)/(4+tm₂)`): then `(ℓ/m₁) = (−1)^{(ℓ−1)(m₁−1)/4}` for odd primes `ℓ | k` (no statement at `ℓ = 2`) | no gain | it only selects windows in which one more quadratic symbol is determined; FRONTIER §4 item 9 |
| induction on `p` through the dual window `4x = p+m` | the transported class is `+e` (wrong sign) | FRONTIER §4 item 11 |
| relaxing `a/b ≡ −1` to `−a/b ≡ □` | a square-numerator relaxation without transport | FRONTIER §4 item 12 (not checked to coincide with ES^□) |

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
certificates is claimed); each has a Type II solution at a small window (least window between 11 and 63). At these primes, for every prime `ℓ | k` with `(ℓ/m) = −1` at every window `m ≤ 999`, the set `R(k/ℓ^v)` misses part
of `ker J_m` (the full `R(k)` may still be everything, e.g. `p = 65521`, `m = 11`, `k = 3·43·127`); the hits there
contain the one needed class without the coverage guarantee.
The range `m ≤ (p+4)/3` is exhaustive for Type II at window `m`: `m | a+b` gives `m ≤ a+b ≤ ab+1 ≤ k+1 = (p+m)/4+1`.
The script skips a window when `∏_{q|k}(2v_q(k)+1) < φ(m)/2`, since coverage needs `≥`.
All-primes run (`… 10000000 999 all`, `data/z110/nova/opc_all_1e7.txt`): among the 332,180 primes `p ≡ 1 (4)`, `p ≤ 10⁷`,
exactly the same 42 primes have no OPC window `m ≤ 999` (classes 1, 121, 169, 361, 529 mod 840: 17, 8, 6, 8, 3), as
the Remark of §2 requires; 327,418 have a strict one.

## 5. Falsifier table (F1–F4, `data/z58/screens/`)

| screen | status |
|---|---|
| F1 odd squares | Lemma A at `n = N²` (gcd(m,N) = 1) gives `(ℓ/m) = (ℓ/n) = +1` (Jacobi symbol with the odd square `n` as modulus) for every prime `ℓ | k`, so OPC (strict or not) never fires and `(m/n) = +1` always; replayed for odd `N ≤ 301`, `m ≤ 199` (§8). The step that is false at squares is "some prime of `k` has `(ℓ/m) = −1`". |
| F2 numerator 8 | For numerator `M` the window is `m = Mk−p`. The implication of Lemma C (given `ℓ` with `(ℓ/m) = −1` and `m ≡ 3 (4)`) does not use `M`; Lemma A and the automatic sign in the strict case are stated for `M = 4` only and are not claimed for `M = 8`. No positivity is claimed, so nothing false is transported: at `8/17`, `8/241` no window `m ≡ 3 (4)` satisfies the hypothesis of Lemma C (replayed, §8); at `8/11`, `8/131` every window is `≡ 1 (4)` and the check is vacuous. Nothing here distinguishes 4 from 8. |
| F3 composites | all statements are for primes, except Lemma D (§9), which is proved for every odd `n`; nothing is transported to composite `n` (4545, Z₇ not engaged). |
| F4 hard primes | §4 is run on 𝔐 and on all `p ≡ 1 (4)`. OPC is a full Type II certificate, not the `c = 1` line: none of the 14 (★)-zero primes, nor 193, 2521, 3361, 66529, is an OPC miss (1724209 has OPC windows, least 7, but no strict one `≤ 999`). OPC fails at 42 𝔐-primes ≤ 10⁷, all soluble. |
| FRONTIER §4 | 1: F1 above. 2–3: F2. 4: **not broken** — the modulus `m` is tied to `k`. 5: `p` fixed throughout; no averages. 6–7: no asymptotic claimed. 8: OPC is a factorisation-shape test at growing windows; no forcing. 9: exactly one quadratic bit is used, as item 9 predicts. 10–19: not engaged. |

## 6. Assessment, limitations, next step

* The blind phase rediscovered the campaign's reduction and its crux without input from the repository; this is one
  more independent arrival at B2, not evidence of anything new. No idea of §3 survives its screen.
* Limitations: §4 has a window cap 999: a prime listed as an OPC miss could have an OPC window `m > 999` (it would need
  `∏(2v_q(k)+1) ≥ φ(m)/2`; not excluded). The lane engine is Python; the reviewer reports an independent C++
  enumeration reproducing all totals and records of pin 84b0eeef5. Lemmas A–C are elementary and known in the cited forms.
* Viable next step: none identified on this line. A new input would have to deliver `≈ log₂ φ(m)` bits of the residue
  class of an unknown prime factor of `(p+m)/4` — beyond reciprocity (one bit) and beyond subgroup confinement — or
  avoid divisor classes altogether. Recommendation: retire P1–P4 and the OPC census (DATA only).

## 7. Reviewer notes addressed

* Type I is stated with `m = 4acd−p > 0` (Prop. 1); in the converse, `p` is cancelled only against `4acd−1`, `m`, or
  `k < p`, all prime to `p`.
* "`(d/p) = −1` necessary" in the first live file was wrong as written for Type II and is corrected as follows
  (`p ≡ 1 (4)`). **Type II:** the witness modulus `A = 4acd−1` has `(A/p) = −1`; the scale `d` of Prop. 1 is
  unconstrained (`p = 1009`, `(a,c,d) = (3,1,1)`). **Type I:** it is the *scale* `d` of Prop. 1 (the level `e` of
  GEOM_LATTICE (I.b), Thm 3(b), which also covers even `d`; it is the scale up to squares, not the Elsholtz–Tao `e`) that has `(d/p) = −1`; neither the window `m = 4acd−p` nor the Elsholtz–Tao quantity `(a+b)/c`
  need be a non-residue (`p = 1009`, `(a,b,c,d) = (1,344,23,11)`: `m = 3`, `(a+b)/c = 15`, both residues;
  `(11/1009) = −1`). Proof for odd `d` prime to `p`: `bm = c+pa` gives `m | 4a²d+1`, so `(−d/m) = 1`,
  `(d/m) = (−1/m) = −1`, and `(d/m) = (m/d)(−1)^{(d−1)/2} = (−p/d)(−1/d) = (d/p)` (cf. `Z69_TWIST.md` §2.2).
* In ideal language the relevant integer is the index (norm) of the ideal, and the genus statement needs `p ≡ 1 (4)`.
* `[25,14,50]` at `p = 1201` represents only `1 mod 4` among odd values: P2 withdrawn (§3).

## 8. Replay

```
uv run --offline --no-project python scripts/z110_nova_check.py 300      # < 5 s
uv run --offline --no-project python scripts/z110_nova_extra.py 600      # §9: Lemmas D, E (both directions), F2 at 131, Remark H panel; < 10 s
uv run --offline --no-project python scripts/z110_nova_opc.py 1000000 999 M    > /tmp/a.txt   # = data/z110/nova/opc_M_1e6.txt
uv run --offline --no-project python scripts/z110_nova_opc.py 10000000 999 M   > /tmp/b.txt   # = data/z110/nova/opc_M_1e7.txt
uv run --offline --no-project python scripts/z110_nova_opc.py 10000000 999 all > /tmp/c.txt   # = data/z110/nova/opc_all_1e7.txt
```
The proofs are in §§1–2; the scripts are finite checks only. `z110_nova_check.py` (exits non-zero on a mismatch) checks:
the complete brute-force solution sets of each type for primes `5 ≤ p < 300` against the parametrised sets of Prop. 1
(1559 solutions) and the divisor / next-multiple forms against existence; Prop. 2 (exchange relations, the `(s,u)`
correspondence, and the two Type II readings) on all triples `uvw = p+u+v`, `u ≤ v`; Prop. 3 with the Pell identity;
Lemma A for `p < 4000`, `m < 200` (including `ℓ = 2`); Lemma B at prime `m`; Lemma C for windows `m < 60` with
`(m/p) = −1` by constructing the solution; the cases of the Remark of §2 and its corollary (OPC at 3 or 7 for every non-Mordell prime) for `p < 20000`; F1 and F2.
`z110_nova_opc.py` asserts at every OPC hit that `−1` lies in the full ratio set of `k`, and finds the least Type II
window of every listed prime exhaustively.

## 9. After the checkpoint: forcing candidates (Assessment) and two elementary lemmas (PROVED)

**Lemma D (dyadic profile).** If `n` is odd and `4/n = 1/x+1/y+1/z`, the 2-adic valuations of the denominators are
`(a,b,b)` with `a < b`, and the odd parts `y′, z′` of the two denominators of valuation `b` satisfy `v₂(y′+z′) = b−a`.
*Proof.* Let `a ≤ b ≤ c` be the valuations; `4xyz = n(xy+yz+zx)` gives `2+a+b+c = v₂(xy+yz+zx)`. If `a = b = c` the right
side is `2a` (three odd terms). If `b < c` it is `a+b` (unique least term, or `xy` alone when `a = b`). Both are
impossible, so `a < b = c`; then `x(y+z)` has valuation `a+b+t`, `t = v₂(y′+z′) ≥ 1`, `yz` has `2b`, and the total
`2+a+2b > 2b` forces `a+b+t = 2b`. ∎
Consequences. (i) For `p ≡ 1 (24)` the greedy expansion `4/p = 1/x+1/y+2/(pxy)`, `x = (p+3)/4`, `y = (p²+3p+8)/12`
(both odd), is a near-hit: read with the rational third denominator `pxy/2` its valuations are `(−1,0,0)`, so the two
high valuations agree and only integrality fails, by one power of 2. It comes from `p²+8 = 3·(p²+8)/3`,
and a 2-adic repair inside `(4x−p)(4y−p) = p²+8` would need a divisor `≡ 7 (8)` of `p²+8 = N(p+2√−2)`, which never
exists. (ii) F2 screen: every solution of `4/131` has an odd least-valuation denominator (else `8/131` would be
soluble), so `8/131 = 2/x+1/(y/2)+1/(z/2)` (with `x` odd and `y, z` the two even denominators) gives numerator-2 near-hits
although `8/131` has no solution: no numerator-uniform
step can repair the dyadic defect.

**Lemma E (mixed-sign Pell factorisations).** Let `p` be an odd prime and `c,t,F,U ≥ 1`, `g ≥ 0` integers with
`ct = p+g²`, `cF² − tU² = 1`, `cF ≡ gU (2)`. Put `B = (cF−gU)/2`, `D′ = (cF+gU)/2`, `A = 4FB−1`, `A′ = 4FD′−1`. Then
`B ≥ 1`, `4BD′ = c+pU²`, `AA′ = 1+4(FU)²p`, `A ≡ A′ ≡ −1 (mod 4F)`, `A ≡ A′ ≡ +1 (mod U)`, and
`4/p = U²/(BD′) + 1/(pFD′) + 1/(pFB)`. Conversely, if `U` is odd, `gcd(F,U) = 1` and `1+4(FU)²p = AA′` with `A, A′ > 0`,
`A ≡ A′ ≡ −1 (4F)`, `A ≡ A′ ≡ 1 (U)`, then `(c,t,g)` as above exist. For `U = 1` this is criterion (II.d) at `e = 1`.
*Proof.* `c²F² − g²U² = c(cF²−tU²) + pU² = c+pU² > 0`, so `B ≥ 1`, `4BD′ = c+pU²`, `B+D′ = cF`, and
`AA′ = 16F²BD′ − 4F(B+D′) + 1 = 1+4F²U²p`. Modulo `U`: `4FB = 2F(cF−gU) ≡ 2cF² = 2+2tU² ≡ 2`, so `A ≡ 1`; same for
`A′`. The identity is `U²/(BD′) + (B+D′)/(pFBD′) = F(pU²+c)/(pFBD′)`. Conversely write `A = 4FB−1`, `A′ = 4FD′−1`;
then `4BD′ − (B+D′)/F = U²p`, so `c := (B+D′)/F ∈ ℤ`; `A ≡ A′ ≡ 1 (U)` gives `U | D′−B`, `g := |D′−B|/U`, and
`2cF² ≡ 2 (U)`, so `gcd(c,U) = 1` and `c(cF²−1) = (cF)²−c = (gU)²+pU²` gives `U² | cF²−1 =: tU²`, `ct = p+g²`. ∎
So every Pell-type relation on a form `[c,2g,t]` of discriminant `−4p` yields a square-numerator near-hit with the Type II
sign on the `F`-part and the opposite sign on the `U`-part; hits are `U = 1`. (Example: at `p = 3361`, where II₁ is empty,
`(c,t,g,F,U) = (31, 8270, 503, 49, 3)` gives `4/3361 = 9/(5·1514) + 1/(3361·49·1514) + 1/(3361·49·5)`.)

**Remark H (a 27-input panel; CERTIFIED on these inputs only, not a census).** For odd prime `U = 3`: a Lemma E relation
with `U = 3` is the same thing as a II₁ solution `9p+c = 4bd`, `c | b+d`, of `9p` at a window `c ≡ 1 (3)` (then
`bd ≡ c ≡ 1`, so `b ≡ d ≢ 0 (3)`, `g = (d−b)/3`, `F = (b+d)/c`, `t = (cF²−1)/9`; conversely `cF² ≡ 1 (3)` and `3 ∤ bd`
give `c ≡ bd ≡ 1`). At the 22 primes of 𝔐 below `3·10⁶` listed in `data/z110/nova/ii1_zero_U.txt` — each has no II₁
solution, i.e. no relation with `U = 1` — the least odd `U > 1` with a relation (`c ≡ 3 (4)`, `gcd(U, bdc) = 1`) is 3 at
20 of them and 5 at 7681 and 1312921 (replayed by search in `z110_nova_extra.py`; the list agrees with
`data/z84/geom_lattice/m1_2_1e8.txt` per the reviewer). For five further II₁-zero inputs of `notes/z84/GEOM_LATTICE.md`
§7.2 (3622081, 3888889, 6193441, 18133369, 11119687681) a `U = 3` witness is recorded and replayed as a relation only
(supplied by the director; emptiness of II₁ and minimality are not re-searched here). So on this panel the square
numerator of `4/p = U²/(BD′)+1/(pFD′)+1/(pFB)` is 9 or 25. This is not a universal cap: at `p = 93097` (`≡ 1 (4)`, not in 𝔐;
S-line of the file, searched) II₁ is empty and the least odd `U` is 7. No statement is made outside the listed inputs; I have no arithmetic
explanation beyond "the II₁ line of `9p` at windows `c ≡ 1 (3)` is the next family of tickets", and no step from `U = 3` to `U = 1`.

**Candidates tried and where they stop (Assessment; not barrier theorems).** (1) Subgroup/parity forcing. An argument
that sees only the residue of the total `N` modulo the modulus must allow `N` to be prime, so it yields a divisor in the
target class only when the total itself is in the target class: (II.b) total `≡ p`, target `−1`: `p ≡ −1 (4eb)`;
(II.d) total `≡ 1`, target `−1`: never; (I.b) total `≡ 1`, target `−p`: `p ≡ −1 (4eb)`; (I.d) total `≡ p²`, target `−p`:
`p ≡ −1 (4ej)`. (2) Legendre–Holzer exactness (also with preselected orientations) needs a diagonal form with known
coefficients; here the coefficient is the integer `p+s = 4bd` (or `1+4ef²p`) whose factorisation is the unknown.
(3) Pell orbits with a common squarefree core (`p ≡ 1 (4)`, `p = Lh²−g²`, `L > 1` squarefree, `h > 0`): I looked for a
congruence among the powers of the totally positive generator of `ℤ[√L]^×` that would force the pattern `U = 1` of Lemma E
at some member of the orbit, and found none. (4) Extremal principles on literal reciprocals (best approximations,
minimal defect `m/gcd(m,b+d)`, minimal wrap on the modular hyperbola, the Hirzebruch–Jung chain of `p/n_p`) produced
near-hits of Lemma D/E type but no guaranteed hit. The exact mechanisms tried in this lane were all reciprocity-type
transport laws anchored by the product formula; no claim is made about mechanisms not tried.
