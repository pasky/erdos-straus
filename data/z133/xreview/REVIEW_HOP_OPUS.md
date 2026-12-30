# Hostile cross-lab review of z133 HOP (Opus) — `notes/z133/HOP.md` at `8b49e6278`

Reviewer: Claude Opus (side agent z133-rhop). Object: the 112-line note `notes/z133/HOP.md`, the only file in
`64dabdfcc..8b49e6278` (no scripts or data in that diff). Author lab: GPT/Astra.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof. No major flaw. One real but local gap: the `(H,x₀)=1` and roughness
step in §2.1 when a bank prime divides `p+1`. It is easily repaired and does not affect the guard, transfer or rank
deletion. Triage **NULL** is correct; STATUS delta `none` is correct.

## 1. Coverage (hand-checked line by line)

* **§1 interface.** (1) follows from `k|T+4Gu²` times v together with `4x≡p (k)`, `(k,p)=1`, and `(v,c)=1` because
  `d=(dc,dv)`. The converse holds by multiplying `k|v+αdc²` by `4Gd`. This direction needs no invertibility, which
  matters for the transfer. The reciprocal identity
  `4/p=1/x+1/(phGd)+αc²/(pGvh)` was verified symbolically and with exact `Fraction`s in 264 replays. With c=1 it is
  an ES decomposition (I: `1/(Gvh)`).
* **Opening (2)–(3).** Given `P≡3 (4)`, `t≡2 (4)`, `t²≡−p (P)` and `p≡1 (8)`, we get `p+k≡4 (8)`. Hence H is odd,
  `k≡3 (8)`, `a≡3`, `b≡1 (4)`, `k₀≡3 (4)` and `4|p+k₀`. Both levels are direct (`k₀≈p/(2P)`). The identities
  `p+4H²=(2H−a)(2H+b)`, `4x₀=(2P+1)k₀−b²` and `4x₀=(4P+2)H−b(a−1)` all hold. The root satisfies `H<k₀/2=H+b/2`, and
  H, k, k₀ are strictly increasing in t.
* **Guard (both types, through p^{1/4−ε}).** From `p≡−b² (k₀)`:
  * The congruences are I: `k₀|V−b²Dz²`, II: `k₀|V+Dz²`. The value 0 in I would force `b|V|x₀`.
  * The dichotomy `V≥k₀/2` or `D≥k₀/(2b²z²)` is valid for both signs.
  * In case 1, `FD≤2x₀/k₀≈P`, so `4FD²z²≤p^{1/2−2ε+o(1)}≪k₀`. In I the dividend `1+4FD²z²` is positive and below k₀.
    In II, `4FD²z²−b²` is nonzero (b is odd) and smaller than k₀ in absolute value.
  * In case 2, multiplying by `4FV` and using `4FVD=4x₀≡−b²` gives `4FV²+b⁴z²` and `4FV²−b²z²`. Both are smaller than
    k₀, since `8P³b⁴p^{1−4ε}<p` for large p. The value 0 in II gives `q|FV|x₀` for each prime q of b, a contradiction.
  * The guard uses only `(b,x₀)=1`, b odd and `P,b=p^{o(1)}`. It does **not** use `(H,x₀)=1`.
* **Transfer.** Units: `(P,k)=1` because t is a unit mod P, and x is a unit mod k.
  * The small-G target `−4Gv²/(αp)` follows from `4Gvd=4x≡p`.
  * The sign vector needed is `(−1/q)(α/q)(v/q)(d_out/q)` (small d) or its analogue (small G). A free bank whose
    columns span hits it for every outside choice. Hensel handles prime powers of k.
  * CRT is taken over `k,v,M`, which are pairwise coprime.
  * Bounds: `c≤2kvM` is polylogarithmic. hv is polylogarithmic only in II with small d, as stated: in I, or with
    small G, h is of order p.
  * The credit is `x/v=PH/v`, which contains H.
