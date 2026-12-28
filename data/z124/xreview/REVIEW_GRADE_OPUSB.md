# Review of z124 GRADE (`notes/z124/GRADE.md` at 013406b08): independent hostile Opus review, part B

Reviewer: Claude Opus (Pi side agent z124-rgradeb), cross-lab review of Astra work.
Object: `git show 013406b08:notes/z124/GRADE.md`. The diff 903e8d724..013406b08 contains only this note: no scripts and no data.
Focus as assigned: §0 and headline wording, §1 statement, §4 (small-rational test, simultaneous construction, counting) and §5 (joint failure, Assessment).
The geometric part (§2 tile/axis inequalities, §3 fans, ordinary terminal cells, FREEFORM (14) connector) is covered by a separate review. Here only its algebra was replayed.

**Verdict: ACCEPT-WITH-FIXES** for §§1, 4 and 5, and for the arithmetic of the §1 price and comparison claims. No CLAIMED proof of ES. No major flaw. Triage BARRIER-SCOPED and `STATUS delta: none` endorsed.

## 1. What was checked and how

### 1.1 Symbolic replay
Done with sympy (`uv run --offline --no-project --with sympy`, in under 5 s; the scripts were scratch files and are not committed). Every identity below holds exactly.
* `B^s D A^d B^i = M = [−k,−2v; 2d,−k′]` with `s=X/d`, `i=t/d`, `v=W/d`, `X=kt+W`, `4t=k′+1`, `p=kk′+4W`; and `det M = p`. This uses `s = ik+v` and `p−4X = −k`.
* (4) for both σ=±1: `y=(bx+2d)/(λx−a)` from the stated `w`, `x`, `y`. Also `(λx−a)(λy−b) = 2dλ+ab = kk′+4W = p`, using `σ²=1`.
* Sharpness identity: `x+y = x₀+y₀+h²/(T+h)` with `T=√p/λ`.
* Price difference: `(k+k′+2√p)/4·(1/λ₋−1/λ₊) = (k+k′+2√p)(k−k′)/(2λ₊λ₋)`. Since `λ₊−λ₋ = 2(k−k′)`, the minus branch is cheaper on the smaller-k row, as stated.
* §4 exact identity `(4jl−ab)k = ab(k′+1−k) − 4δ(jbW+la)`. It follows from `bB=jk+δa`, `aD₁=lk+δbW` and `BD₁=X`.
* Construction: `X_E=(p+E)/4=N−t`, `X_Q=N−u` and `W=(p−EQ)/4 = N−4ut = N−C²+(2t−C)²`.

### 1.2 Hand-checks of §4 and §5, line by line
* **Sizes.** With `C−√p/2 ∈ [p^.40, 2p^.40]` we have `C²−N ≍ p^.9`, so `2t−C ≍ p^.45` and `Q−E = 4(2t−C) ≍ p^.45`. The width in `t` of the W-window is `≍ p^.465/p^.45 = p^.015`. Also `E,Q = √p+O(p^.45)`. Finally `Q>√p>E`: if `Q≤√p` then `EQ ≤ p−p^.95`, which is false. So the roles are fixed by size.
* **λ.** `λ_σ = 2W/d + O(p^.45) ≍ p^.465/d`, because `d ≤ H^{1/4}`. Hence the price is `≍ p^.035 d` and the gap is `≍ √p·p^.45·d²/p^.93 = p^.020 d²`. Both are correct.
* **Small-rational test.**
  * `j ≥ 0` needs `H<k`, and `l ≥ 0` needs `HW<k`. If `j=0`, then δ=+1 and `B=a/b`. If `l=0`, then δ=+1 and `aD₁=bW`, so `W ≤ a·gcd(W,D₁) ≤ HL`, which contradicts `W>HL`.
  * "jl≪ab by multiplication" is true but terse. From `ab·t = jlk + δ(jbW+la)`:
    * δ=+1 gives `jl ≤ ab·t/k ≈ ab/4` at once.
    * δ=−1 needs one more line. Write the identity as `j(lk−bW) − la = abt`, use `lk−bW ≥ lk/2` and `la ≤ lH`, and get `jl ≤ 4ab·t/k`.
  * So `j,l ≪ H²`. The right side is then `≪ H²·p^.45 + H³W = o(k)`, which forces `4jl=ab`. In that case `|ab(k′+1−k)| ≤ H²(p^.45+1) < 4W ≤ 4(jbW+la)`, a contradiction.
  * The step "all such divisors are exactly the divisors of L" uses `X/L` free of primes `≤H`: an integer divisor `a/b ≤ H` of X must divide L. Correct.
