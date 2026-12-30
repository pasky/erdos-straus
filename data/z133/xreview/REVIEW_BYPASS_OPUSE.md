# Hostile review: z133 BYPASS §§9–10 (commit 2157ecdd1)

Reviewer: Claude Opus 5.5 (cross-lab; the author is Astra). Independent, hostile.
Object: `git show 2157ecdd1:notes/z133/BYPASS.md`, diff `aab78687d..2157ecdd1`. The diff touches only the note: a new §0
Result/Label block for §§9–10, a one-word fix in §6, and new §9 (with §9.1 and §9.2) and §10. It has no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive gap in §§9–10 *relative to* §§1–4 and §§6–8 as stated. The
required fixes concern form, labels and scope. The PROVED label stays conditional on the still unreviewed §§1–4 and
§§6–8, so it is "cross-review owed".
**Triage:** BARRIER-SCOPED. Merge it into one FRONTIER §6 line with §§1–5. No STATUS row and no STATUS delta from §§9–10;
the note's §0 proposes none, which is correct. No CLAIMED proof and no major flaw.

## 1. Coverage

**Checked line by line:**
* §9: the derivation of (14) from §1's reduced pairs, from direct lifts and from both complementary labels.
* §9: all three elimination rows, their i and periods, and the necessary-test character.
* §9: the Theorem and the Type II corollary.
* §9.1: the S count, X |i|=1, X |i|=2 (17) with the L-average, X/Y i=0 with the rectangles, and the proof of (16).
* §9.2: the band choice, the parameter inequalities, the swap of the initial law, and the W budget.
* §10: all steps.

**Not checked beyond their use as assumptions:**
* §3 (3)/(4) and their proofs;
* §4's distortion and potential invariant;
* the §6 Lemma;
* §8: the projection bounds (12)/(13), the Markov selection, the clean-scale transfer and the (G) interface;
* §§1–5 and §7 beyond the interfaces quoted.

## 2. Line-by-line findings (substance)

**§9, (14) from §1. Correct.** At the X, Y and S faces, the reduced pair `(h/j)² v/u ≡ −1 (m)` with `uv|N` becomes (14):
* A is the K-part (or C-part) of v and B that of u;
* p goes into e; `p∥N` on X and S gives `|e|≤1`, and `p∤N` on Y gives `e=0`;
* `P=h₀j₀=t²hj`.

**Direct lift. Correct.** `x=Gdb`, `k|b+αdh²`: take `A=d, B=b, D=G`, `e=0` (II) or `1` (I). Coprimality holds: `q|h,k` ⇒ `q|b`, and
`q|b,k` ⇒ `q|p`, which is impossible since `k<p`.

**Complementary labels. Correct.**
* II: `4Gdλ=1+n` and `nv=pλ+dh²` give the S test with `C=Gdλ` and `e=−1`.
* I: `4Gdλ=1+pn` and `nb=λ+dh²` give the Y test.
* In both, `(h,n)=1`, because `q|h,n` ⇒ `q|λ` ⇒ `q|1`.

**The three rows. Correct.** Eliminating the remaining factor through `4K≡p` (X) or `4K≡1` (Y) mod m gives exactly the
tabulated L′ and `i=e+w` (X) or `i=0` (Y). `4F|p+mt²` and `4F|pmt²+1` follow from `F|K`. `(4F,m)=1` is automatic: a
common prime would divide p, or would give `q|pr+1` with `q|r`. Each row is a §2 atom with digit bound 2 and one factor of
4, so `J=4` suffices. S with `e=0` is impossible by Jacobi: every prime of `C=(mt²+1)/4` is a residue mod m, and
`(−1/m)=−1`.

**Theorem logic. Correct.** If some period of a split in band `[B,2B)` were `≤exp(u_B)`, that atom would be on the list
and excluded. So every period has `log n>u_B`, and `P log⁴(2n)>B u_B⁴=L^{4−γ/2}`. For `P>H`, use `n≥2`. The Type II
corollary uses S at `m=n′`. `(4−γ)/(4+η)>1−ε` absorbs the constant in `log p≍L^{4+η}`.

**§9.1 S count. Correct.**
* `τ₃(Q)≤3∑_{d|Q,d≤Q^{2/3}}τ(d)` holds, taking d as the product of the two smallest factors.
* `Q^{2/3}<X` once `X>L^8`; the note's `L^{40}` gives room.
* m lies in one class mod 4d.
* The dyadic cost is `≪log²X`, so the total is `≪u³`.

**X, |i|=1. Correct.** One class per (ordered split of F, m), with harmonic sum `≪u³`.

