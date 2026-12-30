# Hostile cross-lab review: z133 LEVEL (`notes/z133/LEVEL.md` at 2baf38f8e)

Reviewer: Claude Opus (side agent z133-rlevel). Author lane: Astra. Diff `64dabdfcc..2baf38f8e` adds only
`notes/z133/LEVEL.md` (108 lines); no scripts or data were committed.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–3. The theorem in §1 (PROVED rel. Lean-checked
Dirichlet GRH, the FI semilinear main-term inequality and the classical exponential-sum tools) holds as stated, as far
as checked below. All the fixes concern form, precision of the lemma statements and citation/precedent. Triage
**NULL** (no STATUS delta) is endorsed: this is a one-prime orientation and reduction, not a payment. **No CLAIMED
proof of ES**; the scope lines are accurate.

## 1. What was checked, and how

### 1.1 §1: interface, identity (1), switch, payment test (3) — checked by hand and by replay
* Identity (1): for T=1, `1/(pGdj)+h²/(Gvj)=(v+pdh²)/(pGdvj)=k/(px)=4/p−1/x` since `Gdv=x`; T=p is the same with α=1.
  Integrality of j: multiply `k|T+4Gu²` by v, use `u=dh`, `Gdv=x` and `4x≡p (k)`; for T=p divide by p, using `(p,k)=1`. ✔
* Side dichotomy at q: I needs `(−G/q)=1`, i.e. `(G/q)=−1`. Since r is the only inert prime of x and occurs once, `r|G`.
  II needs `(−pG/q)=1`, i.e. `(G/q)=+1`, so `r∤G`. ✔ "Every I credit exceeds kp^δ": `Gd≥r≥Z=Kp^{4δ}>2Kp^δ`. ✔
* (3) in both directions. `kDAB=px(A+B)` with `(k,px)=1` (because `(x,k)=(x,p)=1`) gives `k|A+B`; `p∥AB` at most,
  since `p∤x`. The orientation gives T, and `G=x/(uv)` with debt `d=u`, so h=1. I: multiply `k|v+pu` by `ug`. II: swap
  so that `r|v`, then multiply `k|u+v` by `4gu`. Converse: `z|s²` and `z=gu²` with g squarefree gives
  `v_ℓ(gu)=⌈e/2⌉≤v_ℓ(s)`, so `gu|s`. ✔
* **Replay** (Python, sympy, `ulimit -v 1e6`, mktemp scratch, <45 s each, not committed):
  * The four substitution examples. `(409,19,107,1)`, `(2521,11,211,3)` and `(3361,11,281,3)` have the pattern (2),
    no z in either class and **no** solution `k/(px)=1/y+1/z` by brute force. `(2521,23,53,12)` gives zI=[9], zII=[8] and
    exactly two brute-force solutions. ✔
  * Bounded census: primes `100<p<1500`, `p≡1 (8)`, `k≡3 (4)`, `k<80`, every prime `q|k` with `q≡3 (4)`, `(p/q)=−1`,
    and x with exactly one inert prime, to the first power. This gives **461 instances**:
    * 0 mismatches between "some z in (3)" and brute-force existence of a solution with denominator x;
    * 0 violations of "r|G ⇔ Type I" over all lifts `T∈{1,p}`, `G|x`, `0<u<k`.

  This tests (3) and the dichotomy on general k with such a q, not the asymptotic construction.

### 1.2 §3: sieve construction, parity, deletion — checked by hand
* `k=4x−p≡3 (4)` from `p≡1 (4)`. `(x/q)=(p/q)(4/q)^{-1}=−1`. B consists of split t, inert primes `<W` are presieved
  and inert primes in `[W,Z)` are sifted, so the number of inert prime factors of x counted with multiplicity
  (including 2 when `q≡3 (8)`) is odd. `Z³>p` (needs `a>1/3`) gives exactly one, to the first power. ✔
  Injectivity `k↦r`: `r≥Z>|I|`. ✔
* Rosser lower support: the even-i conditions imply `d≤D`, so including "d≤D" in (4) is harmless. The β=1, κ=1/2 lower
  function `f(s)=2√(e^γ/(πs))·asinh√(s−1)` agrees with `√(e^γ/(πs))∫₁^s dt/√(t(t−1))`, checked by differentiation. It is
  >0 at `s=1+6δ`. The dimension condition with `(1+C/log U)` follows from GRH for `(·/q)` at `Y≥W` (tail
  `≪U^{-1/2}log²(qU)`). Here `q≈L^{10}=e^{10w}<W=e^{w³}`. ✔
