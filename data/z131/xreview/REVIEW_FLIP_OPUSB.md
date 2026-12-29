# Hostile cross-lab review B of z131 FLIP at `c34429bf1`

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show c34429bf1:notes/z131/FLIP.md` (the only
file in `a0563abc2..c34429bf1`; no scripts or data in the diff). Input pinned as instructed: DENSE at `76f61b8d4`.
Focus: §§3–5 (Δ, the pivot/tensor moment, the rank-failure count, rare profiles, the final margin), and the §1 lift.

## 0. Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** for STATUS and STATUS delta none are right. This is **not** a CLAIMED proof of ES
or of any listed relaxation. I found **no mathematical error** in §§1–5. Every deduction I checked holds as written,
including the hidden-dependence, multiplicity, endpoint and union-bound points the parent flagged (§2 below). The fixes
are form, notation and scope. None changes the theorem, the label class or the triage.

## 1. What the note proves (restated to fix scope)

At a DENSE arrival b (`X<b<2X`, `B|b`, `B=lcm(1..A)²`, `A=⌊.05w⌋`) take the small level `k=4bV−p`, `V=⌈p/4b⌉`,
`x=bV`. If the M-primes of x (columns) span `F₂^{ω(k)}` in the signs `(r/l)`, `l|k`, even after deleting any `≤10⁻⁶w`
columns, then for each T there is a lift with `b|credit`, `debt ≤ k/(A+1) < 4b/(A+1)`, `Gu²≤p^{.2+o(1)}`. (1) bounds the
W-weighted mass of non-good b by `X/(B L^.13)`, which is below DENSE's `X/(B L^.10)`. The lift is **not** a minimum at k,
does not keep H, and its debt is only smaller than b by a factor `≍w`. Scope §0 says all of this correctly.

## 2. Line-by-line checks

### §1 lift (hand-checked and toy-replayed)
* `k<4b`, `k>0`: `4b∤p`. `k≡3 mod 4`: all six Mordell classes are `1 mod 24`. `(b,k)|p` so `(b,k)=1`. `(k,x)=1` since
  `4x−k=p`. `(B,k)=1` since `k≡−p mod B`. ✓
* `g` exists from full span; Hensel lifts at odd `l^e‖k` since `l∤Tg`. `−T g₁²/(4gb²)` is a square mod k iff `−Tg` is. ✓
* `c>0`: `a²|B|b` gives `(a,k)=1`, so `k∤az`. This also shows every prime of k exceeds A, so `k>A` and the Dirichlet bound
  `c≤k/(A+1)` is consistent with `c≥1`. (The note's one-line reason is right but terse.)
* `g₁a²|b` (coprime, `(g,B)=1` as M-primes `>A`), `g₂|V`, `G=ga²|x`. `4Gu²≡4ga⁴d₀²z²≡−T(a²d₀g₁/b)²=−T`. ✓
* `x/G=d₀·V/g₂`, so `d=d₀(c,V/g₂)`, credit `bg₂(c,V/g₂)`, debt `c/(c,V/g₂)`. ✓ `Gu²≤g·b²k²≤p^{.2+o(1)}`. ✓
* Note: debt `<b` needs `A≥4`, i.e. `w≥80`. Covered by "sufficiently large p" but worth one clause.

### §2 arc and counting rule
* Arc: in `s` (progression of step m), `f^{(i)}≍Y Z^{−i}` with `Y≍jp/(mX)`, `Z≍X/(Bm)`; `log Y/log Z=19±O(10⁻⁸)` for
  `j≤p^{10⁻⁹}`, `m≤p^{2σ}`, `B≤L`. 18 differencings with `h≤Z^.01`: second derivative `∈[Z^{−1.01},Z^{−.81}]`. Second
  derivative test normalized: `≤Z^{−.4}+Z^{−.49}`. Back-substitution `Z^{−.01/2¹⁸}=p^{−1.9·10⁻⁹}`; Erdős–Turán with
  `K=p^{10⁻⁹}` gives per-pair error `≪p^{−10⁻⁹}`, stronger than the stated `p^{−10⁻¹⁰}`. ✓ `V≡v mod m` ⇔
  `{p/(4Bmt)}∈((v−1)/m,v/m]` (half-open; endpoint convention harmless). ✓
* Bonferroni: order `d≈10⁴w` gives moduli `≤exp(O(w L^{1−η}))=p^{o(1)}<p^{2σ}` eventually, term count also `p^{o(1)}`.
  Omitted term `(6w)^d/d!≤(6e·10⁻⁴)^d=L^{−6·10⁴}` against `e^{−μ}≥L^{−6}`. ✓
* Local probabilities `2/r−1/r²`, `(r−1)/r²`, `(1+(−p/r))/r`; pair coincidences `x∧k` impossible (`r|p`), others
  `O(1/r²)`; sum `O(L^{−19})`. ✓ `E W²≤∏(1+6/r)=L^{6S}`; Cauchy–Schwarz makes every deletion of mass `≤L^{−9}` cost
  `o(L^{−1})` in W. ✓ The `>100w` tail is `≤(5e/100)^{100w}=L^{−199}`. ✓
* Poisson/Stirling: `(μ)^n/n!·e^{−μ}≤L^{−hD_λ(a)}` with `μ=λhw`, `n=ahw`, no small-n issue since `n!≥(n/e)^n`. The
  `(hw+o(w))^n` with `n=O(w)` costs `e^{o(w)}=L^{o(1)}` (the same first-block point DENSE later made explicit). ✓

### §3 multiplicities (the "tensor pivot")
* `R^q≤#{q-tuples in the maximizing dyad}`, all pairwise within `ℓ`. ✓
* Block-i columns lie in `span(𝟏, 0⊕V_i)` of dim `≤d_i+1`, so `d_i+1` fixed coordinate rows determine the block:
  `≤R_i^{d_i+1}` matrices, with `R_i=2^{m_i}` or `binom(m_i,⌊.6hw⌋)` (**per-block** profile — correct for profiled P). ✓
  Finitely many nested-space chains: `O_{q,N}(1)`. ✓