**X, |i|=2. Correct**, and slightly stronger than written: the root count `≤∏(1+χ(q))` is termwise dominated by the Dirichlet
coefficients of `ζL(·,χ_{−4D})`. The comparison in (17) is therefore exact, and the "bounded higher-order log errors" are
not needed. The L-average is also correct:
* PV tail truncation at `Y^{2/3}` gives `Y^{−1/6+o(1)}`.
* For odd a, `(−4D/a)` is a character mod a in D, principal iff a is a square.
* `−4D<0` is never a square, so `χ_D` is nonprincipal.

**X/Y, i=0. Correct.** The forms `Ah²+Bj²`, `4B²Dj²+h²` and `4A²Dh²+j²` are right; each follows from `L′≡−1 (m)` with
`(m,4Fhj)=1`.
* Quadratic roots: `1+(−D/q)` at `q∤2hjD`, none at `q|D`, with simple Hensel lifts.
* Linear variables: `ρ≤1` at allowed q, including `q|B`, where there are no roots.
* The sizes are `≤X⁶` for `X≥L^{40}/2`.
* The Euler comparison `exp(∑_{q≤X}χ(q)/q)≪L(1+1/log X,χ)` holds, with tail `O(1)`.
* The rectangle sum `∑max(log X₁,log X₂)` is `≍u³`.

**(16). Correct.** It is a restricted-prime variant of Elsholtz–Tao Thm 7.1 (I checked the statement in
`sources/elsholtz-tao-1107.1010.pdf`, p. 25: nonnegative coefficients, `ρ(p^j)≤C`, constant depending on degree, l and C).
The note's own proof holds:
* Case 1: at most `2c` primes remain, and CRT gives `ρ(d)(X/d+1)`.
* Case 2: at most `c(s+1)` primes remain. Half of the divisors of D are `≥X^{1/4}`.
* With `q≤X^{1/s}` and `α≤s log s/(2log X)`, one gets `q^α≤√s` and a first-power cost `αlog X/√s=O(√s log s)`. At the
  cap `α=1/4`, `log X<2s log s` still gives `O(√s log s)=o(log X)`.
* The uncapped sum over s converges because `e^{−s log s/8}` beats `2^{c(s+1)}`.

**§9.2. Correct.**
* `u_B∈[L^{γ/8},L^{1−γ/8}]`, which is inside §9.1's range and below L, so f, g and both pins are untouched.
* `H=L^{4−γ}≤b^{1−γ/8}` holds, since `(4−γ/4)(1−γ/8)=4−3γ/4+γ²/32≥4−γ`.
* The §4 potential `H^aV^{−(a−1)+1/5}≤V^{1.2−aγ/8}` is summable for `a>9.6/γ`, so `a>32/γ` is ample.
* The §9 atoms are a subfamily of the §2 atoms at `J=4`.
* Squares through b kill the b-smooth ET, D and P atoms, by ET Prop 1.6 and the sign filter.
* (11) along the §4 path: the retained measure is `≥3/4−1/2=1/4` per prime, so the conditional class probability is
  `≤4/φ(q^v)`.
* There are `O(B log B)` triples per band, and `W≪∑_B B log B·u_B³L^σ·u_B≪L^{4−γ/2+σ}log²L≪R`. This uses `l_E≤u_B`,
  not (12)'s weight; that is consistent. The square prefix costs `≈b<R`.

**§10. Correct.**
* Parameters: `4(k+z)+b′<(4−γ)/(4+η)` makes d feasible.
* `W₀≥exp((log p)^ζ)` and `(log p)^κ≤R^k` hold eventually.
* The smooth-part events have envelope `exp(R^k−R^{d−z})(log W₀)^{O(1)}`, which is super-polynomially small.
* Their periods are `<exp(L^{1−γ/4})<f`.
* The count of simple-prime failures: squarefull numbers, times smooth parts `<exp(R^d)=X^{o(1)}`, times r, gives
  `X^{1/2+o(1)}`, against `≥X^{.9}` good primes, because `μ/φ(Q′)≥e^{−O(R)}` with `R≤c log X`.
* The digit logic: for `w=±1` no coprimality is needed, since `v_s(A)−v_s(B)=±v_s(K)` forces the other two valuations to
  vanish. For `w=0` the gcd cancellation into D is valid and preserves (14), P and the digits. In every case F is
  W₀-smooth, and `P log⁴(2n)≲R^{b′+4d}<L^{4−γ}`, which contradicts (15).
* S is impossible in range, by `b′+4k<…`.

