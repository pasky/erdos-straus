# Hostile cross-lab review: z135 DELTA (`notes/z135/DELTA.md` at 1e7dade9d)

Reviewer: Claude Opus (side agent z135-rdelta). Author: Astra. The diff f5a0ead89..1e7dade9d touches only the note; there
are no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and editorial. I found no mathematical error.
**Triage:** I agree with BARRIER-SCOPED (one FRONTIER §6 line, merged with LOOP/TURN). STATUS delta: none (agreed).
No proof of ES is claimed, and none is implied.

## What was checked

**Symbolic (sympy, fully general).** The free variables were D, a, c, k, u, v, w, with b=ck−a and the output in ET form (3).
q was defined by (2) as a rational function and the input packet by X=x+w, A′=A+u, B′=B+v, F′=F+q, d=XF′−A′B′. All of the
following vanish identically:
- n′m′−1−4pF′ and 4d−(k′F′−A′−B′);
- the error relation 4wF=4d+u+v−qk′;
- r=4Dcj−q;
- all four identities of (6), including (wr+uv)F′=dr−Dj².

**By hand, line by line:**
- **§1.** (1) gives the error d/(XA′B′). The test (2) is necessary and sufficient; it is essentially a change of variables.
  The step F|AB ⇔ F|A² via nB=A+pF is correct, and so is p∤x. The ET parametrization (3) is correct: D|g because (D,k)=1,
  and E=Da², nk=p+4E, nb=pc+a. The sign (n/p)=−1 holds for p≡1 (4): (ℓ/n)=1 for ℓ|A, including the supplement at 2 since
  8|n+1.
- **§2.** The factorization (4) at q=0 is correct, as is F′≤|d|+H/2. The count works: p is fixed by (h,g,t,F′,min(r,s)),
  and Σ(gt)^{-1/2}≪Y/|h|.
- **§3 theorem.** I checked every inequality of the size argument:
  - uv≠0, using p∤n′m′;
  - |q|≤8Hc/a, using p>2Dab and a≤b;
  - F≪|d|+Hb/a, then F≪Hb/a, then R≪HFa/b≪H²;
  - the three limits after (7);
  - Dj²=(q+r)²/(16F)=o(F), which forces (8) by integrality;
  - Da²|d|R≪H²;
  - the h≠0 contradiction A≪H². This works because (7) with p/(H⁵d²)→∞ gives A/(H²|d|)→∞.

  I also checked the exceptional case h=0 (j=−ar, d=Er, u=−4Er, w=4Ev, E′=E). The identity E′B′=XA′+pd holds. The triple
  X, pA′, p(B′−pr) has zero error and B′−pr=XA′/E>0, so it is a genuine payment. The implied constant is absolute and needs
  no bound on w.
- **§4.** (9) follows from S F′=dr−Dj² for d²=1. S=−d is excluded because 3 and 5 are not squares. I checked both branch
  classifications at the level of orders of magnitude. The §5 family fits the S≠0 branch: D=1, q=−5, w=8, S=4, c≍H,
  r≍H². I did not re-derive every constant.
- **§5.**
  - Back-substitution (10) is correct.
  - The family (11) gives a=320t²+196t+29 and k=640t²+408t+31 (integer polynomials), p≍c⁵≍H⁵ and k′=(8t+3)(80t+21).
  - The mark is correct: F′=4f with f odd and 5∤f, and the identity 5(−n′−(c+2)²)=−(64c+13)(c²−5) holds.
  - The inverse class is barren:
    - the solution must keep A′ or B′, because both are below p;
    - at A′, a payment needs complementary factors of A′² congruent to E′ and F′ mod n′. The remainder of E′ lies in
      (A′,n′), and F′∤A′² since gcd(F′,A′)|n′;
    - at B′, the argument F=F′+lm′ → (F′−l)² < lm′ → l=F′ → 4F′|B′ is valid.
  - Type I cannot use a p-slot whose label is nonzero mod p.
  - The two-leg criterion for retaining X is correct: coprime α,β with αβ|pX and k′|α+β. The mod-(8t+3) argument, with
    p≡79 and L≡p/8, is sound.
