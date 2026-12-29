# REVIEW_HUB_OPUSC — hostile cross-lab review of HUB §6 (z132)

Reviewer: Claude (Opus, “smart”), session z132-rhubc. Author: Astra lane. Target: `notes/z132/HUB.md` at `bdb26ccb5`
(diff `907df058f..bdb26ccb5` = §0 “Separate result” paragraph + new §6; nothing else changed). Interface: TAIL `65863a2cc`
§§1–2,6; MANY, SIDESTEP at `471e59584`.

**Verdict: ACCEPT-WITH-FIXES** (fixes to labelling/scope and wording, no logical defect found). **Triage: NULL** (conditional
reduction). **STATUS delta: none.** It is not a STATUS TARGET (see F-1). No CLAIMED proof, nothing about ES itself.

## 1. What §6 claims, restated

The claim is that (5) implies the profiled TAIL (1) input at θ=.134. Take the b-progression `D|b` (`D=L^{.004+o(1)}`, d primes
in `(w²,2w²]`) and the §1 first-drop population at `Z=1,B=D`. For all b in that progression outside μ-mass `L^{−.131+o(1)}`,
some `s∈(z/2,z]` gives an all-split label `n_s=4bs−1`. That label has MANY's exact 𝓜* quotas, one prime per band, a
prime cofactor `Q_s` and a negative bit, and it passes MANY §5's spacing. Then §1's “survives any deletion of mass
`O(L^{−.13})`” gives `≥X/(D L^{.13})=X L^{−.134−o(1)}` b with three levels `(1,H)→(H,b)→(bs,c)`, `c∈(X/4,X/2)` and `g|D`.

## 2. Line-by-line checks (all PASS unless noted)

**Interface with TAIL (1), profiled.**
* `H>4b` (§1 at Z=1). `s≤z<2^w=L^ℓ≤L`. `c∈V`.
* g is squarefree with `g|D|b`, from a fixed list of `2^d=L^{o(1)}` values `≤L`, fixed before c.
* The block partition `η=w^{−.02}, N=⌈w^.1⌉, h=(1−η)/N`, `j₀=⌊hw⌋` is the same in both notes. The upper cutoff is the same
  (`L^{1−η}=L/exp(w^.98)`), and so are `C=10⁹` and the K bands.
* HUB deletes the union over `g|D` of the primes dividing `1+64pgj²`. TAIL §2 explicitly allows this. M_sg forbids hits at
  the deleted primes, so “no others in M_g” holds for the chosen g.
* `d=⌊.002w/log w⌋` is within TAIL §2's `α≤.002`.
* Numerics: with θ=.134 TAIL §6's condition `θ+B<.5` holds with wide margin. Replayed `θ+B−δ` = .4613 (unprofiled), .3167
  (`r=1.8`), .3485 (`r=2`).

**Use of §1.**
* `BZ=D≤L^.472`, and v=0 is allowed. Moduli D and m are coprime (the P-primes are `≥L²⁰` and q is of size X).
* §1's “even after a deletion of μ-mass `O(L^{−κ})`” is the right quantifier: §4 handles an arbitrary E, including a putative
  small surviving set. The §6 exceptional set is defined by the arithmetic of uniform b, independently of §1, so it is
  legitimately charged.
* The margin is `.131` vs `κ=.13`: thin but fixed. Replayed §1/§4 constants: `δ=.0617321<.061733`, `Jℓ/w→.472949>.4729`.
  The three tangent rows give maxima −1.16e−7, −.06744270 and −2.74e−7, all `<−c−8e−8`.
* `q₁I*=.0617996` and `q₂I*+S d₁c₂₁=.0617362>.061736` (the margin is only 2.3e−7, but fixed). `α+κ=.1979>I*+10⁻⁷`.
  `α−κ=−.0621<−.061734`.

**Parameters of §6.**
* `T=z∑m_g=2^{w−d/3}·2^d·2^{−w+o(d)}=2^{2d/3+o(d)}`. MANY (5)'s `w^.98` correction is `o(d)`.
* `(k/2)log T=300 log w·(2/3)(.002w/log w)ℓ=.4ℓw=.27726w` (replayed). `.4ℓ>.20` and `>.131`.
* `k²log k=o(w)` and `(w/c)^k=exp(O(log²w))=L^{o(1)}`.
* `z^{1/50}=L^{.01386}>D=L^{.004}`. `k²/z=L^{−ℓ+o(1)}≤L^{−.6}`.
* Arc: `n_s 2^{−w+d/6}≤8X2^{−d/6}<X/4`.
* SIDESTEP's upper-subinterval condition: the final block lies in log-log `(w−w^.98−hw, w−w^.98]`, inside
  `(w−2w^.98, w−w^.98]` because `hw≤w^.9`. With a positive quota the condition is **implied** by the quotas (see m-2).

