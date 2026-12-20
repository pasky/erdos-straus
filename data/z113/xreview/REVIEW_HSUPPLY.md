# z113 HSUPPLY — live cross-lab hostile review (RHSUPPLY, Claude Opus)

Status: IN PROGRESS (live); last author pin reviewed `ca454dfe8`. Author branch `side-agent/z113-hsupply` (worktree `…-agent-worktree-0025`); base `8d6d77ed1`.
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

## Lead inventory (tracked from `.leads`)
* 15:18 KEEP D-formulation/Baker: became §§1,5 (accepted).
* 15:18 KEEP §12↔§14 fusion: became §2 (accepted as a dictionary only; reviewer flagged re-encoding risk).
* 15:43 RETIRE 2/p trivial donors (k=3, k=1); RETIRE Δ-square factorization of `1+pλ` — not yet audited by reviewer.
