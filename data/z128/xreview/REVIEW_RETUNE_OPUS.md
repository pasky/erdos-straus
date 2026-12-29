# Hostile cross-lab review: z128 RETUNE (`notes/z128/RETUNE.md` at 75851eccb)

Reviewer: Claude Opus (side agent z128-rretune). Author: Astra. Object: `git show 75851eccb:notes/z128/RETUNE.md`.
`git diff 752b47eba..75851eccb` touches only that note (124 lines). It adds no scripts or data, so the lane has nothing to
replay. The checks below are my own.

**Verdict: ACCEPT-WITH-FIXES.** I find no mathematical error in §§1–3. The supply (§2), the guard (§3), the lift sieve
(6), the scale bookkeeping and the retention variant all check line by line with the stated constants. The fixes are
about form and overreading: §0 wording, two implicit constant chains, and a scope note for §4. **Triage NULL confirmed.**
There is no CLAIMED proof, no major flaw and no service issue.

## 1. Coverage

**Hand-checked line by line:**
* identity (2) and its integrality (`Q′≡3 mod 4`, `(k,Gd)=1`), reducedness of `h²`, and Type II at `h=1`;
* (5) ⇒ `k≡3 (4)`, `FD|x`, `(x/(FD),2m)=1`, reduced class, `x` odd for odd D;
* reciprocity `(b/k)=(−k/b)=(p/b)` for `k≡3 (4)`; Mordell classes ⇒ `(2/p)=(3/p)=(5/p)=(7/p)=1`, so `ℓ≥11`;
* case 1: the sign algebra, all size chains and distinctness;
* case 2: the Burgess–Vinogradov mass, the `2^{−J}` Brun–Titchmarsh discard, the column/pool pigeonhole, the parity
  `(−p/k)=1`, `t<ℓ`, and the count `≫T/L²`;
* §3: the discard count, the Bonferroni lift, `d=D` exactly, heights, (3) and the endpoint;
* scales: `T_0≤p^{3ε/8}`, `n≥1`, `n≫L/W`, the fresh-prime budget `2n log 2W<W/2` and `2n+3<π(2W)−π(W)`;
* §3 retention (`v_i≡v_*`, `gcd(P,x_i/G)=D_i`, `v_{i'}≤v_i/B`);
* the floor construction in §1;
* the §4 equivalence `k′≡−p (4Gu) ⇔ Q≡−1 (4Gu)` and the release-D algebra.

**Replayed** (scratch `mktemp -d`, uv, `ulimit -v 2e6`, each run <60 s, one process; the scripts are not committed):
* (2), integrality and reducedness on 300 random instances of (1) with `p∈[10⁹,10¹⁰]` in the Mordell classes;
* `(G/k)=(p/G)` on 691 (p,k,G) triples, and the F1 square obstruction `(G/k)=1≠(−N/k)` at odd squares N;
* the case-1 construction end to end on 15 primes `p~10¹⁷–10¹⁸` with `ℓ≤60`: q with signs (−,+), s with (+,−), Linnik t
  found by search, G|F located, lift (6); asserts `d=D`, `h=mv`, `(h,x)=1`, small-prime part of h = m, and the floor
  construction;
* case-2 sign logic on 200 toy instances: (q/p)=−1, (b/q)=−1, three column pools, majority-sign pair, t in the AP with
  (t/p)=1. Asserts `(−p/k)=1` and that the unique G matching at q,s₁,s₂ also matches at t;
* 10 three-stage online chains at `p~10²¹`: `D_{i+1}=D_i m_i`, `k_{i+1}≡k_i mod 4qFD_i`, `r_i` absent from `h_{i+1}`,
  `F D_i r_i | x_{i+1}`;
* μ_Z brute force at 15 tiny levels, a definition sanity check only. Typically `μ_Z≈k/O(1)–k/200` or ∞.

**Not checked:**
* asymptotic sizes numerically: the Burgess range and the real size of `ℓ>B^A` cannot be reached at toy p;
* the prior-art claims about BANK §§6,8, REMDESC, WILD2 and CAP_ZERO §3 (not re-read);
* novelty against those notes;
* effectivity beyond the note's own disclaimer.

## 2. Substance: what the theorem really is (main critique)

