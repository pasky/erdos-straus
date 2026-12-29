# REVIEW_WIDE_OPUSB — independent hostile review of z131 WIDE at `2e93b544e`

Reviewer: Claude Opus (side agent z131-rwideb), cross-lab review of Astra work. Date 2026-12-29.
Object: `git show 2e93b544e:notes/z131/WIDE.md` (the only lane file in `a0563abc2..2e93b544e`; no scripts or data).
Primary source: Hughes arXiv:2612.15815v1, local `h.txt` in `.pi/side-agents/campaign-z131/`, §§4–8, pp. 23–37 (read in
full for (4.1)–(4.5), Lemmas 25–27, (5.1)–(5.6), (7.1)–(7.3), Thm 28 proof (U1)–(U5), (8.1)–(8.15), Lemma 32).
Baseline: CORREL at `48288297a` (cited by WIDE) and its post-review version `5b03c1cca` (diff read in full).

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** (partial sign input) agreed; STATUS delta none agreed. No CLAIMED proof,
no major flaw. Every growing-K and growing-ν burden that I checked against Hughes's text has the cost WIDE states, and at
the claimed scale the cost is absorbed. The fixes concern pinning, the conventional label, notation and, most importantly,
**scope: what wider progressions do and do not buy** (§4 below). Labels as in AGENTS: my checks are a ledger audit, not a
formal re-proof.

## 1. What WIDE claims (restated)

At a fixed large prime p, with `w=log log p`, `U=exp(w^{5/4})`, `K=⌊√w⌋` bands at spacing 16, `B≤U`, `𝒮⊆[1,U]`, and
F on `P₀=(U^50,X^{1/w²}]` with `μ≥1/U`: outside `≪|ℬ|e^{O(K)}/(mμ)` b of `ℬ={X<b<2X, b≡v mod B}`, both signs of
`χ(4bs−1)` occur `≥mμe^{−O(K)}` times among the marked s. The engine is the bilinear bound (2) with saving `U^{−100}`,
uniform in `|ν|≤U`, obtained by re-deriving Hughes Thm 24 and Lemma 32 with explicit K dependence instead of quoting the
fixed-K theorem with an unknown onset. Note that U is **super-polylogarithmic** in p (`U=(log p)^{w^{1/4}}`), so it really does
go beyond CORREL's `B,S≤L^A` and `μ≥L^{−A}`.

## 2. Determinant estimate (§2): line-by-line ledger against Hughes

The trap to avoid is a diagonal argument: letting K grow with x while using Thm 24's `≪_K` and its threshold. WIDE avoids it
explicitly (end of §2.1), and I checked that every `≪_K` in Hughes §§4–8 has an explicit, harmless K cost.

