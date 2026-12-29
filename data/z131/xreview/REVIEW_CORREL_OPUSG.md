# Hostile review G (Opus): CORREL §6 polylog extension and §5 (4b), at 48288297a

Reviewer: Claude Opus 5.5, independent cross-lab review of Astra work. Object: `git show 48288297a:notes/z131/CORREL.md`,
diff `7cd06b59e..48288297a`. The diff touches only the note: the §0 Extension line, §5 (the collision cutoff fix to
`L^{10A+9}` and the new exact .55 variant (4b)), and the new §6. It adds no scripts or data. Primary source: Hughes
arXiv:2612.15815v1 (`h.txt`, pp. 36–38: (8.13)–(8.15) and Lemmas 33–34).

Brief: an independent mathematical check of §6's moment bound against the exact frequencies in the determinant and §3
decompositions, with attention to the polylog end of the range and to every exponent. I drafted my analysis before I
looked at the earlier review OPUSF of the same commit (`0d4bcec86`). I did not read OPUSF's content beyond its commit
title, so this review is independent of it.

## Verdict: **ACCEPT-WITH-FIXES** (fixes are scope and interface statements; I found no mathematical gap in §6 or in (4b))

Triage: I agree with the note's **NULL for STATUS** (a pointwise sign input). STATUS delta: none. There is no CLAIMED
proof of ES and no major flaw.

## 1. Is §6 necessary? Yes: the old §2.2 really fails at polylog X

* In §2.2 the saving of `B_λ` comes from GRH on a band prime r against conductor `pq`. That gives
  `(Y/d)^{3/4}(log p) l^{O(1)}`, compared with `Y/d ≥ f/4 = exp(w₁)/4`, where `w₁ ≍ l^{.05}`.
* So the old argument needs `l^{.05} ≫ log log p`, that is `X ≥ exp((log log p)^{20+ε})`.
* At `X=(log p)^{100}` we have `l ≈ 100 log log p`, so every band prime is at most `exp(l^{.2}) ≪ log p`.
* The note's warning "not to use GRH on the small bands" is therefore correct and essential. The original Lemma's
  hypothesis `log x≍log p` was the honest limit of §2.

**Pretentious falsifier screen (my addition).** For some p, χ=(·/p) may equal +1 on every prime up to `c log p log log p`
(this is compatible with GRH). For such p, χ≡1 on **all** band primes at polylog X, so `χ(a)=1` on 𝒜 and nothing can
come from the a-side. §6 survives this test only because all of its arithmetic saving sits on the prime `k∈Q`, with
`k>X^{.18} ≥ (log p)^{18}`. GRH cancellation there is genuine, since it lies above the GRH range `(log p)^{2+ε}`.

Two consequences:
* The sign theorem is a statement weighted by W: n_s must have a prime factor in Q. That restriction is what keeps it
  safe from the Granville–Soundararajan bias of size ρ(A)y that smooth numbers can carry at `y=(log p)^A`.
* The note should say this explicitly (fix R3).

## 2. The moment bound (5): checked line by line

Here `B_λ(t)=Y^{-1}∑_{b∈𝒜∩[Y,4Y]} c_b b^{it}`, with `c_b=∏V_i^{-1} ξ̄(b)ψ₀(b/Y)e(νλb/Y)χ_b(b)`.
* `|c_b|≪_K 1`, since `V_i→log 2`.
* `b^{it}` is completely multiplicative, so `B_λ^j` is a Dirichlet polynomial with coefficients `Y^{-j}∑_{b₁⋯b_j=n}∏c_{b_i}`.
  The e(·) and ψ₀ factors stay inside c_b, and no extraction is needed. This is correct.

**Representation count.**
* Ordered representations of n satisfy `r(n) ≤ (j!)^K`. The bands are disjoint, so within band i the j band-i primes of n
  form a multiset, which has at most j!/∏mult! ≤ j! ordered placements.