* Pivots: a basis of `V_1` chosen top-down (`d_i−d_{i+1}` in block i). With nonpivots fixed, the pivot logs lie in
  `P^{−1}(box)` for a nonsingular `{−1,0,1}` minor P, hence each in an interval of length `O_q(1)` whose position depends
  only on nonpivots. Harmonic cost `O_q(L^{−(i−1)h})` since `log r>L^{(i−1)h}`. Abel: `∑(i−1)(d_i−d_{i+1})=∑_{i≥2}d_i`. ✓
* Exponent: `∑e_i(d_i+1)−h∑_{i≥2}d_i+2 = ∑e_i+2+∑d_i(e_i−h)+hd_1 ≤ 72+qΔ+qh` using `d_i` nonincreasing, `Δ≥0`. ✓ With
  `e_i−h=h(a_iℓ−1)` resp. `h(H_p(t_i)−1)` this is exactly (4). Markov at `q=10⁶`, `h≤.0005`: `L^{200−1500}`. ✓
* **No hidden dependence:** the bound forgets avoidance constraints and other lists and only uses `P(list|x)≤∏2/r`
  (resp. `≤∏2/r` for F); this is an upper bound, so dropping the other lists is legitimate.
* §3.2: block packing (`≤C` blocks, bounded large-prime multiplicity), `τ` submultiplicative, `P(d|(b/B)V)≤τ(d)/d`,
  Euler product `L^{2^{CQ+1}η+o(1)}` (primes `<L²⁰` give `(20w)^{O(1)}=L^{o(1)}`). Markov: `L^{1−100}`. ✓ This forces
  `η<2^{−(10^{20}+1)}` (C=10¹⁵, Q=10⁵): legitimate for a fixed η, but see Fix 3.
* (5) second part: divisor count `≤τ(Y)·R_x`, M-part squarefree after §2. ✓

