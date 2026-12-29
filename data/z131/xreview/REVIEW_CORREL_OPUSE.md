# Hostile cross-lab review (Opus) of z131 CORREL at 7cd06b59e

Target: `notes/z131/CORREL.md` at `7cd06b59e` (Astra). The diff `a0563abc2..7cd06b59e` touches only this note; it adds no
scripts or data.
Primary source: Hughes, arXiv:2612.15815v1. I checked the PDF SHA-256 `a30be129…5bda`, which matches §2. I read
`h.txt`: §4 (model, Thm 24 statement, lines 1422–1522), all of §8 (lines 1776–2374), the statements of Lemmas 34–35, and
Remarks 39–46.
Reviewer: Claude Opus (independent, hostile, from the other lab).

**Verdict: ACCEPT-WITH-FIXES** (only minor fixes; I found no fatal flaw).
**Label:** PROVED relative to the *proof internals* of Hughes §8 (not just stated theorems) plus Thm 24, Lemma 31 and
Lemma 35, and Lean-checked Dirichlet GRH. In conventional terms it is **CONDITIONAL on Dirichlet GRH** and on the
correctness of the unrefereed Hughes §§4–8. GRH is essential and cannot be removed (§3 below).
**Triage:** no STATUS row; a WAVES line only. I agree with "NULL for STATUS", although NULL is a misfit as a class name
for a positive intermediate theorem.

## 1. Global logic: what is actually proved

The chain is (2) ⇒ (3) ⇒ (4) + Chebyshev ⇒ §1 ⇒ §5 tilt ⇒ (4a). Every arrow checks. The scope statements in §0 and §5
are honest. The result is a *pointwise-in-p, almost-all-b* sign statement on the full progression `U={X<b<2X, B|b}`,
`B≤L^A`. It is **not** the BIT §3 estimate on the sparse Ω, and it gives only the necessary bit `(4bs−1|p)=−1`. It is
not the full local sign rank that COVER §2's root hypothesis `−4pg □ mod n` requires. Downstream use needs an
**unweighted** arrival set of density `≥L^{−δ}` in U, with `δ<.233` for (4a). DENSE §1 is not in the tree at
`7cd06b59e`, so that interface was **not checked**. It is the main open risk for the chain, not a flaw of CORREL.

## 2. §2 Lemma (2): adapting Hughes §8 (the delicate part)

Hughes fixes ν, and his constants depend on ν (p.28 l.1777; Remark 44: "not attempted an extension to `|ν|≤L^C`"). His
Thm 28 also needs an admissible (Möbius-type) α for the major arcs. CORREL correctly refuses to cite Thm 28 and
re-runs the proof. I grepped **every** occurrence of ν in §8 (lines 1776–2380) and matched each one to a CORREL item:

| Hughes location | ν-dependence | CORREL treatment | check |
|---|---|---|---|
| p.30, common-prime pairs: `(d,ℓ)|ν ⇒ (d,ℓ)=1` | needs band primes `>|ν|` | band primes `>f=exp(l^κ/4) ≫ l^C` | ✓ |
| p.31, comparison: `O(|ν|)` rs per mk | factor `|ν|` | `l^C` absorbed; `∑|D(a,b)|≪xY l^{3+3A₀+C}` | ✓ |
| Lemma 31(i)–(v), (8.2) | `p∤ν`, `(D,ν)=1` | all list primes `>|ν|`. In z-coordinates the kernel is ν-free, including ψ_ν↦ψ₁ and M_ν↦M₁ (checked against the proof of (v)) | ✓ |
| p.32, primitivity | `|t|≪|ν|Y=o(Z)` | same; uses only roughness of k,s | ✓ |
| p.33, path box `C_pos` "depending on ν" | `|z₁|≪|ν|Rd₀Y` | `C_pos=O(1+|ν|)`; absolute mass changes by `exp(O(R log l))`, still `e^{o(l)}` in (U3) | ✓ |
| p.34, `S` prime to ν; Lemma 35 | none beyond `p∤ν` | `S⁴x^{−1/600}`, cubes `x^{−1/3600}`, net `x^{−1/1200+o(1)}` (arithmetic redone) | ✓ |
| p.34, boundaries: `t₀τ−νz₂/(…)`, `ρ′=−ν/τ²` | derivatives `≪|ν||z|` | `e^{o(l)}` boundary values; I verified `ρ′=−ν det(z,w)/τ²` by hand | ✓ |
| p.35, (8.7): `r↦−νr` | measure preserving | same | ✓ |
| p.35, pairings: an edge meets `O(|ν|)` slope intervals | `∑‖h_j‖²≪(1+|ν|)‖f‖²` | loss `l^{C/2}`, and `l^C` is allowed. The Hölder volume bookkeeping recombines to `d₀YMN′` (checked) | ✓ |
| p.36, arcs: `O(|ν|L^{2A₀})` arcs, `q≪|ν|L^{A₀}`, disjointness `≫_ν L^{−2A₀}` | polylog | `q≤l^{C+A₀}`, `Y≥f` superpolylog | ✓ |
| Thm 24 | stated "uniformly in … ϱ and Z" | `ϱ=νr`; Z ratio condition `1/16≤τ′/τ≤16` is ν-free; (4.2) bound 16 | ✓ (rel. Hughes) |