* Hence `∑|a_n|² ≤ Y^{-2j}C^{2j}·max r·∑r = (j!)^K (C²·#(𝒜∩[Y,4Y])/Y²)^j ≤ (j!)^K(4C²/Y)^j`.
* This matches the note. The note does not mention the facts it uses: `#𝒜∩[Y,4Y] ≤ 4Y`, and in fact `≪Y/w_K`. That is fine.
* Brute-force replay on toy bands (5,11), (11,23), (23,47) with K=3 and j=2,3,4:
  * max r = 8, 108 and 3456, against (j!)^K = 8, 216 and 13824;
  * ∑r² lies below `(j!)^K|𝒜|^j` in every case.

**Large values.**
* The mean value theorem on `[−x²,x²]` with length `(4Y)^j ≤ x²` gives `≪x²∑|a_n|²`.
* Chebyshev at level `l^{-H}` gives the displayed bound.
* Using Lebesgue measure rather than Hughes's unit intervals is legitimate, because the exceptional part is bounded by
  measure × sup.

**Exponent check.**
* From `j=⌊2l/log 4Y⌋` we get `(j+1)log 4Y>2l`, hence `2l−j log Y < log 4Y + j log 4`. This is exactly the note's inequality.
* With `log Y ≥ ∑w_i ≫_K l^{.05}` and `log Y ≤ 2∑w_i ≤ (32/15)w_K ≪ l^ϑ`:
  * `j ≤ 8l^{.95}`;
  * `K log j! ≤ Kj log j`;
  * `2Hj log l`;
  * `j log(4C²)`.

  Each of these is `O_{K,H}(l^{.95}log l)`, so `log meas ≤ o(l)`.
* `j≥1` holds because `2w_K≤l^ϑ` keeps `log 4Y<2l`. **Correct.**
* Numerically the o(1) decays slowly when K is small: for K=5, H=10, `exponent/l` is ≈0.029 at l=10⁶ and ≈0.006 at
  l=10³⁰. It decays fast relative to 16^K for the large K the Lemma needs. Either way the statement is purely asymptotic,
  and the note already declares "no effective onset".

**The quantitative need.** The exceptional part is `meas·sup|B|²·sup|M^{(s₀)}|²·sup|N_β|² ≤ x^{o(1)}·1·s₀^{-2}·x^{-.03}`.
So the o(1) in (5) must eventually fall below .03. It does, but the note never states this comparison (fix R4).
* `|M_α^{(s₀)}| ≤ (M/s₀+1)/M ≪ 1/s₀`, and the sum is empty if s₀>2M.
* `|B_λ|≪1` is trivial.
* The complement bound `s₀^{-1}l^{H₀+4−2H}` follows from (8.14), with l³ in place of `L^{2C+3}` because the weights are
  1-bounded, at `T≍x l^{H₀+1}`. **Correct.**
* On my reading, the replacement does not need pointwise smallness of B, and it does not need Hughes's Lemma 30 (Möbius
  α) or the Halász step of Lemma 34. α remains arbitrary. This is consistent with §6 keeping α arbitrary.

## 3. The prime-sum saving `N_β ≪ x^{-.015}`

**The character is safe.**
* β consists of: the class mod d (d=4suB), the rational-arc character χ_k mod q, χ(k), and `k^{−σ+i(τ+t)}`. Expanding the
  class into characters mod d gives φ(d)·(1/φ(d)) characters of total mass 1.
* `χψχ_k` has modulus pdq, and its conductor is divisible by p because `dq ≤ l^{C}·|ν|l^{A₀} < p`. So it is nonprincipal.
* Prime k > N′ > d, q, so k is a unit.

**GRH bound.**
* The Borel–Carathéodory bound `L′/L ≪ log(Q′(2+|τ|))` on σ≥3/4 (from §2.2) holds with `|τ|≤2x⁵+N′ ≤ Q′^{1/2}`, where
  `Q′ ≥ p ≥ x^{10}`, so the height is still polynomial in Q′.
* Perron at height ≍N′ then gives `(N′)^{3/4}(log p+l) l^{O(1)}`. I agree that the dependence on log p is linear.
* With `N′≥x^{1/6}` and `log p≤x^{.011}`: the saving is `x^{-1/24+.011}=x^{-.0307}`, or `x^{-.0197}` even with
  `(log p)²`. Both are below `x^{-.015}` ✓. The standard GRH estimate `√y log²(Q′y)` would give more still.

