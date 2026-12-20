# z113 HSUPPLY — live cross-lab hostile review (RHSUPPLY, Claude Opus)

Status: **FINAL** (2026-12-20 ~18:30 UTC). Final author SHA `397248bca3caa5faa0dd5193f7351e14c8936f1b` (last math
`7db49c7fdc8b499a4e771ab6ac8d9556dccb6311`; `397248bca` changes only §0 Label/Review metadata). All pins reviewed.

**Overall verdict: ACCEPT-WITH-MINOR-FIXES.** Correct, honestly scoped, no ES claim. Labels: PROVED (elementary; §5 rel.
Baker–Wüstholz; §§8,11 rel. Dirichlet), CONDITIONAL only for the §4 Bunyakovsky infinitude illustration, CERTIFIED for
§6 (66529), §11 example (2521), §§12–13 (57241, 101641). Triage: BARRIER-SCOPED + METHOD-CX (the §0 Triage line says only
BARRIER-SCOPED — fix at export). STATUS delta none — agreed. Remaining minor fix: Triage line. Nothing here supplies a
paid label at a prescribed prime; every route tested reduces to B2 (RAW §14 launch with H>p/4 or its Type I mate, §10).
At the final SHA all three author scripts (`slots`, `pivots`, `isolation`) re-run green from a clean archive. Author branch `side-agent/z113-hsupply` (worktree `…-agent-worktree-0025`); base `8d6d77ed1`.
Reviewer scratch (scripts, replays): `.pi/side-agents/campaign-z113/RHSUPPLY-scratch/` in the main checkout.
Labels below: "reviewer" marks RHSUPPLY-originated math or computation (unverified by the author unless stated).

## Frame
RAW §14 (z112) is an **equivalence**: doubled launches with `H>p/4` are exactly the Vieta (reflection) orbits of
ordinary Type II solutions `(a,c,J,F)`, `4acJ−p=(a+c)/F`, at `x=H`; the invariants are constant on an orbit. Any
"supply of paid launches" is therefore literally a supply of Type II solutions (B2). The author agreed (`.live` 15:12–15:16).

## Pins reviewed