### §4 rank failure (the "flip")
* Failure after deletion ⇒ a nonzero dual vector, i.e. squarefree `d>1`, `d|k`, `(r/d)=1` off `≤10⁻⁶w` columns. ✓
* Flip: `(r/k)(k/r)=(−1)^{(r−1)/2}` as `k≡3 mod 4`, so `(r/k)=(−k/r)=(p/r)=(r/p)` using `k≡−p mod r`, `p≡1 mod 4`. Jacobi
  multiplicativity in the denominator needs no coprimality of `d,k/d`. ✓ `k/d=d` is impossible (`k` not a square).
* Nonprincipality: `(·/d)` for squarefree odd `d>1`; `(·/f)χ` for any odd `f<p` (ramified at p), including `f=1` and
  non-squarefree f. ✓ Moduli `≤4fp<p²`; GRH reciprocal bias from `L²⁰` is `≪L²·L^{−10}`. ✓
* §4.1: `P(f|k)=φ(f)/f²·1[(f,4B)=1]`. Convolution `∑_s (hw)^s/s!·(hw)^{m−s}/(m−s)!=(2hw)^m/m!` ✓. Exponent per block
  `−3+a−a log a+j−j log j+jℓ = −[D₂(a)+D₁(j)+(a−j)ℓ]` ✓ (recomputed). Non-M Euler factor `L^{η+o(1)}` ✓.
* §4.2: pairs `(f,g)` in `(Y,2Y]×[1,8X/Y]`, `fg≡−p mod 4B`: `O(X/B)` pairs, both sides `≥p^σ` so residue errors are
  `p^{o(1)−σ}`. x-hit at r: `fg≡−p`, sign `=ε(r mod 4, f mod 4)·(f/r)`, so `(r−1)/2` of `r²` pairs per sign. k-hit
  `(2r−1)/r²`. Per-block exponent `−[D₁(a)+D₁(j)+(a−j)ℓ]−1`; `O(L)` dyads `×L^{−S}` gives `L^η`. ✓ (recomputed)
* **Multiplicity b→k:** k fixes x; b ranges over divisors of `x/B` in `(X/B,2X/B)`. The divisor-count part of (5) is a
  function of x alone, and the bad property and `(a,j)` are functions of k alone, so "x arising from one retained b"
  suffices; no change of measure. ✓ `R=Δ_x−∑h(a_iℓ−1)` ✓ (algebra rechecked, `D₁=D₂+aℓ−1`). (9) dominates (8) as `R≥0`.
* Union bounds: 2 test types, `O(L)` dyads (in exponent), `L^{o(1)}` profiles, deletion sets
  `∑_{i≤10⁻⁶w}binom(100w,i)=L^{1.94·10⁻⁵}` (computed) `<L^{ε₀}` with both signs at equal mass in each case. ✓

### §5 margin (all constants recomputed)
* Weights: D₂(a), D₁(j) at 1; `(a−j)ℓ` at .3; D₁(t) at .7; R at .3. Matches (10). `min(A,B)≤A^.7B^.3` ✓.
* `2(1−2^{−.3})+1−2^{.3}=.144351`; `2(1−2^{−.6})+1−2^{.3}−.3=.149348`; brute grid minimum `.144358/.149348`. ✓
* `max_{t≥.6}(H−.7D₁)=.965141` at `t≈1.7911`; `g′(1.79)=.00071`, `g′(1.8)=−.0060`; concavity
  `g″=−.6/(t(t−.6))−.7/t<0`. ✓ Hence `Δ_F≤.7∑hD₁(t_i)`. ✓
* Final: `.1443(1−.001)−(.002+.3(.0041))=.1409>.13`. DENSE: `.005+.995·D(.6)=.0980≤.10`. ✓ `B=L^{.1+o(1)}≤L^{.15}` ✓.
* Heuristic sanity: typical b (`a=2,j=1,t=1`) has (10) saving `.3ℓS≈.208` (raw bad probability `L^{−ℓS}`), well below DENSE's `L^{−.0935−η}`; the
  geometric mean only has to handle atypical profiles, and it does block by block on both sides of the R-cutoff.

## 3. Stress tests that did **not** break it
1. Rows outside M (primes `<L²⁰` or `>exp(L^S)` of k): small f absorbs them in the Euler product, large f in the free
   factor. No profile of those rows is needed. ✓
