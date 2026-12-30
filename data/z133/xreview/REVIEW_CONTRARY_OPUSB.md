# Hostile cross-lab review: z133 CONTRARY at 21abb7798 (Opus, reviewer B)

Object: `notes/z133/CONTRARY.md` at 21abb7798, diff 4a892d72c..21abb7798. The diff touches **only the note**. No
scripts or data were added, so there is nothing computational to replay. Focus: §§5–7, plus the revised §0, the §1
determinant claim and the new ℓ=43 paragraph in §4. §§2–4 (abc, the P/Q boxes) are unchanged in this range and were not
re-reviewed beyond the ℓ=43 example.

**Verdict: ACCEPT-WITH-FIXES.** One required fix is a wrong formula in §7's ★ plant. It is a typo-level error, but as
written the "soluble" claim of §7 is false. Everything else in the main deductions checked out, by hand and by
spot-checks. No CLAIMED proof of ES; the scope statements are honest.
Triage BARRIER-SCOPED / METHOD-CX is agreed. STATUS delta none is agreed.

## 1. Required fixes

**F1 (§7, first paragraph: ★ plant wrong).** With `f≡−1 mod 4R`, `C=(f+1)/4` and `V=(p+R)/f`, the identity
`p=4RCV−R−V` is false for R>1. Here `4RCV−R−V=Rp+R²+RV−R−V`. The correct choice is **`C=(f+1)/(4R)`**, which is
integral precisely because `f≡−1 mod 4R`. Then `4RCV=V(f+1)=p+R+V`. The denominators are `CRV, CVp, CRp`.
Replayed: R=5,7,12 with actual primes f and p. The stated C fails and the corrected C works.
After the correction, ★ is consistent with the face exclusions:
* `CRV=(p+R+V)/4` corresponds to k=R+V>T;
* `CRp=p(f+1)/4` corresponds to k=f>T;
* `CVp` is not of the form `pY_k`.