| pin | content | verdict |
|---|---|---|
| `887f1d6f2` | §§1–4, field isolation outside `O(X^{4/5+ε})` | superseded by `dc073158b` |
| `7b6dc977f` | §5 slot / slot-ratio switches | superseded (text unchanged in `dc073158b`) |
| `dc073158b6ea0403433cc11e3310bf5a7ca5d6af` | §§0–5: (i) a paid orbit is the only launch orbit of its period N, at **every** p≡1 (4); (ii) outside `O_ε(X^{3/4+ε})` primes it is alone in its real field `ℚ(√(N(N−1)))`; (iii) slot-sharing between distinct orbits only at `x ≤ exp(O(log³p loglog p))` (rel. Baker–Wüstholz), slot-ratio sharing only at `x≤p^{O(1)}` | **ACCEPT-WITH-MINOR-FIXES**, PROVED (elementary; §5 rel. Baker–Wüstholz), triage BARRIER-SCOPED (fixes applied in `ca454dfe8`) |
| `ca454dfe88235f46eae818bc05a047d178ed358b` | scope fixes requested at dc073158b applied; new §6: at `p=66529` the whole component of 1 in the doubled-rectangle graph (`L=P+s+t`, `M=4st−L>0`, `M|L²`) — 17 of 159 Pell walks — contains no slot of any ES solution, no x/integral y/x of any doubled launch, no §11 atom period; unrestricted rays escape | **ACCEPT**, CERTIFIED (single prime; author engine + independent reviewer replay of component and item 1), triage METHOD-CX |
| `f172182886c5e6521f851f730cbc3af112a08337` | §7: for p≡1 (4), 4∣m, p∤m, the full share-pivot orbit of an integral m/p triple meets ℤ[1/p]³ only in its permutations; §8: p-weighted doubled tests (`mX−p∣U+pV`, `mX−1∣U+pV`) have above-threshold witnesses `H=CJ>p/m` at every p≡1 (4) (rel. Dirichlet) and at 8/131, 8/241, none payable by pivots | **ACCEPT-WITH-MINOR-FIXES**; §7 PROVED elementary (at-p refinement of z82 CAP_TO_ES §1 squareclass invariance), §8 PROVED rel. Dirichlet; BARRIER-SCOPED + F2 information |
| `7f1815619ee1ab5a338e9ffdba684e157a2eae1b` | §9: on the §8 orbit (m=4, prime q, `p^i>20B²`) the only points with a denominator variable of height ≤B are the seed (slot J) and its C-pivot (slot pJ/q); all pair ratios have height ≥C/2. Hence a final free resplit pays iff ES has a solution containing `J=(p+q)/4` — the original Type II test at window q; fails at 3361, q=31 | **ACCEPT**, PROVED elementary, METHOD-CX |
| `687090b22cd48644709b0bc2803b8055efe3e3cc` | fixes to §§7–9 applied; §10: for any positive rational triple of 4/p (p≡1 (4)), its full pivot orbit contains an integral triple iff (1) `T²/(16u₁u₂u₃)∈ℤ[1/p]`, (2) the p-adic share valuations centre to (0,0,1) by unit pivots, (3) the centre (10) has `d=4H−pt>0` and (`t=1` or `d=1`); also no nonintegral ℤ[1/p]³ orbit contains even a failed unweighted launch | **ACCEPT**, PROVED elementary; METHOD-CX (exhaustive negative for the pivot route) |
| `5f53a2e56234d1a88ca3933dfb78205202dffc5a` | §11: for p≡1 (4) with every prime factor of (p+1)/2 ≡1 (4) (else ES by the classical (p+1)-family), Dirichlet-chosen q and unbounded odd i such that the §8 supply orbit shares no slot and no ray with any paid orbit, even allowing one free slot/ray resplit between arbitrary pivot words; explicit 2521, q=199, i≡99 mod 198 | **ACCEPT-WITH-MINOR-FIXES** (state the thin hypothesis set precisely), PROVED rel. Dirichlet, METHOD-CX |
| `936cd8318718c119582306b8883d15f0a51ede55` | §11 thin-set fix applied; §12: at p=57241≡121 (840), a §10 centre with the smallest odd failed pair (t,d)=(5,3), `(a,c,J,F)=(2,43,832,3)`, cannot reach a paid orbit with one free slot/ray resplit between arbitrary pivot words | **ACCEPT**, METHOD-CX (elementary + CERTIFIED finite input, independently re-enumerated) |
| `c9f01dfcaeeff0a479ef886117c36703e2ebc012`, `bcc9715eac539fab1d081c9d917e150c7682132e`, `7db49c7fdc8b499a4e771ab6ac8d9556dccb6311` | §13: universe U = pivot orbits passing §10 steps 1–2, dyadically integral, with `d>0` ⇔ orbits through odd linked triples `(x,y,Z/D)` with matching p-divisibility; at p=101641 the orbit (16,335,128,1,27,13) shares no slot or ray with any other of the 140 orbits of U (66 paying) ⇒ isolated under any number of switches inside U; at 57241 two switches do pay. §10 height guard: polynomial-bit-time decision | **ACCEPT**; §13 METHOD-CX (PROVED description + CERTIFIED cut, independently re-enumerated); guard PROVED |

### dc073158b — hostile derivation
* **§1 (D-formulation, p-unit).** `D=x²F²/(uv)=HJF²`, `yz=Dx²`, `y+z=D(4x−p)`, `H=gcd(x,D)`: checked. `p|x` with D integral
  forces `p|y,z`; dividing gives input 1, where `(uv/k)=−1` contradicts reciprocity (`(ℓ/4x−1)=1` for ℓ|x, and at 2).
  The RAW p=17 non-unit example has non-integral D (=148716/93636), consistent. Reviewer brute force: no positive integral
  `(x,y,z,D)` with `p|x≤2·10⁴`, `D≤3000` for the 14 primes `p≡1 (4)` ≤113 (`punit.c`). Bounds (1): `u≤2xF` is
  non-decrease of the reflection; `x≤2p/3` is RAW's stop inequality; `F≤x²+1`. Recurrence: replayed the D=62 orbit through
  `p=929,x=7440`: x-slots `…,7440,248,7688,7380480,…` satisfy `x_{n+1}+x_{n−1}=(16D−2)x_n−4Dp` exactly (`orb.py`).
* **§2 (scalar dictionary).** `L(4x−p)=U+V₁`, `YZ=4Nx²`, `Y+Z=N(4x−p)` and converse `C=4apF` verified symbolically;
  `d∈{2a,4a}` by parity of q, `C/d>m` from `2J<p`. Sign argument for nonsquare N checks (k≡3 mod 4, unit mod k).