**Sharpness sanity check (worth adding to the note).** The planted II2 payment at f is itself a split (14). It is the S face
at `r=f`, `x=pacd=pC`, with `A=3`, `B=2`, `D=d`, `e=1`, `P=1` and period `n=f`. It gives `P log⁴(2f)≈L⁴`. So (15) at
`L^{4−γ}` is tight in exponent at these very primes: `γ>0` is necessary, and the exponent 4 cannot be raised. The direct
face of the same solution has label `r≈p/f`, far out of §10's range. So there is no internal contradiction, and §10's
range excludes it, as it must.

## 3. Replays (EVIDENCE only; uv, `ulimit -v 2e6`, `timeout 45`, scratch `/tmp/xrev-bypass-jjtD`)

1. **Row algebra.** Over 25 primes `p≡1 (840)` near `8.4·10⁵`, r<400, t∈{1,3}, h,j≤5 and splits of K (or C) found by
   enumeration, I found every (14) instance: X 132564, Y 58784, S 14150. All three rows satisfy `p^iL′≡−1 (m)`,
   `4F|p+mt²` (X) or `4F|pmt²+1` (Y), and `(4F,m)=1`. I found 0 failures and 0 S hits with `e=0`.
2. **S Jacobi.** Every prime of `(mt²+1)/4` is a residue mod m, for `m<3000` and t∈{1,3,5}: 0 failures.
3. **|i|=2 root count.** For D<60, odd m<800 and `(m,2D)=1`, `#{x²≡−D}≤∏(1+(−D/q))` held in 19284 cases, with 0
   failures.
4. **f-payment.** For `p=5806081`, `f=23`, the II2 identity holds. The S split `A=3, B=2, D=1` satisfies
   `p·3/2≡−1 (23)`, and the direct label is `252439≈p/f`.
5. **First-moment shape.** The S mass `∑2τ₃((m+1)/4)/m` over `m≤e^u`, divided by u³, is 0.098, 0.094, 0.091, 0.090 for
   u=6, 8, 10, 12. The X i=0 mass `∑τ(A+B)/(4AB)`, divided by u³, is 0.070, 0.068, 0.066, 0.066. Both are consistent
   with `≪u³` and no extra log. This is indicative only.

## 4. Required fixes (by location)

* **R1 (§10 proof, notation collision).** "Increase κ,ζ,β₀ slightly to `k,z,b′`" reuses k, which in the same section
  means the direct label ("every low-debt direct lift at those k"). It also reuses z (the CHARGE/§1 rational z) and d (the
  exponent in (10), and the CHARGE d). Rename them to κ′, ζ′, β′, δ′.
* **R2 (§0 §§9–10 Label).** The §9 Theorem says "In (8)", so for arbitrary endpoint pairs it inherits (G) and Page–Landau
  from §8. State this. The current text only says "No (G) required on the balanced subsequence". Also state that the
  label rests on §§1–4 and §§6–8, which have no review yet: "cross-review owed" until those are reviewed.
* **R3 (§10, scope parenthesis).** "(Type II complementary labels are excluded)" can be misread as "not covered". The
  truth is stronger: such labels with `r≤exp((log p)^κ)` and `h≤(log p)^{β₀}` **do not occur**, because S is impossible.
  Say so.
* **R4 (§10, "within the same log N estimate").** Make this explicit. The new events have `log N≍R^d` and
  `log period≤R^d+R^z`. Since `d<1/4`, `R^d≪L^{1+η/4}≪M`, and §6's term `L log(2N+2)` stays `≪M²≪R`.

## 5. Recommended (non-blocking)

* **S1.** Add the sharpness remark of §2: the planted f-payment has `P=1`, `n=f`, so (15) is exponent-tight.
* **S2 (§9.1).** The multiplicity per digit vector is in fact ≤1, since F and A/B determine the split. "τ(F)" is a
  harmless overcount and can be footnoted.
* **S3 (§9).** Several symbols are overloaded: B (split factor, dyadic band, §6 minorant), D (split factor, §2 D, §6
  modulus), P (root product, HJ list, profinite unit) and Z (`exp u` vs §8's `Q′D`). Rename the band to `B₁` and the
  cutoff to `e^{u}` at least.
* **S4.** The F1–F4 screen table covers only §§1–5. Add one line for §§9–10: constructed soluble primes with a square
  prefix; no prediction at any specific p, composite or restricted prime.
* **S5 (§9.1 (16)).** Cite ET Thm 7.1's hypotheses (nonnegative coefficients), which the three forms satisfy, as a second
  route.

## 6. Scope and labels

The §0 scoping is accurate:
* the result is for a size-constrained, chosen sequence;
* it is compatible with debt one elsewhere;
* it gives no hit criterion and says nothing about ES.

The label PROVED (rel. …) is appropriate only after R2. The new §§9–10 content is a scoped barrier: low-debt splits at
small periods can be forced absent at primes with a planted `H_ES=f`. It does not change FRONTIER §3/§4.