* Combined minorant `U₀Λ−(U₀−L₀)`, with `Λ=∑_{d|x}λ_d≤1_sift`. The pointwise check, in both cases
  `1_pre∈{0,1}`, holds (uses `U₀≥1, L₀≤1` resp. `U₀≥0, L₀≤0` and `Λ≤1`). ✔ Gap
  `(O(log w))^{2w²}/(2w²)! = exp(−Ω(w² log w)) = o(L^{-10})=o(e^{-10w})`. ✔ Term count and moduli:
  `π(W)^{2w²}=exp(O(w⁵))`, moduli `≤W^{2w²}·Bq²≤exp(w⁶)`, coprime to the d-support (primes ≥W). ✔
* The count `≫K/(BqL²)` with `B=exp(O(w²))` is `Kp^{−o(1)}`. ✔
* Reciprocity `(t/n)=(t/k)=(t/p)`. The `(−1)^{(t−1)/2}` factor from `k≡3 (4)` cancels against `(−1/t)` in
  `(k/t)=(−p/t)`. ✔
* Rank deletion: rows dependent ⇔ there is `f|n`, `f>1`, with `(t/f)=1` for all t; `f≠n` by the negative column; `j≥W`
  because n is presieved; the class count `2φ(B)/2^m` per residue mod 4; `B<W/2≤J`. The total
  `O(KL/(Bq2^m))=O(K L^{-68}/(Bq))`. ✔
* The lifts: II target `(−p/ℓ)`, I target `(−r/ℓ)`. The q row gives `(−1)(−1)(+1)=+1` in both cases; Hensel for ℓ odd
  with `(pG,k)=1`. ✔

### 1.3 §2: exponent budget — bookkeeping checked by hand, no numerics
* Global windows (`K=p^a`, `.4≤a≤.5`, `D≤Kp^{8δ}`, `|h|≤p^{50δ}`, `M=p^{o(1)}`). The amplitude
  `|h|R/(MN)∈[p^{.49},p^{.6+51δ}]⊂[p^{.48},p^{.63}]` holds exactly because `a∈[.4,.5]`. For the unweighted/Fejér sum
  `A=N∈[p^{.39},p^{.52}]`. ✔
* Free bound: with `ν=log(C/A)/log B`, `ν∈(.385,5.82)+o(1)`, and `j=max(2,round(ν+1))≤7`. The differenced second
  derivative lies in `[B^{−1.63},B^{−.45}]⊂[B^{−1.7},B^{−.4}]`, and the 2nd-derivative test gives `B^{.86}`. After at most
  5 Weyl–vdC steps with `H=B^{.01}` the saving is `≥B^{−.01/32}≥p^{−3.4·10^{−5}}`, comfortably `≤p^{−10^{−6}}`. ✔
* Bilinear (Cauchy with the long variable outside; free sum over the long variable):
  * diagonal `1/B′≤p^{−.03}`;
  * off-diagonal amplitude `(C/N)(|Δn|/B′)∈[p^{.48−.26},p^{.63}]`;
  * final `≪Np^{−5·10^{−7}+o(1)}`. ✔
* Case `l₁>p^{.25}`: every Rosser constraint involving l₁ is an upper bound or an interval in l₁. Vaughan with `U=V=p^{.04}`:
  * Type I has a free variable `≥p^{.17}`, same amplitude `C/P`;
  * Type II needs the long variable `≥√P≥p^{.125}≥p^{.11}` and the short one `≤p^{.26}`. ✔ (See fix 1.)
* Case `l₁≤p^{.25}`: prefix `m∈[p^{.05},p^{.30}]`, suffix `n≥p^{.1−δ}`. Cross constraints reduce to one ordering
  comparison and one `m≤B(n)` per fixed prefix length. The Fourier separation of the two comparisons costs `O(L²)`. ✔
* Rounding: the arguments `R/(Md)−b_d/M` are right, and dropping λ under the Fejér majorant is legitimate (positivity, `|λ|≤1`).
  Budget: `Kp^{−δ}` (small d) `+ Kp^{8δ−50δ+o(1)}` (Fejér mean) `+ Kp^{8δ−10^{−7}+o(1)}` (main polynomial) `≪Kp^{−δ/2}`. ✔
* Necessity of the device. The aim is `r>kp^δ`, which forces sifting level `Z>|I|`, so the level is necessarily beyond the
  length. For `a≤.5` the direct route (GRH primes in `[p/4s, p/4s+K/4s]`) fails because `K/4s<√(p/4s)`. So §2 is the
  genuinely needed step, and the range `[.4,.5]` is exactly where the exponent windows close. ✔

### 1.4 Not checked
* The primary text of Friedlander–Iwaniec, *Opera de Cribro* Thm 11.13 (the note also says "not rechecked"). Its exact
  error term and the uniformity of the `o(1)` at fixed `s=1+6δ`. Standard, but cited second-hand.