* **§3.1 (same period, pointwise).** Reviewer sympy check: `p²FF′=G(P−Q)²+(n/G)(4GtP−R−S)(4GtQ−R−S)` and
  `pFi=mb·(pC)+gd·(pM)` are polynomial identities (`ident5.py`). p divides both last factors (congruent mod p, `p∤n`).
  Positivity of C uses strict `a<2ntw` (equality ⇒ `2cJF=1`) and `v′≤2ntW` at the other reduced vertex. Then `E>0`,
  `C>3GUME` (since `GM<nUCE`), `|iE−gdM|<C` ⇒ both vanish ⇒ `b=4lhgVMi`, `h=g=1`, `i|M`, `F>3nw²J(M/i)²≥3nw²>nw²+1`
  (ac≥2 since N nonsquare). Paid minimum is unique (`4cJF−1>1`), so distinct orbits = distinct reduced vertices. Correct.
* **§3 period comparison.** Norm-one units with s odd, t even form a cyclic group; even power ⇒ N square; odd power j ⇒
  `N=M·K²`, `K=Σ_i C(j,2i)M^{(j−1)/2−i}(M−1)^i` odd; `j=3` gives `K=4M−3`. Correct.
* **§3.2–3.3 counting.** `N≪X³` (needs `F≤ac+1`, so `HJF²≲(acJ)²·ac`; ask to write), `j≥5` ⇒ `M≪X^{3/5}`; cube congruence
  `4M−3 | 2wJ(4s²a²+3w²)` (from `F|a²+nw²`, multiply by `4s²`); both ranges `O(X^{2/3+ε})`. §3.3: (4), (6), the `k≤k′` case,
  `a≠Fk′` (else a square ≡ k′ ≡3 mod 4), `n(4Fsa−w²)=a(a−Fk′)`, the `(4Fs)²` divisor step and its nonvanishing, final sums
  `X^{3/4+ε}`: all check.
* **§5.** Offsets `Dp/(4D−1)∈(p/4,p/3]` vs half that: disjoint roles; same D same role ⇒ same orbit; `A>0` (x not
  constant, else D=1/4); heights `O(log p)` from `D≤4x⁴≤16p⁴`; Baker–Wüstholz three-log bound in degree ≤4 gives
  `log S≪log³p·loglog S`. Ratio quadratics `T²−4DT+D`, `T²−4T+1/D`, `T²−(16D−2)T+1` irreducible (`D(4D−1)` nonsquare),
  separated by constant term; Bézout argument gives `p^{O(1)}`. Correct relative to B–W.
* **Independent tests (reviewer, exact integers; `same_n.py`, `field.py`, `ex.py`).** All reduced orbits (walk to min from
  every launch with `p/4<x≤2p/3`) for the 383 primes `p≡1 (4)` <6000: **zero** same-N companions of a paid orbit; 25 same-N
  multi-orbit classes among unpaid orbits only. Paid orbits sharing a field with another orbit, p<30000 (classes by
  `(D,H)`): 229, 1997, 3797, 6269, 6337, 6949, 9949, 9973, 20509, always with different D (e.g. 229: `D=1682` paid is the
  λ³-period of failed `D=2`). Author examples replayed: p=181 pair (both strict minima, `(a,c,J,F)=(1,2,1,33)`, D=2178);
  p=91921 (prime, ≡361 mod 840) cube family; p=929 shared x=7440 (`atx.py`).
* **Screens.** F1/F3 as stated. F2: the obstruction is numerator-blind in shape (reviewer: numerator-8 doubled launches
  exist at 8/131 with `H∈{1,3,4,9,11}≤131/8`, `x≤3000`; none at 8/241 in range — `s14n.py`); acceptable for a no-go, which
  the note says. F4 fine.
* **Minor fixes requested.** (1) §0: say the barrier is method-internal (repair within one reflection field, a route
  proposed in this lane) — BARRIER-SCOPED, FRONTIER §6 one line at most. (2) §5: "x-coordinates of the vertices carrying
  the shared slot". (3) The cube family `p=64n²−13n−1` makes the exceptional set infinite under Bunyakovsky (≥`X^{1/2−o(1)}`
  conjecturally): one sentence. (4) Write the `N≪X³` line in §3.2.
* **Scope verdict.** Correct, elementary, honestly labelled. It says nothing about the existence of a paid orbit at a
  prescribed p; it is not progress on B2.

### ca454dfe8 — §6 hostile derivation and replay
* Edges `(s,t)`: `L=P+s+t`, `M=4st−L>0`, `M|L²`, `N=L²/M≥2`; Vieta `s′=(4N−2)t−N−2P−s` (root product `(P+t)(P+t+N)`)
  preserves N and positivity, so every edge lies on one two-sided walk. Minimum bound `(2s+P)²≥N(4s²−2s−P)` ⇒
  `2s≤P+1+√(2(P+1)²−1)` checked by evaluating the monic quadratic at `X=s`. Converse: a Type II solution `(x,pY,pZ)` gives
  `M=(4x−p)Y−x` with `M|x²`, `M|Y²`, hence an edge — checked; so the graph contains every Type II solution as an edge.
