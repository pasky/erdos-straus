# Hostile review — z133 REFRESH §§5–8 at `463c06889` (Opus, cross-lab of Astra author)

Reviewed: `git show 463c06889:notes/z133/REFRESH.md`, diff `d1473cfc5..463c06889` (only `notes/z133/REFRESH.md`
changed; **no scripts or data** in range, so nothing to replay except hand constants). Focus §§5–7 (pooled-multiplier
telescoping under (W),(F)) and §8 (polylog extension under (W′),(F′)); §§1–4 changed only in the `(1≤i≤r)` label and
the ONETAG interface paragraph, which were **not** re-audited.

**Verdict: ACCEPT-WITH-FIXES** (Fix 1 is mandatory before any FRONTIER/WAVES text quotes §§5–8 as a "sufficient
open test"). Triage NULL confirmed. STATUS delta none confirmed. No CLAIMED proof; ES stays open.

## 1. Main finding — (F) and (F′) are heuristically false as stated (MAJOR, fixable)

The deductions (F)⇒path and (F′)⇒path are logically correct (§3 below), but the hypotheses fail under the standard
random model because the edge weight `a(b)=(b/Y)∏_{l≤L^{10}, l|b}(l−2)/(l−1)` compensates the root density `1/b`
and small-prime avoidance, **not the prime density of q**.

* **Sender side** (`v_i`): at fixed `z∈V_i` and `(g,t,h,P)`, an edge needs `q=(4zs−1)/P` prime, density
  `≍1/log q`, with `log q = log z + log(4s/P)`. Across the dyad, `log z` moves by `log 2`, so
  `v̄_i(z) ∝ E_{s,P}[1/log q(z)]` has relative slope `−1/log q ≈ −1/log Y_i` in `log z`; the same sign for every
  `(s,P)`, so no averaging cancels it.
* **Receiver side** (`u_i`): incoming edges at z need a prime `q | z²+4pgt²` in `(4Y_{i−1}s/P, 8Y_{i−1}s/P]`, a range
  independent of z; local densities at large primes are `1+(−pg/r)`, independent of z; the weight `a(b)∝b∝q` is
  harmonic-flat. So `ū_i` is flat to first order.

Hence per level `Y_i Σ_z(ū_i−v̄_i)² ≈ Var(log x)/log²Y_i`, `x` uniform on (1,2), `Var=0.03909` (replayed). The
off-diagonal parts of `U_i,V_i^*,Σuv` reproduce exactly this main-term excess; the omissions in (F) remove only
`≤L^{−2.29}` per level (§6), so they cannot absorb it.

* §7: `Σ_{1≤i<m} Y_i(…) ≈ (0.0391/log 4)(1/ε−20)/L = 0.56/L` at ε=.025 (2.26/L at ε=.01) — **not** `≪_ε L^{−1.05}`.
  So (F) is false for large L under the heuristic. Remark: the path itself would plausibly survive, since the direct
  TV sum from this bias is `≈(0.1704/log 4)·log(.05/ε)` (=0.085 at ε=.025, 0.48 at ε=.001; `E|log x−μ|=0.1704`
  replayed) < 1; but the stated loss `O(L^{−.025})` would become Θ_ε(1).
* §8: weighted by `(T_i^*)^{1.05}` the bias gives `Σ_i T^{1.05}·0.039/T² ≍ (.05L)^{.05}` → ∞, so (F′) `≪1` fails;
  worse, the TV sum from the bias alone is `≈0.123·log(.05L/(1000 log L))` → ∞ (≈0.96 at L=10⁹, 1.77 at L=10¹²),
  so in §8 the telescoping argument genuinely cannot close with `a(b)` weights, even under a weakened (F′).

**Fix 1 (required, §5 weight / §7 (F) / §8.1 (F′)).** Use an edge weight carrying the prime density, e.g.
`a(e)=a(b)·log q/log Y` (or `Λ(q)`-type). All §6 and §8.3 bounds survive verbatim: in both regimes
`log q/log Y=1+o(1)` (since `log(s/P)=o(log Y)`), so the weight stays in `[≫1/w, 2+o(1)]`, and (17),(18) change by
constants only. Then add to §7 (and §8.1) an explicit **main-term matching check**: write the model densities of
`ū_i, v̄_i` and verify they agree to relative L² error `o(L^{−1.03})` (resp. `o(T^{−1.03})`). My own check of the
other candidate sources (small primes `l≤L^{10}` — compensated; `l>L^{10}` dividing z — `Σl^{−3}`; primes of s, P —
z-independent; `(c,t)=1` — `L^{−99}`; `χ_p((4zs−1)/P)` averages; c-count `(Y/4)/(4zs−1)` vs `1/z`) found no further
first-order mismatch after Fix 1, but this is heuristic, not proved. Also add an F-screen line: "(F)/(F′) heuristic
main term vanishes with the stated weights" — the F1–F4 table does not screen the hypotheses themselves.

## 2. Line-by-line checks that PASS (hand-checked)

* **Transfer (§5, (14)).** `4gt²(p+4gu²)≡4pgt²+(4bght)²c²≡4pgt²+c² mod n`, `(n,4gt²)=1` ⇒ k integral;
  `p≡1 mod 8` in all six classes, `n≡3 mod 4` ⇒ `k≡3 mod 4`. `4x=4bgh(pt+bhc²)/n`, `(n,bgh)=1` ⇒ `x=bghV`;
  `D₀=(bhc,bhV)=bh` since `(c,V)|(c,pt)=1` (c<p). Credit `bgh`, debt c ✓. CHARGE §3 (2) with `R=gu²≤p^{.2+o(1)}`,
  `W=c≤p^{.05}`, `x/k≤p^{.05+o(1)}`: larger left side `≤p^{.7+o(1)}<k≈p^{.95}` ✓; g squarefree, `W>1` ✓ (also in §8
  at `c≥L^{1000}/4`). Ratios `b/c∈(2,8)` ✓; m edges ⇒ m minima, m−1 drops ✓.
* **(15).** `j₀=w−3w^{.98}−O(log w)` (harmonic mass `log(A/(2w)/(100w))`) ✓; `Σ_𝒥 1/h≈log(3/2)e^{j₀}/√(2πj₀)=L^{1+o(1)}` ✓;
  `h≤Z^{1/2+j₀/(2w)}≤Z` ✓; `τ₀=2^{j₀+1}≤2L^{.693}≤L^{.71}` ✓.
* **(16),(17)** structure ✓ (`L^{−η}=exp(−w^{.98})=L^{o(1)}`); (17) `=Y·L³·L/L` ✓. Not re-audited: MESH §2 (6) /
  SMOOTH §2 medium-set internals used for (16).
* **§6 one-P companion.** `h′|bh ⟺ k₁=h′/(h,h′) | b ⟺ Pq≡−1 mod 4sk₁` ✓; `(k₁,P)>1` impossible ✓;
  `φ(4s)/φ(4sk₁)≪w/k₁` ✓; `Σ(h,h′)/h′≪τ₀(h)` ✓. Fourth moment: Euler factor `Σ((a+1)³−a³)/l^a≈7.19/l` (replayed at
  l=101) ⇒ `≪(log Z)^{7+o(1)}≤L^{O(1)}` ✓.
* **§6 several-P.** HARMONIC §2 (3) adapts: modulus gt, `(P,2pgt)=1` simple roots, `P≤Y^{.1}`, `ω≤2w`, lcm ≤ Y ✓ (I read
  the HARMONIC proof; the determinant argument is modulus-agnostic). `Σ_{g,t>Z^{1/3}}(gt)^{−4/3}≪Z^{−2/9}` ✓; the
  Cauchy `Σ N Σm′² ≤ (ΣN³)^{1/2}(Σm′⁴)^{1/2}` ✓; `O_ε(1)` giant q per (c,g,t) ✓; distinct keys cannot share q ✓.
* **§6 sender.** ≤`2^{ω(P)+1}≤L^{.71}` c per `(b,g,t,h)` since `n>Y/4`-interval ✓.
* **§7 telescoping.** Omitted mass `Y_iL^{.71}/M_{i−1}=L^{−2.29}/4` ✓; Cauchy twice ⇒ `ΣTV≪L^{−.025}` ✓; the
  propagation `θ_i ≥ θ_{i−1} − TV_i − (deleted)` is correct for **arbitrary** cuts, because (F) is about the uncut edge
  set and only the debt must match — no conditioning/quantifier loss inside the argument ✓.
* **§8.** `D=2.67436`, `D−.8log2=2.11984` (replayed) ✓; `gt²≤Z^{2.25}<q`, `s<q`, `t′c+tc′≤YZ^{.75}<q` ⇒ uniqueness
  arguments in §8.3 ✓; same-l case: `g₀g′₀` nonsquare ⇒ nonprincipal character, P-mass halves ⇒ `2^{−J}` ✓;
  different-l case `2^{−2J}` ✓; subset count `2^{2W+3}` ⇒ (20) `T^{.8log2}` ✓; (19) `T^{.5log2}` ✓; equal-q mixed pairs
  discarded in the correct (upper-bound) direction ✓; `q|1+64pgt²s′²` remark ✓. Exponent margin after weighting:
  `T^{−1.06…}` summable over log-4-spaced T ✓.

## 3. Quantifier issues (minor, required wording)

* **Fix 2 (§7 theorem, §8.1 theorem).** "(F) `≪_ε L^{−1.05}`" / "(F′) `≪1`" at **one** prescribed p is vacuous
  (any finite sum is ≪1). State: for constants `C_W,C_F` there is `p₀(ε,C_W,C_F)` such that every `p>p₀` in the
  classes at which (W) [(W′)] holds with `C_W` uniformly in `i,g,t,h,P,k₁,d` and (F) [(F′)] with `C_F` admits the path.
  §8.1 currently mixes "at this p" with "for all sufficiently large such p".
* **Fix 3 (§6 fourth moment).** `lcm(r₁,r₂,r₃)≤8Z³` exceeds (W)'s range `k₁≤Z³`; enlarge to `k₁≤8Z³` (or note
  `r_j≤2h`).
