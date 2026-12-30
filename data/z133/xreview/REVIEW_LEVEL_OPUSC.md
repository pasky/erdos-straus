# Hostile cross-lab review C of z133 LEVEL (`notes/z133/LEVEL.md` at `fc9381974`)

Reviewer: Claude Opus (side agent z133-rlevelc), independent of the Astra author. Scope: the material added in
`2baf38f8e..fc9381974`, i.e. the three §0 edits (Result (§5), Label, Result (§6), Triage), **§5** and **§6**, with the
§§1–3 interfaces they use. The diff touches only `notes/z133/LEVEL.md` (+105/−2); there are no scripts or data. §§1–4 were
reviewed at `2baf38f8e` by [OPUSB](REVIEW_LEVEL_OPUSB.md). I re-derived only the §§1–3 facts that §§5–6 consume.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §5 or §6. The fixes concern scope and framing: §5 is a
pure counting statement, and its window in `a` and in `x′` should be stated. They also cover one overreaching sentence,
notation collisions in §6 and the OPUSB fixes, which are still outstanding. No CLAIMED proof of ES, and no flaw that
needs an alert. Triage: BARRIER-SCOPED (one FRONTIER §6 line, merged) plus METHOD-CX for §6. STATUS delta: none.

## 1. What was checked, and how