* The precise form of the GRH prime-character bound used (`O(√Y log²(qY))`).
* Fine details of the Vaughan partial summation, of the zero-extension uniformity in differencing, and of the
  cyclic-group Fourier mass constant.
* §4 comparisons with POINTWISE_SPECTRAL, TTL, HN and z132 GLN: not opened.
* Screens F2/F3 at 131, 241 and 4545: not replayed.

## 2. Challenges and failure points probed (all survived)
1. **Can (5) hold beyond length with absolute remainders?** No, and it doesn't claim to. It is a signed estimate
   that exploits the combinatorial structure of λ. The proof only uses that structure (prime factor l₁ large, or a
   prefix/suffix bilinear split). ✔
2. **Does the q-character really force r into every I lift, including high-debt and non-minimal ones?** Yes. The argument
   is the q row of the solvability condition alone, and it is independent of u. Census: 0 violations. ✔
3. **Is "x/r<kp^{−δ} with k<√p" consistent?** At `a=.5−δ`: `r≥p^{.5+3δ}` and `s≤p^{.5−3δ}/4<p^{.5−2δ}<kp^{−δ}`. ✔
4. **Is r≥Z compatible with r²|x or a second large inert prime?** Both are excluded by parity together with `Z³>p`. ✔
5. **Does the result say anything about the classes in (3)?** No, and the note says so (F4 and §4). ✔

## 3. Required fixes (by location)
1. **§2, bilinear paragraph.** As stated, the lemma covers `mn≍N` with `N∈(Kp^{−δ},D]` and a long variable `≥p^{.18}`.
   It is then applied to Vaughan Type II at total scale `P∈(p^{.25},Z)`, where the long variable is only `≥p^{.125}`.
   The proof covers this, because the free bound needs only `A≥p^{.11}`, but the statement does not. Restate it for
   total scale `P∈[p^{.25},p^{.53}]`, amplitude `|C|/P∈[p^{.48},p^{.63}]`, long variable `≥p^{.11}`, short variable
   `≤p^{.26}`, and both `≥p^{.03}`.
2. **§0 Label.** The signed Rosser remainder is the internal §2 lemma (5), not part of "the classical semilinear sieve".
   Split the label: "FI *Opera* Thm 11.13 main-term inequality (κ=1/2, β=1; primary source not rechecked)" and "§2
   lemma (internal)". Keep the repo form "Lean-checked Dirichlet GRH (unrefereed)".
3. **§0 "The new step is …".** Sifting short intervals at a level beyond their length, by ψ-sum exponential estimates on
   Rosser weights, is classical (e.g. the almost-primes-in-short-intervals literature: Iwaniec–Laborde; Halberstam–
   Heath-Brown–Richert; Harman, *Prime-detecting sieves*. Reviewer's recollection, not rechecked). Say "new to this
   campaign" and cite precedent. The note already disclaims priority, but "new step" reads as a methodological claim.
4. **§0 Result.** It should be one sentence (AGENTS §2); move the support/scope sentences to Scope. "Hard prime" in §0 vs
   "any `p≡1 (8)`" in §1: harmonize. Only `p≡1 (4)` appears to be used. Say so, or say where 1 (8) enters.
5. **§1 "The minimum in either type separately is <k/2".** Name the quantity (the least root u, hence the debt `h≤u<k/2`).
6. **Notation collisions.**
   * B is both the product of the t's and the progression-index scale (and `B(n)`).
   * D is both the sieve level and the gcd in `DA, DB`.
   * d is both the debt gcd and the sieve divisor.
   * h is both the debt and the Vaaler frequency.
   * j is three different objects.

   Rename the §2 and §3 copies.
7. **§4.** Label the comparisons with POINTWISE_SPECTRAL, TTL, HN and GLN as Assessment, with section pointers that
   the review can check. They were not verified here.
8. **Screens F2 and F3.** "No doubled divisibility at 131 or 241" and "no implication at 4545" are cryptic. State the
   actual failing step. For numerator 8, `p≡8x (k)` changes the q-row sign by `(2/q)`. For composites,
   `(x,k)=(x,n)` can exceed 1.
9. **Small arithmetic checks.** These have no committed script. Either commit a short replay script or state "hand
   substitution". (They are confirmed here, §1.1.)

## 4. Triage and STATUS
Endorse **NULL** with a WAVES line only, and no STATUS delta. Optionally, at export, add one line under FRONTIER §4
item 17 (large prime factors) or §6: "z133 LEVEL: at large `p≡1 (8)`, rel. Lean-checked GRH, there are `Kp^{−o(1)}`
levels where one inert prime `r>kp^δ` lies in every Type I coefficient and in no Type II coefficient. The payment test
reduces to two classes on `Div(s²)`, and these classes are not forced." Cross-lab review: this file (1 of 1).
