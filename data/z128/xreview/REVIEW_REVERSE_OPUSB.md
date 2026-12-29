# Hostile cross-lab review of z128 REVERSE (`0d5d15017:notes/z128/REVERSE.md`) — Opus B

Reviewer: Claude Opus (side agent z128-rreverseb). Author lab: Astra. Object: `git show 0d5d15017:notes/z128/REVERSE.md`.
The commit `752b47eba..0d5d15017` touches only this note (110 lines). There are no scripts or data to replay.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** for STATUS (WAVES line only), as proposed. No CLAIMED proof, no major flaw.
The main theorem (§1, (1)–(2)) and the exact reduction (3) look correct to me. I checked them line by line, together with
the §2 near-product count, the §3 sign-span/obstruction count (6) and the §4 Burgess/τ² bookkeeping. All of it holds up,
modulo standard details that the note compresses. The fixes below are about scope, citations and honesty of the
Assessment. They are not about validity.

## 1. Exact coverage

**Hand-checked line by line:**
* **(3) identities.** For II (a=1) and I (a=p), with `kJ=V+a d r²`, the sum `1/(pFJ)+r²/((p/a)GVJ)` equals
  `(V+adr²)/(pFVJ)·…=k/(px)` exactly.
* **J is an integer.** Multiply by the unit 4FG mod k and use `4FV≡p`. This gives `Gp−aTG≡0` in both types.
  `(k,FBQ)=1`, because a common prime would divide p.
* **"Integral iff r|V".** I checked the valuation argument (`v_l(J)=j`; `2j+v_l(G)≤2j+1<2v_l(r)`; `l≠p`) and the
  converse. The reverse form is exact because `4Gu=4Fr`, so `k≡−p mod 4Gu ⇔ r|V`.
* **REMDESC §1 chamber substitution.** II: `uv+te=−u²+kdJ=dV`, so `4G·dV=p+t`. I: `uv+te=tdV−u²`, so
  `4G(·)=(p+k)t−4Gu²=1+pt`. Also `t≡3 (4)` in I, because `1+4Gu²≡1`, `k≡3`. I checked `0≤e<u` and `d|e`. I checked that
  `e=0 ⇔ r|V` (in II, `r|J ⇔ r|V` from `kJ=V+dr²`). I checked `u<v` from `V/r≫Fk`, which uses
  `F²k²≤p^{1/√e+2ε+o(1)}=o(p)`.
* **Sizes.** `QB<k`, since `K/Y=p^{ε/4−4ρ}`. `F>kp^{3ρ}`, since `Qz>U=Kp^{4ρ}`. `d≥z>Z≥p^{ε/4}`. For small ℓ,
  `d≥U/ℓ≥Kp^{3ρ}>kp^{2ρ}`. `K∈(p^θ,p^{θ+ε})`. `2^n≥L^{(3/2)log2}=L^{1.0397}`, which is >L^{1.03} as §0 states.
* **§3 reciprocity.** `(b/k)=(−k/b)=(p/b)=(b/p)` uses `k≡3 (4)`, `b` odd and `p≡1 (4)`. It also holds for nonsquarefree
  k as a Jacobi symbol.
* **Obstruction reduction.** No span gives a nonempty `h|rad k` with all `(b/h)=1`. `(Q/k)=−1` forces `h≠k`, so both h and
  `k/h` exceed `p^c`. The "either all 1 or all `(b/p)`" dichotomy follows from multiplicativity in the denominator.
* **Count (6).** For fixed f there is one class of g mod 4BA. The `2^{-n}` fraction holds per class of f mod 4, by
  reciprocity. The upper-sieve length conditions hold (`R/(4B)≥p^{c/2}`).
* **(6) for the pooled case.** It is a valid upper bound even though it ignores the Q column. If a produced k lies outside
  the (6) set, the columns span for *every* Q that produced it.
* **Coset count.** The map G↦sign vector is a surjective hom `F₂^{n+1}→F₂^s`. That gives `2^{n+1−s}` values of G, and
  `2^{s−1}` roots in `(0,k/2)` each, so `2^n` pairs in all.