2. Columns shared by b and V: `g₁` absorbs them; M-squares deleted only in the counting, not needed for the lift. ✓
3. `f=1` (d=k): test `χ(r)=1`, nonprincipal, costs `2^{−n}`; this is exactly the one forced relation from reciprocity. ✓
4. Squares among f in §4.2: the count is over residues, not over squarefree f; enlarging is an upper bound. ✓
5. Few-column b (rank fails trivially): included in the count; `D₂(0)=2` and `R≤S` handle it. ✓
6. Rich-F b (large W): `Δ_F` concentration is beaten by `.7D₁(t)` with slack `.035h` per block. ✓
7. Circularity: DENSE at `a2037c810` cites FLIP §3.1 (at a later `56f6ae5e3`) only in an *optional* comparison; DENSE (1)
   does not depend on FLIP. Not circular. ✓

## 4. Independent replay (scratch `mktemp -d`, uv, `ulimit -v 2000000`, <10 s each)
* Constants of §§4–5 and DENSE (1), and the `ε₀` binomial at `w=10³,10⁵,10⁸`: all as above.
* Toy algebra of §1 and the flip: 60 primes `p≈10⁶` in the six classes, 15 random `b=36·n` each (A=3, B=36), all primes
  `>A` of x as columns, brute-force g and z. **900 states**: `0<k<4b`, `k≡3 mod 4`, `(b,k)=(k,x)=1` every time; flip
  `(r/k)=(r/p)` held at **every** column. **957 lifts** (both T): `x%G=0`, `k|T+4Gu²`, credit `=bg₂(c,V/g₂)`, debt
  `=c/(c,V/g₂)`, `b|credit`, `debt≤4b/(A+1)`: **0 failures**. (843 (state,T) had no g — rank failure is common at toy
  size; this says nothing about (1).)

**Not checked:** GRH and its prime-character input; full vdC bookkeeping beyond the exponent ranges above; DENSE §§1–3
(relied on reviews `a3aeb2754`, `10d970796`); any numerics of (1) (vacuous at any computable p); the deletion-robust
prescription in practice; Lean; priority; later FLIP revisions (`56f6ae5e3`).

## 5. Required fixes by location
1. **§0 Result:** "`10⁻⁶ log₂p` columns" — the body uses `10⁻⁶w`, `w=log log p`. `log₂` reads as binary log (a factor
   `≍L/w` too large). Write `10⁻⁶ log log p`.
2. **§0 Label / links:** at `c34429bf1` `notes/z131/DENSE.md` does not exist (DENSE is on `side-agent/z131-dense`). Pin
   "DENSE (1) and §1 definitions at `76f61b8d4`" explicitly and record that DENSE's later edits (`a2037c810`) keep (1),
   W and the block partition unchanged. Add DENSE's review status.
3. **§0 Label or §3.2:** state that §3.2 forces `η<2^{−(⌈10/σ⌉·10⁵+1)}`, `N≥2000`, debt `<b` needs `w≥80`: numerically
   vacuous, purely qualitative (as DENSE now says of itself).
4. **Notation (§§1,3–5):** a, j (Dirichlet multiplier/integer vs profiles `a_i,j_i` vs DENSE's `a=.60` vs frequency j),
   R (§3.1 concentration vs (9)), d (gcd, divisor of k, dimension `d_i`, Bonferroni order), m, h, g. Rename at least
   the Dirichlet pair and the (9) remainder.
5. **§1:** add "`a²|B|b` gives `(a,k)=1`; hence all primes of k exceed A and `c≥1`".
6. **§2.2:** state the modulus bound `exp(O(wL^S))≤p^{2σ}` for the Bonferroni expansion explicitly, since the arc lemma
   is only for `m≤p^{2σ}`.
7. **§3.1 "Uniform variant for DENSE":** not used in the proof chain; mark it as a remark (it is cited by later DENSE).
8. **Review line:** cite this review; one Opus review so far.

Triage: **NULL** (pointwise partial descent). STATUS delta: none. No master-file change needed.
