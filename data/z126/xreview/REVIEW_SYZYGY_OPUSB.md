# Review B of z126 SYZYGY (`notes/z126/SYZYGY.md` at `134c727ee`): independent hostile check (Opus)

Reviewer: Opus (Claude), from the other lab than the Astra author. Assigned scope: §§6–8 line by line, i.e. every
inventory exclusion (the nine paid faces at levels `E,k,W` and all five root denominators), under the inputs stated in
§§1–5. §§1–5 were checked only where §§6–8 use them: the §3 algebra, the (6) enumeration, the §4 progression estimate
and the §5 coprimality and roughness. §2, §9 (moves at the same level with a different numerator), §10 and §11 are the
complement and were reviewed separately; I did not check them. The diff `c284767f2..134c727ee` touches only the note
(339 lines) and `scripts/z126_syzygy.py` (104 lines). There is no committed data.

## Verdict: **ACCEPT-WITH-FIXES**. The fixes are presentational and labelling; none is a proof gap in §§6–8.

* I found no flaw in §§6–8. Every displayed identity I checked is correct, and every face and every denominator of the
  two rows is covered. Each exclusion is either an exact impossibility (by size, sign, parity or coprimality) or a
  counted loss of `o(P/(V log⁵P))` primes, and the bounds hold at the stated scales.
* No CLAIMED proof or disproof of ES, and no major flaw.
* Triage **BARRIER-SCOPED** (owner resets) is agreed, and so is **STATUS delta: none**. The constructed primes are
  ES-soluble through ★, so this is a statement about a method, not about ES.

## 1. Inputs from §§1–5 that §§6–8 use

All of these were checked symbolically (sympy, §5 of this review) and on four concrete instances (§4 of this review).

* **§3 algebra.** The following identities hold, together with both rows of (5):
  * `b=(aLμ+1)/(2E)`, `kE=8au+1` and `kL=16ab−1`;
  * `W=(2bp+1)/u`, `A=ks−v=2a` and `B=k−u=2b`.

  The two unpaid levels are `m₁=(kp²+2p+E)/(4au)` and `m₂=(up+1)/b`. For a general numerator `j`,
  `4μsv−jp=(kp²+c_jp+E)/(4au)`.
* **Signs and ceilings.**
  * `χ_p(a)=(−36/a)=−1`.
  * `χ_p(μ)=(−E/μ)=(μ/E)=(−2/E)=+1`. This is Jacobi reciprocity with `μ≡E≡3 (4)`, and `E≡3 (8)` gives the last step.
  * `χ_p(v)=χ_p(u)` because `v≡(4u)⁻¹`.
  * `E<4u` and `4v>p` make `s` and `t=1` the true ceilings.
* **(6).** I enumerated all `3⁴` digit patterns over ℚ. With the `a`-exponent zero and the value a negative integer,
  there are exactly two solutions, `(e,m,n,j)=(1,1,−1,0)` and `(−1,0,1,1)`. Both have `h=2`, and they give `y/x=u/b`
  and `bT/a` respectively. I also checked `T≡−32a² (mod k)` from `T≡(4aμb)⁻¹`.
* **§5/§6 coprimality.** The following were checked by hand from the stated congruences:
  * at the primes of `u`, `(E²−1,u)=1`;
  * at the primes of `b`, `L+E=8a`, `L²−1` and `LE+1` are below the roughness cutoff `M^η` (this needs `a≪M^{η/2}`,
    true since `λ=η/10`);
  * the four sides in (7) are odd and are units at 3, 5 and 7, given `p≡1 (840)`, `E≡3 (8)`, `k≡3 (8)`, `3|k` and
    `k≢−1 (5,7)`;
  * `(s,T)=1` follows from `ks−v=2a` and roughness. Hence `C=μsbT` is squarefree, which §8 needs.
* **§4 estimate.** The twist-pruning argument is sound as stated:
  * a nontrivial character on `V` has an inducer whose conductor contains a prime of `V`, and that prime is unbanned;
  * the conductors are at most `840M⁶·M<M⁸`;
  * `P^{1−δ}M^{30}≪PM^{−20}` holds since `θ≤δ/1000`;
  * Montgomery's exponent `3δ/(1+δ)≤3δ` at `σ=1−δ` bounds the number of banned primes by `M^{138δ}≤M^{λ/10}`.

  BV is needed only on `840d≤840M`. I did not re-derive the fundamental-lemma constants.

## 2. Line-by-line findings, §§6–8

**§6, ★ and (7).** `p=4dy−1−y` with `d=(f+1)/4` and `y=(p+1)/f` ✓. Since `f>4k`, `f` divides none of `p+E`, `p+k`,
`pE+1` or `pk+1` ✓. Forcing the `ub`-parts to be exactly `aμ,aμb,1,1` costs at most two lifts modulo `ℓ²` for each
`ℓ|ub` ✓. `V=u²b²f≍M^{5+5λ}<M⁶` ✓.

