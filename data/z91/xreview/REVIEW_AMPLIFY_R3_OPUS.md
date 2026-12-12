# Hostile cross-lab review (Opus): z91 AMPLIFY R3a, `42090633b..65d990e62`

**Scope.** This review covers the single commit `65d990e62`: new §§17–19, `scripts/z91_amplify_moment.py`, and the §0
update. I reviewed it through `git show`/`git diff` only. R3b and later are not covered.

**Bottom line.** Every mathematical claim in §§17–19 is correct, and I verified the decisive ones independently with code
that does not reuse the script:
* the Fermat-quotient–Bernoulli transform;
* the Lucas-algebra identities G=g and z=(u−v)Z;
* the trace = hit count;
* the §18 progression law with no wrap, for every t;
* E₁=E₂E₃;
* the shifted-scalar lemma;
* the Newton route.

All of these are exact *re-evaluations* of the hit count, i.e. alternative formulas for the same B2 quantity. They are not
constraints, which the note says. One wording fix: 193 is not a hard prime. My replay also shows that the §19
normalization fake is much more common than the note's two examples suggest. Triage NULL with no STATUS delta stands. ES
remains open.

## 1. Script replay

`z91_amplify_moment` ran in 19 s with 151 MB. It reproduces exactly:

| p | trace (hits) | nonzero coefficients of Z |
|---|---|---|
| 193 | 5 | 48/48 |
| 409 | 4 | 101/102 |
| 1201 | 5 | 299/300 |
| 2521 | 2 | 630/630 |
| 3361 | 4 | 840/840 |

The (Tr E₂, Tr E₃, Tr E₂E₃) lines are (5,7,4) at 409 and (10,12,9) at 577. All of the script's internal asserts pass:
* the idempotent assertions;
* the Newton-route equality through 577;
* E₁=E₂E₃ in R;
* the shifted unit checks.

## 2. The Fermat-quotient–Bernoulli transform (PROVED; verified)

**Derivation (checked by hand).**
* Substituting r→[ar]=ar−pm_r in S=Σr^iQ(r) gives (1−a^i)S=a^{i−1}Σr^{i−1}m_r, using Σr^i≡0 (p).
* Expanding Σ[ar]^i mod p² with Σr^i≡pB_i (p²) gives a^{i−1}Σr^{i−1}m_r≡(a^i−1)B_i/i. The congruence holds for i=1 (with
  B₁=−1/2), for even i, and for odd i≥3, where it is ≡0.
* So S_i=−B_i/i, and orthogonality gives c_i=−S_i=B_i/i. Q(1)=0 fixes c₀=−b(1).
* p-integrality of B_i for i≤p−2 is von Staudt–Clausen.

This is the classical Glaisher-type expansion.

**Independent replay.**
* Exact rational Bernoulli numbers from my own recurrence: for every prime p<262 and every r, Q(r)=B(1/r) mod p, where Q
  is computed from r^{p−1} mod p².
* Σ_{r<p} r^i≡pB_i (mod p²) for all 1≤i≤p−2.

There were no failures.

## 3. The Lucas algebra, traces and moments (PROVED; verified)

**Algebra (checked by hand).**
* u+v=1 and uv=w give the P/U recursions; u/v+v/u=1/w−2 gives the V recursion.
* P_n(w)=u^n(1+x^n) vanishes exactly at the d unordered pairs of N, because x↦1/x swaps u and v.
* The degree is d=n/2, with leading coefficient n/d=2 times (−1)^d. The roots are distinct, since w determines {u,v} and
  hence {x,1/x}. Also w≠0 and u≠v, because x≠0, ±1.
* So R≅F_p^d.
* G=2b(1)−Σb_iV_i=−Q(x)−Q(y)=g.
* z_x=B(gu)−B(gv)−B(u)+B(v), using 1/j=gu, 1/k=gv, 1/u=x+1, 1/v≡y+1, and Q(y+1)−Q(x+1)=−Q(x)−g/(x+1) from x(y+1)=x+1+pg.
  This equals (u−v)Z(g).
* Lagrange gives Tr f=[w^{d−1}](H′f mod H), and the script asserts trace(1)=d.

**Independent replay** (all negative pairs at p=193, 409, 577):
* G evaluated from the V recursion equals g;
* (u−v)Z(g) equals both the B-difference and the actual z_x=(L−1)/j;
* z_x=0 ⟺ g|x+1.

The unordered hit counts are 5, 4 and 9, matching the script's traces. The moment Σz^{p−1} equals n−2·hits.

**Newton route (§19).**
* A=(1−4w)Z² is z_x², because (u−v)²=1−4w.
* R is split, so the degree of det(1−T·A) equals the number of nonzero coordinates. Newton's identities are valid because
  k≤d<p.
