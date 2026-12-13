# Opus hostile review R1b: z102 ROTATE supplement (ec329cc30..afb7f8bfa)

Assigned range: `ec329cc30..afb7f8bfa` (one commit, afb7f8bfa: `notes/z102/ROTATE.md` §§0, 3, 4, 6 edits and new
§§7–10; `scripts/z102_rotate.py` `transfer_control()`). Read via `git diff`/`git show`. Earlier review of §§1–6:
`data/z102/xreview/REVIEW_ROTATE_OPUS.md` (2928a12f3).

**Verdict: ACCEPT.** §§8–10 are accepted as CONDITIONAL on Schinzel H, plus Dirichlet and QR. There is **one required
scope fix (W1, the width/ℓ dependence)** and a few optional items. I found no mathematical error in the construction. I
checked all the local conditions, the irreducibility, the exhaustion of the negative labels, the singleton analysis and
the size argument for the moving offsets by hand. The §7 unconditional example reproduces exactly with an independent
engine. The R1 fix (`T²W`) and O1–O3 from the first review are applied correctly. Triage BARRIER-SCOPED and "STATUS delta:
none" remain appropriate.

## 1. Fixes from the first review
* R1: the §3 display now reads `O(1+X^{2η}T²W/√X)`. This is consistent with the final `T^{9/2}/√X` bound. ✓
* O1: §4 now says that the ratio formula applies to `k−j=1`, and that integrality uses `F(qH,1)≡α²+5β²ℓ² (mod q)`. ✓
* O2: the §6 orientation sentence. ✓
* O3: the `X^η` factor for ℓ. ✓
* The §0 Review line reflects this correctly. The §0 Result line now omits the §4 density statement. That is acceptable
  because the body is unchanged, but the export should still quote §4 by its own label.

## 2. §7 unconditional example (EVIDENCE): reproduced independently
I used my own sympy code (Legendre symbols, `sqrt_mod`, `factorint`, `divisors`) and did not import the author script.
* At `p=41018041`:
  * `ℓ=47`, with both roots `U=14080033, 26938008` primitive.
  * `Q={47,59,71,349,509,1511,2719,100333,14080127}`.
  * `2ℓ−U=−14079939=−3·71·66103`.
* The trial `(q,W,v)=(71,154458,24)` gives:
  * `s=2848031`, `e=2`, `r=1988106147`, `t=198250`, `C=28633192353`;
  * `s|p²+4qv`, `χ(v)=+1`;
  * `sC=3²·499·743·8581·2848031`.
* Offset sets: there are 67 offsets `mF` (`m≤19`, `F|sC`, `≡3 mod 4`) and 34 offsets with arbitrary multiplicities on
  the primes of `sC`. All three tests (6) miss on the union. The reciprocal test misses for `f≤19`.
* Closure: over the union, all labels in Q and all `v` (including `v>W`), the only deficit-2 trial is `(71,2848031,24)`.
  I found this by enumerating every `v|2W'²` with `v/gcd(v,W'²)=2`, which is a different parametrization from the
  author's.
* At label 71 over all `0<s<p`, the only deficit-2 trial with `v≤W` is this one. The first paid offset at 71 is `s=79`.
* `1215` with `R=374239182116` is a reflected hit, as stated.
* The author script at afb7f8bfa also passes in 2.3 s with identical output.

## 3. §§8–10 conditional construction: hostile audit

**§8.1 trial geometry.** I verified each item.
* `g=gcd(W²,v)=4dℓ²` (d, a odd), `e=2`, `r=da²`.
* `s(h+a)=a(p+s)+4ℓ=2ℓ(4qr+2)`, so `t=(h+a)/(2ℓ)∈ℤ` (since `(s,2ℓ)=1`) and `C=tW−r=dah`.
* `v<W` because `a>4ℓ`.
* Symbols:
  * `(a/s)=(−1/a)=1`.
  * `(ℓ/s)=(s/ℓ)(−1/ℓ)=(−p/ℓ)(−1/ℓ)=−1`, and similarly for q.
  * `(p/s)=(−1/s)(ℓ/s)=1`.
  * `d≡−1/(2qa²) (mod s)` gives `(d/s)=(−1)(1)(−1)=1`.
  * Then `(p/d)=(−s/d)=(−1/d)²=1`, so `χ(v)=χ(2d)=1`.

