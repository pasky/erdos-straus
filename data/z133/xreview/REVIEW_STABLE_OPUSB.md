# Cross-lab review B of z133 STABLE (Opus, hostile, independent)

Pin: `b6ba9dc87:notes/z133/STABLE.md` (the only file in `64dabdfcc..b6ba9dc87`; no scripts/data).
Reviewer worktree: side-agent z133-rstableb. Inputs consulted at `64dabdfcc`: CHARGE §§1–3, DILATE §§1–3, SMOOTH §§0–1, SEAM §§0–4.

## Verdict: **HOLD** (theorem for R≥2 not proved as written; R=1 survives; a repair exists on paper, needs rewrite + re-review)

Not a CLAIMED proof of ES. Triage NULL agreed. A major flaw was alerted to the parent mid-review.

## 1. Major flaw — §4 backward pruning loses a factor B per level

Normalize as the note does: `U_i` = discarded states at stage i over `K_i/B`.

* A failing full-span parent has, for some (type, g, root class), `≫ K_{i+1}/(B K_i L³)` discarded children (by (5) with `q=k_i`; the `1/B` is the cost of `B|c`). Correct as stated.
* Each discarded child has `≤ L^{o(1)}` preimages (§3 inverse bound). Correct as stated.
* Discarded children number `U_{i+1} K_{i+1}/B`.

Edge counting gives `#failing parents ≤ U_{i+1}(K_{i+1}/B)·L^{o(1)}·B K_i L³/K_{i+1} = U_{i+1} K_i L^{3+o(1)}`.
Normalizing by `K_i/B`:

    U_i ≪ L 2^(−n) + B · L^{3+o(1)} · U_{i+1},

**not** `L^{3+o(1)} U_{i+1}` as in §4. The `B` cannot be absorbed: `B ≥` product of `n+1` distinct primes `≫ 2^n`
(here `log B ≍ 20 n log L`, i.e. `B = L^{Θ(w)}`, not `L^{o(1)}`), while the rank-failure fraction in (7) is
genuinely of order `L 2^(−n)` (a prime `ℓ|k` with all bank signs +1 already has density `≍2^(−n)`). So the
recursion is vacuous from `R=2` on.

Root cause (same structural point as DILATE §3, which §0 says this note beats): the average number of
(parent, choice) preimages per child is `≈ C/B ≪ 1`, but the inverse bound only controls the maximum
`L^{o(1)}`. The rank-failing children (fraction `L2^(−n) ≫ 1/B`) could, as far as the argument shows, cover every
child that has a parent at all. Consequently even the *existence* of a single length-2 chain with full span at
`k₁` is not proved, not just the "for every type/g/root" robustness.

What survives at the pin: **R=1** (launch minimum `b₀` → one full-credit exhibited drop at `k₀`, either type).
There only the stage-0 rank deletion is used, against a conditioning modulus `t ≤ 2L¹²`:
`U₀ ≪ L2^(−n) = L^{1−69(R+1)} = o(L^(−16))` and the launch count `K₀/(B t L³)` both carry the same `1/B`. ✓

### Repair (checked on paper by me; not in the note; needs the author's rewrite and re-review)

Use stage banks `B_i` with `n_i` primes (one common negative-sign prime Q; others distinct in `(L²⁰,2L²⁰]`).
Redoing the edge count, the factor is the **parent** bank:

    U_i ≪ L 2^(−n_i) + B_i L^{3+o(1)} U_{i+1},   U_{R−1} ≪ L 2^(−n_{R−1}),
    U₀ ≪ Σ_j L^{1+3j+o(1)} (∏_{l<j} B_l) 2^(−n_j).

Choose `n₀=⌈100(R+1)w⌉` and `n_j ≥ 21 log₂L · Σ_{l<j} n_l + (3R+20) log₂L`. Then `U₀=o(L^(−16))`,
`n_j=O_R(w^{j+1})`, `B_j=exp(O_R(w^{j+2}))=p^{o(1)}`. Checks: g-menu `(n_j+2)^{O(1/ρ_j)}=L^{o(1)}` (inverse
bound unchanged); (7) unchanged with `n_i`; (5) needs `(q,B_{i+1})=1` for `q=k_i`, true since bank primes
`<2L²⁰<p^{ρ_i}` and `k_i` is rough; launch gcd `(b₀,(t+1)/4)=1` unchanged; `N=p^{e−O(η)−o(1)}` unchanged.
So banks must **grow forward** (equivalently shrink in the backward-pruning order). Shrinking forward fails:
`U₀ ≪ … + B₀L³U₁` needs `n₁ > log₂ B₀ > n₀`.

## 2. Line-by-line audit of the rest (all hand checks)

* **§1 DILATE reading / type.** `G=x/g`, `u=gc` gives `x/G=g`, so `d=(gc,g)=g` for **every** c: exact gcd,
  credit `x_i`, debt c. `T+4Gu²≡T+pgc²`, giving `α=p/T`. ✓ Both types need only `g|B|b_i|x_i`. ✓
  "Not minima": `c>k_i` since `X_{i+1}/K_i=p^{δ_i/2}`; reducing c mod `k_i` gives a full-credit lift with the
  same g and debt `<k_i/2<c`. ✓ (Framing: the exhibited power drop is therefore dominated by a larger full-credit
  drop at the same lift family; the large-dyad c is chosen only to make the next level viable. Say so in §0.)