**§6, the sieve.** It is a dimension-4 sieve on primes. Each `ℓ∤840V` excludes at most 4 of the `ℓ−1` unit classes,
and fewer when `ℓ|E` or `ℓ|k`. Summed over `d≤M`, the §4 errors are `Σ4^{ω(d)}·PM^{−20}≪PM^{−18}` ✓. Removing the
nonsquarefree tails costs `P/(VM^η)+√(kP)`, which is negligible ✓.

**§6, eliminating variable digits.** The tail residues are correct:

|face|tail|residue|
|---|---|---|
|`X_E`|`s`|`p/(4aμ)≡−2ap (mod E)`|
|`Y_E`|`Y_E`|`1/4 (mod E)`|
|`X_k`|`X_k`|`p/4 (mod k)`|
|`Y_k`|`T`|`(4ub)⁻¹ (mod k)`|

* *Exponents.* After eliminating the heaviest group, the two remaining groups have exponents equal to differences of
  distinct digits. These lie in `±{1,2}` ✓.
* *The `j≠0` case.* For odd `m`, `p` lies in at most `2^{ω(m)}` classes modulo `m` and in one class modulo `v₀`. Here
  `(v₀,840Vm)=1` because the tails are rough and are units at `ub`, at `f` and at `m`. The combined modulus is about
  `M⁸(kP)^{2/3}<P` ✓.
* *The `j=0` case.* The marked prime lies in at most `2^{ω(m)}` classes. The harmonic sum is
  `2^{ω(m)}(M^{−η}+log P/m)` ✓.
* *The "+1" terms.* The note does not mention them. They total `≪(kP)^{2/3+o(1)}`, which is negligible.
* *Total loss.* It is `(P/V)·H·M^{o(1)}(M^{−η}+1/E+1/k)=o(P/(V log⁵P))` ✓.

**§6, the surviving common-digit tests.**
* *Static `C_m`, zero `p`-digit.* The two eliminations give `m|h+4Dy²≪H²` or `m|1+4hDx²≪H³`. Both are positive and
  `o(E)` ✓.
* *`X_k` and `Y_E`.* The value is `4^{0,±1}`, and `−h≡1,4,1/4` would need `m|h+1, h+4, 4h+1` ✓.
* *`Y_k`.* The cases are exactly (6), with the non-constant `b`-digits removed in §5 and the non-constant `T`-digits in
  §6 (the `j=0` branch) ✓. The two solutions give `d=T` and `d=μs` respectively. Both reproduce (5), using `u+2b=k` and
  `2a+v=ks` ✓.
* *`X_E`.* Enumerating over ℚ with `a≡−36/5` (`n=e−2m₀+j∈[−4,4]`) leaves exactly one solution, `(e,m₀,j)=(−1,0,1)`
  with `h=2`. It gives `x=pa`, `y=s` and `d=μ(2pa+s)/E=μv`, which is row 1 ✓.
  * Near-miss checked: `(m₀,j)=(−1,0)` has value `−8` but needs `e=−2`, which is not a digit.

**§7, (9).**
* The setup checks out:
  * `lp≡−1 (mod m)` in all three cases;
  * for reuses of `C=uT`, `m=((k−jb)p+1)/b`, the fraction is reduced because `(j,C)=1` and `p∤C`, and `j≤5` because
    `k/b→16/3`;
  * `4lN₀≡−j`, except `4C_W≡1` at `C_W`;
  * `p` moves onto `x` or `y` as `(−w,l)` and `(lw,−1)`.
* *Nonzero dividend, both orientations.* The four dividends are `jw+4l²Dy²`, `4lDwy²−jw`, `−jlw−4lDy²` and their
  `x`-mirrors. All are nonzero because `4l>jw`, and all are `O(Z^{12})<m≍p` ✓. At `C_W`:
  * `−w+8bDy²=0` fails by size;
  * `2b=4wDx²` fails parity;
  * `bw=2Dy²` forces `b|Dy|C_W`, which is excluded by `(b,C_W)=1`.

  The proof of that coprimality is correct: `u(W+1)≡u+1 (mod b)`, and `u≡−1/L` gives `ℓ|L−1` ✓.
* *Zero dividend.*
  * At `X_W=bT`, roughness leaves only `w=2`, `x=b`, `y=1`, with `d=uT`. This is row 2 ✓.
  * For reuses of `C`, `l|wC` and `(l,u)|(2−j)` together give `l/(l,wu)|T`. Each such case costs `P/(Vq)` with
    `q≫k/H`, or is impossible if `(q,k·840V)>1` ✓.
  * At `j=2`, `l=u` and `d=bT` recover row 2 ✓.
  * The trivial case `(w,1)`, `wx+y=0` is unstated (F5).
