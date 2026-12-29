# REVIEW_SWAP_OPUSC — independent hostile review of `notes/z128/SWAP.md` at 6fef52d9a

Reviewer: Opus (Claude), cross-lab hostile review of Astra work. Scope: the whole note (§0, §§1–4, thin variant, Limit),
read from `git show 6fef52d9a:notes/z128/SWAP.md`. The diff `c3be36390..6fef52d9a` touches only this note: no scripts and
no data to audit. REVERSE §4 and LIT_SCOUT §2 were read only where SWAP cites them. RETUNE and REMDESC were not re-audited.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. The required fixes concern framing
and scope. The headline "power drop" comes entirely from the size of the level. It is not a consequence of the payment,
and in level-normalized terms it is a regression (R1). **No ES claim** is made by the note or by this review. Triage
**NULL** is agreed. STATUS delta none is agreed.

## 1. Line-by-line checks (by hand)

**§1 setup.** The criterion is right. With `Gu|x` and `v=x/(Gu)`: Type II has `4Gu(u+v)=4Gu²+p+k`. Type I has
`4Gu(pu+v)≡p(1+4Gu²) (mod k)`. The divisor pairs (u,v) and (pu,v) of px give `k/(px)=1/y+1/z` by the standard two-divisor
identity. Debt 1 is the same as full payment. Compact states: in II, `k|x/G+u²` follows from `4G(x/G+u²)=p+k+4Gu²` and
`(4G,k)=1`. That gives `0≤e<u`, and `u<v₀` needs `Gu²+Guk=o(x)`. This holds for the old state (`≈p^.14`, `p^.21`) and the
new ones (`≤(PWk)²≈p^.28`). The paragraph is correct but not used by the theorem.

**§2 guard.**
* Hard classes are squares mod 840 with p≡1 (8), so ℓ≥11. GRH/Ankeny gives ℓ≪L².
* `t≡−1/p (24ℓ)` and p≡1 (24) give t≡23 (24), so t≡3 (4) and 6|M.
* `(ℓ/t)=(t/ℓ)(−1/ℓ)=(−1/ℓ)(p/ℓ)(−1/ℓ)=−1`, so `(−ℓ/t)=1`. ✓
* The GRH count for f is correct. All seven nontrivial products of `(−1/·),(ℓ/·),(p/·)` are nonprincipal. The error is
  `√X log²(qX)≈L⁶` against `X/8=L⁸/8`. The conditions exclude f∈{3,ℓ,t}.
* `x₀=ℓZ` is the identity `ℓ(M+W²)/t=(pt+1+4ℓW²)/(4t)`. Integrality: `4ℓ(M+W²)≡1+4ℓW²≡0 (t)`.
* Exactly one lift of the root class mod t is bad mod t², because W is a t-unit.
* Z is odd (M even, W odd). Z is a unit at t (lift deleted) and at f (`x₀≡p/4`). Also Z≡2 (mod 3).
* (W,Z)=1 follows from (W,M)=1 and W being a t-unit.

**Guard exhaustion.**
* Any `G|x₀`, `d|x₀/G` has `Gd|x₀=ℓZ`. With Z p^c-rough and ℓ∤Z, `Gd≤p^c` forces `Gd∈{1,ℓ}`. This covers nonsquarefree G,
  since ℓ²∤x₀.
* II: `−p/G` is a nonresidue at f|k₀ for G=1 and for G=ℓ, and f∤u is forced. ✓
* I with G=1 dies at a 3 mod 4 prime of k₀. ✓
* I with G=ℓ: d|Z, so d=1, and `u≥√((k₀−1)/(4ℓ))≍W/√t`. ✓
* The bound holds for every u, not only the least one. ✓

**§3 discrepancy.**
* H/N exponent: `log H/log N=.93/.07+O(ρ)+o(1)=13.2857…` ✓.
* Twelve A-processes. The 12-fold differenced phase has `g''=∫…∫f^{(14)}`, of constant sign, so
  `|g''|≍∏rᵢ·HN^{−14}∈[N^{−.72},N^{−.58}]⊂[N^{−.8},N^{−.5}]`. ✓ For fixed shifts the ratio over the range is O(2^{15}).