* **(1)/(2) bookkeeping.** `a_i>.99a`; `X_i/K_{i−1}=p^{e_i}`; `b_i/b_{i+1}>p^{δ_i/2}/2`; onset remark
  `log p>2^{80/a+1}log 4` ✓. `K_{i+1}>K_i` since `δ_{i+1}<δ_i/2`, so levels increase strictly; `k_*≈p/t` exceeds
  them ✓. Distinct children ⇒ distinct `b_{i+1}` (V-interval length `K/(4b)<1`) ✓.
* **§2 (6).** Main term `K log2/(4BqAJ)` ✓; `F=hp/(JX)` ✓; `θ=(1−a_i)/e`, `D−θ∈(.5,1.5]` ✓;
  `λ∈[p^{−1.5e−η},p^{−.49e+(D+20)η}]⊂[p^{−1.55e},p^{−.4e}]` ✓; second-derivative saving `≥p^{.18e}` ✓;
  `D−2` Weyl–vdC steps give `p^{−e/(100D·2^{D−2})}` ✓, and `>p^{100η}` holds with room since
  `log₂(1/η)=40/e ≫ D ≈ 1/e` (also at the tower-small later `e_i`) ✓. ET discrepancy `p^{−19η}` ✓; error
  `Np^{−18η}` vs main `Np^{−δ}/J≥Np^{−η−η²}` ✓. Sieve error sum `≪Xp^{−15η}/(Bq)` ✓.
* **Local densities.** `3/r−2/r²` off `2B`, `2/r−1/r²` on `2B` ✓ (recomputed). `(q,A)=1` because `ρ_i<ρ_{i−1}`
  ✓. Hard-prime classes make `2,3,5,7` residues, so `Q≥11`; `g(2)=3/4`, `g(3)=7/9` `<1` ✓. Dimension-3 lower
  bound `≫L^{−3}` ✓ (fundamental-lemma constants not re-derived).
* **§3 sign/rank.** `(r/k)=(−k/r)=(p/r)` for `k≡3 mod 4`, `k≡−p mod r` ✓ (also machine-checked). `(Q/k)=−1`
  forces `h<k` (squarefree k) or `h≤rad k<k` ✓; `(r/(k/h))=(r/k)(r/h)` valid with overlap ✓; `f∈[p^{ρ_i},√(2K_i)]`
  ✓; `O(2^{−n})` fraction mod `4P` per dyad, `O(K/(Bf))` levels per f ✓ ⇒ (7) ✓. States per k `≤2^{1/ρ_i}` ✓.
  `≤⌈1/ρ_i⌉` columns ✓; Hensel at `ℓ∤2αg` ✓. Inverse bound: `1+αgc²<p³`, `≤2^{3/ρ_i}` rough divisors ✓.
* **§4 launch.** t exists by GRH in progressions mod `4Q` twisted by the ramified `(−p/·)`; main `≫L^{10}` vs
  `O(L⁸)` ✓. `t≡1 mod Q` ⇒ `Q∤t+1`; bank primes `>L²⁰>(t+1)/4` ⇒ `(b₀,(t+1)/4)=1` ✓; `k_*≡3 mod 4`,
  `0<k_*<p` ✓. CHARGE §3 with `g=1,U=b₀,D=1`: both sides of its (2) `≤p^{8a+o(1)}` vs `k_*≥p^{1−o(1)}`, needs
  `a<1/8` — given `a≤.1` ✓; unique minimizer, Type II, credit 1 ✓. Launch class costs: `t|Vk` exclusion
  `O(K₀/(Bt²))` ✓, final `≥K₀/(BL¹⁶)` levels ✓ — **given** the (unproved for R≥2) `U₀` bound.

## 3. Required fixes (by location)

1. **§4 recursion** (blocking): replace with `U_i ≪ L2^{−n_i}+B_iL^{3+o(1)}U_{i+1}` and adopt growing stage
   banks as in §1 above (or another genuine averaged inverse estimate); update §1 Interface ("a fixed bank B",
   `n=⌈100(R+1)w⌉`), theorem counts (`K₀/(B₀L¹⁶)`, thresholds `K_{i+1}/(B_{i+1}K_iL⁴)`) and §3 (n → n_i).
2. **§0 Label**: until repaired and re-reviewed, PROVED only for `R=1`; `R≥2` "proof gap (B-loss in §4)".
3. **§0 prose**: drop/qualify "We beat the inverse multiplicity cost of DILATE §§2–3" — the unrepaired §4 is
   exactly that cost; after repair the claim is "beaten by growing banks", which must be stated.
4. **§3 last paragraph**: "For each k the state count is bounded as in (7)" → the divisor bound after (7).
5. **§4 last stage**: `B|c` for the final debt is unnecessary (no further level); harmless but say why or drop.
6. **§0/§1 framing**: note the exhibited `c` is dominated by the least representative at the same g (both full
   credit), so "power-factor drop" is a design choice for continuation, not a strength claim.

## 4. Coverage

Hand-checked: §§0–4 line by line, including multiplicities, rank, sign, type, launch lock, exponent
inequalities of §2 at symbolic level. Machine (in `mktemp -d`, uv + sympy, <90 s, `ulimit -v 4e6`): 8,400
Jacobi-reciprocity identities `(r/k)=(p/r)` at hard primes near 10⁶, 0 failures; 13,050 DILATE-reading lifts
(`k|T+4Gu²`, `(u,x/G)=g`, credit x) for random c in root classes incl. `c>k`, 0 failures.
Not checked: fundamental-lemma constants, full vdC iteration constants, GRH inputs (Ankeny, prime-character),
reproof of CHARGE §3, asymptotic-scale numerics, priority. The repair in §1 is my own sketch, not reviewed.