* Only even moments of order ≤2d=(p−1)/2 enter.

The script asserts the result through 577. All correct.

## 4. §18: the progression law, no-wrap, and the scale 2 and 3 criterion (PROVED; verified)

**Equal products (checked by hand).**
* Z(S)=0 ⟺ Q(j′(y+1))=Q(k′(x+1)) for congruent units below p² ⟺ j′(y+1)=k′(x+1) ⟺ (j′,k′)=m((x+1)/D,(y+1)/D) with m≤M
  ⟺ S≡D/m.
* D|g, since x≡y≡−1 (D) and (D,p)=1.
* No wrap: Mh≤(p−1)g/(y+1)<xy/(y+1)<x.

**Scales 2 and 3 (p≡1 (24)).**
* E₂E₃=1 ⟺ h=1, M≥3.
* If h=1 then M=⌊x−(x+1+g)/(y+1)⌋≥x−2≥3, because x≥5 (1, 2, 3 and 4 are residues).
* So E₁=E₂E₃.
* The norm a²−wc² vanishes only at a=c=0, because (w/p)=(x/p)=−1.

**Independent replay.** For every negative pair at p=193, 409 and 577 and **every** t∈[1,p−1]:
* the zero set of Z(g/t) equals {h,2h,…,Mh} exactly, with Mh<x;
* at 409 and 577 (both ≡1 mod 24), E(1)=E(2)∧E(3) and the norm criterion hold row by row;
* the shifted-scalar lemma of §19 holds for **all** S∈[1,p−1]: Z(S/2)=Z(S/3)=0 ⟹ Z(S)=0.

All assert. The lemma's integer step 3m₂=2m₃ uses M≤(p−1)/3, from x+1≥2D and y+1≥3D, which is correct.

## 5. §19: the normalization pressure (correct; wording and strength)

* B→B−1/2 leaves Z unchanged and shifts G to G+1. The script's check that (G+1)^{p−1}=1 is trivially true, since
  1≤g+1≤p−1.
* **Wording (should):** the note calls 193 and 1201 "small hard primes". 193≡193 (mod 840) is **not** a Mordell class.
* **Strength (optional, recommended):** my replay counts primes p≡1 (8) below 6000 at which the fake Z(g+1) is zero-free on
  R, even though actual hits exist. The criterion is that (g+1)m≢D (p) for all m≤M. This happens at **44 of 186** primes,
  including the hard primes 1009, 1129, 1201, 2689, 3049 and 5209. So a constant error defeats any argument tolerant of it
  at a large share of primes, not just at two.

## 6. Assessment

The trace, the Newton degree and the idempotent intersection all equal **exactly** the number of unordered diagonal hits,
or test its vanishing. The Bernoulli–Lucas route is a new evaluation formula. It avoids enumerating pairs, but it costs
about p·M(d) operations against O(p) for a direct search. It adds no constraint that would force the count to be
positive. The note says this ("not a proof of strict positivity", "independent coefficient evaluation is not independent
nonvanishing"). §18's "nonorthogonality of two idempotents" is likewise just a restatement of a hit. The citations in
§19's comparison paragraph were not audited in depth.

## 7. Changes and verdicts

**Changes:**
* S6 (should): correct "small hard primes" for 193.
* O9 (optional): report the 44/186 frequency of zero-free normalization fakes, and note that the G+1 unit check is
  automatic.
* O10 (optional): state explicitly that Tr(E), c_d and E₂E₃ are exact re-encodings of the hit count (B2).

**Verdicts:**

| item | verdict |
|---|---|
| FQ–Bernoulli transform | PROVED; independently verified for p<262 with exact Bernoulli numbers |
| Lucas algebra, G=g, z=(u−v)Z, trace=hits | PROVED; independently verified at 193, 409 and 577; script traces through 3361 match the grid counts |
| moment / Newton route | PROVED; verified |
| progression law, no-wrap | PROVED; exhaustive replay over all t |
| E₁=E₂E₃ (p≡1 mod 24), norm criterion | PROVED; verified at 409 and 577 |
| shifted-scalar lemma | PROVED; exhaustive replay over S |
| normalization pressure | correct; stronger than stated (O9); wording (S6) |

There is no promotion and no candidate proof or disproof.

**Not checked:**
* I did not independently re-implement the quotient-ring arithmetic (packed convolution). It is validated only through
  agreement of its traces with direct counts.
* I did not audit the citations to `Z53_WILDCARD`, `Z63_PRECEDENT`, `Z64_EQUIV`, `Z65_LIFT` or `BRIDGE` §14.