| item | method | result |
|---|---|---|
| §5 preliminaries: `s′≤p^{.5−11δ/4}`, `(r,s′)=1`, `p∤x′`, `(k′,px′)=1` | by hand: `r≥Z=Kp^{4δ}=p^{.5+3δ}` (at `a=.5−δ`); `r²≥p^{1+6δ}>p^{1+δ/4}≥x′`; `r<p`, `s′<p`; `gcd(4x′−p,x′)|p`, `k′` odd | ✔ |
| substitution `r≡p/(4s′) mod k′` turns (7) into `k′ | N`, where `N>0` is the numerator of `P+A/C` and **does not depend on k′ or r** | by hand. Denominator primes `2,p,ℓ|s′,ℓ|C` are all prime to `k′`. Replay: 14,943 random (7) instances with no hit (as expected), plus 15,026 instances with forced hits (A solved mod k′). Every forced hit has `k′|N` | ✔ 0 failures |
| height `N≤p^{O(E)}`; digit lists `∏(2Ev_ℓ+1)≤(2E+1)^{ω(s′)+2}τ(s′)=p^{δ/20+o(1)}` | by hand. In fact `≤p^{δ/40+o(1)}`, since `log s′≤L/2` | ✔ (conservative) |
| Rankin divisor count `≤X^σ∏_{ℓ|N}(1−ℓ^{−σ})^{−1}`, `σ=δ/8` | by hand: `X^σ≈p^{δ/8}`; the log of the product is `O_σ(1)+O(ω^{1−σ})`, `ω≤O(EL/log(EL))`, `(EL)^{1−σ}=L^{1−3δ/40−…}=o(L)` | ✔ (gives `δ/8`; the note's `δ/5` has slack) |
| total §5 deletion | `p^{.5−11δ/4}·p^{δ/20}·p^{δ}L·p^{δ/5}=p^{.5−3δ/2+o(1)}` vs `#k=p^{.5−δ−o(1)}`; margin `p^{−δ/2}` | ✔ |
| injectivity `(s′,digits,A,C,k′)↦r↦k` | `k′` fixes `x′`, hence `r=x′/s′`; `r>|I|` fixes `x,k` | ✔ |
| debt clause: a lift at `x′` with debt `h` gives `v/(αd)≡−h² mod k′`, a (7)-word with `E=1` | by hand: `T+4Gd²h²≡0`, times v, `4Gdv≡p`, divide by T. Letters `v,d|x′`, `α∈{1,p}` | ✔ |
| integral-solution clause: completion ⇒ coprime `A,B`, `AB|px′`, `k′|A+B` ⇒ (7) at `A=C=1` | by hand (`k′DAB=px′(A+B)`, `(k′,px′)=1`). Replay: all 315 completions `4/p=1/x′+1/y+1/z`, `p∤x′`, `p/4<x′<2p`, for 12 primes `p≡1 (8)` in `[400,1600]` | ✔ 0 failures |
| "neither class (3) hit" ⇐ §5 at `x′=x` | via the completion clause (a class hit gives a debt-one completion). The II target `−p/4` needs no letter 2; the completion route covers it | ✔ |
| §6.1 list conditions (i)–(iii) | by hand: the GRH pool error at `Y≍L^{100}` is relative `L^{−48+o(1)}`, also for the modulus `zq≤pq`; there are two nonprincipal extensions per ψ; bounded-variable concentration; `(1/l+O(L^{−40}))^m` with `l>J`; Markov; collisions `m²/L^{98}` | ✔ |
| §6.1 sieve rerun: `M≤exp(L^{.3})`, `π(W)^{2w²}` terms, gap `(O(w))^{2w²}/(2w²)!`, products `L^{−.4}·L^{−.4}` | by hand: moduli `≤W^{2w²}Bq=exp(2w²L^{.2}+O(L^{.15}w))≤exp(L^{.3})`. §2's dyad error carries a factor M, still `p^{o(1)}`. `(d,M)=1` holds since `𝒫⊂[W,Z)` | ✔ |
| §6.1 deletions: primes (BT, `φ(B)∼B`), `z²|n` (`N/W`), `ω(n)>100w` (`2^{100w}=L^{69.3}`) | by hand | ✔ |
| §6.2 case A: `1−Re u²≤4(1−Re u)`; `|Σψ|≤m/2⇒Σ(1−Re ψ)≥m/2`; `f=n` via `(t/n)=(t/p)`; `f<n` via rank deletion with Hamming radius `m/200`, `H₂(.005)·m≈.032m≤.1m` | by hand (reciprocity `(t/k)=(p/t)` re-derived from `k≡3 (4)`, `k≡−p (t)`) | ✔ |
| §6.2 case B: `F≥exp(−m/100)` (chord `−.55u≥−u`), Fourier mass 1, constant `(2/3)^{|𝒯|}`; `#{t|d}≤L^{.1}/(100 log L)` | by hand | ✔ |
| (9): the Kummer symbols over the `φ(d)` primes above z give exactly `{θ(A): ord θ=d}` | by hand (`(A/σ_a𝔷)_d=σ_a((A/𝔷)_d)`, A rational) | ✔ |
| (9) nonprincipality of `κ·ξ∘N` when the twist modulus B **contains** the letters | two independent arguments. (a) `ξ∘N` is fixed by complex conjugation c, while `κ∘c=κ̄` since F₀ is CM and A is rational; principality would force `κ²=1`, but κ has exact order `d>2` (an Eisenstein prime `𝔱|t`, `t∤d`). (b) `F₀(A^{1/d})⊂F₀(ζ_B)` would make `ℚ(A^{1/d})` Galois, with `ζ_d` in a real field. KIT §7.2's argument (letter not in twist modulus) does **not** apply here, and the note correctly replaces it | ✔ |
| (9) conductor budget: `log|disc F₀|≤d log d`; radicand `≤B^{d−1}`; `log N(disc(x^d−A))=O(d³(log B+log d))`; norm-lift conductor `|B𝒪`; square `≤d⁶L^{O(1)}` | by hand | ✔ |
| §6.2 count: `exp(.01m)(2/3)^{m−o(m)}dU/B≤(U/B)e^{−.39m}`; `√U≥Bd⁶L^Ce^{.26m}` as `log U≥L^{.2}≫L^{.15}w`; ψ-count `q(2J²)^{100w}=e^{o(m)}`; constant term counted without ξ, so there is no exceptional-ξ list (unlike KIT §7.3) | by hand | ✔ |
| §6.3 generation: the two-prime collision for `l>BL^{20}` (`O(N/(BL^{18}))`) and for `J<l≤BL^{20}` (class mod `Bl`, `W≫Bl`; `O((N/B)L²/J)`); one-prime support via list (iii) (`O(N/(BL^{10}))`) | by hand | ✔ |
| §6.3 coverage: `|(1+u)/2|≤exp(−(1−Re u)/4)`, so the transform is `≤e^{−m/400}`; relative error `≤Je^{−m/400}`; small primary part (Rankin at `1/log S`, `X^{−σ}=exp(−L^{.04})`, product `exp(O(log log S))`); order `≤q·exp(100wL^{.08})<J` | by hand | ✔ |
| targets in H | `(−s/p | q)=(−1)(+1)(−1)=+1`, `(−p/4 | q)=+1` | ✔ |

Replays: two scripts, `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout ≤120 s`, one process,
in `mktemp -d` scratch (`/tmp/tmp.E7X2FnWGbk`, not committed). Each took under 20 s.

**Not checked:** the uniform GRH explicit formula for Hecke characters (Iwaniec–Kowalski 5.15 / Lagarias–Odlyzko)
against its sources. It is inherited "as stated" from KIT §7.2, which itself says that the numbering and degree
dependence are unverified. Also not checked: the semilinear-sieve source (OPUSB fix 4 still applies), §§2–4 beyond the
interfaces, the §4 and §6 comparisons with CAT4, POWER and KIT, and anything at effective sizes. A sample onset: the
coverage step alone needs `L^{.15}/400>L^{.1}`, i.e. `log p>400^{20}≈10^{52}`.

## 2. Substance and challenges

**§5 is correct, but its force is counting, not structure.** The proof uses exactly three facts about the selected
primes: `r≥p^{.5+3δ}`, `r↦k` is injective, and there are `p^{.5−δ−o(1)}` of them. It never uses q, the sign pattern (2)
or the sieve. Read correctly, the result is a stronger lemma. At most `p^{.5−3δ/2+o(1)}` primes `r≥p^{.5+3δ}` divide some
`x′∈(p/4,p^{1+δ/4}]` admitting a (7)-word or a lift of debt `≤p^δ`. Any family of `p^{.5−δ}` distinct such primes is
therefore mostly untouched. So "the forced side can block the last move" really means that the forcing makes a **generic**
large prime compulsory on the I side, and a generic large prime is almost never in a cheap exit. This is the same root
cause as the omitted-digit count in z108 POWER §7, which the note cites. The section is still useful, because it confirms
that §1's orientation cannot be cashed by keeping r. But §0 and the §5 heading should say plainly that the obstruction
comes from genericity (fix 1).

**Exact window.** With the note's exponents, the §5 count is `p^{1−a−5δ/2+o(1)}` against `p^{a}` for general a. It works
iff `a>.5−5δ/4`. So only the δ-thin top of §1's range `.4≤a≤.5` is covered, and `a=.5−δ` sits inside it with margin
`p^{−δ/2}`. In `x′` the statement covers **every** direct level (`k′<p`) with `r|x′`, and also `k′∈[p,4p^{1+δ/4}−p]`.
It covers any denominator of a solution in that range. Since the least denominator of any solution lies in
`(p/4,3p/4]`, §5 in particular forbids r dividing the least denominator. It says nothing about r dividing a larger
denominator above `p^{1+δ/4}`, about words mixing several x's, or about exits that release r. The note says the last two.

**Overreach (fix 2).** "The conclusion persists if a sequence of steps keeps r in the credit throughout" holds only if
the terminal denominator is `≤p^{1+δ/4}`. A chain whose last level exceeds that is not covered.

**§6 is correct and the new nonprincipality argument is the crux.** I stress-tested the four places where §6 could
break:
1. **Twists that cancel the Kummer character.** The twist modulus B contains the letters, which is new relative to KIT.
   The conjugation argument closes this for `d>2`, and the quadratic case is handled separately by the case A rank
   deletion and the q-list.
2. **An exceptional-ξ list for the constant term.** There is none: the constant term is bounded by counting integers in
   the class, not by characters.
3. **Generation by large primes l.** The two-prime collision count and list (iii) together cover `l>J` exhaustively.
4. **The sieve rerun at the larger M.** Only `M=p^{o(1)}` is needed.

**Is §6 meaningful?** It is a METHOD-CX, not an obstruction to ES. Quotients of order `≤J=exp(L^{.1})` are minuscule
against `|H|≍p^{.5}`, and `2^m=exp(.69L^{.15})>J` divisors suffice to equidistribute there. The content is the
conjunction: at actual levels with a compulsory r, every small-quotient projection test (including the full `S`-smooth
primary part) passes, while §5 makes the full class fail. A certification scheme by small quotients therefore cannot
succeed at these levels. The note scopes this correctly ("What this does not exclude"), and it should not be read as
more.

**Labels.**
- "PROVED rel. Lean-checked Dirichlet GRH (unrefereed)" follows the campaign convention in STATUS.
- §5 adds only elementary inputs, as stated.
- The §6 label (CONDITIONAL on Dedekind ERH + the KIT §7.2 estimate) is correct and appropriately conservative.

**Falsifiers.** The F1–F4 screens remain valid for §§5–6. §5 asserts non-existence, which is consistent with "neither
class hit" (F4). §6 asserts quotient hits only.

## 3. Required fixes (by location)

1. **§0 Result (§5), §0 Scope, §5 heading and its closing paragraph:** state that §5 uses only `r≥p^{.5+3δ}`,
   injectivity and the size of the family. It is a genericity/counting exclusion, the same root cause as z108 POWER §7,
   not a consequence of the q-structure. Add the scope to §0 Scope: `a>.5−5δ/4` only (here `a=.5−δ`), `x′∈(p/4,p^{1+δ/4}]`,
   every direct level, any solution denominator in that range (hence the least one), exponent box `E`, `AC≤p^δ`, debt
   `≤p^δ`. Not: larger denominators, cross-level words, releasing r.
2. **§5, "The conclusion persists if a sequence of steps keeps r in the credit throughout":** add "provided its final
   denominator is `≤p^{1+δ/4}`".
3. **§5 proof:** optional. Record the margin (deletion `p^{.5−3δ/2+o(1)}`, or `p^{.5−63δ/40}` with `σ=δ/8`, against
   `p^{.5−δ}`), and note that the class-hit corollary comes from the completion clause, so the II target `−p/4` needs no
   letter 2.
4. **§6 notation:** several symbols collide with earlier sections:
   - J is §3's dyad scale and §6's `exp(L^{.1})`;
   - N is §5's height and §6's `K/q`;
   - d is the Rosser index, the lift d and the local order;
   - z is the divisor in (3), the prime of n and "the divisor z of B" in the theorem;
   - A is §5's multiplier and §6's radicand;
   - D is the Rosser level and the smooth divisor;
   - e is `e(t)` and `n/z`.

   Rename at least the local order and the prime of n.
5. **§6 Theorem:** say that B (the product of the t) is the same for all retained k at p, and that the hitting divisor
   depends on the quotient and the target (the latter is said).
6. **§0 Label (§6):** list Rankin's trick among the elementary inputs, and repeat KIT §7.2's caveat that the
   explicit-formula numbering and degree dependence are unverified.
7. **OPUSB fixes 1–7 at `2baf38f8e` are still open at `fc9381974`.** Fix 1 (the bilinear scale) also covers the §6
   rerun of §2.
8. **§0 Review:** replace "none" with OPUSB (§§0–4) and this review (§§0,5,6).

## 4. Triage and STATUS

I agree with BARRIER-SCOPED for §5. It is one FRONTIER §6 line, merged with the z108 POWER §7 omitted-digit line (same
root cause: a generic large letter is not in a cheap exit), for example: "retaining LEVEL's forced inert prime `r>p^{.5+3δ}`
in the credit cannot pay at any `x′≤p^{1+δ/4}` (counting)". §6 is a METHOD-CX: small-quotient certification passes while
the class fails. It belongs on a line merged with the z117 CAT4 §9 quotient line. §§1–4 stay NULL, as OPUSB said. STATUS
delta: none. Nothing here moves ES. This is not a payment or a debt-one result, and not a proof.