**(6) and the unsigned moments.**
* Disjoint label classes at `r>z`, so there is one position per hit prime.
* Truncation at `t=w^{3/2}`: `(1+3^t)(2kw)^t/t!=exp(−(½+o(1))w^{3/2}log w)≪L^{−20k}=exp(−O(w log w))`.
* CRT moduli `Z₀^{O(t)}=X^{O(w^{−1/2})}`.
* Ratios against independent labels: no-hit `∏_{r>z}(1−j/r)/(1−1/r)^j=1+O(j²/z)`, used primes `1+O(j/L^C)`.
* Double-g overcount `j2^dL^{−ℓ+o(1)}` (from `m_{gg′}/m_g` in MANY (5)).
* Binomial comparison: the error expansion is bounded by `L^{−.6}𝔼(N_bin+Ja)^k≤L^{−.6}(T+k)^k`, using Touchard
  `𝔼N_bin^i≤(μ+i)^i`. The centred binomial moment is `≤exp(O(k log k))T^{k/2}`.
* Markov at `Ja/2≫T/w`: `L^{−.277+o(1)}+L^{−.6+o(1)}`, so `O(L^{−.20})` holds.
* `𝔼N^{k/2}≤L^{o(1)}T^{k/2}` (k/2 is an integer).

**Spacing.** The fixed-j factorial moment of the defective count is `≪T^jL^{−cj}`. Markov at `T/w⁶` gives `L^{−cj+o(1)}`.
The second digits at distinct primes are independent across labels. Correctly, no `c>.13` is needed. (See m-4 for one
omitted cost remark.)

**One-sided passage.**
* The identity “ordered distinct sum = `∑_σ sgn σ ∏_{cycles} p_{|c|}`” was **replayed exactly** for k=2..5 on random reals.
* `|p_m|≤M^mN≤U^m` for m≥2. The case split at `|S₁|≥√(2k!)U` is correct, and so is the bound
  `k!(2k!)^{k/2}=exp(O(k²log k))`.
* `𝔼S₁^k≤2·(5)+2e^{O(k²log k)}M^k𝔼N^{k/2}` gives `P(|S₁|≥cT/w)≤L^{−.131+o(1)}+L^{−.277+o(1)}`.
* `|E_s|≤2log(8Xz)/c_Z+1=(2e^{−γ}+o(1))w²+1`.

**Contrapositive and lift.**
* At a nondefective success with `Q_s` not prime, or with a positive bit, `E_s=−1`. So `S₁≤−N+(M+1)T/w⁶`, which
  contradicts `|S₁|<c₀T/(2w)`.
* Reciprocity: `(g/n_s)=1` (since `n_s≡−1` mod each odd prime of g) and `(−pg/n_s)=−(n_s/p)`. **Replayed** on 14,000
  instances: p in the six classes near 10⁶, D=101·103·107, all g|D.
* Hence `λ_g(Q_s)=1`, `n_s` is squarefree and all-split, the roots exist, and covering gives c. The lift and lock are MANY
  §5 / CHARGE §3, as in previously reviewed text.

## 3. Findings

**F-1 (substantive, scope/label; REQUIRED).** (5) is a parity-sensitive, prime-detecting correlation of **growing** order
`k≍600 log w`. The note does not say so.
* Its untwisted component `∏(Y_s[(log Q_s)1_{prime}/c_Z−1])` is a k-point prime correlation for the linear forms `4s_ib−1`,
  `s_i≤L^.69`, in one variable b in an interval of length `p^{.05}`.
* Via §6 itself, (5) implies an almost-all-b statement of Gallagher/Hardy–Littlewood strength. Off `XL^{−.131}` of the b,
  some `n_s` with `s≤z` equals a profiled small part times a single prime with a prescribed Legendre sign.
* A sieve cannot distinguish one large prime from two (the parity barrier).
* The twisted part involves `(∏(4bs_i−1)/p)` over `b≤2p^.05` with prime weights, outside Weil/Burgess range. The note
  gives no route.