* **Injectivity of r and of u.** Both need `G≤QB<k`.
* **§2 count (4)–(5).** At most one y. Main term `M=K log2/(4BQ)`. Local densities: `1/l` at `l|4BQ` and `2/l−1/l²`
  elsewhere, using `(z,k)=1`. Error budget: `p^ρ L^{O(1)}(Zp^{-10ρ}+M/Z)=o(M/L²)`, because `M≍Zp^{-4ρ}/B` and
  `Z≥p^{ε/4}`.
* **Discrepancy fact.** I checked the parameter ranges: `H∈[p^{.8},p^{.9}]`, `N∈[p^{ε/5},p^{.16}]`, so
  `w∈[≈5, ≈4.5/ε]`. I checked the differenced second-derivative window `[N^{-3/2},N^{-1/4}]` for `lδ≤1/4`. The order of
  quantifiers is right: the saving σ(ε) is fixed first, then ρ.
* **§4 Burgess mass.** `log(β/(θ+ε/4))<1/2 ⇔ β<1/4+ε√e/4`, so a β>1/4 exists. Hence there are `≫p^β` smooth
  nonresidues, and the negative primes ≤Y have reciprocal sum ≫1. This is the Vinogradov trick, and it is exactly where
  θ=1/(4√e) comes from.
* **Split of the Q range and multiplicities.** Split into small Q (≤p^ρ, multiplicity `ω(x)=O(L)`) and pooled large Q
  (Q rough, because c<ρ, so multiplicity O(1)).
* **§4 τ² moment.** At most 10 large primes and at most 21 blocks, so `τ(m)²≪Σ_{d|m,d≤p^{.1}}τ(d)^{42}`. The `+1` floor
  term is `≤p^{.1+o(1)}≤|I|`, because `|I|≍K/ℓ≥p^{.15−ρ}`.
* **Sum over B.** The harmonic mass is `≈(.9 log L)^n/n!≥1`. The multiplicity is `≤τ(x)` (or `τ(x/ℓ)`, using
  `τ(x)≤2τ(x/ℓ)`). The discarding step leaves `≫K/L^{C}` distinct k. F determines k.

**Replayed numerically** (scratch `/tmp/tmp.gwIqrzgpkI`, not committed; uv, `ulimit -v 2e6`, each run <80 s, one process).
I used toy parameters that ignore the asymptotic size constraints: p≡1 (8) prime in [10⁴,10¹⁰], n=1 or 3, random B, Q, z,
and `k=4BQzy−p`. Results:
* **Levels:** 22 506 toy levels in total. `(Q/k)=−1` held at all of them.
* **Sign span and pair count:** at every level where the BQ columns spanned (12 426), with `T∈{p,1}`, the count was
  exactly `2^n` pairs (G,r) with `0<r<k/2`. That is 24 152 checks. All 700 apparent exceptions had `QB≥k`, which is the
  very hypothesis the note uses for injectivity.
* **Exact identities:** for every pair, J is an integer, (3) holds in `Fraction` arithmetic, and the third denominator is
  integral ⇔ `r|V`. There were 190 actual hits `r|V`, and 0 failures in either direction.
* **Chamber:** 0 failures of the chamber identity, `t≡3 (4)`, `0≤e<u`, `d|e` or `e=0⇔r|V`. `u<v` failed only in the toy
  regime: no failure occurred whenever `4F²k²<p/10`.
* **1/r heuristic:** `Σ1/r` over the pairs predicts the hits to within a factor 1.5 (275 predicted, 190 seen at p~10⁴·⁵;
  0.07 predicted, 0 seen at p~10⁷·⁵).

**Not checked:**
* The fundamental lemma's dimension-2 constant regime (I accept the standard form).
* Full details of the iterated van der Corput argument (accepted after the parameter check; see fix 4).
* Any numerical onset (none is claimed).
* LEAST §2, BANK §8 and SCARCITY §§1–3 themselves (cited only for comparison).
* F2–F4 beyond reading them. The screens are coherent: the method needs a prime Q with `(Q/p)=−1`, and none exists when p
  is an odd square, so F1 is respected rather than evaded.

## 2. Challenges and plausible failure points (none fatal)

