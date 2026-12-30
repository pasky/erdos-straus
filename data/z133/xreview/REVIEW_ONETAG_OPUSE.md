# REVIEW_ONETAG_OPUSE — independent hostile cross-lab review of ONETAG §§8–9 (two drops, five coprime integers)

Reviewer: Claude Opus (Pi side agent z133-ronetage), reviewing Astra-authored work.
Object: `notes/z133/ONETAG.md` at `7ebef18e8`. §§8–9 were added in `3a034c20b`; `7ebef18e8` changes only §0 Triage and the final Assessment paragraph. The diff `400c6e87d..7ebef18e8` touches **only** the note; no scripts or data. Inputs read at the pins the note cites: z132 `HUB.md` §§0–5, z131 `CORREL.md` §§1–5, z131 `HARMONIC.md` §§0–4, z131 `MANY.md` §4 (all at `64dabdfcc`), z133 `MATCH.md` §4 at `0c47f3c7f`.

**Verdict: ACCEPT-WITH-FIXES** for §§8–9 (the "separate result"). I found no mathematical error in the parts I was asked to focus on: §9.1's signed roughness, §9.3's HARMONIC thinning and the quantitative pair count. All the stated numerical margins replay. The required fixes concern form: label completeness, explicit thin margins, and one unclear sentence. **No CLAIMED proof of ES. No major flaw.** Triage: NULL for STATUS, as the note proposes. The FRONTIER §7 refinement is appropriate once this review is integrated.

## 1. Coverage