* **Note (no fix):** the onset is astronomically non-effective. In §8.4 the margin `D−.8log2−2.11≈0.0099` must
  dominate o(1) terms such as `T^{−6W^{−.02}}` from `(1−5W^{−.02})^J`, which needs `W≳600^{50}`. Covered by "No
  effective onset", but a reader should know the o(1)'s are not small at any physical size.

## 4. Form (minor)

* **Fix 4 (§0).** Result line still describes §§1–4 only; Scope ("positive useful r requires enormous w", "direct
  levels") was not updated for §§5–8. Add scope: terminal debt `≍p^ε` / `≍L^{1000}`, not debt one, not paid levels,
  not ES; hypotheses (W),(F),(W′),(F′) open and (pre-Fix-1) heuristically false.
* **Fix 5 (§0 Label for §§5–7).** Also list SMOOTH §2 medium set and MESH §2 (6) (used for (16)) as inputs.
* Triage NULL is right: (F) is a reformulation of the transfer problem as an L² marginal-matching hypothesis at
  fixed p, at least as hard as the obstacle; the "sufficiency" content is the (correct) telescoping lemma plus the
  collision bookkeeping. If Fix 1 is not adopted, the honest triage of §§5–8 is METHOD-CX (stated tests fail).

## 5. Coverage

Checked by hand: all of §§5–8 arithmetic and inequalities listed in §2; HARMONIC §2 proof and CHARGE §3 lock read at
current HEAD (`cccd86139`). Replayed (one `uv` process, `ulimit -v 1e6`, <1 s, `mktemp -d`): `Var log x`,
`E|log x−μ|`, D and its margin, the bias sums for ε∈{.025,.01,.001} and §8 for L∈{10⁶,10⁹,10¹²,10²⁰}, the lcm Euler
factor. **Not checked:** SMOOTH/MESH/QUADRATIC/INTERSECT/SIDESTEP internals; GRH-based prime-mass claims beyond
plausibility; §§1–4 and the ONETAG interface; any numerical test of (W)/(F) (infeasible at the required scales); the
random-model claim that no other first-order bias remains after Fix 1 (heuristic only).
