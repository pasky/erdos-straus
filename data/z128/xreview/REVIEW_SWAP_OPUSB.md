# Hostile cross-lab review: z128 SWAP (6fef52d9a, `notes/z128/SWAP.md`)

Reviewer: Claude Opus (side agent z128-rswapb). Author: Astra. Object: `git show 6fef52d9a:notes/z128/SWAP.md`. The diff
c3be36390..6fef52d9a touches only that note; there are no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. The fixes concern framing (F1), parameter order
(F2) and bookkeeping (F3–F7). **No CLAIMED proof, no major flaw.** I agree with Triage NULL and STATUS delta none.

## 1. What the theorem really says (main critique, substance)

* At **any** direct level k where the signs are free, choosing `0<r<k/2` already gives `debt≤r<k/2`. In §4 the bound
  `debt<k/2` therefore uses nothing about the old state.
* The "power drop" factor `p^{ρ/2}` is just `Y/K=p^ρ` (up to `L^{O(1)}`), and this ratio is fixed by the choice
  `K=Y p^{-ρ}`.
* The old minimum is large because §2 builds k₀ to be rigid: only Type I with `G=ℓ` survives, so `u≥√((k₀−1)/4ℓ)≈W/√t`.
  It is a **deliberately expensive level**, not a representative of one.
* The comparison is also asymmetric in credit. The new credit is `PW(r,V)≥W≈p^{.07}`, while the old minimum ranges only
  over credit `≤p^c`. The Scope admits this ("No guard against larger initial credits").
* So the only content that genuinely couples the two levels is this: **the exact old debt W, times ℓ, divides
  `x(k)=(p+k)/4` for a small level `k<W p^{-ρ}`**, with rough W, Z and k, and with free signs at k. That is a correct and
  non-trivial existence statement for divisors on a reciprocal arc. It is not evidence of descent.
* The §0 Result and the Theorem's closing sentence ("smaller … than the minimum just compared, not just smaller than a
  deliberately expensive representative") oversell it.

## 2. Line-by-line checks (all by hand unless marked [toy])

**§1, the criterion.**
* `(k,x)=1` because `k<p` is prime-coprime. Type II: `p≡4x (mod k)` gives `k|4Gu(u+v)`, hence `k|u+v`. Type I: `k|pu+v`.
* The two-divisor expansions are correct.
* The e-states: `(x/G+u²)/k∈ℤ` in II, and `0≤e<u<v₀` follows from `2Gu²+2Guk<x`. Correct, but never used afterwards
  (F7).

**§2, the guard.** Every step is correct.
* Mordell classes are ≡1 mod 24, so `t≡−1 (24)` and `t≡3 (4)`.
* `(ℓ/t)=(t/ℓ)(−1/ℓ)=−(−1/ℓ)²=−1`, hence `(−ℓ/t)=1`. Together with `f≡1 (4)` and `(ℓ/f)=1` this makes the roots mod tf
  exist.
* The lift to t² is excluded by one linear condition `Z₀+2jW≢0 (t)`, so exactly one lift is lost.
* `x₀=ℓZ` holds identically.
* `k₀≡3 (4)`.
* Z is odd (6|M, W odd), a t-unit, and an f-unit (`f|k₀`, `(k₀,x₀)=1`).
* `(W,Z)|(W,M)=1`.
* `Gd≤p^c` and `Gd|ℓZ` with Z rough give `Gd|ℓ`.
* Type II is impossible at f for `G∈{1,ℓ}`: `(−p/f)=(−pℓ/f)=−1`.
* Type I with `G=1` is impossible because k₀≡3 (4).
* For `G=ℓ` one has d=1, so `1+4ℓu²≥k₀`.
* f is distinct from t (residues mod 4) and from 3 (`(p/3)=1`).
* [toy] On 212 levels k₀ (p∈[10¹³,10¹⁴], toy roughness 40), exactly `(G,T)=(ℓ,I)` was admissible among G≤40. 0 failures.

**§3, discrepancy and sieve (priority).**
* **Phase.** Take `N≍Y/m` with `m=Ja≤p^{ρ+o(1)}`, and `H=h p/(4PbY)` with `h≤p^{20ρ}` and `b≤p^{2ρ}`. Then
  `log H/log N ∈[(.93−2ρ−o(1))/.07,(.93+20ρ+o(1))/(.07−2ρ−o(1))]`, which is 13.2857… + O(ρ) + o(1). The stated
  (13.28, 13.30) holds.