* This differs in kind, not just in order, from MANY (H), which is a character-only `R−1` and bilinear/Hughes-type. It
  also differs from SIDESTEP's two-point (SM). No implication either way is shown.
* The growing order is **forced** here. `T=L^{O(1/log w)}`, and the diagonal of any fixed-order `S₁`-moment is already
  `≍(Tw)^{k/2}=L^{o(1)}T^k`. So no fixed-order (in particular no two-point Hughes) input can replace (5) in this
  architecture. Why prime detection was needed: MANY's `R=∏(1+λ_g)` has cofactor moments controlled only for
  `q≤.04 log w` (MANY (4)/(7)), which is far below k.
* Fix: in §0 “Separate result” and after (5), state that (5) is a growing-order, parity-sensitive prime-correlation
  hypothesis with the almost-all prime-existence consequence above, beyond sieve and known bilinear methods, and that it is
  not a strengthening of (H)/(SM) along any proved route. “Sufficient **open** estimate” understates this. Heuristically
  (5) is plausible: in the independent/HL model the distinct sum has mean ≈0 and the k-point singular series at `r>Z₀`
  is `1+O(k²/Z₀)`.

**F-2 (label completeness; REQUIRED).** The §0 “Separate result” must also say the implication is relative to HUB §§1–4
(the first-drop count and its deletion robustness, with their GRH/DENSE/MESH/COUNT inputs; `Review: none` before this
review). Currently only MANY §§3–5 and (5) are named. Also say that TAIL's own conclusions remain conditional on its THREE
inputs: §6 replaces only the supply (1), at the cheaper θ that TAIL §6 contemplates (threshold `.215` profiled, `.145`
unprofiled). TAIL (10) stays open, as the note already says.

**F-3 (falsifier; REQUIRED, one line in the F1 row).** At an odd square modulus, `(n_s/p)=1` for units, so `E_s=−Y_s`. The
distinct sum is then `N(N−1)⋯(N−k+1)≈(T/w)^k≫L^{−.131}T^k`, so (5) fails there, as it must (hand-checked; Jacobi=1
replayed for `q²`, `q=10007`). Record this: the hypothesis is non-vacuous only through the nonprincipal twist. The current F1
row speaks only of §§1–5.

**Minor (recommended).**
* m-1 (§6, definition of m_g): specify that m_g is the model probability over digits at primes in `(z,Z₀]`, including the
  `r²` law for exponent one and the split condition for g.
* m-2 (§6, `M_{sg}`): the SIDESTEP §1 upper-subinterval requirement is implied by the positive final-block quota. Say
  “(automatic)” or drop it; the text currently reads as if it carried a cost (“costs boundedly”).
* m-3 (§6, after (6)): “union hit mass summed over primes `≤2kw`” is garbled. Intended: “the expected number of hit primes
  over the j labels is `≤2kw`”.
* m-4 (Spacing): MANY §5's relative factor `exp(−Ω(d log w))` is relative to the exact-split-list mass without I, bands and
  the outer no-hit product. Note that restoring m_g costs at most `exp(O(w^.98+w^.3))=exp(o(d log w))`, so the factor
  survives.
* m-5 (One-sided passage): write `M=(2e^{−γ}+o(1))w²+1` explicitly. Note that the `L^{o(1)}` loss
  `(w/c)^k=exp(O(log²w))` is what consumes the `.131→.13` margin.
* m-6 (§0 Review line): update to cite this report at its commit.

## 4. Coverage and what was not checked

* **Checked:** the whole diff; §6 line by line against TAIL `65863a2cc` §§1–2,6 and MANY `471e59584` §§1–5; the SIDESTEP §0–1
  upper-subinterval convention.
* **Numeric replays** (uv/mpmath, one process, <1 s): §1 constants, the §4 tangent table and margins, all §6 exponents,
  and TAIL `θ+B` at θ=.134.
* **Exact toy checks:** the cycle identity (k≤5), reciprocity (14,000 instances) and the square falsifier.
* **Not checked:** §§1–5 proofs beyond their numeric constants; DENSE/MESH/COUNT/CORREL/COSINE/COVER/HARMONIC inputs; MANY
  §§3–5 proofs (prior reviews A–D relied on); Hughes adaptations; TAIL's downstream §§3–6; asymptotic onsets; no Lean.
* The (6) step on mass lost to independent-label list intersections is stated tersely. It is plausible, but I verified it
  only at the order-of-magnitude level (`k²w²L^{−10⁹}`).
* No attempt was made at (5).