* *`Y_W`, identity and (10).* I verified both the identity `(lnR−c₁c₂ux)(c₂p+R)=n(lR²−c₂R+c₂²u)` and (10)
  symbolically, eliminating `p=(um−1)/l` (sympy returns 0). The size chain `g²n³≪PZ^{11}` is correct.
  * `Q≠0` follows from `(b,u)=1` and `b>H`.
  * The right side is nonzero because `|h/(4l)|<1`.
  * The norm count gives `P^{o(1)}` per `(g,n,h)` in every sign case.

  Total `O(H√(PZ^{11})P^{o(1)})` ✓.

**§8, `C=μsv`.**
* *Pair without `p`.* The dividends `wjp+4Dy²` and `jp+4wDx²` are `≪H²p`, while `m≍P²/a` ✓.
* *Pair with `p`.* The branch `Gy≥m/2` gives a contradiction with `4FDx²+Gj≪H³`. Otherwise (11) holds with `n≪H³a`
  and `D≪auH³`.
  * The leading coefficient is nonzero by `(k,au)=1` and `4jF<k`. It must be positive, since otherwise the right side
    is negative for large `p`.
* *Discriminant.* Sympy confirms `Δ/n=16au[n((2−j)²au−j)+jFE]` (equivalent to the note's
  `n(c_j²−4kE)+16jFauE`).
  * For `j≠2` this is positive, so `Δ≠0` ✓.
  * For `j=2`, `w=1` forces `F=G=1` and `n=E`. Then `Dy²=(p+E)²/(16au)=μs²` (symbolic). With `C` squarefree, `y=s`,
    `D=μ` and `d=u`, which is row 1 ✓.
* *The other denominators.* For `us` and `v`, `j≥2` is impossible (both are `<p/2`) ✓. At `puv` with `2≤j≤H`:
  * the fraction is reduced because `Y_k` is `H`-rough;
  * the pair must use `p` because `m>Y_k+1`;
  * `(j−1)x+ky≡0` makes one variable `≫P`, and the two positive dividends are `O(Z⁵)` ✓.
* *Coverage.* The five root denominators `us, puv, μsv, v, uT` and the nine faces at `E,k,W` are all covered in
  §§6–8 ✓.

## 3. Stress points and falsifiers I tried

1. **The "rational identity by size" steps in (6) and §6 `X_E` are genuinely asymptotic.**
   * At `a=107` (`E=571`), the `X_E` congruence has the non-identity solution `y/x=μs/p`, `h=4`. The test value is
     `2^{−2}a^{−1}≡−5/144≡−4 (mod 571)`, because `4·144−5=571`.
   * My instance search found exactly this extra cost-4 row in both `a=107` instances.
   * It disappears at `a=947`, as predicted. The thresholds are explicit absolute constants, roughly
     `E>3·10⁷+O(H)` for `X_E` and `k>2^{12}a⁶H` for (6).
   * This is not a flaw, but the note should state the thresholds (F3).
2. **The other extra rows found at small scale are all of the counted kind.**
   * At `a=107` (rows of cost 5, 6 and 7) and at `a=947` (cost 4), the `s`-digits split across `x`, `y` or the
     cofactor (e.g. one prime of `s` in `x` and the other absent).
   * These are exactly the probabilistic exclusions of §6, whose loss per prime is about `H·log/E`. That loss is not
     small at `E≤4771`.
   * No extra row ever appeared at `X_W`, `C_W`, `Y_W`, `X_k`, `C_k`, `Y_k`, `C_E`, `Y_E`, at `μsv` or `uT` (any
     `j≤8`) or at `puv` (`j≥2`). These are the exact, non-counted exclusions of §§6–8.
3. **Hidden use of `p mod m`.** None. `E` and `k` are coprime to `840V`, so the extra classes are independent of the
   progression ✓.
4. **Scope wording.** I attacked the claim "the component cannot pay even with any number of steps". This is correct
   for the subgraph `h≤H`, because the component is closed there. The §0 sentence "even permitting any common
   denominator or complementary numerator" depends on §9, which is outside my scope. The theorem says correctly that
   no minimality is asserted.

## 4. Replays and exact coverage

The scratch directory was a fresh `mktemp -d`, and every run used `ulimit -v ≤2 GB` and `timeout ≤120`.

* `scripts/z126_syzygy.py` (as committed): passes in 0.15 s. It reproduces both §1 illustrations, with minimum extra
  cost 10 at 180289 and three extra cost-2 rows at 7681.