The parameters pass Hughes's hypotheses: `κ=.05<κ₀=min(.2,(1−.4)/3)=.2`, `2ϑ+3κ=.55<1`, `c=2`, (U5) spacing `16=8c`
exactly, `f=e^{w₁}` superpolylog (so every C♭ condition holds automatically, as for the standard start), `R=l^{.3}≤l`
(Thm 24 with C=1), and `M,N′≥x^{1/6}` (`k≥X^{.18}`). The three terms of (4.5) are `o(l^{−E})` under the stated
`A₀,K` choices. The exponent bookkeeping `E>2D+2C+20` is more than Hughes needs (`E>2D+C+7` suffices with 1-bounded
coefficients).

**Do the minor arcs use only size of α and roughness of β?** Yes. Hughes says so himself ("Only roughness of k and s
has been used", p.33; "also when m has band prime factors", p.32). The admissibility of α enters only through Lemmas
29/30/34 in the major arcs. Cauchy removes γ completely.

**Major arcs (§2.2).** This is the genuine novelty and it is correct. The ψ-twists come from expanding the phase
`e(h·bmk/q)` as a function of the unit `b m₁ k` mod q. The b-factor is
`B_λ(t)=∏V⁻¹Y⁻¹∑_{b∈𝒜}χψ(b)ψ₀e(νλb/Y)b^{it}`, independent of α and β. Here `χψ` has modulus `pq` with `q<f≪p`, so
it is nonprincipal. Extract the band-1 prime r, write `b=rd`, and note that `[Y/d,4Y/d]∩P₁≠∅ ⇒ Y/d≥f/4`. GRH gives
`∑χψ(r)r^{it}≪(Y/d)^{3/4}l^{O(1)}` for all `|t|≤x²`: the twist sits inside the Dirichlet series and the
log-conductor is `≍l`. That yields `B_λ≪l^{O(1)}f^{−1/4}`. The L′/L bound (disk of radius 1.49 about 2+iτ,
Borel–Carathéodory, Cauchy) is the standard one. The Mellin kernel now has support `|ζ|≪1+|ν|`, so `|F|≪l^C` times
decay at scale `l^{H₀}`. Cauchy plus (8.14) then gives `polylog·l^{−H}`. Only one side's saving is needed, so the
step is correct. I also tried an adversarial α: making the comparison term large would require α_m to track the band
divisor of `mk+ν` as k varies, and the bilinear structure forbids that. The major-arc term itself is
α,β-independent apart from mean squares.

## 3. Why the label is genuinely conditional

The saving comes from prime sums of a character mod p over `r≍exp((log p)^{.05})`. Unconditionally this is hopeless:
it lies far below Burgess, and Linnik/zero-density methods give nothing at this length. So the result **is** a
GRH-conditional theorem, and "PROVED rel. Lean-checked Dirichlet GRH" follows the campaign convention (z84 LIT_SCOUT
§2). In the opposite direction, GRH is used only for nonprincipality at conductor `pq`. See R1.

## 4. §3 reduction, §4 moments and §5 tilt

* **§3:** I replayed `u n_s+(u−s)=s n_u`, `mk≡−u (4suB) ⇔ B|b` and `u|m` for primes `k>u`, `k|n_s`, by a script on
  3000 random cases (`mktemp -d`, sympy, <1 s). The other parts check by hand:
  * the γ construction gives exactly one a when every band has a unique simple prime, and none otherwise;
  * `χ(n_s)=χ(m/u)χ(k)`;
  * Perron at half-integer endpoints and the loss count `D=D₁+10A+20` are adequate (needs `D≳D₁+6A+4`).
* **§4:**
  * The joint model is TV-close (`∑q⁻²`, with disjoint classes since `q>|s−u|`).
  * The subset-inversion truncation works: `|g|≤2^j`, the error is `(1+3^r)binom(T,r)`, and
    `E binom(T,r)≤(3w)^r/r!` with `r=C_A w` saves any power.
  * The termwise CRT has `X^{.38+o(1)}` terms.
  * Chebyshev: `M²L^{−D₁}≪Mμ` holds because `M≤L^A`, `μ≥L^{−A}` and `D₁=6A+10`.
  * Band success tends to `(log 2)/2` and the Q-count to `log(.19/.18)`.
* **§5:**
  * The Poisson large deviation `μ=L^{−D(ρ)+o(1)}` is right; the reciprocal mass of P₀ is `w−3log w+O(1)`.
  * Both tails are right: small primes `≤L^{10A+9}` give `(C log w)^r/r!` with `r=w/√log w`; large primes, via the r
    smallest of `≥4r`, give product `≤n^{1/4}<X^{.3}`.

## 5. Interface (4a) to COVER §2: every assertion checked

I replayed the numbers with `uv`, in <1 s:

| quantity | value |
|---|---|
| `D(.55)` | `.1211896` |
| `D(.5505)` | `.1208910` |
| cost `D(.5505)−.5505 log(1−5·10⁻⁶)` | `.1208937 < .121 < D(.55)` ✓ |
| `.36−cost` | `.23911 > .233` ✓ |

* The §1 "Use" example `δ+D(.5)=.38343<.39` ✓.
* `𝓜=[L²⁰,e^{L^{1−η}}]⊂P₀∪bands` (with A=1, so P₀ starts at `L^{19}`), and the bands lie in 𝓜 eventually. Hence
  `ω_𝓜=⌊.5505w⌋` exactly ✓.
* "None in P₀∖𝓜" costs `L^{−η+o(1)}`, which is correctly folded into "∏ over P₀ stays `L^{−1+o(1)}`" with
  reciprocal mass `(1−η)w` ✓.
* The squarefree union bound `XL^{.36−20}` ✓, `μ≥L^{−1}` ✓, `|S|≤L^A` ✓.
* COVER §2 (working tree `d0f247406`) needs `≥⌊ρw⌋` simple 𝓜-primes with `ρ=.55≤2`, and B=1 is consistent.
* COVER §3 then needs `s≤L^α`, `α<γ<.55 log 2=.38123`. With `S=[1,L^{.36}]` this forces `γ∈(.36,.3812)`. That is
  feasible but tight, which is worth one sentence in the interface.
* The `(4a)` count `|S|L^{−D(.55)}` absorbs the constant `c_K≈((log2)/2)^K·.054/24` only through the margin
  `L^{.0003}`. For A=1 one gets `K≥(2E+4)/κ≈4800`, so `c_K≈10^{−2200}`, which needs `log₁₀L≳7·10⁶`. This is fine
  given "no effective onset" and is noted only so that nobody reads (4a) numerically.

## 6. Required fixes

* **R1 (§0 screen F3).** "Primality in the conductor argument" is inaccurate. The argument uses only that the
  conductor is not a square, so that `χψ` is nonprincipal. Hughes's σ-randomization also handles `χ(q)=0`. The proof
  therefore holds verbatim for Jacobi symbols mod any large non-square odd n. State this. It is harmless, because the
  bit is not ES, but the F3 claim as written is wrong.
* **R2 (§0 Label).** Say explicitly that GRH is indispensable (§3 above), so the result is CONDITIONAL on GRH in
  conventional terms. Also say that it relies on unstated intermediate claims of Hughes's *proof* of Thm 28
  ((8.1)–(8.12) and the proof of Lemma 32), not on stated results alone.
* **R3 (§2 Lemma statement).** The Lemma never says what χ is and never invokes GRH. Add the hypothesis "χ=(·/p) with
  `log p≍l` (or: completely multiplicative, unimodular on band primes, χψ nonprincipal of conductor `x^{O(1)}` for
  every ψ mod `q≤l^{O(1)}`), assuming Dirichlet GRH".
* **R4 (§5, first paragraph).** "`q>L^{10A+20}`" contradicts the P₀ floor `L^{10A+9}`; either floor suffices for the
  collision bound.
* **R5 (§3).** Notation clash: M denotes both `|S|` (§1, §4) and the dyadic α-length in "`x=MN′≍Xsu`". Rename one.

Optional:
* O1: add one line in §2.2 explaining the `l^C` prefactor of F (kernel support area `O(1+|ν|)`).
* O2: add one line in (4a) on the forced γ window `(.36,.3812)` for COVER §3.

## 7. Coverage and what was not checked

* **Checked line by line:** CORREL §§0–5; Hughes §4 statement and Thm 24 statement, all of §8 including Lemmas 29–32,
  the "Good states" proof, the real root, (8.6)–(8.12) and the major arcs (8.13)–(8.15); the statements of Lemmas
  34–35; Remarks 39–46. The SIGN §§1,4 and BIT §3 interfaces were skimmed only.
* **Not checked:** the proof of Thm 24 (§§5–7, Lemma 25); the proof of Lemma 35 and its source [25]; Hughes §§2–3 and
  §10; DENSE §1 (absent); whether the downstream arrival weights are unweighted at density `L^{−δ}`. Nothing was
  simulated. The only replays were the identities in §4 and the constants in §5.
* No CLAIMED proof of ES or of any listed relaxation is made, and none is implied.
