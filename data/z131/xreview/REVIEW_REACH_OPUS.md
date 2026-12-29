# Hostile review — z131 REACH at `454061169` (Opus 5.5, cross-lab review of Astra work)

**Object.** `git show 454061169:notes/z131/REACH.md` (the only file changed in `a0563abc2..454061169` for this lane; no
scripts or data). Inputs read at their pins: MESH `dd56f954c` (§§1–5 in full), MANY `889501821` (§§1–6 in full),
INTERSECT `23d29bcd8` §0–§1 (statement only), COVER `7af65bd99` §§1–3 (statements, constant condition), COSINE
`7af65bd99` §4 (7), COUNT §2 (headers only), SIDESTEP `4a6e06976` §0–§1 (interface only).

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** (conditional partial transfer) agreed; STATUS delta none agreed. No
CLAIMED proof of ES; no major flaw found. The fixes concern provenance, label placement and three clarifications. No
numerical error found.

## 1. What was checked, line by line

**Handoff parameters (§1).** `D` = product of `d=⌊.002w/log w⌋` primes in `(w²,2w²]`: `log D=(.004+o(1))w`, `2^d=L^{o(1)}`.
This is inside MANY's `[w²,2w³]`, `D≤L^.007`, `D|B`, `D|v` (here `B=D`, `v=0`), and inside MESH (4)'s explicitly allowed
`B`. MANY's `s≤z=2^{w−d/3}<L` ✓. MANY §6's failure weight `2^{−2d/3+o(d)}+O(L^{−2+o(1)})` is `≤exp(−κd)` with e.g.
`κ=.4`, and `d∼d_*`, so MESH (4)'s deletion interface applies ✓. The `.390294…=𝒟(2)+.004` b-count follows from MESH
(4)'s `μ(A∖E)≥L^{−(2ℓ−1)−o(1)}` times `X/B=X L^{−.004−o(1)}` ✓.

**Inverse estimate (5), the main new content.** Checked:
* *Per-c multiplicity decomposition.* Tuples at c ≤ Σ over divisors n of `F_g(c)` in `(4X−1,8XL]` of the number of
  `s≤L` with `s|(n+1)/4`. Split `n=y·m` with `y|Y` (non-`M_g` part) and m a squarefree `M_g`-divisor in one of `O(w)`
  dyads; so tuples ≤ `L^{o(1)}·τ(Y)·O(w)·R` ✓.
* *(6) via MESH §4.* Replacing `binom(m_i,j)` by `2^{m_i}` gives `e_i=h t_i ℓ`, `∑e_i≤100ℓ`; the projected columns,
  pivot minors with entries in `{−1,0,1}`, `(1+2^q)^{qN}` space count, harmonic pivot cost `(1+q!)L^{−(i−1)h}`,
  nonpivot padding `exp(2w)` and the telescoping `∑d_i(e_i−h)≤qΔ` are all unaffected by allowing arbitrary rows.
  `(100ℓ+2)w<100w` ✓; Markov at `Δ+h+300/q` gives `exp(−200w)` per profile ✓; moduli `p^{o(1)}<|V|` ✓; no p-adic
  or `pg` root issue since `M_g⊂[L^C,exp(L^{1−η})]` ✓. Heuristic sanity: divisors in a dyad at log-height `L^{kh}` ≈
  `2^{∑_{i≤k}m_i}/L^{kh}`, i.e. exponent `∑_{i≤k}h(t_iℓ−1)` — matches Δ.
* *The two inequalities.* `𝒟(t)−(tℓ−1)` has minimum 0 at `t=2`; `𝒟(t)+1−2(tℓ−1)` has minimum 0 at `t=4` (replayed on a
  grid, §3). Prefix summation: `2Δ≤∑_{i≤k}h𝒟(t_i)+kh≤I+1` ✓. Hence `I>1.80 ⇒ I−Δ≥(I−1)/2>.40` ✓.
* *Bullet 1 (s-multiplicity).* Proportion with ≥`a=⌊w/√log w⌋` small prime factors ≪`(log w+O(1))^a/a!=L^{−(1−o(1))√log w}`;
  otherwise `binom(a+w/ℓ,a)=exp(O(w log log w/√log w))=L^{o(1)}` ✓. Root count `≤2^{ω(n)}` (n odd, `(n,p)=1` as
  `n<p`, primes of squarefree g appear to exponent one) ✓; V shorter than n ✓; Cauchy with `∑τ_4≪XL^4` gives
  `L·(XL^{−29}·XL^4)^{1/2}=XL^{−11.5}` ✓.