1. **The theorem contributes no expected success. This is the main Assessment gap.** Treat `r|V` heuristically as
   probability `1/r`, with r roughly uniform in `(0,k/2)`. My replay matches this heuristic. Each selected level then
   expects about `2^{n+1}·θL/K` hits. Over the `≍K/L^C` guaranteed levels that totals `≈L^{2.04−C}→0`, and C is
   enormous: it must exceed C₀, which comes from `Στ(d)^{42}/d`. Even if all ≈K levels and all `≤τ(x)` choices of F were
   allowed, the total would be `L^{O(1)}`, which is just the generic Type II count. So "≫K/L^C levels × L^{1.04} roots"
   is a supply of *tests* that is heuristically nearly certain to contain **no** success. §0 ("leave the same integer V
   to test against more than log^{1.03}p distinct residual roots") and §5 bullet 3 invite the opposite reading. The note
   says "no pointwise lower bound for such a hit" but never states this count.
2. **The (6)-versus-(5) margin is only `L^{0.0397}`.** It is valid asymptotically: the implied constants are fixed, and
   (5)'s fundamental-lemma constant is positive. But the margin is purely an artefact of `n=⌈(3/2)log L⌉`. Any
   `n=⌈A log L⌉` with `A log2>1` works at no cost (B stays `p^{o(1)}`, and C absorbs the larger 2^n). Taking A=2 or 3 makes
   the comparison comfortable.
3. **The ρ(ε) dependence is extremely weak, which matters for any "ρ" quoted downstream.** w reaches about 4.5/ε, so there
   are l≈4.5/ε differencings, and the saving is about `N^{-2^{-O(1/ε)}}`. Hence ρ, c and η=ρ are exponentially small in
   1/ε. That is fine for an existence statement, but §0's "η>0 depends on ε" should say so. The small-ℓ clause
   (`ℓ≤p^ρ`) inherits the same tiny ρ.
4. **The scope of the small-ℓ clause.** §0 says "if ℓ is small", but the proof uses `ℓ≤p^ρ` with this tiny ρ(ε).
   Unconditionally, Burgess only gives `ℓ≤p^{θ+o(1)}≫p^ρ`. The clause is therefore unconditional only at p with
   `ℓ≤p^ρ`, which covers all but O_ρ(log log X) primes ≤X by Linnik's large sieve, a remark the note could add. Under GRH
   it covers all large p, because `ℓ≪log²p` (Ankeny 1952; explicit `ℓ<2log²p`, Bach 1990). Citing an "external Lean check,
   unrefereed" as the source of a classical refereed theorem gets the evidence ranking backwards.
5. **"Different levels use different F" and "p^{o(1)} preassigned F cannot account".** Both are trivial consequences of
   "F determines k". They are correct, but §5 bullet 1 presents them as if they meant more than "this is not a universal
   payment". SCARCITY is not contradicted; it is not engaged either.
6. **Uniformity of (5) in Q and B.** It is genuinely uniform: the discrepancy fact uses only the window of H and N, and
   `B=p^{o(1)}`. Summing over B is necessary rather than cosmetic, because a single B gives only `K p^{-o(1)}` levels. The
   note handles this correctly.

## 3. Required fixes (by location)

* **§0 Result + §1 last paragraph.** Replace "If the least nonresidue ℓ is small" with "If `ℓ≤p^ρ` (ρ=ρ(ε) from §1)".
* **§0 Label.** Cite Ankeny (1952) or Bach (1990) for the GRH least-nonresidue input. The Lean pointer can stay, as
  secondary.
* **§5 bullet 3, and a clause in §0.** Add the heuristic count from challenge 1, roughly: "under the 1/r heuristic the
  guaranteed family carries `L^{2.04−C}=o(1)` expected successes; all of the difficulty remains in r|V".
* **§2 discrepancy paragraph.** Either cite the k-th derivative test (Titchmarsh Thm 5.13; Graham–Kolesnik Thm 2.8) with
  k=l+2, which works directly since `λ_k=N^{w−l−2}∈[N^{-3/2},N^{-1/2}]`, or keep the sketch. In both cases state that ρ is
  `exp(−O(1/ε))`-small.
* **§0 Review field.** Update it to this file.

**Optional:**
* Take `n=⌈2 log L⌉` to widen the (6) margin.
* Remove the notation clashes: s means both ω(k) and a sieve divisor; t means both a sieve divisor and the chamber t; c
  means both the sieve exponent and REMDESC's c.

**STATUS/FRONTIER:** no delta. A WAVES line only, with the scope "pointwise partial divisibility; no hit; heuristically
o(1) successes from the guaranteed family".