| part | depth |
|---|---|
| §0 (both results' label/scope/triage), §8 statement and transfer | line by line |
| §8.1 (11) | line by line at the logic level: slack/floor, rescaling by `d⁻¹`, event transfer by rounding, Bonferroni through `w⁴`, large-prime separation. Not a re-proof of MATCH §4.1's Sperner/rank moment |
| §8.2 first arrow | line by line: new congruences mod 8, 3, `g≡1 mod 3`, ω(H) discard, coprimality bookkeeping. Took the GRH q-law at the HUB §2 interface |
| **§9.1** | line by line, including a re-derivation of the insertion of `I_s` into CORREL §3 (3), the per-progression CORREL (4), the Chebyshev step and MANY §4's sieve/bounded differences at the new scale |
| §9.2 | line by line: `.535` raise, ω bounds, one-s-per-prime deletion, e count, COVER-style transfer of the switch law, coprimality of all ten pairs |
| **§9.3** | line by line, including the multiplicity chain, the per-n discard cost with `L^.006` e's, the triple charging and the e-range of HARMONIC (3) |
| Final Assessment paragraph | read; scope is correct |
| §§1–7 (the conditional (A)/(B) part) | **not reviewed** |

Not checked: Hughes/CORREL §2 internals, Dirichlet GRH inputs, HUB §§1–4's δ/κ margins (only that §8.2 changes (1) by `L^{o(1)}`), MATCH §4.1's antichain bound, COVER §3 lock (replaced here by §1's transfer, which I checked algebraically), any asymptotic-scale simulation, and priority.

## 2. §9.1: signed roughness. Correct

* **Insertion into (3).** I checked the identity `u n_s+(u−s)=s n_u` by hand and on 6,000 random toy cases with 0 failures. In CORREL §3, `n_s=mk/u` with `k∈Q` prime `>X^.18>S`. So the primes `≤S` of `n_s` are exactly those of `m/u`, and the test goes into α. CORREL (2) puts **no** condition on α beyond support and 1-boundedness ("a restriction on β, not on α"; §2.1 item 2). Also `n_u=ah/s`, where every band prime is `≥exp(w₁)`, `w₁=(log X)^.05/2`, so far above S. The test therefore goes into γ, which is arbitrary. β is untouched, so the k-roughness and χ(k) structure is preserved. The `L^−16` after normalizing is CORREL's `D₁=6A+10` at A=1, and `S²L^{−16}≪S m₀` holds.
* **Unsigned per-progression (4).** Conditioning on `b mod R`, `R=∏_{r≤S}r=exp((1+o(1))S)=p^{o(1)}`. Every tested prime is `>L^{19}>S`, so R is a unit there and the classes stay primitive linear. m₀ is unchanged, and the rounding is `X^{.38+o(1)}·R/X`. The off-diagonal unsigned term is therefore fine per progression. The **signed** off-diagonal term is used over the full interval, which is exactly what (3) with `I` gives. The displayed second moments are correct.
* **Sieve (MANY §4 at z→S).** Only odd primes `r∤b` exclude a class of s, namely `s≡(4b)⁻¹`. Primes with `r|b` or `r|s` never divide `n_s`. The dimension-1 lower sieve at sifting limit `S^{1/50}` and level `S^{1/2}` (s=25) gives `≫S/log S`. Bounded differences with `∑(2(S/l+1))²≪S^{2−1/50}` give failure `exp(−cS^{1/50}/(log S)²)`. With `S^{1/50}=L^{.0054}` in row 1, this is `≪L^−100` eventually. Toy: the rough fraction of `4bs−1` at S=200 is .276, consistent with `≍1/log S` times the `s/φ(s)` correction.
* **Chebyshev and margins (replayed with mpmath, 30 digits).** `D_t(.525)=.1367125189`, and m₀'s exponent is `.1367126189` (including `1−t`). In row 1, `S m₀=L^{.1332874}`. So the exception exponent `.1332874` beats `.133` by `2.87·10⁻⁴`, and the count `S m₀/log S` beats `2L^{σ−.137}` by the same `2.87·10⁻⁴`. Row 2 is comfortable. These are thin asymptotic margins. That is acceptable, but they should be displayed (fix F2).
* The exception set is in the **full** interval, with no conditioning on the first arrow, and `L^{−.133}=o(L^{−.13})` fits HUB §1's deletion allowance. Correct.

## 3. §9.2: supporting steps. Correct

* `D_t(.535)=.13036359>.1303`. The `.535` raise costs `o(XL^{−.13})`. It is a deletion on b, not a change to the rank bound, as stated.
* Rank: I replayed `min_z D_τ(z)+zℓ=τ/2` at `z=τ/2`. The exception exponent is `.137−τ/2−D_τ(ρ)+ρℓ+(1−τ)=−.135810`, as in HUB. The superset argument (no `I_s` needed) is valid.
* A prime `r>S` dividing `n_s,n_u` with `r∤b` forces `r|s−u` with `|s−u|<S`. So one s is lost per prime, O(w) in total. The toy found 0 violations over 300 b × 100 s. The ω(b), ω(F_g(b)) bound with `h=⌈300w⌉` works: `(2w)^h/h!=L^{−≈1400}`, products `≤X^{.6}`, and at most `22·500w` large factors.
* e count: there are `2^{ω_{M′}(b)−ω(n_s)+1}≥2^{.009w}` solutions, and `.009 log 2=.0062383>.006`. Products below `H₀` number `L^{o(1)}`. Correct.
* Transfer: with `e|b` and `J‖n_s`, the digit `n_s/l mod l` is uniform **nonzero**. Multiplying by the fixed nonzero `2r_l` gives the switch law. The union bound runs over all `(e,J,s)`, not only selected ones, so it is valid before history choices. `∑1/(eJ)≤L^{2t}`, giving total `XL^{−9.6}`. Rounding is `p^{o(1)}` in total, because `wL^t=o(L)`.
* Coprimality: I checked all ten pairs of (10). The primes 2 and 3 are covered by `H` odd with `3∤H` (`m≡3 mod 8`, `m≡1 mod 3`), `b≡1 mod 6`, `F_g(b)≡2 mod 3` (from `p≡g≡1 mod 3`), c odd, and `3∤n_s` by roughness. That last fact is also needed for (11)'s `(6,N)=1`, which the note does not say explicitly; it is harmless. `3|F_e(c)` can occur when `e≡2 mod 3`. That is permitted, because none of `H,b,F_g(b)` contains 3, and the note's wording is accurate. At primes `l|e` the condition `F_e(c)≡c²` makes the single class `c≡0` suffice. `(c,F_e(c))=1` follows from `c<p`, `e|b`, `(c,b)=1`.
* Slacks: `2^{j_*}λ` is `L^{.00170}` in row 2 and `L^{.00390}` in row 1. The `a′` slack is `L^{.000402}` in row 2. In the first arrow `Jℓ/w=.4729486`, with slacks `.00295` over `.47` and `.00095` over `.472`. The bans `2L^{.0005}+O(w)` fit in each case. The `ω(H)>100w` discard has exponent about `−67`.

## 4. §9.3: thinning and pair count. Correct

* Tuple count: `−.13+(.362−.137)+.006=.101`.
* Discarded n: `n≤8XL^{.362}≤8XL`. Each n carries at most `L` choices of s (each determines b), times `⌊L^.006⌋` e's, times one c. So the cost is `O(XL^{−20}·L^{1.006})`, which is correct and correctly adjusted from HUB's one-e version.
* Multiplicity chain at fixed `(c,e)`:
  - There are `L^{o(1)}` choices of `Q_l` (by (4) and `F_e(c)≤X^{22}`).
  - The small parts lie in the class `−Q_l⁻¹ mod e`, because `n≡−1 mod e`. The toy found 0 violations in 1,500 cases.
  - With at most 2 small parts, there are `L^{o(1)}` values of s per n.
  - Fixed `(n,s)` gives b, and fixed `(b,s,e)` gives one c, so there is no hidden multiplicity.
  - When k≥3 small parts are present, the k tuples are charged to at least k ordered triples. With both `L^{o(1)}` factors the bad mass is `≪XL^{12+o(1)}H₀^{−1/3}=O(XL^{−20})`, which needs `w>9216` (inherited).
* **No upper range on e in HARMONIC (3).** I confirmed this. The proof uses `D≤X^{.3}<Y` and the determinant bound. If `e>X^{.2}`, two distinct congruent fractions `x_i/y_i` with all entries `≤X^{.1}` are impossible, so the count is 0 and (3) holds trivially. `e≤2X` from `e|b` suffices. The c-range is exactly HARMONIC's `V` when `θ=.0002`. The requirements `A_s≤X^.1`, `ω≤.526w≤2w`, odd and unit mod e are all met.
* Conclusion: there are `≥XL^{.101−o(1)}` distinct `(c,e)` pairs, so `≥XL^{.10}` eventually. The margin `.001` absorbs `exp(O(w log log w/√log w))` only asymptotically.

## 5. §8: points checked and minor remarks

* §8.1's event transfer, coupling Haar shifts to nonzero grids by an exact `≤1/r` coupling and enlarging/shrinking arcs on a mesh of step `L^{−2}`, legitimately avoids MATCH §4.1's `λ^{−q}` rounding blow-up. The floor `L^{20}` is therefore enough for the union over `d≤L^{20}`. The mod-6 and `w⁴` sieve and the relative error `O(w^{−20}(log w)^3)` are correct. The large-prime step matches MATCH §4.2 with `∑_{L^{20}≤l≤p²}(l⁻²+1/(lY₀))≪w L^{−20}`.
* §8.2: the new congruences are compatible. The mod-3 and mod-8 conditions on q are independent of `(−pg/q)` since `3∤4pg`. The statement "the new conditions only remove the need to ban `m≡−1 mod 3` when `3|(t+1)/4`; this is already excluded" is hard to parse (fix F3).
* The §1 transfer at `(A,G)=(bs,e)` gives `(V,c)=1` from `c<p`. Correct.

## 6. Required fixes

* **F1 (§0, "Separate result" label).** Replace the imperative "Use MATCH §4's Haar moment argument … CRT, Mertens, Stirling, fixed-AP PNT" with a "relative also to" clause. List the inputs §§8–9 actually use beyond HUB §0: this note's §5, QUADRATIC §2's arc sandwich (cited in §8.1), the COVER §2 transfer pattern (§9.2), and HARMONIC §§2–3 (§9.3; via HUB's inputs, but cite the pin). Add "Ineffective, numerically vacuous", as in HUB §0 (e.g. `w>9216` for the HARMONIC discard, plus the fixed Sperner orders).
* **F2 (§9.1, §9.3).** Write "eventually" on `m₀≥L^{−.1368}`. Display the margins: the row-1 Chebyshev exception `.1332874` vs `.133`; the negative-bit count `.0002874` over `.137`; `2^{j_*}L^{−a′}=L^{.000402}` in row 2; and the pair exponent `.101` vs `.10`. Say that all of these are asymptotic only.
* **F3 (§8.2).** Rewrite the t-count sentence. Suggested text: "Since now `3∤H`, the condition `(H,(t+1)/4)=1` holds automatically at 3, so no extra ban on the class of m mod 3 is needed."
* **F4 (§9.2, optional).** Note that roughness gives `3∤n_s`, as required by (11)'s `(6,N)=1`, and that the prime-power cofactors of `n_s` outside M′ have Hensel-lifted unit roots (`ℓ∤4pe`).
* **F5 (Triage/STATUS delta).** Keep NULL for STATUS. For FRONTIER §7's "Two strict moves" bullet (line 1610 at `7ebef18e8`), propose concrete text: "z133 `ONETAG.md` §§8–9 adds `H,b,F_g(b),c,F_e(c)` pairwise coprime at the same counts, and ≥`XL^.10` distinct `(c,e)` in row 2 (HUB: `.09`)". Mark it "cross-review owed" until a second review exists.
* **F6 (§0 Review line).** After integration, cite this review with scope "§§8–9 only; §§1–7 not covered".

## 7. Falsifier screens and scope

* F1: the note uses the negative bit only off squares, and the §4 screen in §§1–7 is inherited. At an odd unit square the negative bit of §9.1 is unavailable, so the result says nothing there. Correct.
* F2: it uses `4H−1` and `4bs−1` literally.
* F3: it uses the primality of p in χ and in the gcds.
* F4: no integral triple is claimed.
* Scope is stated accurately: disjointness holds only within a history, there is no control of collisions between different e, and there is no third drop or iteration. **No ES claim**, and none is implied.

Scratch: `/tmp/onetag_rev.cHueaX` (`num.py` mpmath margins; `toy.py` identity, prime-sharing, roughness and unit-class checks; each <45 s, <2 GB `ulimit -v`).