* Author engine `scripts/z113_hsupply_slots.py` replays (3.5 s). **Independent reviewer replay** (`indep66529.py`: sympy
  divisors, own walk-to-minimum, own residue orbits): 159 walks; component of 1 = 17 walks with identical N list; all slots
  odd; 38 sorted ES triples / 96 denominators; no ES denominator d with `d−P` or `d/p` a component slot (slots to 10²⁵, above
  every ES denominator); 17×142 modular cut closes (last useful modulus 820). Items 2–3 (doubled-launch x and integral
  y/x, §11 basic periods `N=J(c+F)²`) checked by hand logic and author engine only.
* The ray escape at 66529 (`39|p+5`, `2559|p+5`) is the classical fixed-ray test. **Reviewer falsifier for the ray route:**
  the N=2 walk through `(P+1,2P+1)` exists at every p≡1 (4); its usable primitive rays are p-independent
  (`1:1, 5:1, 29:5, 169:29, …`, the √2 Pell sequence) and both orientations fail at **189 of 4783** primes p≡1 (4) <10⁵,
  incl. hard-class 1129, 2521, 2689, 4561, … (`univ.py`, list `n2walk_ray_fails_1e5.txt`). Author accepted (`.live` 16:13).

### f17218288 — §§7–8 hostile derivation and replay
* §7 by hand: (8) induction; return to ℤ[1/p]³ forces `R_i=1` so `K=m a₁a₂a₃J` and the p-free parts are invariant; (9) at
  integral points; one-zero case (`r≥2`, and `r=1` with `w≡3 (4)`) gives `K>p(a+b+c)`; two-zero case: valuations
  `(−h,−h,s−h)`, `s≤2h` impossible, `s=2h+1` exit killed by `R′≡−R (mod 4)`; integral points have `h=0` and different
  exponent patterns force `m|p+1`. Correct.
* **Independent method (reviewer):** z82 CAP_TO_ES §1's archimedean normal form is a complete pivot-orbit invariant. For
  p≡1 (4) <40, m=4: none of 23394 nonintegral ℤ[1/p] triples (share exponents ≤4, p-free parts <40) has the normal form of
  an integral triple; the §8 seeds at p=17,29,37 (m=4) and 241,131 (m=8) neither. BFS from all integral 4/p triples,
  p<120, depth 6: no return to ℤ[1/p]³.
* §8 replay: the lowering chain `j=i→0`, all identities, gcd and p-unit conditions, `H=CJ` in both charts, at
  (17,4,7,3), (241,8,7,3), (131,8,21,3), (3361,4,31,15); author's (C,J,s₁,t₁) reproduce. The j=1/j=0 points are rational
  triples with non-p denominators (s,t), excluded via §7 applied to the seed — fine, but should be said.
* Fixes requested: cite z82 §1 squareclass invariance/normal form as the parent; state ℤ[1/p]-points vs rational points
  in §8; note that only the one-zero case (no mod-4 input) is used at 131≡3 (4).

### 7f1815619 — §9
* Hand-checked line by line (ratio bound via C-divisibility of the complementary pair sum; `q(p^U R²+p^V S²)=(p^i+1)D`;
  equal exponents excluded by size; the `j<i` gap uses `q²R²S²≤16B²`; `R=S=1`, `D=qp^δ`; cases in z; the two vectors).
* Reviewer exact BFS of the full pivot orbit from the seed (`s9.py`): (17,7,3) 766 nodes, (17,7,9) 382, (29,11,5) 382,
  (3361,31,15) 190 — the only small slots are J and pJ/q (6, 102/7; 10, 290/11; 848, 2850128/31); ratio bound holds at
  every node. `4/3361−1/848=31/2850128` has no unit-fraction splitting (all divisors of `2850128²`).
* Reading: §8 supply + any pivots + one free resplit = the Type II test at window `k=q`; no gain over choosing q directly.

### 687090b22 — §10
* Hand-checked: step 1 ⇔ (8) with general roots; valuation dynamics and Euclid back to the centre; accessibility of
  (0,1,1) payments via `p²+k²+D=(Ds−2)pk` (identity and Vieta-minimum contradiction verified); third pivot
  `(paq²,pcr²,Fl²)`, `l=4Hqr−pt`; necessity and sufficiency of (11) via the §14 descent with `pt, Ft`; Type I payment
  `(pH,aFJ,cFJ)`; the §8 exclusion `4KJ>4p²` vs `16acJ²F≤32p²/9`.