**Range arithmetic.**
* At `X ≥ (log p)^{100}`: `x ≥ X` gives `x^{.011} ≥ (log p)^{1.1}`. The real requirement is only `X ≥ (log p)^{91}`.
* At `X ≤ p^{.05}`: `x ≍ Xsu ≤ p^{.05}L^{2A}·8`, so `x^{10}≤p^{.5+o(1)}` ✓.
* The range `(log p)^{100}≤p^{.05}` is non-empty only when `log p ≳ 1.98·10⁴`. The extension is asymptotic only, and
  nothing in the note says otherwise.

## 4. The §3 decomposition against exact frequencies (re-derived)

**Identities.**
* `mk=u n_s=4bsu−u` and `s n_u=4bsu−s`, so `mk+ν=s n_u` with `ν=u−s` ✓.
* `B|b ⇔ mk≡−u (mod 4suB)` ✓.
* k is prime and k>u, so u|m.

**Characters.** `χ(m/u)χ(k)=χ(n_s)` and `χ(a)χ(h/s)=χ(n_u)` ✓.

**Frequencies.**
* On the s-side, for fixed b the number of (m,k) equals the Q-count of n_s. That is exactly the factor in W.
* The band and P₀ tests on n_s pass to m, since u<band floor, k>X^{1/w²}, and the u-primes lie below L^{10A+9}.
* On the u-side the condition "no band prime divides h/s" makes the a-count equal to 1 exactly when every band has a
  unique prime, of exponent one, in n_u, and 0 otherwise. I checked the cases of a square, two primes in a band, and no
  prime in a band ✓. The same condition makes the "a,h sum bounded" in the Perron step literally true (at most one a).

**Lemma hypotheses at polylog X.**
* `N′≍X^{.18} ≥ x^{1/6}` needs `X^{.0133}≫L^{A/3}` ✓.
* `k>Z=exp(l^{.95})` ✓ and `|ν|Y=o(Z)` ✓.
* `d=4suB≤4L^{3A}≤l^{4A+4}` ✓ and `|ν|≤l^C` ✓.
* Perron: τ up to x⁴ ✓, `|t±τ|≤2x⁵` ✓.

**§2.1 under the new hypotheses.** I checked that §2.1 never uses `log x≍log p`:
* band primes `<x<p` make χ unimodular;
* in Theorem 24 the term `l^{K+3A₀+1}f^{-1/20}` and the cost xYl³/f of shared primes use only f=exp(w₁);
* the step "common prime > Z divides t" is free of p.

The claim "§2.1 holds unchanged" is therefore right, **assuming §2.1 itself**. That assumption rests on the baseline
reviews and is not re-checked here.

**§§4–5 at L=log X.**
* The model error `∑_{q>L^{10A+9}}q^{-2}` beats `L^{-D₁}` ✓.
* Truncation: `E binom(T,r)≤(3w)^r/r!` and `(9e/C_A)^{C_A w}` ✓.
* Term count: `X^{r/w²}=X^{C_A/w}=X^{o(1)}`, with moduli `≤X^{.38+o(1)}<|U|` ✓.
* Tail: `(O(log w))^r/r!` with `r=w/√log w` saves `exp(−(1+o(1))w√log w)` ✓, and `n_s^{1/4}<X^{.3}` ✓.

## 5. Exponents in §5 (replayed)

| quantity | note | replay |
|---|---|---|
| D(.55) | .12118… | .121190 ✓ |
| (4a) cost D(.5505)−.5505 log(1−η), η=5·10⁻⁶ | <.121 | .120894 ✓ |
| (4a) margin .36−cost−.233 | >0 | .0061 ✓ |
| (4b) cost (1−η)D(.55/(1−η)) | <D(.55) | .121187 ✓ (gap ≈.45η, fixed) |
| (4b) exceptional exponent | ≤−.233 | −.2388 ✓ |
| d/dt[tD(.55/t)] | 1−.55/t | ✓ by D′(y)=log y |
| (1) example δ=.23, ρ=.5 | M=L^{.39} | .23+D(.5)=.3834<.39 ✓ |