- **§6.** I checked all the parameter identities by hand: hc=ar+j; p=kn−4a²=u+vnn′; qk=4+u+v+4uvF′, which reduces to
  (4c−1)n′=1+4u(c²+4c−1) and checks out; A′, E′, F′, k′=2+vn. Also:
  - the mark (u/n′)=−1, from n′≡3 (8), 4c−3≡1 (8) and 2n′≡1 mod 4c−3;
  - v≡7 (8);
  - the exclusion of X in both bullets, including the equality case E′|X;
  - the CRT conditions: (W,c⁷nn′)=3, agreement at 3, the reduced class (−56 mod c), and v≥c⁷−2 from the least positive
    member of the class;
  - least nonresidue >Y≫log p, by Linnik and Chebyshev.

**Replayed numerically** (uv, ulimit -v 2 GB, each run under 45 s, scratch in mktemp -d):
- **§5 family, t=1..29.** In exact rationals: output payment, input error =d/(XA′B′) with d=1, positivity of both E′,
  p≡1 (8), k≡7 (8), a+b odd, the k′ factorization, gcd(F′,A′B′)=1, F′<n′, B′>F′², A′,B′<p, the n′ cubic, the E′
  remainder in (A′,n′) with the half-integer identity, the mark identity, and (n′/p)=−1 at prime p. At t=28, p is prime;
  p/H⁵≈7.8e−5.
- **Polynomials.** The monic reductions mod 17 match the note, and sympy confirms both are irreducible mod 17. Both factor
  as irreducible over ℚ. The leading coefficients are 2¹⁶·5³ and 2¹³·5³. At t≡91 (840), p≡1 and L≡379 mod 840. p·L has no
  fixed prime divisor ≤13. p(−3/8)=79 and (L−p/8)(−3/8)=0.
- **Replay snippet.** The note's snippet passes. I also ran an independent coprime-divisor-pair check (α,β | X times p
  placements) at both §2 p=569209 and §5 t=28: 0 hits, so X does not pay at either.
- **§2 example.** Exact: payment of (142485, 2714, 210), input error 1/(XA′B′), and both labels nonresidues.
- **§6 family**, at c=141 and c=1191 with sample v (not CRT/Linnik-chosen): payment, error +1, the A′/E′/k′ formulas, and
  the barren-class inequalities.

## Not checked
- All §4 constants.
- Positivity and the remainder inequalities for t>29, which I checked only asymptotically by hand (leading terms
  6400t³ vs 3200t³).
- The divisor-bound bookkeeping in the §2 count.
- Priority, and consistency with the cited LOOP, TURN, PLAIN and STITCH notes.
- The §6 supply, which I did not instantiate numerically (there is no Linnik prime to replay).

## Substance and scope
- (5) is a correct, elementary, pointwise statement. The exception is precisely "X pays with one input p-slot",
  with the other slot shifted by a multiple of p.
- Sharpness at |d|=1 is genuine. Each prime of the family gives a nonexceptional repair at p≍H⁵ with q,w≠0.
- Sharpness in the d² factor is neither claimed nor tested. That is fine.
- The note correctly says that nothing here supplies a repair at a prescribed p (Gap paragraph). The labels and the F1–F4
  screens are appropriate.

## Required fixes (minor)
1. **§5 / §0 (sharpness scope).** The nonexceptional condition, that X,pA′ (or pB′) do not pay, is **unconditional** at any
   prime of the family, because of the barren-inverse-class argument. Infinitude for the 1/5 sharpness of (5) therefore
   needs only Bunyakovsky for the single quintic p(t). Two-polynomial Schinzel is needed only for the exclusion of X. State
   this, and soften "conditional on Schinzel H" accordingly.
2. **Notation.** Several symbols are reused:
   - L is both Linnik's exponent (§6) and X/2 (§5);
   - t is both the §2 factor and the §5 parameter;
   - r, h, g, s are reused across §2 and §3.

   Rename them. Also define "inverse congruences" (n′m′≡1 mod p) at first use.
3. **§3, "Assume p>8H², so uv≠0".** This only needs H<p and p∤n′,m′. Say so, and keep p>8H² for the |q| bound.
4. **§5, "their gcd is 1".** Add the general one-line reason: a prime dividing F′ and A′ divides n′d=±n′=4A′−1.
5. **§5, the E′ remainder.** Display A′ as a polynomial in t (≈3200t³), so that "remainder ∈ (A′,n′)" can be checked for
   all t.
6. **"Exit first"/§2.** State explicitly that w=0 means X itself pays, so it is excluded trivially.
7. **§0.** The Review line should be updated after the reviews.