**§8.2 fixed offsets.**
* The sign lemma holds: every prime of `j=(1+f)/4` has symbol +1 mod f, by `f≡−1` and reciprocity, and for 2 by
  `f≡7 mod 8`.
* With `(p/f)=1`, the middle test fails. If also `x=b·P` with `b|j` and P prime, then `(P/f)=1` and tests 1 and 3 fail.
  The Y test fails in the same way.
* Singleton `s` (where `x=2aℓqd`):
  * Test 1: a reduced ratio `A/B≡−1` with `AB|x` is impossible by size without d. With d it forces `A'=2qa²B`, and
    `a²∤2aℓq`.
  * Test 3: `4(−1)^iT+(2qa²)^i=0` has no solution, because `qa²` is odd.
  * Closure at the singleton: `(R,e)=1` (deficit reduction, `q'>K`) forces `i=1`, `e=2` and `R=dqa²`, so `q'=q`.
    I checked that coprimality is genuinely needed. In a toy instance (below), `(2R₀,4)` and `(4R₀,8)` also satisfy
    `s|4R+e`, but they are just rescalings of the displayed trial and are excluded by `(R,e)=1`. The note handles this
    correctly.
* Non-singletons: x is the S₁-smooth part times a prime tending to ∞, so no label divides it. ✓

**§9 moving offsets.**
* At most one moving prime can occur in range (a product of two moving primes is ≍ p²).
* The residue table checks out:
  * `4x≡−B`, `4j≡1`;
  * row 1: `B, B`;
  * row 2: `B, 1/B`;
  * row 3: `−1, −B²`.
* Constant candidates are negative or non-integral: `s/4`, `ℓ/a`, `1/(4s)`, `a/(16ℓ)`.
* The resultant argument forces proportionality to Z, and the constant terms give:
  * row 1: λ<0;
  * row 2: `R=Bj` (needing both the numerator and the denominator of B to divide j);
  * row 3: `R=x/B`.
* `D=h`: this needs `a|j` or `a|x`, i.e. `1+ch≡0 (mod a)`, with `h≡−4ℓ` and `c≡±m∏_{j<i}a_j^{u_j} (mod a_i)`. That uses
  `a_j≡1 (mod a_i)` for `j>i` and `s_j≡1` (resp. `s_i≡−1`) mod `a_i`, both prescribed. Since `c<(a−1)/(4ℓ)`, the
  condition is impossible.
* `D=d`: this needs `c≡2qa²` or `c≡−8aℓq (mod s)`. Here c is odd and small (later `s_j≡1 (mod s_i)`; all a's are
  `<s_i`), so neither holds.
* Closure on moving offsets: the analysis gives `R=ex/B`, which again forces `s|x` or `a|x`. ✓

**§10 local conditions and H.** I went through every prescription.
* `d_i` valuations at 2, `a_i`, ℓ and `q(i)`:
  * at 2: exactly `2³`, since `s≡7 (16)` and `p≡1`;
  * at `a_i`: exactly `a_i¹`, since `s≡−1+a_i (a_i²)`;
  * at ℓ: exactly `ℓ^{1+[q=ℓ]}`;
  * at `q(i)`: exactly `q¹`.
* Units elsewhere:
  * other q's (`δ_q≢−2`);
  * other a's and small primes (residue 2);
  * earlier and later s's: `a_j−4ℓ` and `a_js_i−4ℓ` are nonzero and smaller than `s_j`.