So §7 (and §0's "soluble") stand once C is fixed. §1's ★ (`C=(f+1)/4`, R=1) is correct as written; I checked it by hand.

## 2. Recommended (non-blocking)

* **R1 (§5.1, remote ℓ in r, c>Z).** The count "Z in one residue modulo m, costing O(X/m)" should read `O(X/m+1)`.
  The extra term contributes `∑_{D≤H}∑_{m≤2D}τ(D+m) ≪ H² log X = o(XH log²X)`, so this is harmless.
* **R2 (§5.1, remote ℓ in r, c≤Z).** The rounding cost `√(nH)` per n gives a total `X√(XH)`, which is of the **same
  order** `X²/log²X` as the main term at `H=X/log⁴X`. It is still `o(X²/log X)`, so this is fine, but the margin is
  only log X. State it explicitly so that a later enlargement of H does not silently break it.
* **R3 (form: notation overload).** Letters are reused across sections:
  * D: determinant, and `β−α` in §2;
  * T: `u^i` in §2, and the shift bound;
  * K: z99's constant, and the pair count;
  * H: box quotient, and the D bound;
  * m: `4d`, and the complement;
  * X: `(p+k)/4` in §1, the dyadic scale in §5, and `X_k` in §6;
  * a,b: reused in §6 (the note flags this one).

  At least rename §2's `D,T` and §5's `X`.
* **R4 (§0, faces).** §6 already proves the static face `p(k+1)/4` **unconditionally**. It also proves, unconditionally,
  that the faces `X_k, pY_k` need ≥2 factors with primes > B (> `p^{1/(10000K)}` on the §7 sieve set). §0 says only
  "under Dickson also all three whole denominator faces", which undersells the result and blurs the line between
  conditional and unconditional. Add one clause.
* **R5 (§0 Result vs Label).** The Result line says "affine Dickson" and the Label line says "qualitative Dickson".
  Use one phrase.
* **R6 (positioning).** This result is incremental on [z126 WILD] §§6–9 and [z132 FORCE] §4. It is the same root
  cause: a one-prime profinite profile, CRT, then Dickson or a sieve for the remote factors. At export, **merge** it into
  the existing FRONTIER §6 line for that construction family rather than adding a new line.

## 3. What was checked (line by line, with hand derivations)

### §5 reduction (5a)/(5b)

* `ar≡b`, `bs≡a mod q` follow from `r≡−p`, `s≡−1/p`.
* If `q>max(a,b)`, write `ar=b+xq` and `bs=a+yq` with `x,y≥0`. When x,y≥1 we get `ab·rs≥(a+q)(b+q)>q²`, hence the
  trichotomy.
* `q>2T(H+1)` gives `T(1+Hq)<q²`. Hence `ar=b` (so `r≤T`) or `bs=a`.
* `gcd(q,r)=gcd(q,s)=1` from `qD=rs−1`. The congruences `m+pD≡0 (r)` and `m+D≡0 (s)` follow, and so do the
  complements `am` and `bm`.
* The signs: `χ(q)=χ(rm)` in (5a) and `χ(m)` in (5b).
* The "least price is min(r,s) once `(1+Dq)³<q⁴`" claim follows via `min(r,s)≤√(rs)`.

Spot-check: 300 random primes p≈10⁵, random T≤12 and H≤40, over all negative divisors q of all `ap+b` with `ab≤T`.
There were 13306 instances with `D≤H` and `q>2T(H+1)`. All of them were (5a) (7331) or (5b) (5975), with zero
exceptions. All congruences, complements and signs were asserted. The identities `u=sv−D` and `ru=pD+v` were asserted on
every negative divisor.

### Profile lemma

* **ε.** `ε(n)=(−1)^{v_ℓ(n)}` follows from `p≡1 (8)`, `p≡1` at the odd primes ≠ℓ, and reciprocity.
* **D=0.** Discarding `g≡−1` excludes D=0 in all three tests. Coprimality follows from `m|π+r` (resp. `πs+1`), and so
  does `r=1` (resp. `s=1`).
* **Small-label test.**
  * The identity `tab−a−b=DZ` holds.
  * The 5/6 bound gives `tab≤6DZ`.
  * The pooled triple count is `O(XH log²X)`.
  * `DZ<X²` means the triple determines ℓ.
* **Remote, ℓ in m (both tests).** (6) was derived:
  * `b(kn−Z)=D+k`, `c>0`, `k<3Z`, `kn≤5Z`;
  * ℓ is fixed by `Z=kn−c`;
  * the weighted divisor sum is `O(XH log²X)`, using `√k≪H`.
* **Remote, ℓ in r.** (7) was derived:
  * `cb=Dn+1` and `cm=DZ+k`;
  * `c≤Z ⇒ kn≤2Z`;
  * `c>Z ⇒ m≤2D`, which holds for Z≥3;
  * D is invertible mod Z because `D≤H<ℓ`.
* **Completeness of the case split.** Test 3 forces ℓ|m. In test 2, ℓ lies in exactly one of r,m.
* **Brute-force check of (6) and (7).** At Z=101, all D<Z, t<3000 and b<400: 3235 instances of type (6) and 4841 of
  type (7). Every identity and bound asserted, with no failures.
* **j≥3.**
  * The counts `O((DZ)^{1/3+η})` and `O(Z^{1/2+η})` hold, via the three divisor parametrisations.
  * `D≤H<ℓ≤Z^{1/3}` in the c>Z case.
  * The lost measure is `≪ H ℓ^{−1.47}→0`.
* **Markov.** The step is correct: the average lost fraction is `O(1/log X)`.
* **ET.** Theorem T gives `μ_ℓ≤ℓ^{−2/5+o(1)}` (read in Z66_UCOVER §4), which is still o(1) on nonsquares.

### §6

* `S_{a,b}` is the exact B-smooth part. It does not depend on later increases of B.
* **Small-supported q.** Then `q|S_{a,b}` and test 1 applies, with the residues and signs prescribed.
* **Small-supported complement.** Then `q≥p/S_*`. (5) puts m below `S_*` and r,s below T, which contradicts test 2 or
  test 3. q>p is covered, since its complement is ≤T<B.
* **Faces.**
  * The (u,v,w) criterion was re-derived, including `(N,k)=1` for all three N, and the converse denominators were
    checked.
  * With at most one rough factor, every slot lies in a finite polynomial list.
  * Non-identities fail for large p. The polynomial identities are killed by ET19 plus Dirichlet, as in z126 WILD §8.
  * The list does not grow when B increases.

  I see no circularity.

### §7

* **Unconditional sieve.**
  * At most K classes per prime.
  * `K/(q−1)≤1/2` because `B>2K+2`.
  * f divides no shift because `0<aR−b<f`.
  * The count `P/(log P)^{K+1}` is consistent with FORCE §4.2 (read). Consequently any divisor supported below
    `p^{1/(10000K)}` is B-smooth, and §6 transfers.
* **Dickson.**
  * The forms are pairwise non-proportional.
  * They are units at the primes through B and at f.
  * Primes above B exceed K+1 and do not divide the slopes, so the system is admissible.
  * Each shift then has one rough prime, so every divisor split has a B-smooth side.
* **The five-number claim.** D=0 is ruled out by the shift p+1. The cases `u≤T ⇒ s≤T+H` and `v≤T ⇒ ru=pD+v` (price ≤HT)
  both work. One of r,u is ≤ the a-priori `S'`, which depends only on π. The cutoff is therefore chosen in advance, with
  no circularity, provided the final shift bound is `≥max(T+H, HT, S'+H)`. The note says this only implicitly, so this
  is a suggested clarification.

### §1 and §4 changes

* **Determinant lemma.** The monotonicity derivatives are `s²+3s+2>0` and `2r²+3r+1>0`. The minimum is `(Z−3)/4`.
  Equality forces j=1 and h=2. `(ℓ−1)/2` is odd at ℓ≡3 (8). The lemma is correct.
* **Replay of the minimum.** Exhaustive over `q=ℓ^j h<2·10⁵` with j∈{1,3}, at ℓ=11,19,43,59,67,83. The minimum is
  always at q=2ℓ with `(r,s)=((ℓ−1)/2,ℓ−2)` and `D=(ℓ−3)/4`.
* **ℓ=43 exception.** With `(a,c,d)=(4,35,1)`: `4·4·35−1=559=43·13` and `13|39`. Then `ρ=−4/35≡22≡1/2 mod 43`, so this
  is a genuine Z66 (F) catch at level 1. Correct.

## 4. Falsifier and scope check

* The F1–F4 table is unchanged and adequate.
* The scope is honest about the following:
  * these are soluble primes;
  * the prefix bounds are not global;
  * Dickson is needed for remote divisors with two rough sides;
  * T is not uniform in p;
  * there is no transfer to a hypothetical counterexample.
* The label PROVED (relative to the listed inputs) is appropriate once F1 is fixed.
* The sharpest claim, `D(q)≫ℓ/log⁴ℓ` for every negative q≤T, holds. It is near the trivial ceiling `D(ℓ)<ℓ`, losing
  log⁴, and is consistent with the per-ℓ count `∑_{D≤H}τ(1+Dℓ)≈H log ℓ`.

## 5. Not checked

* The internals of FORCE §4.2's sieve (Bonferroni bins, the BV error): I read them and confirmed they transfer, but did
  not re-verify them.
* ET §3's sextuple bounds behind Theorem T, and ET Prop 1.9 itself.
* §§2–4 apart from ℓ=43 (unchanged in this range).
* There is no numeric test of the profile lemma's density claim, since it is asymptotic only.