| Hughes location | K/ν/T dependence in the source | WIDE's accounting | check |
|---|---|---|---|
| (5.3)–(5.4) | `B=KR` sectors; sum over `4^K` pairs (S,I) | `4^K`, `B_*=KR` | ✓ |
| Lemma 25 | `‖u‖≤1` exactly | used | ✓ K-free |
| Lemma 26, multipliers | `Ym(a)≪_K 1` | `≤∏V_i^{−1}≤2^K` (a≥Y on supp ψ₀, `V_i≥1/2`) | ✓ |
| Lemma 26, Fourier | `d>L^{A₀}`; norm `d^{−1}+Y^{−.1}log Y+d log d/Y` | with radius 2T/Y, `T<d≤⌈Y/T⌉`; `≪T^{−1}log Y` | ✓ (rechecked: if `d≤T` then θ∈𝔐₁ since `T/(dY)+T/(2Y)≤2T/Y`); needs `Y≫T²`, true as `Y≥f/4` |
| Lemma 26, `a_i=b_i` | Schur `≪_K(1+L^{3A₀})Δ` | `O(K(1+T³)/f)` | ✓ (Schur weight `√m(b)`, forced prime mass `≤Δ≤2/f`, K choices of i) |
| Lemma 27 raw, I=∅ | 16 positions, weights ≤1 | absolute | ✓ |
| Lemma 27 raw, I≠∅ | `B(J+1)^{−K}+B^K f^{−1/4}` times `∏_{i∈I}V_i^{−1}` | `2^K(B_*(J+1)^{−K}+B_*^K f^{−1/4})` | ✓ (uniqueness of DZ from (4.3) needs `p_*>e^{w_{i*}}`) |
| Lemma 27 comp | `L^{3A₀}`, `B^K L^{3A₀}(f^{−1}+Y^{−.1})` | `T³`, `2^K B_*^K T³(f^{−1}+Y^{−.1})` (`|𝔐₁|≪T³/Y`) | ✓ |
| (8.5) test 1 | `(J+1)^K Y^{−1/2}` | `(J+1)^K=e^{.05w^{3/2}}=f^{o(1)}` | ✓ |
| (8.5) test 2 | `#DZ≤e^{w_{i*}/6}` needs `K log(J+1)≤w_{i*}/30`, `∑_{i<i*}cw_i≤2w_{i*}/15` | same, `2^K` sets I | ✓ (spacing sum replayed) |
| (U2)/(U3) | `log Y≪_K L^ϑ`; path primes `K(J+1+2R)`; path mass `o(L)` | `log Y≤l^{.07}`, `log d₀≤l^{.13}`, path mass `l^{.42+o(1)}`, `C_*²` included | ✓ (`log C_*²≈KJ log J=l^{.05+o(1)}`) |
| (8.6) boundaries, Lemma 35 | `e^{o(L)}` tests, `S⁴x^{−1/600}`, cubes `x^{−1/3600}` | same with `log S=l^{.35+o(1)}` | ✓ |
| (8.10) vs error | `L^{−2RE}` vs `x^{−c₁}` | `U^{−1900R}` vs `x^{−1/4000}`: `R log U=l^{.3}w^{5/4}=o(l)` | ✓ |
| (8.11) Hölder | `#_j≪d₀Y L^{O(KJ)}`, `^{1/(2R)}≪1`; `O(|ν|)` intervals | `(log d₀Y+K(J+1)w)/R→0`; `O(U)` | ✓ |
| (8.12) | `(J+1)²/f`, `L^{3A₀}f^{−1/3}` | `K(J+1)²/f`, `T³2^K f^{−1/3}` | ✓ |
| (8.1), t=0 | `Y²f^{−1}`, `4^{K₀}` | `τ(a)τ(b)=4^K`, `O(1+|ν|)` partners | ✓ |
| Lemma 31 / (8.2) | list primes coprime to ν | band primes `>f>U≥|ν|` | ✓ |

**The decisive inequality** is the dirty term `(B(J+1)^{−K})^{1/2}≈e^{−.025w^{3/2}}` against the target `U^{−950}=e^{−950w^{5/4}}`.
It holds because `K log(J+1)/log U=.05w^{1/4}→∞`, exactly as §2.1 says. The clean term `T^{−1}=U^{−1000}` and every
`U`-power-times-`f^{−c}` term are harmless because `log f≍l^{.05}` dwarfs every power of `log U`. Replay (below): the dirty
inequality first holds near `w≈2·10¹⁸`. This is consistent with "sufficiently large", but it shows that the exponents
950/1000 are wasteful, not structural.

**Major arcs (§2.3).** CORREL's device carries over. Fix all but the band-1 prime; the twist `χψ` with `q≤UT<p` is
nonprincipal; GRH gives `(Y/d)^{3/4}l^{O(1)}`, and the smooth weight has total variation `≪1+|νλ|≤1+UT`. Summing `1/d` is
absorbed by `∏V_i^{−1}` up to `V₁^{−1}≤2`. The saving `f^{−1/4}(UT)l^{O(1)}` beats every fixed U power ✓. Kernel: in
`ζ=x log(w/w′)` the support is `≪U`, the z-derivatives pick up `≪λν≤TU` per order, and the transform bound
`U(1+|t|/(xTU²))^{−j}(1+|s|/(TU²))^{−j}` is correct (generous) ✓. Inside the box, `|t|,|s−t|≤x²` ✓. Arc count `O(UT²)`,
character mass `q⁶`, disjointness via `Y≥f/4≫(UT)²` ✓. WIDE's width `O(T/Y)` is looser than the post-review CORREL's
`O(T/(|ν|Y))`, which is harmless.

**§2 verdict:** sound at ledger level, as far as I checked. The adaptation is still asserted, not written out: e.g. "the
same norm bounds apply with just one list at the start", and the boundary-count claims for (4.3) with all `T_f` listed. I
found no step where a hidden `≪_K` survives.

## 3. Application (§3): identities, CRT, moments

* `u·n_s+(u−s)=s·n_u` and `mk≡u(4sv−1) mod 4suB` ⇔ `b≡v mod B` replayed (2000 random cases, both directions) ✓. Since the
  class of k is a unit mod `4suB`, the class of m is fixed and `u|m` ✓. No unit hypothesis on `4sv−1` is needed ✓.
* Factorization uniqueness: the band test on `h/s` (no band prime) gives exactly one `a` iff every band has exactly one prime
  to exponent one ✓. F and the bands live on `m/u`, and since all tested primes exceed U this is the same as on m ✓.