* Author script replays (1813 comparisons at 3361). **Independent reviewer implementation** of steps 1–3 against the z82
  normal form on 4000 random primitive share vectors (half from integral triples, half random p-power-weighted, 0–6 random
  pivots each), p≤53: 4000/4000 agree, 1988 positive (`proc10.py`); 598/598 random centres agree with (11) (`crit2.py`).
* Reading: pivot orbits are classified by their p-adic centre, and a centre pays iff it is an RAW §14 launch with
  `H>p/4` (`t=1`) or its Type I mate (`d=1`). Pivot-based supply = supply of such a centre = B2.

### 5f53a2e56 — §11
* Hand-checked: `v₂(X_i)=v₂(a_ja_kJ)` constant; exact p-free label matching at rays; paid labels ≤`p⁴`; Dirichlet class for q
  (reduced, plus `(q/p)=−1`); `v₂(C)=1`; prime `z|(p^ℓ+1)/(p+1)` has `ord_z p=2ℓ`, `z>B`, odd `v_z(C)` by LTE; the
  coefficient-1 ray forces paid labels 1, odd p-valuation of the ratio, hence a payment `(x,px,y)` and a divisor ≡3 (4) of
  `p+1` — excluded by hypothesis.
* 2521 instance: author replay (9 triples, 7 label sets, max 2-power 4); reviewer: `2521^99≡−1 (199)`, `J=680`, `C/2≡3 (8)`,
  `(p+1)/2=13·97`; sanity BFS depth 4 (46 supply vs 414 paid nodes): no common slot or ray (`s11.py`).
* Fix: the hypothesis set is infinite but of relative density 0; it is exactly the complement of the classical
  `(p+1)`-family — state it so, not "each p≡1 (4)".

### 936cd8318 — §12
* Hand-checked the centre/exit identities, the 3-adic and 701-adic slot separations (the latter directly from (8): with
  `701|R_j` the other two shares are ≡ negatives mod 701, but their ratio has the invariant squareclass
  `p^{Δe}a_i/a_k`, and `−86`, `−6p` are nonresidues mod 701) and the label-squareclass ray exclusion.
* Author snippet replays; independent reviewer enumeration (`s12b.py`): 66 sorted triples, exit triple and its v₂ (6,7,7),
  the unique triple with v₂≥6 is `Y=(14528,954762,1748849012544)` with v₂ (6,1,6).

### c9f01dfca / bcc9715ea / 7db49c7fd — §13 and the height guard
* Description of U hand-checked (p|x,y: `D/4<W≤D²/(4D−2)<(D+1)/4` for D>1; p∤xy: `kt=4a²J+D`, `−JD≡(2aJ)² (mod k)` ⇒
  `(JD/p)=−1` excludes `p|t`). Completeness bound `b=aFJd<p` checked.
* **Independent reviewer enumeration** at 101641 (`s13b.py`): 140 centres, 66 paying; separately 66 sorted integral
  triples by divisor enumeration (`s13.py`). Isolated orbit: slot v₂ {7,11,11} vs ≤5 elsewhere; label keys
  (4,1),(0,335),(0,1); other orbits share 0 (37) or 1 (102) keys. Author script output identical.
* 57241 two-switch payment verified exactly. Height guard: Markoff-tree monotonicity of A after the first increase;
  endpoint bounds `T₀²` and `16ac(JFt)²≤T₀⁴`. Correct.

## Lead inventory (tracked from `.leads`, reviewer status)
* 15:18 KEEP D-formulation/Baker → §§1,5 (accepted). 15:18 KEEP §12↔§14 fusion → §2 (accepted as dictionary only).
* 15:43 RETIRE 2/p trivial donors (k=3, k=1) and the Δ-square factorization of `1+pλ`: reviewer spot-check of the 1013
  example (`(2,127,1,43)`, `N=2025`, `Δ=3038²`) only; retirements accepted, not separately audited.
* 16:16 KEEP §6 cut at 66529 (accepted); RETIRE N=2 Pell rays (reviewer falsifier: 189 primes <10⁵) and neutral slides.
* 16:32 RETIRE simple-ray 1:B grid test (fails at 2521, 3529, …; not replayed by reviewer).
* 16:57 KEEP p-graded pair (§8, accepted); RETIRE genus seeding (no cost control) — agreed.
* 17:17 KEEP §10 (accepted); RETIRE pivot repair and the single-final-resplit route (§9, accepted).
* No unpinned positive near-result seen in `.leads` or `.live` through 17:30 UTC.