* The second-derivative test gives `≪N^{−.25}+N^{−.64}`, within the claimed `O(N^{−.2})`.
* Unwinding gives `N^{−.01/4096}≈p^{−1.7·10⁻⁷}`, far below `p^{−10ρ}=p^{−10⁻⁹}`, even after the Erdős–Turán factor L. ✓
* The moduli are within the claimed ranges: `m=Ja`, `Jl≤p^{2ρ}`, `b≤p^ρ tf`.

**§3 sieve.**
* The count is at most one V per W, since `K/(4PW)<1`.
* Koksma per class: the constant shift `−v₀/b` is fixed because W is fixed mod b|a. ✓
* `β_l` formula ✓, `h_l≤3` ✓, `h₃=1` (3|M) ✓, `β₃=5/9<1` ✓. Primes of B: k is automatically a unit there, so `β_l=h_l/l`.
  ✓
* t and f are handled by inclusion–exclusion on V. ✓
* Remainder: `Σ_{d≤D}#classes·err≤D²·err=p^{2ρ}(Yp^{−10ρ}+K/(PY))=o(K/(PJL¹⁰))`. ✓ (The per-class error is actually smaller
  by the factor 1/(Ja), so this is conservative.)
* The fundamental lemma has dimension ≤4 and `s=ρ/c→` large for small absolute c. ✓
* The deletions for `(W,M)=1` are of negligible size, in both regimes of l. ✓

**§4 rank.**
* `(ℓ/k)=(k/ℓ)(−1/ℓ)=(−p/ℓ)(−1/ℓ)=−1` ✓, so h≠k.
* s=min(h,k/h) lies in `(p^c,√(2K)]`. This also covers non-squarefree k: h is squarefree, so h=k forces k squarefree and
  contradicts `(ℓ/k)=−1`. Both h and k/h exceed 1 and are p^c-rough.
* `(b/(k/h))=(b/k)=(p/b)` via k≡3 (4) and k≡−p (b). ✓
* Half the residues mod each b, so `2φ(B)/2ⁿ` classes. The dyadic sum works because each dyadic range `≥p^c≫B`, and the
  `+1` is absorbed since `4Ps≤K`.
* Bad multiplicity is `O_c(1)` rough divisors W|x. ✓

**§4 construction.**
* (W,k)=1 since a common prime would divide p.
* P is a unit mod k.
* Hensel works at odd prime powers of k.
* `d=(PW/G)(r,V)`, `Gd=PW(r,V)`, debt `r/(r,V)<k/2`. W|d and ℓW|Gd. ✓
* Distinctness: W↦k is a function (unique V), and W↦k₀ is injective. ✓