* **Derivatives.** `φ^{(j)}=(−1)^j j!A m^j/(W₀+mn)^{j+1}`. Each has constant sign and magnitude `≍_j HN^{-j}`, with a
  max/min ratio ≤2^{15} on (Y,2Y].
* **Twelve differencings.** After 12 differencings with shifts in [1,N^{.01}], the second derivative equals
  `∏a_i·φ^{(14)}` averaged over a box. Its size lies in `[N^{-.72},N^{-.58}]⊂[N^{-.8},N^{-.5}]`. ✔
* **Second-derivative test.** Normalised, it gives `λ^{1/2}+N^{-1}λ^{-1/2}≤N^{-.25}+N^{-.6}`. ✔
* **Weyl–vdC recursion.** `|S/N|^{2^{12}}≪N^{-.01}+N^{-.2}`, so `|S/N|≪N^{-.01/4096}≈p^{-1.7·10^{-7}}`. Against the
  needed `p^{-10ρ}=p^{-10^{-9}}` that is a margin of ≈170× in the exponent. Erdős–Turán with `H₀=p^{20ρ}` gives
  `D≪p^{-20ρ}+L·p^{-1.7·10^{-7}}=O(p^{-10ρ})`. ✔
* **Main term.** `Σ_{W≡w (Ja)}K/(4PWb)=K log2/(4PJab)+O(K/(PY))` by Koksma. ✔ The V-class is fixed because `b|a`. ✔
* **Remainder.** For sieve modulus a there are ≤a W-classes, ≤4a with the t,f inclusion–exclusion. Each has error
  `≪(Y/Ja)p^{-10ρ}+K/(PY)`. The note's per-class `O(Yp^{-10ρ})` is conservative. Summing over `a≤p^ρ` gives
  `≪p^{2ρ}(Yp^{-10ρ}+K/(PY))=Yp^{-8ρ}+p^{ρ}/P`. The main term is `≫Yp^{-ρ}/(PJL⁴)=Yp^{-ρ-o(1)}`, so the margin is
  `p^{7ρ-o(1)}`. ✔
* **Local densities.** β_l is correct. `h₃=1` (3|M). `β₃=5/9`, `β₅≤17/25`, `β_l≤4/l` for l≥5, and β_l<1 for every l∤J.
  Dimension ≤4 and `V(p^c)≫_c L^{-4}`. ✔
* **(W,M)=1 deletion.**
  * Primes `l>p^{3ρ/2}` cost `O(c^{-1}(Yp^{-3ρ/2}+1))`, which is `≪` main by `p^{ρ/2-o(1)}`. ✔
  * Primes `p^c<l≤p^{3ρ/2}` cost `O(c^{-1}K/(PJp^c))` plus discrepancy, which is negligible. ✔
  * This tacitly needs `c<3ρ/2` (see F2).
* **Uniqueness.** At most one V per W, since `K<4PW`. ✔

**§4, sign span.**
* `(ℓ/k)=(k/ℓ)(−1/ℓ)=(p/ℓ)=−1` and `(b/k)=(p/b)`, both using k≡3 (4) and `k≡−p (4P)`. ✔ [toy: 390/390 levels]
* The argument survives a non-squarefree k:
  * if h is squarefree with `h=rad k≠k`, then `k/h>1` is still rough;
  * s=min(h,k/h) lies in `(p^c,√(2K)]`, and the two Jacobi options remain valid by multiplicativity.
  * The wording "h≠k" should say this (F4).
* **Class count.** There are `2φ(B)/2^n` classes mod B at fixed s mod 4. The dyadic sum, including the O(1) terms, is
  `≪KL/(P2^n)+BK/(P2^n p^c)`.
* **Multiplicity.** O_c(1) W per k, since there are ≤2^{1/c} rough divisors.
* **Size of C₁.** C₁ needs `L^{0.69C₁}≫L^{5}·J`. ✔
* **Construction of G and u.** `G|P|x`. `A=PW/G` is a unit mod k. `u=Ar` gives `k|T+4Gu²`, `d=A(r,V)`, `W|d`, `ℓW|Gd`,
  and `debt≤r<k/2`. ✔ [toy: 633 constructed states, all assertions hold]