* *Bullet 2 (M_g-squares).* `XL^{1+(5−C)/2}` for `C≥40`; `XL^{3−C}` via `2^{ω(r²m)}≤2τ(m)` for `20≤C<40` ✓.
* *Bullet 3 (τ(Y) moments).* `F_g(c)≤X^{22}` ⇒ ≤88 primes above `X^{1/4}`; greedy packing into ≤89 blocks ≤`X^{1/2}`;
  `∏x_k≤∑x_k^{100}` ✓. Euler product over `r∉M_g`: `∑1/r=O(log w)+w^.4+(ηw+O(1))=O(w^.98)` ✓ (the top range
  `(exp(L^{1−η}),X^{1/2}]` contributes `ηw`). Truncation at `L^ε` and Cauchy against COSINE (7) ✓.
* *Large-hit tail.* Unordered list bound `≪XL^{1−100log(50/e)}`; second moment of ≤100w-prime squarefree `M_g`-divisors
  `≤∏(1+6/r)=L^{6+o(1)}` with CRT errors `p^{o(1)}` ✓.
* *Consequence.* For `I≤1.80`: `L^{Δ}XL^{−I−.405}≤XL^{−.405}`; for `I>1.80`: `XL^{Δ−I}≤XL^{−.40}`; times `2^d`, `O(w)`
  ⇒ `O(XL^{−.399})` ✓, also with the fixed-partition `L^{.0001}` (`−.3999<−.399`) ✓. Sanity: `T_g(V)≈X·w=XL^{o(1)}`,
  matching (5) at `E=V` (the `t≡2` profile has `Δ=I`).

**Endpoint (§3).** (7): disjointness of `c≡0` from the roots of `F_g`, total no-hit mass `2(1−η)w`, list factor
`((1−η)w)^{vw}/(vw)!` ⇒ `L^{−I−𝒟(v)+o(1)}` ✓; `𝒟(.2)=.4781>.47` ✓. (3)⇒(2): worst exponent over `v∈[.2,100]` is
`−.41685` (at `v=1/2`), margin `.0119` ✓ (replayed). Short roots: COVER §1 needs `γ<ρ log 2` (`.686<.68968`) and
`C>2ρ log2+γ+2≈4.07` (`C≥20`) ✓; the union over `(j,e,list)` is correctly weighted by CRT reciprocals
`≤∏(1+2/r)=L^{2+o(1)}`, not counted (a naive union over `2^{vw}` values of e would have failed) ✓;
`N′L^{−.686}≤2XL^{−.006}<XL^{−.005}` and `2XL^{−.005}<X−1≤N′` ✓. Distinct counts: `XL^{−.390294}` b's vs
`XL^{−.399}` lost tuples (margin `.0087`) ✓; `−.390294−1.40=−1.7903>−1.80` ✓.

**Locks and lift algebra.** For `(F,a,y)`: `R=4F−1`, `u=(F/a)y`, `k=(p+4au²)/R`. Checked by hand: integrality from
`4F≡1 (R)`, `k≡3 (4)`, `Rx=F(p+(F/a)y²)`, `(R,F)=1`, `(V′,y)|p`, `d′=F/a`, credit F, debt y; Hensel/CRT roots since
`−pe` is a unit mod each prime of `N′` (`q|e⇒N′≡−1 (q)`, `p>N′`). CHARGE §3 bounds `Gu²≤p^{.2+o(1)}`,
`x/k≤p^{.05+o(1)}` ✓ (CHARGE itself not re-audited). Debts strictly decrease: `H>8X>2X>b>X>X/2>c>X/4>2XL^{−.005}>z` ✓.
F1 row: for odd `r|F`, `(r/4F−1)=1` by reciprocity, so all-split forces `(p/N′)=−1` ✓ (replayed).

**Replay (sympy, one process, <1 GB, <90 s, scratch `mktemp -d`).** Constants `𝒟(2)=.386294`, `𝒟(.2)=.478112`,
`.995ℓ=.689681`, `.9ℓ=.623832`; grid minima of both Δ inequalities = 0, `min(𝒟(v)+vℓ)=.5`; (3)⇒(2) margin `.01185`.
Lift algebra on 1145 random `(p,F,e,z)`, `p∈[10^{13},10^{13}+3·10^5]` hard classes, `F<300`, e a random squarefree
divisor of F, z the least positive root: all identities, `0<k<p`, `k≡3 (4)`, credit F, debt z and `(p/R)=−1` hold
(0 failures). Script core:
```
u=(F//e)*z; k=(p+4*e*u*u)//R; x=(p+k)//4; dd=gcd(u,x//e)
assert (p+4*e*u*u)%R==0 and k%4==3 and x%F==0 and e*dd==F and u//dd==z and jacobi(p,R)==-1
```

## 2. Challenges and required fixes (by location)