1. **The online descent adds no strength beyond a one-scale supply lemma.** At stage i+1 any `D≤B` is admissible (§1
   bullet 1, §4 first sentence). The levels, G and lifts at stage i+1 depend on stage i only through the integer `D_{i+1}`,
   which could be fixed in advance. The "actual factor of the current unpaid cofactor" that gets paid is planted by the
   request `m_i` at stage i. So the theorem equals: (single-level lemma: for every `D,m≤B` and every scale T there is a
   generic level with `d=D` exactly and `μ_Z(k)≥k/B^{4C₀}`) × (choose `T_i=B^{R(n+1−i)}`). The length
   `n≍εL/(RW)` only counts how many factors `B^R` fit below `p^{ε/2}`. Nothing is propagated that could compound. §4 says
   this ("also its weakness"), but §0 and the last paragraph of the preamble ("next input can be chosen after factoring
   the current root") sell it as a feature.
2. **The guard (3) compares costs at different levels.** The inequality `h_{i+1}≤μ_Z(k_i)/B` follows from (a)
   `μ_Z(k)≥qT/B^{3C₀}`, a property of almost all levels in the window (§3 discard), and (b) `k_{i+1}` being chosen
   `B^R` times smaller. It does show that the drop is not obtained by inflating the old lift. It does not measure progress
   toward any ES certificate: the endpoint still has `μ_Z(k_n)≥B` and an unlinked square `h²` with `h>B`. The note's NULL
   triage is right.
3. **The single-level lemma is a modest extension** of LEAST §3: an exactly prescribed paid divisor D, a small-prime
   profile of h, and a guard. The case-2 adaptation from LEAST §2 is new and correct: b runs up to `(log L)²`, and the
   threshold is `ℓ>B^A` instead of `p^κ`. That justifies keeping the note as a recorded NULL/DATA-level lemma, not a
   FRONTIER barrier.
4. **§4 test.** At `w=1`, "`Q″|p+4G′h²`, `Q″≡−1 mod 4G′h`" is precisely a B2 tied-modulus divisor event
   (FRONTIER §3 B2): the modulus contains the solution datum h. With variable `w≤B` it is a B2 event with a cap-B menu.
   The note says "no proof". It should also say that this is B2 and not a new mechanism, and that any TARGET use must
   pass the FRONTIER §4 screens.

## 3. Line-level verification notes (no errors found; implicit steps)

* **§2 case 1, `t≪(8FDm)^H≤B^{C₀/2}`.** This is true only through the case-1 bound `F=35ℓ≤35B^{A}`, which gives
  `8FDm≤280B^{6H+2}` and `t≪B^{6H²+2H+o(1)}≤B^{50H²}`. The theorem's generic `F≤B^{C₀}` would give `B^{H(C₀+2)}≫B^{C₀}`
  and break `k≤qTB^{C₀}` and `t<q`. The note should display the chain.
* **§2 case 1, "q,s exceed the modulus":** `B^{C₀}>280B^{6H+2}` ✓ (C₀=100H²). And `q≤2B^{C₀}≤p^{ε/80}` ✓.
* **§2 case 2:** `8FDm≤280(log L)²B²` and `t≪B^{2H+o(1)}≤B^{4H}<B^{6H}<ℓ≤q` ✓. The pools sit in `(√T,2√T]` with
  `√T≥B^{R/2}>B`, so `s_i∤Dm` ✓. `s_i≠q` follows from the columns ✓. Siegel–Walfisz: modulus `≪(log L)²≤log √T` ✓. The
  Brun–Titchmarsh modulus `M=e^{(1+o(1))(log L)²}<B^{A/2}` ✓. The dyad sum is `O(log(L/AW))=O(log L)` and `J≍(log L)²/log log L`,
  so the discarded mass is `o(1)` ✓. `b≥13` is arbitrary; 11 would also do. Harmless.
* **§3 discard:** `#{(G,d):Gd≤Z}≤Z(1+log Z)` counts all G, not only `G|x`, so it is a superset ✓. Two classes of h mod q, or
  none if q|Gd ✓. `(ω+1)⁴=O(L⁴)` divisors ✓. The total is `T·B^{−C₀}·O(WL⁴)=o(T/L²)` ✓.
* **(3):** this needs `R≥5C₀+1`, since `qT_iB^{2C₀−R}≤qT_iB^{−3C₀−1}`. `R=10C₀` ✓. The endpoint is `qB^{R−3C₀}≥B` ✓.
  Writing the inequality `R≥5C₀+1` out would help readers.
* **(6):** `d=D` uses `(m,F)=(m,x/(FD))=1` and `(v,x)=1` ✓. q never divides `h`, so q never enters `D` ✓.
  `Gd≤B^{C₀+1}≤Z` ✓. `u≤B²·k·e^{O((log L)²)}≤qTB^{2C₀}` uses `e^{O((log L)²)}≤B` ✓.
* **Retention:** `D_n≤(2W)^n≤B` ✓ (`W²≥L log L`). For non-consecutive retained steps the bound still holds, because the
  scale ratio is only larger ✓.

## 4. Required fixes (by location)

1. **§0 Result.** "beats even the old minimum with **bounded credit**" is wrong wording. The credit cap is
   `Z=B^{2C₀}≥exp(200H²√(L log L))`, which is unbounded. Write "with credit ≤ Z=B^{2C₀}".
2. **§0 Result/Scope.** State plainly that the transitions are decoupled. `D_{i+1}` is unconstrained by stage i apart from
   `D_{i+1}≤B`. The paid "actual factors" are planted by the request `m_i`. The theorem is therefore a per-scale supply
   lemma chained along prescribed scales. Delete or soften "can be chosen after factoring the current root" in the
   preamble, or say that it adds no strength.
3. **§2 case 1.** Display `8FDm≤280B^{6H+2}` ⇒ `t≪B^{H(6H+2)}≤B^{C₀/2}`, so that nobody plugs in the theorem's
   `F≤B^{C₀}`.
4. **§3, after (3).** State `R≥5C₀+1` as the inequality that is used.
5. **§4.** Identify the release-D test at `w=1` as a B2 event (FRONTIER §3). Do not list it as a TARGET without the §4
   screens.
6. **§0 Review.** Point to this file. The large-p threshold depends on ε and is ineffective (Siegel–Walfisz); say this
   next to "No effective onset asserted".

Optional: §1 "positive floor construction" needs a pointer to where it is defined (BANK §8 or REMDESC). "Bounded credit" in
§1 (3) commentary: same fix as item 1.

## 5. Labels, scope and falsifiers

* Label **PROVED rel. Burgess, Mertens, BT, QR, PNT, SW, Linnik**: correct. The elementary Bonferroni sieve needs no
  citation. No GRH is used ✓.
* The scope disclaimers (no capped-ES improvement, no funded root, no ES claim) are accurate.
* F1: correct. At odd squares, `(G/k)=(N/G)=1≠(−N/k)`. I replayed this.
* F2–F4: no assertions are made, so there is nothing to falsify.
* Triage NULL and STATUS delta none: agreed. No FRONTIER §6 line is needed. At most a WAVES mention: "single-level
  prescribed-D supply ≤p^{θ+ε}, chained; ends at B2".
