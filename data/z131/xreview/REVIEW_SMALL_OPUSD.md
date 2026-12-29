# Hostile cross-lab review D of z131 SMALL (Opus) — new §4 classification at `e9f9ad99a`

Reviewed: `notes/z131/SMALL.md` at `e9f9ad99a` (diff `5ef6433e8..e9f9ad99a` touches only this note; no scripts or data).
Focus: the rewritten §4 (classification of debt-two payments retaining `pC`, descent lemma, two orientations,
sufficiency, uniqueness, cubic corollary), the new §5 paragraphs ("Every depth", "All divisors of `p+16`",
"Remaining gap"), and the edited §0/§1/F2 lines. §§2–3 are unchanged since `5ef6433e8` and were checked by
[REVIEW_SMALL_OPUS](REVIEW_SMALL_OPUS.md); I only re-read the §1 criterion and the §2 `E=0` argument that §4 uses.
Context read: CHARGE §§1,3 at `e9f9ad99a`.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in the new theorem. All the fixes are expository or concern
scope and priority.
**Triage:** NULL is acceptable. I prefer BARRIER-SCOPED: one FRONTIER §6 line, merged with the locked-debt line
proposed in review A. Suggested text: "debt-two Type II exit retaining `pC` iff (9); never for `d<λ`, in particular never
at a divisor `n≡3 mod 8` of `p+16`". **STATUS delta: none** (agreed).
**There is no CLAIMED proof of ES.** The new material is pointwise and static: one denominator, one level.

## 1. Hand checks, line by line

**§1 (used by §4).**
* `λ=(V+dh²)/k` is integral because `(k,Gd)|(k,x)=1`.
* `nV=pλ+dh²`, `(h,V)=(h,λ)=1`.
* `p∤n` because `p∤4Gd²h²` (`Gd≤x<p`, `h<p`). This holds without `C<p`.
* The case `p|λ` is harmless. `(n,pC)=1` still holds, and the reduction "ab∤C ⇒ p divides exactly one of a,b" still
  works.
* Completion retaining `pC` ⇔ `∃ yzw=C`, `n|pz+y`. Since `pλ≡−4d (mod n)` and `(λ,n)=1`, this is equivalent to
  `n|λy−4dz`, which depends on `(G,d,λ)` only.

**Descent lemma (11).**
* `X′=X−Um>0` because the right-hand side is positive.
* `Xm′=mX′−DU/(4G)` (expanded).
* Case `m′≤−1`: this gives `Um<X<DU/(4G)`, so `D>4Gm`. Then `XX′<U(m+1)/(4G)≤Um/2<X` (using `m+1≤2Gm`), which forces
  `X′<1`. This contradiction is correct.
* Invariance of (11) under `X=X′+Um`, `m=m′+DX′`: I expanded both sides, and they are equivalent in both directions.
* The matrix `[[1,−U],[−D,1+DU]]` has determinant 1, so the gcd is invariant.
* The terminal state `m=0` gives `X²=U/(4G)`.
* `m′≡m (mod 2)` when D is even, so a start with m odd can never terminate. This is correct.

**Orientations.**
* `E,A,B` are integral:
  * `zA=GdE` and `yB=GλE`, with `(yz,n)=1`.
  * `A=wyE/λ` and `B=wzE/d` (checked).
  * `AB=GwE²`.
* `E=0`: here `4wz²=Gλ²`, which is impossible because `ord₂(Gλ²)≤1` (G squarefree, λ odd).
* Negative case:
  * `4wz²=Gλm+β` with `m=λ−4βd`.
  * `β<Gλ²/n<Gλ`, so `m≥0`. m is odd.
  * `4βd²=αλm+αβ/G`, equivalent to (11) with `(X,U,D)=(d,α,4β)`. I multiplied out with `λ=m+4βd`.
  * By parity this case gives no solution. Correct.
* Positive case:
  * `wy²=4Gdm+A` with `m=d−Aλ`.
  * `A<4Gd`, so `m≥0`.
  * `Aλ²=4Bdm+AB/G`, equivalent to (11) with `(λ,4B,A)`. Checked.
  * `λ>4Bm` gives `A=⌊d/λ⌋=a`.
  * The terminal gcd is `J=(λ,d)`, with `J²=B/G`.
  * The reversed steps are exactly (10) with `b=GJ²`.
  * `wy²=a(λ/J)²` gives the identity in (9).