* Lemma sizes: `N′≈X^{.18}≥x^{1/6}`, `k>Z=e^{l^{.95}}`, `w₁` in the admissible start range ✓. Losses: classes `≤4U³`,
  `x/|ℬ|≤8U³`, dyads and Perron `l^{O(1)}`, so `≪U^{10}` ✓.
* `m₀`: the formula `μ(∑_Q 1/q)∏_i[V_i∏_{P_i}(1−1/q)]` is **exact** in the independent-digit model, because
  `P(exactly one, exponent one)=∏(1−1/q)·∑1/q` (exact rational replay) ✓. `W≤6` holds (in fact `≤5`) ✓.
* Subset inversion at degree `r=⌈w^{3/2}⌉`: `(1+3^r)(3w)^r/r!≈e^{−(1/2)w^{3/2}log w}=o(U^{−20})` ✓. The number of terms is
  `X^{r/w²}=X^{w^{−1/2}}=X^{o(1)}` per side, `X^{.38+o(1)}` overall ✓. The truncation bound `(1+3^r)binom(H,r)` was
  replayed exhaustively on random Boolean functions (n=6,7; r=2,3) ✓. Since `E binom(H,r)≤(3w)^r/r!` needs `∑2/q<3w` over
  `(U^{50},X^{1/w²}]`, this holds ✓.
* Second moment: `m U^{−20}≤U^{−19}≪m₀` (uses `μ≥1/U`, `e^{O(K)}=U^{o(1)}`) ✓; Chebyshev gives (1) ✓;
  `(T₀±T₁)/2≥mm₀/4` ✓, and `n_s<8XU<p`, so `χ(n_s)≠0` (unstated; see fix F6).

## 4. Scope and AP and profile implications (the main critique)

1. **No lcm bank.** BIT's bank is `B=lcm(1..A)³` with `log B≍L/log L`, which is astronomically beyond `log B≤w^{5/4}`. Even
   shrinking to `lcm(1..A)³≤U` forces `A≈w^{5/4}/3` and `S≈A/10` consecutive multipliers. Then `m≈w^{5/4}/30` against the
   `e^{O(√w)}` loss in (1), and **the bound is vacuous**. WIDE §0 says "not polynomial moduli" but never says this. It must
   (F3 below), because it answers the director's "AP uniformity sufficient for an enhanced bank" question in the negative.
2. **Divisor-closed banks are newly in range (unremarked).** Take `𝒮={s:s|B}`, `v=0` and B the primorial up to `y≈w^{5/4}`.
   Then every `s|b`, `m=2^{π(y)}=exp(Θ(w^{5/4}/log w))≫e^{O(√w)}`, and (1) is nontrivial. This is the only "bank-like" use
   WIDE actually enables, and it reaches only primes up to `(log log p)^{5/4}`. Worth one sentence (Assessment), with no claim
   that any descent step can use it.
3. **Regression for small inputs.** For `B,m≤L^A`, `μ≥L^{−A}`, WIDE is strictly **weaker** than CORREL, by a factor of
   `e^{O(√w)}` (super-poly-log-log, `L^{o(1)}`). It supersedes CORREL only beyond polylog moduli, multipliers or profile
   costs. Small multiplier sets, such as TWO §3's `j≤(log w)²`, get a vacuous bound here. §1's last sentence hints at this; it
   should say it in these terms.
4. **Profiles.** Allowing `μ≥1/U` is new (CORREL: `μ≥L^{−A}`). The CORREL §5 tilts carry over at unchanged L-exponents,
   with an extra `L^{o(1)}`, in progressions of modulus `≤U`. Primes below `U^{50}` have reciprocal mass `≈1.25 log w=o(w)`.
   WIDE does not claim this, so nothing is required; if it is used later, it needs its own tail check (CORREL §5's small-prime
   range changes from `L^{10A+9}` to `U^{50}`).
5. **K choice.** `K=⌊√w⌋` is not forced. The proof needs only `K≫w^{1/4}` (to beat `log U`) and `K=o(w)` (for `16^K=l^{o(1)}`).
   `K=w^{1/4}g(w)` with slowly growing g cuts the loss to `e^{O(w^{1/4}g)}`. Conversely, `log U` can apparently go up to
   `o(Kw)`, for instance `exp(εw²)`-type U with `K=εw`, at loss `L^{O(ε)}`. This is optional and not checked in detail, but it
   shows that "5/4" is a choice, not a barrier, and the note should not suggest otherwise.