* **Uniqueness of the prefix (§2).** The step `d+j′k = d` is a correct application of the test: that divisor has residue `d/1` and `d ≤ L ≤ H`. CURL (5) itself was not checked.
* **Construction and sieve.**
  * `C ≡ −x (RS)` gives `R,S | N`, so `R | X_E` and `S | X_Q`.
  * The step `2RS` gives one class (t odd, `R|t`, `t≡C (S)`).
  * `p≡1 (8)` makes x even, so N is even and both X's are odd; there is no sieving at 2.
  * At `q|R` the Q-form is `≡ x`, a unit by `(RS,p−1)=1`, and the E-form has coefficient `2S`, a unit. Symmetrically for `q|S`.
  * At other `q≤H` at most two classes are removed, so `ω(q)<q` (`q=3` leaves 1 of 3, which is fine for dimension 2).
  * Level `p^.007` against `z=p^η` gives `s ≥ 70`.
  * The remainder is `Σ_{d<D} 2^{ω(d)} ≪ D log D`, as claimed. The main term `p^{.015−η/4}/log²` dominates.
  * Primes `>H` shared by `N` and `X_E` (equivalently by `t` and `X_E`), or by `X_E` and `X_Q` (dividing `2x+C = X_E+X_Q`), number at most `2/η` per C. Each removes at most `O(range/q+1)` indices.
  * Hence `gcd(X_E,t)=R` exactly (since `X_E/R` has no prime `≤H ≥` primes of R), `gcd(X_Q,u)=S`, the X's are coprime, and `gcd(W,X)=gcd(kt,X)=gcd(t,X)` because `gcd(k,X)=gcd(k,p)=1`.
* **Count.** `#C ≍ p^.40/(RS)` times `≫ p^.015/(RS log²p)` survivors gives `p^{.415−η/2−o(1)} > p^.41 + p^{.4+o(1)}` for `η ≤ 10⁻⁴`.
  * Labels do not repeat: given E, Q lies in an interval of length `4p^.465/E ≍ p^{−.035} < 1`, and `(C,t) ↦ (E,Q)` is injective.
  * The Type II deletion uses ET Prop. 1.7, `f_II(n) ≪ n^{2/5+O(1/loglog n)}`, consistent with the repo's other citations. Each Type II solution with `x=X_k` fixes `k=4X_k−p`.
* **§5 criterion.** I rederived the classical Rav-type lemma: `m/n = 1/y+1/z` iff some divisors `d₁,d₂ | n` have `m | d₁+d₂`. For `n=pX` and `p∤X`, pairs that are both p-free or both p-divisible reduce to Type II with `x=X`, and mixed pairs are exactly Type I with `x=X`. The necessity direction keeps the p-placement because `p∤e=n/(y₁z₁)` when `p|y₁`. The mixed case is `4AB ≡ −1 (k)` with `A,B|X`, which is correct since `4X ≡ p` and `gcd(X,k)=1`.
  * If A has height `≤H/4`, then `B ≡ −b/(4a)` has height `≤H` and a forbidden sign (or A itself has the forbidden sign). Divisors of L have height `≤ L ≤ H^{1/4}`. So (6) with `J,K>1` is the exact residual condition. Correct.

### 1.3 Numerical replay
Toy scale, under 90 s, one process. Since p does not enter the test, it was checked directly by enumerating all divisors with sympy.
* 48 rows (24 pairs) were built by the §4 recipe at random primes `p ≡ 1 (8)`, `p ∈ [10¹⁸, 2·10¹⁸]`, with `(R,S) ∈ {(1,1),(3,5),(5,1),(1,3)}` (subject to `(RS,p−1)=1`), `H=6` and `W ∈ [10⁶, 2·10⁶]`.
* Every row satisfied `p=EQ+4W`, `E,Q≡3 (4)`, `X=(p+k)/4` and `gcd(W,X)=L` as prescribed (R on the E-row, S on the Q-row).
* There were **0 violations**: no divisor of X has residue `±a/b`, with `a,b≤6` and `(b,k)=1`, other than the positive equality `bB=a`.
* Negative control: with `W ≤ 50`, which violates `H²|k−k′| < W` and `W>HL`, 197 of 300 random rows violate the test. So the check is not vacuous.
* This is evidence for the lemma's correctness only. The asymptotic exponents (.015, .41) cannot be replayed at feasible sizes.

