# Independent hostile review: z128 OVERFLOW at `b5f76135a` (Opus, D)

Target: `git show b5f76135a:notes/z128/OVERFLOW.md` (the only file in `752b47eba..b5f76135a`; there are no lane
scripts or data). Author: Astra. Reviewer: Claude Opus, cross-lab.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap in the main theorem (1). The fixes concern form, the comparison and
the precise scope. There is no CLAIMED ES proof and no major flaw, so nothing needed escalating.
**Triage:** RECORD qualifier on the z127 LEAST §§5–8 clause of STATUS §1B. This is a support and trade refinement, not
a new cap or shift exponent. It should be at most a one-line clause, with no new row.

## 1. What is claimed, restated

At every large prime `p≡1 (8)`, uniformly for all `N≥N₀`, there is a linked capped packet with:
* shift `k=4x−p≤p^{θ+ε}`;
* at most N root primes, all `≤(log p)^C`;
* `log(1+cap) ≤ (2θ+ε)log p/N + O((log log p)^C)`.

Compared with LEAST §8, the large primes of x are no longer overdrawn. W=x/b enters exactly once, and the common
odd power T₁ is replaced by Schreier coefficients bounded by H.

## 2. Line-by-line audit of the main deductions

I checked each of the following by hand. All are correct unless a fix is noted.

**Packet algebra (§6).**
* `1/y+1/z=(1+w)/y=k/(px)` holds.
* z simplifies to `pb(1+w)/(k∏v_i^{2d_i})`. Since `v_i∤pbk(1+w)`, the denominator is exactly `(∏v_i^{d_i})²`.
* At a prime `l|W` with `l≠v_i`, `v_l(y)=v_l(x)=v_l(w)`. At b, `v_b(z)=1`.
* If x is even, then w is even and `1+w` is odd, so `v_2(z)=v_2(1+w)≥0`. The claim "including if x is even" is right.
* `v_i∤k` follows from `gcd(x,k)=gcd(p,k)=1`.
* Unlike LEAST, `b∥x` is not needed. This simplification is valid.

**Signs.**
* `(x/q)=(p/q)=−1`, so `(W/q)=−(b/q)=(−1/q)` by (4).
* For t dividing S: `(x/t)=(p/t)=1` because `t<ℓ`, and `(b/t)=(t/b)=−1` by reciprocity (since `b≡1 (4)`) and the η cut.
* Hence `−1/W` lies in the group (6) at q and at each t (each `t≡3 (4)`).
* **The two parity constraints coincide.** `qS≡3 (4)` needs `(−1)^{Σm_j}=−(−1/q)`. The η-coset of (5) needs
  `(−1)^{Σm_j}=η(−p/q)=(b/q)`. Condition (4) makes these the same requirement, so one parity choice of `m_1` serves
  both. This is a nice point, and it is correct.

**§4 equidistribution.**
* For χ mod F outside `{1,η}`, both χ and χη are nonprincipal. Their primitive inducers are products of primes from
  `{b,v_i}`, each `≥X^{100/γ}`, so they are covered by (4) and the list test.
* The restricted mean is at most `4X^{−ρ}`.
* Requirement: `ρ(J−1)m/2 ≥ 3(B+nE)` with `m≥n/1000`. This holds because `ρJ/2000≈5000E`.
* The bound for "the law conditioned on (5), restricted to one block, is at most twice the uniform law" follows from
  the ratio `P(S_{−j}≡a/σ)/P(S≡a)=1+o(1)`.
* The joint law of (list, block j) is therefore at most twice the product law. This is what §5 needs.

**§5 generation.**
* A prime-order character is supported in one block, because the `(t−1)/2` are coprime across pools.
* There are at most `r^{m+2}` such characters per block (at most `m+1` coordinates plus q).
* `v↦ψ(v²)` is primitive at each active prime. For `r=2` at q it is the Legendre symbol.
* The q-discard covers conductors `qd` because `(2X)^{m+1}=Q^{o(1)}`.
* Small r: `Σ r^{−.89n+3}`. Large r: about `2^{n}X^{4−.004n}`, which needs `n>10³`. N₀ is therefore absolute but
  large: roughly `max(10³, log₂(20J))`, with `J≈5·10^{14}δ^{−3}`.
