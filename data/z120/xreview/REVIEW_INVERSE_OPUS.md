> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review: z120 `notes/z120/INVERSE.md` §§1–8. Hardy decoders, constants, pointwise vs averaged, erasure, Salié transform, square-frequency calculation, error uniformity

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`. Fresh worktree, no edits.

**Scope:** §0 (as it bears on §§1–8), §§1–8 in full, and `scripts/z120_inverse.py`. I did not review §§9–14 (the second pass, reviewed separately) and did not judge its results.

**Inherited interfaces, checked only as statements:**
- `WINDSEMI` §§5, 18: I read the statements.
- `MINWIND` §2: I matched the four divisibility tests.
- `R_BELOW_619` §3: I read the transfer statement and checked that its hypotheses (4) hold here.
- `GLUE` §1: I read the coset/flattening proof sketch but did not re-verify it.
- `DEDEKIND_ES` Cor. 4.6: I checked only the script's numerical agreement.
- Kim–Lee arXiv:2612.32020: I read §3.2–3.4 in the cache.

I did not independently verify Burgess, Weil, Helfgott, BSG or van der Corput; they are used as classical black boxes.

## Overall verdict

**ACCEPT for §§1–8, with local and cosmetic fixes only.** I found nothing fatal and no gap that changes a label. The pointwise claims (§§1, 4–7) never average over p. The averaged claims ((6), (26), the density-one upgrade in §5) are labelled as averaged. Scope disclaimers are accurate. The only substantive wording fix is in §6.

| Item | Verdict | Severity of issues |
|---|---|---|
| §1 K4 equivalence of the peak test with (1)–(2) | ACCEPT | none |
| §1.1 identities (3), test (4), p≡1 (24) payment, three counterexamples | ACCEPT | cosmetic |
| §2 product scale (5), actual scale theorem (6), ratio 96 log 2/π² | ACCEPT (proof of the small-a step checked only in outline) | local (exposition) |
| §3 prime variant (10), budget (11), Kim–Lee source audit | ACCEPT rel. GLUE §1 (interface) | local wording |
| §4 HJ test (12), spacing theorem (13) | ACCEPT | none |
| §5 erasure (14)–(15), both upgrades, §5.1 lower limit and (16) | ACCEPT | none |
| §6 involution J | ACCEPT-WITH-FIXES | local wording |
| §7.1–7.4 theorem (18) | ACCEPT (constants and margins re-derived) | cosmetic |
| §7.5 falsifier, (25) open, (26) and the 40× claim | ACCEPT | none |
| §7.6 survival under erasure | ACCEPT | none |
| §8 replay | ACCEPT (reproduced exactly) | none |

## Derivations and replays

### §1 and §1.1 (re-derived by hand)

- **Integrality of k:** `k=(de−4tw)/p` is an integer because `de≡16twxy≡4tw`. Expanding gives `k=4twh−4wx−4ty+p≡1 (4)`.
- **The identities in (3):** `s=wh−y=(dy−w)/p` holds. `4sr=h(k−p)+4xy=kh+1` holds.
- **Positivity of s:** `s=0` would force `d|w`, hence `d|p` with `d≡3 (4)`, which is impossible. So `s>0`.
- **The bound 2s<h:** from `dy<(ph+1)/2` we get `2s≤h`, and `h≡3 (4)` makes it strict. Then `kh+1=4sr<2sh` gives `k<2s`.
- **Sign chain** `χ(y)=(y/h)=−(s/h)=(s/k)`: I checked it including the even cases (h≡7 (8); and kh≡7 (8) forces `(2/h)=(2/k)`).
- **Test (4):** k=5 requires the small digit to be 3, and `(3/5)=−1` excludes it. The converse also holds: u≤3 gives `dy=pu+w<4p`, t≤3 gives `de<5p+4tw`.
- **Branch I uniqueness:** `(2w−1)d<p` gives `y>2w−1`. Then `e=(4t−d)y+w` forces `4t−d∈{0,1}`, and 0 is excluded mod 4.
- **Peaks below p/2:** every K4 has `y<p/2`, so "no missed peaks at y≥p" holds.
- **p≡1 (24) payment:** `(p−1)/4=4tuvw−tu−tw−vw`. The resulting divisibilities `w|tu, t|vw, u|w(t+v), v|t(u+w)` are exactly `MINWIND` §2's four tests, after relabelling MINWIND's order (u,v,w,t) to (t,u,v,w). The formula for p is invariant under the K4 reversal (t,u,v,w)→(w,v,u,t).
- **Independent replay** (my own code, not the lane's): for all primes p≡1 (8) in [601,4000] and every y, on all 29,493 pairs satisfying (1), I checked:
  - the identities in (3), `0<k<2min(s,r)` and k≡1 (4);
  - the full sign chain;
  - (4) ⇔ (k=1 and min(t,s,r,w)≤3);
  - the K4 reconstruction at k=1.
  There were no failures; 2,472 pairs passed (4).
- **The p=3529 example** (not covered by the script): I computed t=28, w=5, h=7, s=r=3, k=5, χ(y)=+1, pair in (1), dy<4p. Matches the note.

### §2

- **List lengths and (5):** I re-derived both from the harmonic sums. The number of dyadic D is `.005L/log 2`.
- **Ratio:** both branches give actual/predicted = 8C log 2 with C=12/π². So the ratio is 96 log 2/π² ≈ 6.74.
- **Centers m:** the II center is (C/4)VL² and the I center is (C/8)VL². The local factor is 1+1/ℓ² in both charts. In I this already includes discarding simultaneous divisibility, which is why the harmonic center is taken *without* the gcd test: 1−(2ℓ−1)/ℓ²+2/ℓ = 1+1/ℓ².
- **Matched void:**
  - In II, `de+4t` is a multiple of p, ≡1 (4) and below 5p, so it equals p.
  - In I, `dy+w=p` and then `4t−d=1`.
  - The sign is `(y/h)=(s/h)=(h/s)=1` with h≡1 (4).
  - In the ¼-identity, only the two "same reflection" terms survive (each equals 2Z), which gives exactly Z.
- **Formula (8):** the telescoped inner sum equals `g[z≡z₀ mod g]`, and the whole expression equals φ(g)/φ(f)·[compatible]. Correct.
- **Bound (9):** I re-derived it in both charts, including the coprime split `a=a₁a₂` in I.
- **Large-a cases:**
  - In II, t≠t₀ gives k≤X^.01. For t=t₀, `a|u−u₀` gives k≪X^.359 against PQ≫X^.36.
  - In I, the equal-sum case is linear in d₀ for a fixed reduced ratio and fixed w, w₀. The coefficient vanishes only for the identical atom. There are O(X^.04) configurations.
- **Transfer:** I checked `R_BELOW_619` §3 (4): pair cells have modulus ≤X^.75<X, absolute coefficient mass X^{.75+o(1)}, and Haar mass ≤E(Z+m)²≪L⁴. Then ⟨(Z−m)²⟩_* = m+O(X^{−c}) = O(L²). Chebyshev gives an O(L^{−2}) exceptional proportion. Restricting to p≡1 (8) by nonnegativity is legitimate.
- **Independent small-scale control** (EVIDENCE, artificial scales): D=4096, t∈[9,64], 3,000 primes p≡1 (8) just above 10⁹.

  | quantity | value |
  |---|---|
  | Haar Σ1/φ(d) | 0.4250 |
  | C·harmonic | 0.4266 |
  | prime average | 0.4103 (±0.012) |
  | product model | 0.0633 |

  Haar/product = 6.71 and prime/product = 6.48, against 6.74. Rectangle count equalled atom count on 30 primes. This is consistent with (6); it is not a proof.

### §3 (source audit)

- **The Kim–Lee description matches the cached text:**
  - Prop. 3.3 has zero-centered F (excluding 0) and an arbitrary center ξ for G.
  - Steps (3.8)–(3.10) are as described: translation averages with |σ|≤μ, a 4k-th root, δ₀=c/(16k), δ_c=δ₀/2=c/(32k).
  - Theorem 3.5 truncates z_k at T=q^{1−c/2}.
  - Theorem 3.6 uses Fejér at L=Q^{(1+θ)/2} with L² loss Q^{(θ−β)/2}=Q^{−(1−θ)/4}.
- **The complex-weight step is sound:**
  - Pointwise domination `|(σ*σ̌)^{*m}|≤(μ*μ̌)^{*m}` holds.
  - With Plancherel, `dim·‖λ̂^{*m}(ϱ)‖²_HS ≤ |G|‖λ^{*m}‖₂² ≤ p^{1/2}`, which gives the operator bound O(p^{−1/4}).
  - The χ-homogeneous space has no invariants; its irreducible pieces have dimension at least (p−1)/2.
- **Center:** the p+1 center for η=0 corresponds to the constant on P¹ with F(∞)=G(∞)=0.

### §4

- **(12):** I re-derived `qv=B+1, qa=A+1, p=qav−a−v` from `aB=p+v`, `vA=p+a`. The two versions of (12) agree on graph pairs.
- **(13):**
  - The bound `p≥4tuvw` holds.
  - On an interval of x the number of v is O(1+B₀p/D²): d moves by O(wB₀) and `e=p/d+O(w)`.
  - In the u-fixed case, xy≍puv≥pU.
  - The product bound B₀²/U²<B₀ holds when U>√B₀.
  - The local Plancherel–Pólya lemma (Σ_E|F|²≪(n/B₀)‖F‖²) is correct.
  - All three digit-pin cases and the HJ case check out.

### §5

- **Gram stability:** off-diagonal entries are ≪√p log²p + O(M), where the O(M) is the fractional-modulation coefficient. Normalized row sums are p^{−1/6+o(1)}.
- **Correction v:** ‖v‖₂≤K√(N/p)=p^{o(1)}. ‖v‖_∞≤KN/p=p^{−1/3+o(1)} via ℓ^∞-stable row sums, so the weights are positive.
- **Real part:** taking Re v is justified by the column set being closed under conjugation.
- **Symmetry averaging** preserves the test space.
- **(15):** the S-part is bounded by (13) and the rest by `‖v‖₂‖F‖_∞‖G‖₂` with `‖F‖_∞≤√(H/p)‖F‖₂`.
- **Upgrade 1:** the sup bound p^{−1/6−ε} is correct.
- **Upgrade 2:**
  - Mean K(p)≤X^{o(1)}, then Markov.
  - The cross-axis block uses (10) as an operator bound; the zero frequency is excluded so ΣF=0.
  - The mixed blocks use Hilbert–Schmidt p^{−ε/2}.
  - ‖v‖_∞≤√N·‖b‖/p≤KN/p.
- **§5.1:** the √(H/p) lower limit (averaging projections over translates) is correct. The two-measure logic behind (16) is sound and correctly scoped to "terms covered by (10)".

### §6

- **Sign and fixed points:** 4x²≡±1 forces χ(x)=+1 at p≡1 (8).
- **Auxiliary coordinates near .197p or .803p fail (1):** t would lie in (1.269, 1.769).
- **(12)-distance:**
  - When A is the auxiliary coordinate, a/p ≈ .182 or .212 with v≤3, and no B works (B≤6 checked; larger B overshoot).
  - When B is auxiliary, a≥4 overshoots. For a≤3 the closest residuals are .182 and .212, which miss 1/5 and 1/6 by more than .012, far above the tolerance.
- **Existence count:** p^{5/6} eliminations ≪ p/M².
- **Spacing:** (1+B₀/√p)·min(B₀,K)=O(B₀) because K<√p.

### §7

- **(19):** standard Salié with b=n/4 and ε_p=1. The script checks it exactly at p=17, 41, 73.
- **(20) and (21):** I re-derived both Poisson normalizations. The factor bookkeeping (prefactor 1/(8√p t), times 2Re) is correct.
- **Fresnel:** `∫₀^∞e(−us²/4)ds=(1−i)/(2√u)`. Then `Q₁(r)=(1−i(−1/r))/2` for odd r and 0 for even r.
- **Landsberg–Schaar:** gives `P_t(r)=(1−i)/(2√r)Σ_z e(tz²/r)`; the script checks it for t≤40, r<40, including gcd>1. The mean over t mod r is #{z²≡0}=1 for squarefree r, so it is essential not to drop gcd(t,r)>1.
- **Final value:** `Re(−iQ₁·(1−i)/(2√r))` is −1/(2√r) at r≡1 (4) and 0 at r≡3 (4). This gives (C_fC_g/16)·Σ1/t·B_p. The tail Σ_{j≥1}(4j+1)^{−3/2} ≤ .0894+.2236 = .313, so B_p>.68.
- **Margins:**
  - Burgess r=6: .327/6−7/144 = .00589 > .0056.
  - √T·p^{−.0056} with T≤p^{.005}... (T≤X^{.01}, so √T≤X^{.005}).
  - Replacing A: √(DTR/p)=p^{−.144}.
  - Replacing B: T√(R/D)≤p^{−.0015}.
  - The deviation of the t-sum is τ(r)√r log r. My derivation: the j=1 term gives O(r) and the j>1 terms give PV×Gauss, r log j each; both are then scaled by 1/√r.
  - Large sieve: multiplicity ≪T^{1+o(1)}/q, Σ|c|²≈T^{−1}, bound ((R+T²)/(RT))^{1/2}.
- **§7.4:** the λ-sector factorization for fixed (h,b) is valid. The separation |R|≫√p from `R²≡16λz′²` uses 16|λ|z′²=o(p), and λ is not a square. Σ1/‖·‖≤p^{1/2+o(1)}. The derivative test needs u∈(20, 61.8) with fixed orders l. The small-n range gives exponent (.215−.36)/2<0.
- **§7.5:**
  - The misaligned falsifier is right: the product lies in (1.32, 1.56), so Z_D≡0 and E_D=−Z_D[1]+O(p^{−κ}).
  - The 40× claim: C_fC_g≤√(.1·.0641)·a ≤ (.1/1.2)·a. Retained ≤.00688a against full .304a, a ratio of about 44.
  - (26) is labelled as a prime average.
- **§7.6:** N≤p^{.645}. The cost of the removed rows is p^{−.022}. The correction costs √((p+N√p)N)·L/p ≈ p^{−.105}.

### §8 replay

`scripts/z120_inverse.py` (inspected first; standard library only) ran in 0.6 s under `ulimit -v 1800000`. It reproduces every printed number in §8:
- 7,160 / 149 / 26 / 214;
- all (★) peaks;
- the composite and square controls;
- 10 direct and 12 reflected rectangle hits;
- the two finite-identity checks (<10⁻¹⁰).

## Required fixes (none fatal)

1. **§6, first paragraph (local).** "no displayed test hits" for "(1),(4)" is literally false for bare (1): unchanged K4 pairs outside S still satisfy the strip condition (1). Restate as: no pair of J's graph passes (4) or its reverse, the divisor test (any K4 digit dividing (p−1)/4), or the distance version of (12).
2. **§3, justification (local).** "the coset bound … of GLUE, verbatim with unequal lengths, arbitrary starts" should read "by the same argument". GLUE §1 proves it for j,k∈[1,H] with equal H. The generalization is immediate (mass ≤1/min length; only differences of j and k are used), but it is not verbatim. Keep (10) as PROVED rel. GLUE §1 plus this remark.
3. **§2.2, "Small a" (local, exposition).** State explicitly that the pin-independence of the center needs the variables to be long compared with the periods (t-range X^{.004}·X^{.006} against period ≤X^{.002}). Say that pins with t₀ or u₀ inside the box are handled by deleting the atom. The argument is correct but very compressed; currently it is "checkable in outline".
4. **Cosmetic:**
   - §2: "both variations are O(X^.365)" is undefined; delete or define it.
   - (11): "0<δ≤.01" should say that δ is the GLUE exponent at c≈.13, hence ≤.004 by the c/32 normalization.
   - §7.2, large r: "Summing a,b then costs at most O(√(pt)/R)" holds only for R≲Dt; otherwise it is √(p/(RD)). The final bound p^{−.0056}√T is unaffected (I checked both cases).
5. **§0, Review line:** record this review once it is archived.

## Challenges and scope remarks (no change required)

- **What the barriers cover.** §§5–6 and 7.6 rule out proofs that use only L² bilinear operator bounds, exact low-area/congruence moments and small-|λ| Salié sectors. They do not touch arguments using unweighted counting identities (for example the multiplicative structure `d|p+4t, d≡−1 (4t)`) on the true graph. §5's weights are not uniform, and §6 keeps uniform weights but leaves the true graph. The note says all this (end of §5.1 and §8, "What is still open"). Triage as BARRIER-SCOPED is appropriate, not BARRIER-BROAD.
- **Size of the positive term.** (18) is a correct pointwise positive term, but it is at most 1/40 of the aligned main term. §7.5 shows it cannot drive a proof without the misaligned falsifier's cancellation. The note says this plainly.
- **Thin margins.** The §7.2 margins are tight (T√(R/D)≤p^{−.0015}, Burgess .00589 against .0056). Any change of the J/D exponents must re-check them. The note's own self-check flags this.

## Residual uncertainty and explicit skips

- **Not independently verified:**
  - GLUE §1's flattening/BSG–Helfgott step.
  - The full small-a completion error terms of §2.2, beyond the structure and power margins.
  - The exact correspondence of (12) with DEDEKIND_ES Cor. 4.6, beyond the script's p≤600 equivalence with Euclidean length.
  - The explicit δ₀ of the van der Corput step; it only needs to be positive.
- **No numerical test of (18) or (25)** at any scale; the error exponents are too small to make one meaningful.
- **Skipped:** §§9–14 entirely, including references to them in §8, as assigned.