* `sym.py` (sympy, about 5 s) checks:
  * every §3 identity listed in §1 above, together with both rows of (5);
  * the `m₁`, `m₂` and `c_j` formulas;
  * the §8 discriminant and the `j=2` identity `Dy²=μs²`;
  * both §7 identities;
  * the exhaustive digit enumerations for (6) and for `X_E`.
* `inst.py` (sympy `factorint`, at most 11 s) builds **real instances** of the §3/§5/§6 congruences:
  * `a∈{107,947}`, two `μ` each, `b` prime, `p≡1 (840)`, `p≡−E (u)`, `p≡L (b)`;
  * `s,T,X_k,Y_E` squarefree with all primes above 200;
  * at `a=947`, `μ>E` plus `(μ,E²−1)=1` instead of `μ>E²`;
  * `f` and ★ not imposed.

  It asserts the rational identities, both owner signs and `k≡3 (8)`. It then enumerates every row of cost `≤8` that
  contains a root denominator (any `j≤8`) or a paid term at `E`, `k` or `W`. Findings are in §3 above. Example
  instance: `a=947`, `μ=11438923`, `p=999130285179198895975561`, with zero extra rows.
* **Not checked:**
  * §9 (moves at the same level with numerator `≥2`, and the unpaid levels `m₁` and `m₂`);
  * §2, §10 and §11;
  * the fundamental-lemma and BV constants, and Montgomery's theorem itself (cited);
  * instances at the true asymptotic scales, which are infeasible;
  * the case `H` above about `a^{1/10}`.

## 5. Required fixes (by location)

* **F1 (§0 Label).** The note says "PROVED" while its Review field says "none". Write "PROVED (lane claim; cross-review
  owed)" until the reviews are merged. The EVIDENCE clause is fine.
* **F2 (§§1, 5–8, notation).** Several letters are reused with different meanings:
  * `j` is the (1a) numerator, the `p`-exponent in §6, the `s`-digit and the `T`-digit;
  * `D` is the (1a) slot, the §6–8 cofactor `N₀/(xy)` and the §2 `rr'S³`, and it is distinct from `d` in (1);
  * `m` is a level and also the `μ`-digit in (6).

  Rename them locally (e.g. `δ` for the cofactor, `ι` for the `p`-exponent) or add a one-line glossary at §6. This is
  the main obstacle to checking the note.
* **F3 (§5 (6), §6 `X_E`).** State the absolute size thresholds explicitly, e.g. "`k>2^{12}a⁶(H+1)`" and
  "`E>2⁴·36⁴+2⁴·5⁴H` (crude)". Add a remark that at `a=107` the identity `576−5=E` creates a genuine cost-4 row at `X_E`, so
  the small-scale illustrations must not be read as instances of the theorem.
* **F4 (§6, counting).** Add one clause noting that the `+1` terms of each progression count total
  `≪(kP)^{2/3+o(1)}`.
* **F5 (§7).** Add the trivial impossibilities `wx+y=0` and (at `X_W`) `w=1⇒x=2b` even. Note also that the `X_W`
  roughness argument needs `H≥2`; otherwise only `w=1` exists and it is excluded anyway.
* **F6 (§8, (11)).** Say explicitly that the leading coefficient is positive (not merely nonzero), because the left
  side is positive.

**Triage:** BARRIER-SCOPED (owner resets), as proposed. FRONTIER §6 gets one line, merged with WILD2 §§6–11 / PIVOT if
the root cause is the same. STATUS delta: none.

## Appendix: replay sketch

The scripts are not committed, per the task. Their logic is given here so that the checks can be reproduced.

* **`sym.py`.** The symbols are `a,μ,p`, with `E,L,k,b,s,T,v` defined as in §3.
  * It asserts `simplify(r1−4/p)=simplify(r2−4/p)=0` and the identities listed in §1.
  * It prints `factor(Δ/n)` and asserts `Dy²−μs²=0` at `n=E`, `j=2`.
  * For §7 it solves `nRm=c₁x(R+c₂p)+c₂n` for `R`, with `p=(um−1)/l`, and checks both identities. They return 0.
  * It enumerates the digits in `{−1,0,1}` with exact `Rational` arithmetic.
* **`inst.py`.** For each `μ≡−(8a²)⁻¹ (E)` that passes the §5 tests, it takes `p` by CRT `(840,u,b)` and steps through
  the progression until `p` is prime and the tails are rough and squarefree.
  * For each root denominator `Z` and each `j≤8`, and for each paid face `(p+m)/4`, `p(m+1)/4`, `p(pm+1)/4` at
    `m∈{E,k,W}`, it factors the remainder denominator.
  * It enumerates the coprime splits `x,y` and applies (1) with `h≤8`.
  * It asserts that every row found sums to `4/p`.