1. **§0 Label / all links — provenance (required).** MESH, MANY, INTERSECT (and SIDESTEP) are **not in the tree at
   `454061169`**; they live on sibling branches `side-agent/z131-{mesh,many,intersect,sidestep}`, so the relative links
   are dead in this commit, and all four inputs have `Review: none`. Add "(inputs unreviewed at their pins)" to the Label
   and ensure the export lands them with REACH (or cite paths by commit). The two-drop count is only as good as
   unreviewed MESH §§1–5 and MANY §§1–6.
2. **§0 Label — Hughes placement (required).** "These include the sibling adaptations of Hughes…" follows the
   three-drop sentence and reads as if only (B)'s chain used it. (A), hence the third level `(bs,c)`, the `XL^{−.39}`
   b-count and the `XL^{−1.80}` c-count, rest on MANY→INTERSECT→Hughes §§4–9 proof internals (unrefereed, unaudited).
   State this in the two-drop clause. (5) alone does not use Hughes.
3. **§1 (3) — SIDESTEP pointer (required).** "This is the intended SIDESTEP interface" names a note absent from the
   tree. Link `[SIDESTEP](SIDESTEP.md) 4a6e06976` or drop. The interface matches (3) verbatim except that SIDESTEP (1)
   carries an additive `O(XL^{−7})`. Let (3)/(2) allow an absolute `O(XL^{−3})` (absorbed by (5) at `L^{1.40}`), so that
   the interface is literal.
4. **§0 Label — inputs (minor).** Add COUNT §2 (Stirling step of (7)) and Hensel, Cauchy–Schwarz, Markov, and the
   COSINE (7) packing to the inputs of (5).
5. **§2 end — ε→0 (minor).** "ε tending to zero sufficiently slowly" is a valid diagonal argument, but its Euler factor
   is `1+O(2^{100a}/r)`, so it needs `a(ε)≤c log w`. Either say so or state (5) with `L^{ε}` for fixed ε: every downstream
   use has a fixed margin (`.0087`, `.0097`), so fixed `ε=.001` suffices.
6. **§3 "each retained c costs at most `L^{1.40+o(1)}`" (clarify).** Retention is per pair `(c,g)`. A c may have
   `I≤1.80` for one g and `I>1.80` for another; the latter tuples are in the discarded `XL^{−.40}`. Say so.
7. **§1 Theorem wording (minor).** "Under (A)" suggests a hypothesis; (A) is supplied (rel.) by MANY. Write "Using
   (A)". Make "three/four Type II lifts" = levels explicit (two resp. three arrows), matching §0's "three strict
   decreases".
8. **(B) plausibility (recommended, not required).** Add the expected-count heuristic. The all-split test for some
   `e|c` is an `F₂`-span event with probability about `2^{vw−ω(N′)+1}`, so `E#≈L^{.68−(1−v)ℓ}`. This is positive only
   for `v>1−.68/ℓ≈.019` (covered: `v<.2` is handled by (7)), and (3) is exactly `L^{.07}/E#` for `v≤.9`, i.e. a
   Chebyshev-level second-moment demand. With this, (B) does not look like an ES-strength or obviously false hypothesis.
   No numerical evidence for (B) is possible at feasible p (`w≈3.5`).

**Stress points that held.** Adversarial tuple choice per b (handled by counting all tuples). The union over `2^{vw}`
multipliers e in coverage (handled by weighted CRT). The g-bank multiplicity (`2^d=L^{o(1)}`). The s-multiplicity
(no fixed exponent lost). `I>1.80` landings (`2Δ≤I+1`). The fixed-partition loss. Whether `.995w` exact `M_g` primes is
atypical (no: the mean is `w−w^.98−O(log w)`, which is above `.995w` asymptotically).

**Scope and labels.** The §0 scope (fixed p, minima at chosen levels, not over levels; no descent, no debt one, no ES)
is accurate. The CONDITIONAL label on (B) for the third drop is correct. The "Limits" paragraph is correct: any
threshold `>.390294` works with the growing mesh, and the method's worst case `Δ=(I+1)/2` (prefix hits `t≈4`) caps the
c-count near `L^{−1.79}`.

## 3. Coverage

Checked: all of REACH line by line, MESH §§1–5 and MANY §§1–6 as used at the interfaces (parameters, deletion
clauses, (2)–(4), §4 moment mechanics), the COVER §1 constant conditions, COSINE (7), the SIDESTEP interface.
**Not checked:** INTERSECT's proof, the Hughes adaptation and MANY §§2–5's analytic content; the MESH §5 selection
argument beyond plausibility; the CHARGE §3 lock proof; COVER §1's proof; the GRH inputs. No numeric test of (B) or (5)
(asymptotic only).