* **Injectivity.** `k₀=(1+4ℓW²)/t` is injective in W, and W↦k is a function (`4W|p+k`, `K<4W`), so distinct k give
  distinct W. ✔

**Thin variant.**
* `Σ_B 1/B≥((.9+o(1))log L)^n/n!·(1−O(n²/L³))=L^{-O(1)}` for fixed C₁. ✔
* Discarding k with `τ(x)>L^{C₂+C₃+2}` costs `Σ τ²/T≪KL^{-C₂-2}`. ✔
* The adaptation of the REVERSE §4 block proof is consistent: at most 25 primes >p^{.04}, ≤51 blocks, exponent 102,
  and the "+1" terms total `p^{.04+o(1)}≪K`.
* Shiu's Brun–Titchmarsh theorem for multiplicative functions gives `Σ_{x∈I}τ(x)²≪|I|L³` directly for `|I|≥p^{ε}`. It is
  cleaner (F5).

**Screens F1–F4.** All pass. F1 holds because the construction needs p to be a nonsquare (existence of ℓ and of f with
`(p/f)=−1`). F3 holds because it uses `(k,p)=1` and the units in p.

## 3. Required fixes (by location)

* **F1 (§0 Result, Theorem last sentence, §1 bullet 2).** State that `debt<k/2` is the generic bound at any sign-free
  level, and that the drop factor equals the chosen `Y/K`. Also state that the old level is rigid by construction and
  that the comparison is credit-asymmetric (new credit ≥W vs old ≤p^c). Reword "beats … even the optimal debt" and
  "not just smaller than a deliberately expensive representative" accordingly. The real content is `ℓW|x(k)` with
  `k<Wp^{-ρ}`, rough W, Z, k and free signs.
* **F2 (§3 head).** Write down the parameter order explicitly:
  1. ρ=10^{-10};
  2. c ≤ ρ/C(κ=4), as required by the fundamental lemma with `s=ρ/c`, and also `c<3ρ/2` for the deletion;
  3. C₁ in terms of the Linnik/GRH exponent behind J and the L⁴, L¹ losses;
  4. then p₀.

  State that the O_c(1) and V(p^c)≫_c L^{-4} constants do not feed back into C₁.
* **F3 (§3, remainder line).** Give the W-class count per sieve modulus (≤4a) and the per-class error with its 1/(Ja)
  normalisation, so that the `p^{2ρ}` factor is derivable.
* **F4 (§4).** Spell out the case of non-squarefree k (`h=rad k≠k`).
* **F5 (Label, Thin variant).**
  * Cite Ankeny for `ℓ≪L²` (GRH) explicitly, as REVERSE does.
  * Say whether Linnik or GRH supplies t.
  * Cite Shiu, or keep the block adaptation and list it in the Label.
* **F6 (Scope).** "The lifted root is below half the old direct level" is ambiguous. Name the root (`u=(PW/G)r`) and give
  the reason: `u≤PWk/2<k₀/2` because `BtK<4W`.
* **F7 (§1).** The e/v₀ state paragraph is unused. Cut it or mark it as context only.

## 4. Coverage and what was not checked

* **Read:** all of §§0–4. **Hand-checked:** every deduction above.
* **Not checked:**
  * explicit Linnik/GRH constants, and the exact log-power of J;
  * the REVERSE §2 and §4 proofs themselves, beyond consistency of the adaptation;
  * any numerics of the §3 sieve count, which is asymptotic only;
  * novelty or priority.
* **Toy replay:** one script, `ulimit -v 2000000`, `timeout 90`, scratch `/tmp/tmp.CyI7wxVbLt`. It covers the algebra
  of §§2 and 4 only. The toy sizes are not representative of the asymptotic regime, and toy levels with span failure
  (147 cases, k not sieved) were skipped as expected.
* **Process incident:** a malformed heredoc of mine started an unbounded `python3` with no ulimit/timeout. The director
  stopped it at >200 s; its output was discarded and it was not rerun.
* **Triage:** NULL. STATUS delta: none. No ES claim.
