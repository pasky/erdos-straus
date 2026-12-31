# Hostile cross-lab review: z136 COBRA (Opus 5.5 reviewer, Astra author)

Target: `notes/z136/COBRA.md` at `f1bcf7283` (diff `fe0055107..f1bcf7283`: 4 commits, the note only, no scripts/data).
Reviewer: Claude Opus (side agent z136-rcobra). No changes made to the work.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about scope and wording. No mathematical error was found that affects any claimed result.
**Triage: agree BARRIER-SCOPED / METHOD-CX. STATUS delta: agree none** (at most one FRONTIER §6 line). There is no CLAIMED proof of ES, and nothing is mislabelled as one.

## 1. What was checked, and how

### §1, by hand, line by line
* **Identity (1).** `4/p−1/X−1/(pY)=W/(4XY)` checks out. `W=4(SX−Y)`. `2Q|W` because `g|SX−Y`. The valuation argument for `W|4XY ⇔ W|Q²` holds at every prime of `W/4`, including 2. The two sub-cases are `ν(X)≠ν(Y)`, where `ν(W/4)=min`, and `ν(X)=ν(Y)`, where the conditions coincide. `p∤XY`, and `Q≤2X<p` gives `p∤W` when paid.
* **Type I map.** Checked against ALLOY (3)/§2: `X=AUt`, `pY=pAUV`, `S=L` and `R=4AUt−p=(4AU²+1)/L<p`, with `R≡3 (4)`. Then `W=4AU²` and `Q=2AU`, because `(t,V)=1`.
* **`b | gcd(R,S)`.** Follows from `[R,S]|F`, prime by prime. `gcd(Q,RS)=1` makes `w≡−1` meaningful.
* **Integer case.** `C=Ax | Q` holds via the squarefree-exponent check. `a≡b (C)` holds because `F≡RS≡1 (C)`. `e=RS/b²` is an integer. Identity (3) holds. The descent `x′=x−kes`, `s′=s−kAx′` checks out: `ess′=Ax′²+1` and the symmetric form of (3) both verified. It needs only `e≥2`. `e=1` together with `b|gcd(R,S)` forces `R=S=b`. **Correct.**
* **Case b=1 (Vieta).** Checked: `Axc=a−By²`, the impossibility of `c>0` (`x>aℓBy≥2a`), the Vieta flip (`x′<x` from `xx′<By²/A≤x²`), and that coprimality is preserved via `a|F` and `(u,v)=1`. The terminal `c=0` gives `B=y=1`. Sign mod ℓ is preserved, so ℓ divides one original variable and `W|C²`. **Correct.**
* **Cost comparison.** Checked the descent `b′=kav−b`, `u′=ab′e−v` and the identities `ebb′=kv²−1` and `kvu′=eb′²−1`. `b′<b` uses `u≥v` at a b-minimal unordered triple. **`k≥2` is essential:** at `k=1` the descent legitimately terminates at `v=1` (see the replay below). **Correct** as stated.
* **Activity.** `(q/R)=(−R/q)=(p/q)=(q/p)` for odd `q|Q`, using `q|X` and `p≡−R (q)`. The 2-part splits into two cases: X odd gives `ν₂(W)=2`, and X even gives `R≡7 (8)`. So `(W/R)=−1` forces a negative odd q. The unenlarged and the `R≡3 (8)`, odd-`ν₂(w)` evasion clauses are correct. At `R=S`, `p≡−1 (q)` and `q≡3 (4)` follow. The ★/Type I construction `R=q`, `S=1+(p+1)/q` gives `S≡3 (4)`, `Y=X(S−1)`, `W=2Q=p+q` and `2|Q`. **Correct.**
* **F1 example.** `R=S=3`, `w=2`. X is odd, so g is odd and `8∤Q²`: the collision is unpaid. **Correct.**

### §1 "single lost 3" at 1074483481: CERTIFIED replay
* The author's inline block, run verbatim in a mktemp dir under `ulimit -v 1e6` and `timeout 45`, passes.
* **Independent second criterion** (my own code). `L/Z=1/y+1/z` iff some `δ|Z²` has `δ≡−Z (L)`. This uses residues of divisors of Z², not the author's opposite-pair test on divisors of Z. All six slots miss: `[False]*6`.
* Further independent checks:
  * `X` and `Y` are exact integers (`(p+R)%4=(pS+1)%4=0`), which the author's `//4` did not assert.
  * `Q=495154=2·11·71·317`.
  * `B(w)=2·11²·71²·317² | Q²`.
  * `F=1320411`, `RS=3F`, so `b=3`.
  * The ★ identity is `4·11·3·8202164=p+3+8202164`, giving `4/p=1/(abc)+1/(acp)+1/(abp)`, verified with Fractions.
  * `(71/p)=−1`, so **the pair is active**. Also `b=3<Q^{1/3}≈79.1`.

  So this p is an explicit active pair violating §2 item 1. That is consistent only because p fails the §5 population condition for `B₀≥71`. The note should say this: it shows the population restriction is doing real work (fix 2).