* The total failure probability is below `1/10+1/10+o(1)`.

**§3 large sieve.** Ordered i-fold products give a thin-bad count of `≪(C₂ i X^{.02}log P)^i`. I checked
`≪L^{.1}` for both populations and for `X/2≤L≤exp(U²)` (the exponent is about `.02+.04/E`, plus lower-order terms).

**Collision discard.**
* `ΣC_q≪QI+RI²`. The difference sizes `O(Rn log Y)=o(RU)` hold because `n log Y≤AEU/D²`.
* Markov gives `O(Q/U³)` exceptions. Averaging over the q-independent list law works.
* The discarded reciprocal mass is `Σ_{dyads}U^{−3}≪(log ℓ)^{−2}=o(1)`, using that the reciprocal mass of the
  negative q in `[ℓ,p^{θ+ε/2}]` is `≫1` (the BANK §4 form of the Burgess–Mertens argument).

**§6 digit box and the N trade.**
* The Cayley diameter is `≤3RU³+2`, so `B₀=6R²U³`.
* The Schreier generators `c(g)+e_i−c(gv_i²)` generate `ker(ℤⁿ→G_q)`. Since (6) is a direct product, their image is
  the whole S-part.
* Greedy doubling keeps at most `log₂S` of them. Their coefficients lie in `[0,H)`, which is valid because the
  exponent of `∏G_t` divides H.
* The constants: `log(1+2B₁)≤2log R+log H+O(D)≤2U/n+O(D^{C₁})` with `C₁=100/δ`, and `U≤(θ+ε/2)log p+1`.
* So **2θ** comes from R² (diameter times step radius). The method's own floor is `(1+cap)^n≥(q−1)/2`, i.e. θ
  (§7 says so). The additive term is really `O((log₃p)^{C₁})` in the large-ℓ branch and `O(log₂p)` in the small-ℓ
  branch, so the stated `O((log log p)^C)` is true but loose.

**§2 pools.** This is a modification of z85 Lemma S and was not covered by earlier reviews. Checked points:
* `de∈𝒟`, and `(d,e)↦de` is injective, so the Prop D error totals `O(X^{1−δ/2})`.
* Inclusion–exclusion with `Σ_e1/φ(e)≍log M` gives a relative error of `O(e^{−c/δ}log²M)`.
* **Exceptional conductor.** If it is supported on primes ≤M, it is a fixed character and cannot be exceptional for
  large X. Otherwise, omit one of its primes above M from the alphabet.
* Brun–Titchmarsh at ds holds since `ds≤X^{.6+2δ}`.
* Sequential coprimality: `JM^{−1/3}log M≈2·10^{16}δ^{31/3}log(1/δ)`, which is small. This is why `M=δ^{−40}`.
* Pigeonhole leaves at least `X^{.5+1.49δ}` primes per pool. H is the product of the letters times `∏a_j`, so
  `log H≈Z/2=(log X)^{C₁}/2`.
* Disjointness of pools and pairwise coprimality of the `(t−1)/2` hold.

**Small ℓ (`ℓ≤(log p)^{AE+2}`).** I checked this against z81 CAP_ZERO Cor. P, quoted from the source:
* The root is a power of ℓ, and ℓ is odd because `2` is a square at `p≡1 (8)`.
* `e≤13(q′−1)/4=O(ℓ^L)`.
* `k=q′` or `q′F_a≤q′ℓ^{12}`, so `k=O(ℓ^{L+12})≤p^θ`.
* `ω(r)≤1`, `log(1+cap)=O(L(AE+2)log₂p)`.
* Unlike LEAST, z120 P is not needed. This is correct because z81 P is polynomial in ℓ.

**§7 example at 2521.** Correct. `4·633=2521+11`. Modulo 11, `2521≡2`, `211≡2` and `3≡3`, so the divisor residues
are `{1,2,3,4,6}`. That set is disjoint from its negatives, so `−1` is not in the signed box `D·D^{−1}`.

## 3. Independent replay

Scratch: `mktemp -d` (`/tmp/tmp.KeWBBkCFgE/toy.py`), one process, `ulimit -v 2e6`, under 90 s.
* **Primes.** p≡1 (8) with ℓ=53 (p=9257329) and ℓ=47 (p=3818929). Three other inputs (23689, 3361, 2521) added no
  cases. The two candidates p=1868881 and 5951191 were not prime and were skipped.