* **§2 supply.**
  * GRH projection: `(−p/·)ψ` is nonprincipal by ramification at p. The error is `L⁴·L²≪L⁸`. The input is genuinely
    needed for polylogarithmic P, since unconditional least-nonresidue bounds would make P a power of p.
  * `P≡3 (4)` needs m odd. `P≡1 (3)` is essential, because `P≡2 (3)` would forbid all three classes at l=3. The
    note's ν(3)=2 is right.
  * Reciprocity (4) holds: `(r/a)=−(a/r)` since `r≡a≡3 (4)`, and `(r/b)=(b/r)`. Each single vector is nonconstant
    on the bank, and their product is constantly −1, so all three whole-factor choices are nontrivial.
  * a and b are coprime.
* **§2.1.**
  * The sieve classes `P,−P,P+1 mod l` are right, with ν=2 exactly at `l|2P+1`.
  * Lower fundamental lemma: dimension 3, sifting level `s=.1/γ`, remainder `≪U^{.1+o(1)}`.
  * `(b,x₀)=1`: the step `4x₀≡(4P+2)H (b)` is correct, `(H,b)=1` follows from `4PH=p+ab`, and `2P+1<Z`.
  * Divisor gap: progression length `≫U^{.4}`. The harmonic sum over Z-rough w in the gap is `O(η/γ+1/(γ log U))`,
    and η is chosen after γ. The "smaller member `≤U^{1/2−η}`" claim follows because `√(3U)<3U^{1/2}`.
* **§2.2 rank deletion.**
  * A failure gives a squarefree `f|k` with trivial sign. With `s_j=min(f_j,j/f_j)`, relation (6) follows from Jacobi
    multiplicativity, and `s_a=s_b=1` is excluded by (4).
  * Both s lie in `(Z,U^{1/2−η}]` or equal 1, and they are coprime. The progression length is `≫U^{η}` (this uses
    `P≤U^{η/10}`).
  * Upper bound (7): `W(Z′)/W(Z)≍(γ/γ′)³`, with sifting level `≥50`.
  * Class count: after fixing `s mod 4`, (6) and `r≡3 (4)` prescribe `(s/r)`. That leaves `2∏(r−1)/2=2φ(B)/2ⁿ` of the
    `2φ(B)` reduced classes mod 4B. The per-class harmonic weight `O_γ(1/B)` uses `B≤U^{γ/10}` against dyad length
    `≥Z/2`. The other s has total weight `O(1/γ)`.
  * Hence the loss is `O_{γ,η}(2^{−n})` per bank; a union bound over the J banks then works.
  * The order of choices (γ, η, m, C) is consistent. The rank needs `n≥ω(k)`. This is implicit, since
    `ω(k)≤2/γ+O(1)`, and the deletion argument covers it automatically.

**Not checked:** I did not check:
* the claimed uniformity of the sieve constants in m and C, beyond the dimension and level bookkeeping above;
* the exact constant form of the GRH prime-character estimate;
* the HINGE §6 and FORCE cross-references in §3, which I only skimmed for consistency;
* priority and effective onset (neither is claimed).

The asymptotic regime (`P` of size `L^{8m}`) cannot be realized numerically.

## 2. Independent replays

These were run with `uv --offline` and sympy, `ulimit -v 2e6`, in a `mktemp -d` scratch directory (`/tmp/hopxr.*`). The
scripts are not committed, per the task scope. Toy parameters were Mordell-class p of size 10¹⁷ to 10⁷¹, with bank
primes `≡7 (12)` split for `−p`.

| test | count | result |
|---|---|---|
| (2)/(3) identities, parities, directness and monotone data | 179 t-instances | all pass |
| reciprocity (4) `(r/a)=−(t/r)`, `(r/b)=(t/r)` | 811 | all pass |
| transfer (every v avoiding a bank, both T, both modes, random outside choices, random class mod 101/103) | 264 lifts on 6 rank-ok instances | 0 failures; exact d, debt class and credit ⊇ H all verified |
| exact unrestricted minimum at k₀ (all F, D, roots mod k₀ via sqrt_mod, all z classes, gcd checked) | 61 instances, p up to 2¹³³ | min always > the proof's explicit threshold z* (z* reached 7 at p≈10⁴⁰); `log_p(min)∈[0.467,0.831]`; **min≠H in all 61** |