### Small brute-force sanity checks (<45 s each, under 1 GB)
* **Integer case.** I took labels `3 mod 4` below 400 and integer u ≤ 1e7 with `[R,S]|u+1` and `u|(W/2)²`. This is a superset of `u|Q²`, since `Q|W/2`.
  * At `R≠S` there are 0 noncanonical words.
  * Sensitivity at `R=S`: 57 noncanonical words.
* **Cost comparison.** `u+v=abe`, `kuv=eb²−1`, `e<40`, `b<60`: 0 solutions at `k≥2`.
* **Cost-comparison sensitivity at `k=1`.** There are 7105 solutions, 203 of them with `min(u,v)>1`, e.g. `(e,b,u,v,a)=(2,12,41,7,2)`. In each one the note's descent ends at `v=1`, as it should. This confirms that `k≥2` is what makes the argument work. These examples are not label-realisable (`RS=eb²` is even), so they are irrelevant to the claim.
* **Case b=1.** I took fractional collisions at labels <160 with `C|W/2` and `RS|F`. 240 collisions were tested, 9 of them with b=1, and 0 violate `W|C²`.

### §§2–5, by hand (orders of magnitude, quantifiers, dependencies)
* **§3 four-way count.** Each bound was re-derived:
  * (i) `ℓa≤2bu/C`, which gives `Cb²/v`. The binary form has nonzero discriminant, because `A=B=1` would make w a square, which is impossible at `R≡3 (4)`.
  * (ii) `a | v(b²v+Ak²)`, a nonzero integer. For `k<0` this gives `Nb²v/x=Cb²v/u`.
  * (iii) `#(b,e)≍F/a`.
  * (iv) `abN`.
  * `uN²≤M²N²=C²` gives the product `≤C⁴b⁶`, hence `min≤C^{2/3}b`.
  * The `k>0` branch gives `k≤a/M≤b/(AN)` from `a≤bx/N` (via `ℓ≥2`), hence a count of `≪b²`.
  * `a≠bv` and `k≠0` are correct.
  * **Defect (fix 1):** see §2 below.
* **§4.**
  * The digit allocation is valid, and so is the primitivity reduction: no even powers at R, and odd `m≥3` gives `B(w₀)≤Q^{2/3}`.
  * The cleared difference is nonzero by independence, including the edge cases i=0 and j=0.
  * Its size is `≤2(2T)^{4D}`, and every factor is a unit at L because `(Q,RS)=1`.
  * `L≥√d` from `gcd(d,[R,S])`, prime by prime.
  * **L > X₀ case.** The loss is `exp(O(D log T/log log T))` against a saving of `X₀^{1/2}≥exp(log T/(30D))`. This is exactly where `D≪√(log log T)` is needed. Correct.
  * **L ≤ X₀ case.**
    * `Y₀≥(L/2)^{1/(60D²)}/2≥L^{1/(100D²)}/4` holds for large L.
    * The joint kernel bound `≤|det|≤4D` per cyclic component follows from Smith normal form.
    * `Σ_{L>H}(4D)^{ω(L)}L^{−1−δ}≤H^{−δ}(log T)^{O(D)}`.
    * `H^{−δ}=(log T)^{−KD/200}`. This beats both the `(log T)^{O(D)}` box count and the Mertens loss once K is a large absolute constant. That is why the threshold exponent is `D³`.
    * The box count `(O(log T))^{15D}` is super-polylogarithmic when D grows. It is still absorbed in every case, and I checked this explicitly.
* **(6) and the weighted Cauchy step.**
  * The Landreau-type grouping is valid: `F≪U³` gives a bounded number of blocks.
  * Divisors of F are coprime to the coefficients because `(u,v)=1`. This leaves one class (linear variable) or `≤4·2^{ω(h)}` classes (quadratic variable).
  * The `16^{ω(Q)}τ(Q⁴)` count of words is correct.
* **§5.**
  * The class `p≡−R (2Q)` is the only constraint, and it agrees with `pS≡−1`.
  * Brun–Titchmarsh with a bounded prefix modulus gives a relative cost of `≪2^{ω(Q)}/φ(2Q)` for `Q≤√P`, and the integer count `P/T` works above that.
  * `Q≤B₀` is inactive.
  * The Type I witness `q∈(B₀,B₀²]` with `q≡3 (4)` and `q|p+1` is independent of the QR conditions by CRT. Its density is `→1−2^{−1/2}`.
  * The deletions go to 0 as `B₀→∞`. The result is a positive lower relative density. **Correct.**