* **Toy rules.** b, t and v_i were taken below ℓ, with b≡1 (4) and (b/q)=−(−1/q); the t were all ≡3 (4) with
  (t/b)=−1; q was a negative prime ≥ℓ. I required b times a subset of the v's to divide `x=(p+qS)/4`, and searched
  for digits.
* **Sign checks.** 377 cases, **0 failures** of `(W/q)=(−1/q)` and `(W/t)=−1`.
* **Packets.** 31 exact Fraction packets, 15 of them with x even. Each passed the identity, `den z=r²` exactly,
  `rad r|y` and `(r,2p)=1`.
* **Limits.** This tests the algebra and the signs only, not the asymptotics. The small-prime toy also cannot exercise
  the coprime-order, large-sieve or diameter steps.

## 4. Required fixes, by location

1. **§1 comparison with BANK.** "Larger log-cap" is misleading. BANK uses `ω(r)≤4n=O(√(log p/log log p))` and has
   `log-cap=O(√(log p log log p))`, so `ω·log-cap≍log p`. That is the same trade line as here, up to constants (and
   OVERFLOW's `log rad r` constant `4AE` is much worse than BANK's 400). State that at BANK's N there is no gain, and
   that the gain is (i) the whole range `N≥N₀`, including bounded N and `N≈log p/(log₂p)^B` (polylog cap), and (ii) the
   explicit leading constant `2θ+ε`. BANK keeps its stronger every-unit, W|x conclusion. Also say that the BANK
   method plausibly gives other points on this line for `N≫log₂p`, but that this is not proved there.
2. **§0/§1 quantifiers.** Make explicit that `p₀=p₀(ε)` is uniform in `N≥N₀`, and that C and the implied constant are
   absolute (the dependence on δ is fixed). Label the result ineffective, as LEAST does: the (G) and exceptional-zero
   inputs are used.
3. **§2 harmonic losses.** Relative to (3), the costs carry the factor `1/V≍log M`. They should read
   `O(M^{−2/3}log M)` and `O(JM^{−1/3}log M)`. This is harmless since `J≍δ^{−3}` and `M=δ^{−40}`, but write it, and
   record the dependency order `δ→(B,E,J,M,A)`.
4. **§4 sentence.** "each character mod F other than 1,η and its η twist have nonprincipal inducers" is garbled.
   Rewrite: "for χ mod F, χ∉{1,η}, both χ and χη have nonprincipal primitive inducers of conductor a product of primes
   from {b,v_i}, each ≥X^{100/γ}."
5. **§6 "Reduce their coefficients modulo H".** Taken literally (reducing kernel-vector coordinates), this would leave
   `ker(→G_q)`. Say instead that the multiplier `a_j` of each kept generator is taken in `[0,H)`, which is allowed
   because the exponent of `∏G_t` divides H. B₁ already matches this reading.
6. **§6 end, and the STATUS delta.** Note the true additive term `O((log₃p)^{C₁})+O(log₂p)` (optional), and that 2θ is
   a factor-two loss from R² against the method's own floor θ.
7. **Notation.** B, D, M and N clash with LEAST, z85 and the §1 "fixed B". Rename, e.g. `B→B_b` or the §1 exponent `β`.
8. **STATUS delta.** Fold it into the existing z127 LEAST sentence as one clause. Mark it "cross-review owed" until
   the second review. Say "uniformly in N≥N₀ (N may depend on p)", "ineffective", and "recovers BANK's
   polylog-support point up to constants". Keep "not for fixed N".

## 5. Coverage, and what was not checked

Checked: §§0–7 line by line, as in §2 above. This includes the parameter chain, the small-ℓ branch against the
z81 P source, the BANK, LEAST and z85 §§3–4 interfaces as quoted in those notes, the 2521 example, and the F1–F4
screens (they are consistent with LEAST and BANK).

Not checked:
* z85 Prop D's dispersion proof, (G)/Gallagher or Burgess internals;
* z85 §4's without-replacement lemma beyond its statement;
* any numerical onset or effectivity;
* external priority (none is claimed);
* any asymptotic behaviour numerically.

ES remains open. This is a capped-relaxation result only.
