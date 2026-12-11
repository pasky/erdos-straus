# Second independent hostile audit — notes/z85/CAP.md §§1–3 (at 68419f0a3)

Reviewer: Claude Opus (cross-lab relative to GPT authorship), no prior reviews read.
Scope: Prop D (1), its proof in §§1–2, and Lemma S (§3) only. Gallagher (G0),(G1) assumed as stated in
H4_NOT_POLYLOG. Theorems A/B and §§4–6 were not examined.

**Verdict: no mathematical error found; §§1–3 hold as written up to two cosmetic fixes below.** Prop D and Lemma S
are sound at the stated strength (power saving X^{−δ/2}; γ=δ; log h ≪ (log X)^{100/δ}).

## What was checked (all pass)
* **Character split.** Characters with c(χ)>T are exactly [c(χ_u)>T²] ⊔ [c(χ_u)≤T², c(χ)>T]. The first part is
  exactly 1[mn≡1 (r)]·λ_u(mn), with no leftover 1/φ(d). ‖λ_u‖₁ ≤ τ(u)τ(·)=X^{o(1)}: each "factor-through-e"
  block has ℓ¹ norm φ(e)/φ(u)·φ(u)/φ(e)=1.
* **Large-sieve part.** Writing d=ck, with ≤RQ/J values of k and 1/φ(d)≈1/(RQ), gives
  √(MN(M+J²)(N+J²))/J ≤ X(1/J+2/√N+J/√X). Here T<J≪RT²≤X^{.5−8δ} and N≥X^{.32}, so this is X^{1−δ}.
* **Projection range.** r∈[NX^{−11δ},NX^{−10δ}] exists by greediness, since primes are ≤X^δ. This gives Q≥X^{11δ},
  H≪X^{16δ} and H/Q²=X^δR/M≤X^{−9δ}. All three were verified.
* **Zero mode.** The average over m mod rl is nonzero only if χ₁ and χ₂ are induced from one character mod g. That
  character then has conductor dividing g, so the mode vanishes for g≤T². The count of
  R·(Q/g)²·Mg/(RQ²)·N(N/(Rg)+1) is correct. The Σ_g 1/g in the "+1" term costs log Q, which is absorbed in X^{o(1)}.
  The result is MN²/R·(X^{−2δ}+X^{−10δ+o(1)}).
* **Nonzero modes.** By CRT, the r-phase is e_r(h l̄ n̄), and both copies share n and k. (A,r)=(hl'−h'l,r) because
  l,l' are units mod r. rL≤X^{1.04+41δ}. The bad-r count RX^{−.01+o(1)} is correct. In the rational-equality case,
  ≤2H(l,l')/Q² pairs and Σ(l,l')/(ll')≪log³ were checked.
* **Differencing.** r₀∈[X^{.10},X^{.11}] exists since r/(A,r)≥X^{.30}. The blocks are coprime to r₀, and
  j≤4 in fact (j≤5 as stated). The product structure of F is needed only to split it over the blocks, and it does
  hold, because the phases e_l(·) and the unit and compatibility tests are local by CRT. The van der Corput endpoint
  errors are X^{.25}≪N^{1−ε}.
  * Five square roots of X^{−.01}, with a final X^{−.025}, give X^{−.0003125}. This is below the claimed X^{−.0002}.
  * Then H²X^{−.0002}≤X^{32δ−.0002}≪X^{−9δ} for δ≤10^{−6}.
* **Root/pole degeneracy (Weil step).**
  * The coefficient at offset x is Σ_{s_I≡x}(−1)^{|I|}. Its absolute value is ≤2^j≤32<v, so it is nonzero mod v
    iff it is nonzero over ℤ. The generating polynomial ∏(1−Z^{s_i}) vanishes to order exactly j at Z=1 over 𝔽_v,
    because each cofactor 1+…+Z^{s_i−1} takes the value s_i≢0 there. So it is not ≡0 mod (Z−1)^v, and some simple
    pole survives.
  * A simple pole excludes the Artin–Schreier form g^v−g+c, whose poles have orders divisible by v.
  * The excluded primes divide the products of ≤5 differences, each <X^{.01}. Together they are ≤X^{.05}, which
    leaves a good part ≥X^{.05−o(1)}.
  * Correct.
* **Final assembly.** Σ_r B ≪ RN X^{−9δ}, followed by Cauchy over r, the factor M/r and the N/R values of k, gives
  MN²/R·X^{−4.5δ}. Then √(RM·Σ) gives X^{1−δ+o(1)}, which is within the claimed X^{1−δ/2}.
* **Type I.** Using periods mod 4c for odd c and inclusion–exclusion, the bound is X^{.40+o(1)}(1+T²/φ(d)) per d,
  hence X^{.9+2δ} in total.
* **Lemma S.**
  * d=X^{.5+1.5δ+o(1)}∈D, since 2^{−v}=X^{o(1)}. The count exponent (1−1/C) is correct, via log v/log z→1/C.
  * The exceptional character is excluded by omitting one odd prime of its conductor from the alphabet. In the
    degenerate case the conductors 1 and 4 are fixed, and conductor 8 cannot occur as 4c with c odd.
  * The imprimitive deletions are ≤2·log(4d) per character, and the prime-power total is X^{.5+o(1)}.
  * The main mass X^{1−(.5+1.5δ)/C} is larger than the high part X^{1−δ/2}, because (.5+1.5δ)δ/100<δ/2.
  * Pigeonholing on b≤X^{.5−1.5δ+o(1)} works because the map d↦t=2db+1 is injective. The result is
    ≥X^{.5+1.5δ−δ(.5+1.5δ)/100+o(1)}≥X^{.5+δ}, then halved for the class mod 8.
  * b is odd automatically, since t≡3 (4).

## Corrections (cosmetic, no change to the statements)
1. **§1 grouping.** The sentence "initial product first reaching X^{.32}, hence ≤X^{.64}" needs every factor
   ≤X^{.32}. If some factor lies in (X^{.32},X^{.60}], take that factor alone as one group. Its complement is then
   ≥X^{.40}, so min(M,N)≥X^{.32} still holds. Equivalently, order the factors with that one first.
2. **§1 zero mode.** The "+1" term carries Σ_{g>T²}1/g≪log X. This is harmless, but the displayed line silently
   absorbs it into X^{o(1)}.

The only input taken on trust is the Gallagher constant-tracking (".01X at each endpoint", including the exceptional
term after removing its main term), as instructed.