**(4b) structure.**
* With A=1 we have `P₀=(L^{19},X^{1/w²}] ⊃ 𝓜∖bands`. The bands lie in 𝓜, since `exp(L^{.05}/2)>L^{20}` and
  `exp(2w_K)<exp(L^{1−η})`.
* So `ω_𝓜=j+K` exactly ✓.
* "No condition outside 𝓜" correctly makes `∏(1−1/q)` run over P₀∩𝓜 only. That gives the exponent
  `−(1−η)+.55+.55 log((1−η)/.55)=−(1−η)D(.55/(1−η))` ✓.
* The fix of the collision cutoff to `L^{10A+9}` agrees with P₀ ✓. This was baseline fix F2.

## 6. Required fixes

* **R1 (§5 "Interface to COVER §2" and the §6 Extension sentence; interface scope; required).** COVER §2 (`notes/z131/COVER.md`
  l.42 at `1f084f40f`; COVER is not in the 48288297a tree) fixes `L=log p`, `X=p^.05`, and `𝓜=[L²⁰,exp(L^{1−η})]` in log p. In §6, (4a)
  and (4b) hold with `L=log X`. So 𝓜, S=[1,L^{.36}], w, B, the multiplier range and the exceptional fraction L^{-.233}
  are all measured in log X. At X=(log p)^{100} this is a different medium range.
  * State in §6 that the (4a)/(4b) interface is the **rescaled** one.
  * Say that COVER §2 as written consumes only the case X=p^{.05}.
  * Downstream use at polylog debts needs COVER (and TWO) to be checked with L=log X, which §6 does not do.
* **R2 (§0, falsifier row F1).** This row places the nonprincipal twist on "the medium-prime character twist in §2". Under
  §6 the twist lives on the large prime k∈Q, at conductor pdq. Add this to the row.
* **R3 (§6 opening; recommended).**
  * Add the pretentious screen from §1 above: χ may be ≡1 on every band prime at polylog X, and the proof is immune
    because the saving is on k>(log p)^{18}.
  * State that the restriction to W (a Q-prime factor) is essential at this scale.
* **R4 (§6, after (5); precision).**
  * Write "≤x^{ε} for each fixed ε>0 and large x".
  * Note that this must beat the `x^{-.03}` saving from sup|N_β|².
  * Record `log 4Y<2l` (so j≥1), using `2w_K≤l^ϑ`.
  * Mention the facts `|c_b|≪_K1` and `#𝒜∩[Y,4Y]≤4Y` that are used.
* **R5 (§6 Proof, first bullet; precision).** Say that χ=(·/p) with p prime, and that the Lemma is uniform in p as well as
  in ν and the weights. State that GRH is used only for the characters χψχ_k mod pdq on prime k. Optionally record that
  the true lower threshold is `X≥(log p)^{91+ε}`.
* **R6 (§0 Review line; form).** The line still reads "none". It should cite the baseline reviews (`01e36f510`,
  `0d09c415b`) and the reviews of 48288297a.

## 7. Coverage

**Checked:**
* §6 in full, against Hughes (8.13)–(8.15) and Lemma 34 (source read);
* the §3 decomposition and the frequency identities, re-derived;
* the conductor and range inequalities;
* §§4–5 at L=log X;
* all §5 exponents, by script (uv, in a mktemp dir, ulimit 2 GB, under 1 s);
* a brute-force check of the (j!)^K count on toy bands.

**Not checked:**
* §2.1 itself: the uniformity of Theorem 24 and Lemmas 31/35 under the ν-shift. I took it from the baseline reviews.
* The Borel–Carathéodory/Perron details beyond the exponent bookkeeping.
* Hughes's own theorems.
* COVER and TWO.
* Formalization.

**Labels:** "PROVED rel. Hughes v1 + Lean-checked Dirichlet GRH (unrefereed)" follows campaign convention. Nothing here is
effective.