6. **"Superlogarithmic" (§1) is ambiguous.** It presumably means that subsets of `ℬ` of density down to `U^{−1+o(1)}` (beyond
   every `L^{−A}`) can be charged, given `m≈U`. State that.

## 5. Falsifier and label screen

F1–F4 table present and adequate. p is prime, χ is nonprincipal, and the progression modulus satisfies `B≤U<p`, so no
progression can freeze χ. No sampling. **Label:** "PROVED relative to Hughes … as adapted" matches the campaign convention.
It should adopt CORREL `5b03c1cca`'s explicit sentence: "In conventional terms conditional on Dirichlet GRH and on
correctness of the cited Hughes machinery (proof internals §§4–8, not statements)". The note relies on Hughes internals even
more than CORREL does, because it re-derives Thm 24's dependence rather than quoting it.

## 6. Required fixes (by location)

* **F1 (§0 Label).** Pin CORREL `5b03c1cca` (the reviewed version), not `48288297a`, and add the conventional-terms sentence
  above. State that §2 re-derives Thm 24 / Lemma 32 constants from Hughes's proofs; it does not apply Thm 24 as stated.
* **F2 (§0 Scope).** Add: (a) `B≤U` does not reach BIT's lcm bank, and even `lcm(1..A)³≤U` leaves (1) vacuous (§4.1);
  (b) for `B,m≤L^A` the result is weaker than CORREL by `e^{O(√w)}` (§4.3).
* **F3 (§1, last paragraph).** Replace "lose a superlogarithmic factor" with the precise statement: subsets of relative density
  `≥e^{O(K)}/(mμ)`, down to `U^{−1+o(1)}` at `m≈U`. Optionally note the divisor-closed bank (§4.2) as an Assessment.
* **F4 (§1, §3 notation).** `m=|𝒮|` collides with the variable m in `mk=u n_s` and with `m m₀` in the moments. Rename it
  (e.g. `M_𝒮`). Also, T (the arc parameter `U^{1000}`) collides with Hughes's operator T (Lemma 26), the T of (8.14) and
  `T_f`; B (the modulus) collides with `B_λ`/`B_*`; Q with `Q_Y`. Add a local-notation line, as CORREL did.
* **F5 (§1).** As in the CORREL fix, state that `B,v,𝒮,ε_s,F` are fixed before b varies and the exceptional set depends on
  them, with no simultaneous assertion over b-dependent choices.
* **F6 (§3 end).** Note `0<n_s<8XU<p`, so the signed masses are `(T₀±T₁)/2`. Optionally replace `W≤6` with `W≤5`.
* **F7 (§2.1, optional).** Remark that K and the exponent 5/4 are choices (§4.5) and that the onset is astronomically large
  (dirty-term inequality near `w≈2·10¹⁸` for the stated 950/1000). No effective claim is made, so this is informational.

None of F1–F7 changes the theorem. F2 changes what a reader should infer from it.

## 7. Replays (bounded; one process, `uv run --offline --no-project python -B`, `ulimit -v 950000`, `timeout 80`, fresh `mktemp -d`)

1. The shift identity and the progression ⇔ class equivalence of §3: 2000 random `(B,v,s,u,b)` ✓.
2. The exact band probability `∏(1−1/q)∑1/q` (rational arithmetic, q∈{5,7,11,13}) ✓.
3. The subset-inversion truncation error `≤(1+3^r)binom(H,r)` (exhaustive over subsets, 100 random Boolean H) ✓.
4. The spacing sum `∑_{i<i*}2w_i≤(2/15)w_{i*}` at ratio 16 ✓.
5. Onset: `16^K≤l^{.02}` from `w≈2·10⁴`; dirty term `≤U^{−950}` only from `w≈2.1·10¹⁸` (asymptotic only, as the proof says).

Hand checks: every table row in §2 above; the major-arc kernel and transform; the §3 sizes and losses; `m₀`; the second-moment
arithmetic.

## 8. Coverage

**Checked:** all of WIDE §§0–3 against Hughes §§4–8 text (pp. 23–37) and CORREL §§2–4 (both pins). Every K, ν and T
dependence is in the table.

**Not checked:** Hughes Lemma 35 and Lemma 31 proofs, the Efron–Stein/line-basis identities (5.2)–(5.6) beyond their K
counts, and the full measure-theoretic boundary argument of Lemma 32. I took those as given. Also not checked: the CORREL
§2.2 GRH prime-sum bound (accepted as reviewed by CORREL A–G), the z84 GRH status, any Lean formalization, or any
downstream use in TWO/DENSE/COVER. No asymptotic simulation of the analytic bounds is possible or attempted.