**Sufficiency and uniqueness.**
* The identity in (9) is `4Gdm+a=aλ²/J²`. This is (11) with `(λ,4GJ²,a)`, whose terminal value is `J²`.
* Along the reversed chain, `J|X` and `aJ|m`, so `aJ|d` and `z=G(d/a)J` is integral.
* `n|p+4R′` follows because `R′=R−an`. Multiplying by z and using `4C≡1` gives (3).
* `k′=k−4a≡3 (mod 4)`, `k′>0`, `x′=x−a`.
* Uniqueness: every completion has `A=a`, so `wy²` and `y/z=R′/C` are fixed. With the sum fixed, this fixes both
  denominators.

**Cubic corollary (13).**
* `n+1=4GJ²L(M+aL)` and `4GJ²M≤L−1`, with equality only at the first update.
* `4c≤L−1`, where `c=GaJ²`.
* The product bound gives `L³−L`.
* At `n=λ³−λ−1`, `J>1` is impossible because `L≤λ/3`. Both inequalities must then be tight, which gives `λ=4Ga+1`,
  `d=a(λ+1)`. This is a depth-1 term, so the converse holds.
* This is consistent with the theorem at `5ef6433e8` (`B₀=a`).

**§5.**
* "Every depth" construction:
  * With `a=J=1`, the identity gives `4Gd²≡λ²` and `4Gdλ≡1 (mod n)`, so `d≡λ³ (mod n)`. The prescription
    `p≡−4λ² (mod n)` therefore gives `pλ≡−4d`, which the note uses but does not state; see fix 4.
  * Checks of the resulting lift:
    * `n|p+16Gd²`;
    * `k≡7 (mod 8)`;
    * `x=Gd(λk−4d)` and `V=(pλ+4d)/n`, which is odd;
    * `d=(2d,dV)` and `h=2`.
  * The CHARGE §3 (2) hypotheses hold for large p at fixed `(G,d,λ)`, since `x/k→n/4` and `R=4Gd²` is fixed. The
    roles in CHARGE are `t=n`, `g=G`, `U=2d`, `D=d`, `W=2`.
  * CRT compatibility: `210|G` gives `(n,840)=1`.
* Example 2: `a≥8`, and a noninitial `λ=5` would need `5≥4a+1`. Neither holds, so there is no completion.
* `p+16` paragraph:
  * The setup holds: `p≡1 (mod 8)` and `p≡1 (mod 3)` in the Mordell classes, `n≡3 (mod 4)` gives `k≡3 (mod 4)`, and
    `3∤p+16` gives `n≠3`.
  * `n≡7 (mod 8)` gives x even, so the lift has debt 1.
  * `n≡3 (mod 8)` gives x odd, `d=1`, `λ≥3`, `a=0`, so (9) fails.
  * The "counterexample" corollary is correct as a contrapositive of the `7 (mod 8)` half: the prime residues mod 8
    that can never multiply to a residue `7 (mod 8)` are exactly `{1,3}`.
* "Remaining gap": `d<λ` gives `a=0`, so there is no payment. This is correct.

## 2. Independent computation

Setup: scratch `/tmp/smallrev.efUw`, `uv` Python, one process, `ulimit -v 1 GB`, every run <90 s. Criteria are
replayed via `n|λy−4dz` over all `yz|C`, independently of the note's algebra.

* **Exhaustive check of the theorem.** Squarefree `G≤12`, `d≤120`, odd `λ≤61`: 29,760 tuples.
  * Existence ⇔ (9) ⇔ "(λ,d−aλ) is a term of (10)". **0 mismatches.**
  * 2,516 tuples pay, and every payment has a unique ratio `y/z`.
  * Every payment satisfies `wy²=4Gd²−an`.
  * 20 payments are noninitial. All satisfy (13). 19 are exactly the edge pattern `λ=4Ga+1, d=a(λ+1)`. One is
    depth 2 (`G=1,d=35,λ=29`).
* **Targeted sequence test.** Squarefree `G≤30`, `J∈{1,3,5}`, `a≤4`, depth ≤4, `λ≤2·10⁵`, each term plus 4
  perturbations: 1,725 cases, **0 mismatches**, every term pays.
* **§5 "every depth", `G=210`.** Depth 1 (`λ=841`) and depth 2 (`λ=708121`, `C≈1.05·10¹⁴`):
  * `n≡839 (mod 840)`, `d≡λ³ (mod n)`, `n|16Gd²−4λ²`;
  * a unique completion ratio.