Rank failures are frequent at toy scale, because banks of 2–6 primes face `ω(k)` up to about 8. This is expected and
is not a flaw.

## 3. Findings

**F1 (gap, local; required).** In §2 and §2.1, a bank prime r may divide `p+1`. This is compatible with `r≡7 (12)`
and `(−p/r)=1`: for example r=19 (r=7 is impossible in the Mordell classes).

* **Why it breaks.** If the chosen root is `t≡1 (r)`, which is forced when the bank sign is `(t/r)=+1`, then
  `r|a−1=t−P−1` for every t in the class. The §2.1 requirement that `(a−1)/2` be free of primes `≤Z` then cannot be
  met. The sieve silently sets `ν(r)=0`, so the requirement is in fact only enforced off `2P`.
* **What fails.** The gcd argument ("a prime dividing `(H,x₀)` divides a−1 … above Z") misses `q=r`. Whenever
  `r²|p+k` (about a 1/r fraction of t), we get `r|(H,x₀)`. Then Theorem bullet 1 (credit 1, debt H) fails for those t.
* **Replay.** p = 761606168926176098281, P = 19·43·67, signs (+,−,−), t ≡ 1 mod 19: 13 of 250 t in the class have
  `19|(H,x₀)`. The example is t=107861234, where `(H,x₀)=19`.
* **Impact.** The guard, transfer and rank deletion are unaffected. The density loss is at most `m/L⁸`.
* **Fix.** Choose the bank primes with `r∤p+1`. Only O(L) primes are excluded, and the GRH count is unchanged.
  Alternatively, delete `t` with `r²|p+k`. In either case, state the roughness requirement as "free of primes
  `≤Z` not dividing 2P".

**F2 (wording, required).** The §0 Result says "transfer a short-root debt H …". The construction chooses k (and P, t)
first and defines H and k₀ from them, so nothing is transferred from given data. Scope admits this, but the Result line
should say so: "construct jointly engineered linked levels". In addition, H is not the k₀ minimum. Replays put the true
minimum at about `p^{0.47–0.83}`, far below `H≈p^{1−o(1)}`. The honest drop is from the guarded minimum `>p^{1/4−ε}`
to polylog. Add one clause saying that "power-factor debt drop" in the transfer proof is measured against the
displayed H, and that against the minimum the drop is "≥p^{1/4−ε} → polylog".

**F3 (substance of the claim; recommended for the Result/Scope).** At a polylogarithmic level k, any credit pattern
with a solvable root automatically has debt `≤kvM`. The polylogarithmic size is therefore a consequence of choosing
the level small. The content lies elsewhere: the sign-rank solvability for every credit pattern that contains H, and
the guard at k₀. The note should say this explicitly. It supports the NULL triage.

**Nits.**
* (a) Theorem bullet 3: the rule "1<c … adding kvM if the representative is 1" discards c=1, which would be an ES
  decomposition at p. Say so, or allow c=1.
* (b) "absolute constants for this J" is self-contradictory. Use "constants depending only on J".
* (c) The condition `U^γ>L³` in §2 appears unused; `2P+1<Z` already follows from `P≤U^{γ/10}`.
* (d) The Label should list the elementary divisor bound (used for sieve remainders) and Jacobi reciprocity
  (used in (4) and (6)) explicitly.

## 4. Labels, scope, falsifiers

* The label "PROVED rel. Dirichlet GRH (Lean-checked, unrefereed; deduction not formalized) + sieve, Mertens,
  reciprocity, CRT, Hensel" is accurate and follows the house convention. GRH is used only for the bank primes.
* The scope disclaimers are adequate: no iteration, no minimality of the displayed lifts, a modular rather than
  individual terminal, and no ES conclusion. There is no hidden claim of B2 progress.
* Screens: F1 is correct and sharp, since there are no split `r≡3 (4)` for `−n` at an odd square n, so the
  construction cannot run there. F2–F4 are correct and non-predictive.

**Triage: NULL** (agree). **STATUS delta: none** (agree). No FRONTIER change is needed beyond an optional §6 merge
line.