### 1.4 Not checked
* The §2 tile-tree and axis inequalities (`2s−1<pz<2s`, `2u−1<1/z<2u−1/(2j)`). Only the downstream arithmetic was checked: `u=d`, then `j>s/k=i+v/k`.
* The §3 fan geometry: positivity of the factors, the count of "at least `x−O(1)` alternating letters", and sign conventions at the corners. In particular I did not check that on the minus corner the first g step is a normalized B, which is what makes "exactly s" exact.
* The ordinary-cell clearance argument, the reflected anchor and the use of FREEFORM (14), CURL §§1,3 and EISEN §§8,10.
* The sieve lemma was checked only against its standard hypotheses, not with explicit constants.

## 2. Critique and required fixes

No issue below changes a mathematical conclusion. F1–F3 are required wording fixes. F4–F7 are recommended.

* **F1 (§0 Result, required).** `d` is undefined in §0. "Complete small rational divisor spectra … can be prescribed" omits the constraints: R and S odd and coprime, `(RS,p−1)=1` and `RS ≤ H^{1/4}=p^{η/4}`. "Small" means height `≤ H = p^η` with fixed `η ≤ 10⁻⁴`.
  * The constraint `(RS,p−1)=1` is structural, not cosmetic. If `q | (p−1, R)` then `q | x`, and `q | t` gives `q | X_Q`, which destroys coprimality. So e.g. 3 can never be prescribed when `p ≡ 1 (3)`.
  * Suggested wording: "… and, for any prescribed odd coprime R,S with `(RS,p−1)=1`, `RS≤p^{η/4}`, the divisors of `X_E`, resp. `X_Q`, with residue of height `≤p^η` mod E, resp. Q, are exactly those of R, resp. S; the gap is `≍p^.020 d²` for the cell of `d|L`."
  * Also replace "tight compact cut" by "the marked first-lift cell M of (2)".
* **F2 (§0 Label and §5 rhetoric, required).** The following sentences are not statements proved in the note:
  * "one cannot force the missing product by improving the winding price of these many supplied small arms";
  * "No supporting reserve combination is lost";
  * "The arm obstruction occurs before the ordinary comparison, and gives a polynomial gap even at soluble primes".

  Mark them **Assessment** or replace them with what is proved:
  * no Type I completion at `x=X` uses a divisor of residue height `≤H/4`;
  * the price gap holds at *every* large `p≡1 (8)`, soluble or not, so it carries no information about solubility.

  The second is the real barrier message and should be stated plainly.
* **F3 (§5 Assessment, required).** The "strict deficit in combined support" test is just a restatement of (6): it holds iff `Z ∩ (−1/Z) ≠ ∅`, since `z↦−1/z` is injective. Say so, so that it is not read as a reduction or a new target. In the same paragraph, "The constructed band is sparse and I would not assume a hit there" is a first-person Assessment and should be labelled as such.
* **F4 (§4, recommended).** Expand "jl≪ab by multiplication" with the one-line δ=−1 argument of §1.2 above. That case is not immediate from multiplication alone.
* **F5 (§4, recommended).** Make "No label repeats … W-interval of length `o(√p)`" precise: the Q-range for a given E has length `4p^.465/E < 1`.
* **F6 (§5, recommended).** Cite the classical two-divisor lemma (Rav 1966 / ET §2) for the criterion, with the p-placement remark. CUTS §2 is written in seam language and does not state the Type I/II split at `x=X` directly.
* **F7 (§1 and §0, recommended).** Two of the sharpest claims rest wholly on the §3 corner and fan geometry, which this review did not check:
  * "every unrestricted minimizer through M has this exact exterior exponent s";
  * "on the larger row none does".

  The note should point to the exact §3 sentence each one depends on. For the latter, also restate the qualifier "at the indicated cut with shortest prefix" in §0's Scope.

## 3. Falsifiers, labels and scope
* The statement is a lower bound on cost plus a divisor-spectrum statement at windows that exist at every large `p≡1 (8)`. It has no consequence for solubility, so the F1–F4 screens cannot falsify it. The table's entries are adequate.
* The §4 part is effective. Ineffectivity enters only through the FREEFORM upper bound, which is correctly stated.
* "PROVED rel." is appropriate for §§1, 4 and 5 as checked. Its dependence on ET Prop. 1.7 and on the fundamental lemma is correctly listed.
* "Review: none" should be updated to cite this file and the geometric review.
* **Triage: BARRIER-SCOPED, at most one FRONTIER §6 line, merged with the existing "break symmetry / routing to a cell does not force the cut" root cause (FRONTIER line on z123 FREEFORM).** No STATUS change, and no new TARGET: the §5 "next test" is tautological (F3).