* `h_i`: the valuation at `s_i` is exactly 1. It is a unit at the other s's (distinct a's), at ℓ (`2δ`), at the q's (δ_q
  avoids `−4ℓ/a_i`), and at S₁ (`a_i+4ℓ`, by the choice of the a's).
* (7) is a unit at S₁ by the definition of `b_f` and the high precision of `p≡1`. At ℓ and the q's the identity test
  `z+C(−z)^w≡0` holds only for singletons, with `C<ℓ` and `C<q` as claimed, and `1+zC(−z)^w` is never identically zero.
  At `s_i`, the expressions `a_ic−4ℓ` and `a_i−4ℓc` are nonzero.
* Decoupling of p and U through N: `p≡(U²+5ℓ²)/N` reproduces the prescribed p mod M. `N≡5 mod 8` and `N≡1 mod 5`, so
  `(−5/N)=1`. ✓
* Irreducibility:
  * P and all affine-in-P expressions: positive definite in U, so irreducible.
  * Second-root labels: the discriminant `(bN−4ℓ)²−(16+20b²)ℓ²` (rederived) is a non-square for large N.
  * First-root labels: linear.
* No fixed prime divisor:
  * all primes `<ℓ` are in S, and the sum of degrees is `<ℓ`;
  * outside primes ≠ N have nonzero leading coefficients;
  * at N, P has slope `2U_*M≢0`, and first-root labels are nonzero constants (else `N|(4+5b²)ℓ²`).
* Content 1 follows from the local checks. Positive leading coefficients follow from the chosen signs. ✓
* Q is exhausted: the only S-prime with negative character dividing a form is its assigned q. The ℓ slot is avoided
  because `U≡1` and `p−U≡δ−1`; the a's, s's and small primes are QRs. The prime cofactor then has `χ=+1`. ℓ is
  the least nonresidue and `p≡1 (840)`. ✓
* The optional G: `G|x+1` at `f=G`, `χ(G)=−1`, G divides no label, and the new local numerators are nonzero. ✓

**W1 (REQUIRED, scope/width).** §10.1 chooses ℓ *after* K, n, J, with
`ℓ > max(100(L₀+K+n₀+10)(Jn₀+2), 10K·2^{Jn₀})`, where `L₀=K(J+1)^{2n₀}` and `n₀=|I|≥9n`. The arguments genuinely use
`K<ℓ` and `K·2^{Jn₀}<ℓ`:
* item 1 needs `p≡1` at every prime of `f≤K`;
* the singleton closure is a size comparison;
* the reductions of C mod ℓ need `C<ℓ`.

So "bounded pooling" means bounded **and much narrower than the least nonresidue**. Item 1 does **not** cover a battery
whose width scales with ℓ, for example all `f<4ℓ` or the least offsets `s₀≡−p (mod 4ℓ)` used in §6. The
theorem statement in §8 and the §0 Scope must state this order of quantifiers explicitly, i.e. that ℓ is taken ≫ the
displayed function of K,n,J. Otherwise the FRONTIER line would over-scope the barrier.

**Optional.**
* P1. §8 item 3 calls the trials at ℓ "§5 trials", but §5 is phrased for `q|L`. Say "trials in the sense of (1) without
  `v|W²`" (M_e and (5) are not used in §§8–10).
* P2. In the §8.2 closure, say once that `(R,e)=1` is what excludes the rescaled pairs `(2^kR₀,2^{k+1})`. These really
  satisfy `s|4R+e`; see the toy below.
* P3. §9 asserts "at most one moving prime in range" only for large p. Note that this is part of "all sufficiently large
  specializations".

## 4. Bounded replays (each <1 s)
* `transfer_control` was rerun as above, and independently replayed (§2 of this report).
* Toy §8.1/§8.2 instance respecting `s>100(2aℓq)⁶`:
  * parameters: `q=ℓ=11`, `a=73`, s a 114-bit prime with `j=(s+1)/4=2·3³⁴5¹⁸7³·73`;
  * found by search: `h=57851145587` prime and a 143-bit prime p with d prime;
  * all §8.1 identities and symbols hold;
  * tests 1, 2 and 3 miss at s;
  * the only `(R,e)` with `e≤10` and `s|4R+e`, `R|x²` are `(R₀,2)`, `(2R₀,4)` and `(4R₀,8)` with `R₀=dqa²`; only the
    first is coprime (P2).
* §9 row 2 at moving offsets `f=ch`, with c odd ≤199: no hits. At `c=5`, `a|j` occurs (the toy violates the §10.1 spacing
  `c<(a−1)/(4ℓ)`), but `4ℓ∤j`, so there is still no hit. This is consistent with the "both numerator and denominator"
  condition.

## 5. Not checked
* I did not instantiate the full §10 construction: H makes that impossible, and the required ℓ is astronomically large.
* I did not test rows 1 and 3 at moving offsets numerically (they would need factoring of ~140-bit x).
* I did not check the upstream Remaining.md, or priority outside this repository.
* I did not check the formal statement of Schinzel H beyond its standard form (finitely many irreducible integer
  polynomials with positive leading coefficients and no fixed prime divisor of the product).

**Promotion:** a FRONTIER §6 BARRIER-SCOPED line, labelled CONDITIONAL on H, is warranted after W1. The quantifier order
"for fixed `K,n,J`, ℓ ≫_{K,n,J} 1" must appear in that line. No STATUS change.