* **Uniqueness.** `d=max(R,S)>√(2Q)` because `RS>W≥2Q`. `D=2`, then `w′=w^j`, j odd (sign), and `j<3` from `B(w)>Q^{2/3}`. Correct. This needs `B₀` large enough that `2≤c√(log log B₀)`. That is implicit in "one fixed lower bound" and is fine.
* **§6.**
  * Checked by order of magnitude:
    * `Σ1/(q−1)→∞` over `q∈(f₀,L^{.25}]`, since `log f₀=o(log L)`.
    * The second moment.
    * The r-count mean is `(1+o(1))log L`, with variance `O(log L)`, and the Chebyshev union cost is `O(log log L/log L)`.
    * Square-free-ness: the cost of any `r²|Q` is `o(1)`.
    * Pigeonhole: `C(m,⌊m/2⌋)≥2^m/(m+1)≈L^{0.347}/log L>L^{.25}≥q`.
  * `z=W(s/t)²`:
    * `z≡−1 (q)`.
    * The valuations are 3 and −1.
    * `ν₂(W)=ν₂(Q)+1≤3ν₂(Q)` because `2|Q`, so `B(z)|Q³`.
    * The mixed signs make z independent of W.
  * BV (rather than Siegel–Walfisz) is genuinely needed for moduli up to `P^{.25}`. **Correct.**
  * The deduction "the threshold cannot be a subpower of log" is valid: a positive-density set meets a density-one set.

### Debate and challenge points (no defect found)
* **Is (4) false for some structural reason?** I hunted for built-in relations at the §5 witness pair. `qS=2Q+1` gives `2Q≡−1 (S)`, but that relation is `W` itself. `RS≡1 (Q)` gives nothing mod `d|RS`.
* **What (4) implies at non-paying pairs.** At a non-paying active pair with a fractional collision w, the integer `W` is ≡ −1 mod `R,S` and independent of w. So (4) silently implies `W∤Q^D` for all `D≤c√log log Q` at such pairs on the good primes. This is consistent with the counting, but worth one sentence because it is a non-obvious consequence (optional).
* **Is the theorem vacuous?** No. Fractional collisions at active pairs exist at p≡1 mod 840 (the 1074483481 example). §2 is a genuine population-restricted METHOD-CX, and the scope line says so ("choose primes last").

## 2. Required fixes, by location
1. **§3 (5), quantifier range.** The `k>0` branch yields `≪T^{o(1)}J²`, which is not `≤T^{2/3+o(1)}J` when `J>T^{2/3}`. Restate (5) as `≪T^{o(1)}(T^{2/3}J+J²)`, or restrict to `J≤T^{2/3}`. "Enough alone" holds only for the application `J=Q^{1/3−ε}`. The theorem is unaffected.
2. **§1, "A single lost 3".** Record that `Q=495154=2·11·71·317`, that `(71/p)=−1` (so the pair is **active**) and that `b=3<Q^{1/3}`. This is an explicit active violation of §2 item 1, at a prime excluded only by the §5 population (B₀≥71). Also add `assert R%4==S%4==3` and the two `%4==0` checks to the replay, because `//4` floors silently.
3. **§0 Result, last sentence.** Give the actual quantifiers, `D≤c√(log log Q)` and `d|RS`, `d>(log Q)^{KD³}`, instead of "growing exponent inflation" and "sufficiently large divisor".
4. **Wording (§1).** Rewrite or delete these sentences, which are unparseable as they stand:
   * "At a unit odd square the same reciprocity calculation precludes payment."
   * "In particular choosing a divisor of F for each label need not allocate disjoint prime powers in the integer test."

   In §2, replace "Conversely … cannot be turned into payment at both those slots together, not even by replacing the word" with the plain consequence of uniqueness: on these primes, an active pair carrying a fractional collision is unpaid.
5. **Notation.** Add a one-line notation key. These letters are overloaded:
   * `P`: the product in §4 and the prime scale in §§5–6.
   * `L`: the label in the replay, the odd modulus in §4, and `log P` in §6.
   * `B`: the squarefree part, the cost `B(·)`, and `B₀`.
   * `X₀`, `Y₀` versus the slots `X`, `Y`.
6. **§0 Label/Review.**
   * The 1074483481 countertest now has an independent replay with a different criterion (divisors of Z² against the opposite pair on divisors of Z). Cite this file.
   * Note that `K, c, B₀` and the density are not computed (all inputs are effective, but no constants are given).

## 3. Coverage: what was not checked
* ALLOY §2's completeness of the Type I parametrisation (taken from z135 and its review). Only the map into COBRA's (R,S,X,Y,Q,W) was checked.
* BRACE §1 beyond the b=1 descent that COBRA re-proves.
* All analytic estimates were checked by order of magnitude and dependency structure only. No constants were tracked. In particular:
  * the precise compatible-class bookkeeping in the Brun–Titchmarsh step against the QR prefix;
  * the BV error accounting in §6;
  * the standard bound for representations by an indefinite binary form.
* No Lean. Small-range sanity checks were run instead of sweeps; there was no exhaustive census.