* **`p+16` claim.** For every `n≡3 (mod 4)`, `n<2·10⁵`, at `p≡−16 (mod n)`: a completion exists ⇔ `n≡7 (mod 8)`. The
  only exception is `n=3` (λ=1), which the note excludes via `3∤p+16`.
* **Real primes, direct search.** I searched every `X≤2pC/n` for `n/(pC)=1/X+1/Y` with actual primes p, building the
  full lift (k, x, V odd).
  * `(G,d,λ)=(2,10,9)` and `(3,14,13)` at Mordell-class primes: exactly one split, and it contains `x−a`.
  * `(1,35,29)` (depth 2) and `(1,114,111)` (`J=3`, the only `J>1` instance realised with a prime) at primes
    `≡1 (mod 8)`: exactly one split, and it contains `x−a`. Here `G=1` forces `3|n`, which conflicts with the
    Mordell-class residue; this is why §5 needs `210|G`.
  * `(1,7,5)`, `(1,36,29)`, `(5,9,7)`: no split, matching the theorem.
* **Squarefreeness is essential.** `G=4,d=1,λ=3` pays although (9) fails. `G=4,d=λ=1` has two completion ratios. In
  both cases the failure is the `E=0` branch.

**Not checked:**
* §§2–3 beyond what §4 uses (review A covers them).
* The CHARGE §3 lock proof itself.
* Any lock instance at a real prime of the §5 sizes. I did no large census, per the brief.
* Priority and literature.

## 3. Critique and challenges

1. **(9) is over-stated.** Both `a≥1` and `d/λ<a+1/4` are implied by the identity when `a=⌊d/λ⌋`:
   * `a=0` makes the left side `4Gd²≠0`;
   * (11) at `X=λ` gives `λ>4GJ²m≥4m`.

   The criterion is simply `4Gd²−⌊d/λ⌋n=⌊d/λ⌋(λ/J)²`. This is harmless, but readers will look for a role the
   inequality does not have.
2. **The squarefree hypothesis carries real weight in §4** (the `E=0` branch). It is stated only through (1), and the
   theorem fails without it (§2 above).
3. **The `p+16` "consequence" is weak and probably classical.**
   * The `n≡7 (mod 8)` half is a debt-one direct lift (`p≡−4Gd² (mod 4Gdλ−1)` with `G=1,d=2`). That is a standard
     Type II identity family.
   * The corollary "a counterexample has `p+16` with prime factors only in {1,3 mod 8}, or none `3 (mod 4)`" uses
     only this half, not the new theorem.
   * The note should not present the corollary as new constraint information.
   * The `n≡3 (mod 8)` half is new only as a static statement about the denominator `p(n+1)/4`.
4. **"Unique `x−1` exit"** (§5, "Every depth") means unique *among completions retaining `pC`*. It is not unique
   among ES solutions at p.
5. **F2 screen wording.** "Both orientations of (10)" is wrong: the orientations are the signs of `A,B`, and (10) is a
   single recursion.

## 4. Required fixes (by location)

1. **§4, (9):** drop the redundant `a≥1` and `d/λ<a+1/4`, or mark them "(automatic)".
2. **§4, theorem statement:** add "(G squarefree is essential: `G=4,d=1,λ=3` pays outside (9))".
3. **§5, `p+16` paragraph:** say that the counterexample corollary uses only the classical debt-one half. Add "priority
   not checked".
4. **§5, "Every depth":** state `d≡λ³ (mod n)` (from (9) at `a=J=1`), so that `p≡−4λ²` gives (2). Replace "unique
   `x−1` exit" with "unique completion retaining `pC`, at `x−1`".
5. **F2 row:** replace "both orientations of (10)" with "both sign orientations of `A,B` in §4".
6. **Carry-over from review A, not applied at `e9f9ad99a`:**
   * §0 should state the explicit cutoff `C>λ³h¹⁶` (`C>λ³h⁸` for completion);
   * the §2 bound derivations;
   * the `λ=1` qualifier in the §3 "Global consequence";
   * §5 should name which examples are soluble where;
   * the Review line should cite reviews A and D.

The label is unchanged: PROVED (elementary; §5 rel. Dirichlet and CHARGE §3) is correct for the new §4–§5.