**Thin variant.**
* `Σ1/B≈(.9 log L)ⁿ/n!=L^{−O(1)}` for fixed C₁ (Stirling). Primes t,f in the window cost O(1).
* Second moment with p^.04 blocks: ≤25 primes >p^.04, ≤51 blocks, so `τ(m)²≪max τ(d)^{102}`. The tail term is
  `p^{.04+o(1)}≪K≈p^{.07}`. ✓ (Shiu's theorem gives the same bound directly.)
* Discarding gives `K/L^{C₂+2}` lost incidences, then `≫K/L^{2C₂+C₃+2}` distinct k.
* 4W|p+k with K<W gives k↦W injective across B. ✓

**Quantifier order.** The order ρ → c (sieve level) → C₁ is consistent. C₁ depends only on the log-power of J, and
`2ⁿ=L^{C₁log2}` beats the c-dependent constant of (3) eventually. ✓

## 2. Debate and challenge (substance)

**R1 (main point: the drop is a level-size effect, not a payment effect).**
* At any level k where −T/G is a square, the least root r<k/2 already has debt ≤r<k/2, whatever the credit.
* So "new debt < k/2 < K = Y p^{−ρ}" is just "the new level is p^ρ smaller than the old debt". Nothing in the payment
  contributes to it.
* In level-normalized terms the move goes backwards. The old guarded minimum is ≍√k₀/polylog (exponent 1/2 in its level).
  The new bound is only the generic <k/2 (exponent 1).
* The genuine content is threefold:
  * the guard (§2);
  * the joint existence of short levels with `4ℓBW|p+k` and rough W, Z, k (§3);
  * sign spanning (§4).
* §0 "Result" and the theorem's last bullet ("smaller by at least a factor p^{ρ/2} … not just smaller than a deliberately
  expensive representative") are literally true, but a reader can take them to mean progress.

**R2 (comparison across credit regimes).**
* The old minimum ranges only over credit ≤p^c. The new state has credit PW(r,V) ≥ Y ≫ p^c, which lies outside the
  compared class.
* Scope says "no guard against larger initial credits", and Limit says credit rises. But the §0 Result line should itself
  state that the new credit is ≥W>Y.

**R3 (what "pays W" means).**
* The new x is divisible by ℓBW by construction (`k=4PWV−p`), and that is the only link between the two levels.
* The old root W lives at k₀, and W re-enters only as a divisor of the new x. No root, class or primary is transported.
  §0 Scope says this ("not a graph edge").
* The word SWAP is fair. "Pays the first lift's entire price" is fair at the level of divisibility only.

**R4 (could the drop be made larger trivially?).** Taking K smaller is limited only by the discrepancy saving: one needs
`Yp^{−10ρ}≪K/P`. So the "fixed power" is an artifact of the van der Corput exponent, not a structural gain. This is
consistent with R1.

No falsifier triggers. F1: at odd squares neither ℓ nor f exists. F2, F3, F4: the claims in the screen table are accurate.

## 3. Required fixes (by location)

1. **§0 Result / §1 Theorem, last bullet:** add one sentence. The bound `debt<k/2` is the generic least-root bound at any
   sign-solvable level. The drop is the ratio of the old guarded debt to the new level size and owes nothing to the
   payment. Normalized by level, the new state is no better (R1).
2. **§0 Result:** state inline that the new credit is ≥W>Y, outside the `≤p^c` class of the compared minimum (R2).
3. **§0 Label:** add Stirling (thin variant), as REVERSE does. Optionally note that Linnik is unconditional and that GRH
   enters through ℓ≪L² and through the choice of f.

Optional:
* (a) §4, "h≠k": add "(h squarefree, so this also covers non-squarefree k)".
* (b) Thin variant: cite Shiu (1980) as an alternative to the block argument.
* (c) §1: say that the compact-state paragraph is not used by the theorem.

## 4. Independent replay (toy scale; algebra and identities only)

Scratch: `mktemp -d` under `/tmp/swaprev`. Pure Python via `uv run --offline --no-project`, with `ulimit -v 1000000` and
`timeout 88`. Each run took under 8 s.

* **Guard run.** 266 random hard-class primes `p≈10¹¹–10¹²` (p mod 840 ∈ {1,121,169,289,361,529}).
  * Computed ℓ, t, f, J and the W class as in §2. Asserted `t≡3 (4)`, `(−ℓ/t)=1`, `6|M`.
  * Took Y=20000 and roughness 200 in place of p^c, giving 207 old levels.
  * For each identity, asserted `k₀≡3 (4)`, `x₀=ℓZ`, `(W,Z)=1`, and Z a unit at 2, t, f, with f|k₀.
  * For 182 levels, brute-forced every G≤200 with G|x₀, both T, and all u≤W. The only state with credit ≤200 was
    T=1, G=ℓ, d=1, u=W, meeting `u≥√((k₀−1)/(4ℓ))`.
* **Construction run.** 4905 primes. The W class used roughness 40, and B had 2 primes from 37 upward.
  * The interval was enlarged to K=40PW. This violates K<W, deliberately, to get hits; distinctness was therefore not
    tested.
  * k was 30-rough, giving 3199 new levels. Each one satisfied `(ℓ/k)=−1`, `x=PWV`, and (W,k)=(P,k)=1.
  * 2613 levels spanned. For both T, the constructed u (Tonelli, Hensel and CRT, least r<k/2) satisfied the following:
    `k|T+4Gu²`, `G|x`, `d=(PW/G)(r,V)`, `W|d`, `ℓW|Gd`, debt `<k/2`.
  * 586 levels failed to span, as expected with only 3 letters. All 684 annihilating h had h≠k and
    `(b/(k/h))=(p/b)` for every b|B.
* **Not checked:**
  * any asymptotic count, numerically;
  * the fundamental-lemma constants, or the vdC iteration beyond the exponent bookkeeping above;
  * the GRH f-bound, numerically;
  * REVERSE, RETUNE and REMDESC themselves;
  * Lean;
  * priority.
* The script (hash `3bbf25e0c2557467`) was not committed, per the one-file instruction. It is reconstructible from this
  section.
