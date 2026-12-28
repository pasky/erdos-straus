# REVIEW_FLOOR_OPUSC — hostile cross-lab review of z122 FLOOR round two (§§5–7, script)

Reviewer: Claude Opus (author: Astra). Target: `277cdaaf2:notes/z122/FLOOR.md` §§0 (R2 lines), 5–7 and
`277cdaaf2:scripts/z122_floor.py`. Scope: only `git diff d42f98a3b..277cdaaf2` on lane files. §§1–4 and the
round-one fixes are taken as stated (prior report `REVIEW_FLOOR_OPUS.md`). Only the interfaces were checked: the
REM (3) floor, REM §4 activation, and the PIVOT §4 terminal count `p^(.4+o(1))` that §6 uses.

**Verdict: ACCEPT-WITH-FIXES.** No claimed proof of ES. I found no mathematical error in §§5–7. The fixes below are
about scope, labels and form. Triage for R2: **NULL/DATA, as a scoped construction** (a WAVES line only). It is not a
barrier and not a record. STATUS delta: none (agree).

## 1. What I checked line by line (hand derivations)

**§5 setup (11)–(13).**
* `qB=pJ+r`: `dBq=B(p+4P)=(B+1)p+D`, then divide by d. `4JP=q+r`: multiply by d and use `4BP=p+D`. ✓
* `M|q`, because `M²|p+4P` and `d|M`. `q≡3 (4)`, because `dq≡p≡1 (4)` and `d≡3 (4)`. `J/4∈ℤ`, because `4M|B+1`. ✓
* Upper row: `w=(Bq+B−pJ)/4=(B+r)/4`, which is integral since `r=(M/d)R≡1 (4)`. The opposite diagonal is q and the
  defect is r. ✓
* Lower row, assuming `s|P` and `s|X_d`:
  * `(s,d)=1`, because a common prime would divide p. Together with `d(q+1)/4=P+X_d` this gives `s|(q+1)/4`.
  * `w=(qd−p)/(4s)=P/s`, `Q=(p+d)J−1=pJ+B` and `4vw−q=4JP−q=r`. ✓
  * The site's own `d=4su−p` equals the shift d. Hence `W=s(dJ−1)=sB`, `wW=X_D`, and
    `H=4vt/r=J(q+1)/r=(B+1)(q+1)/D`. ✓
* Signs: `χ(X_D)=χ(D)=−1`, so `χ(P)=+1`, `χ(q)=χ(P)χ(d)=−1` and `χ(Q)=χ(B)=−1`. ✓
* **The floor claim** uses REM (3), whose floor is `r<4J₀` with `J₀=w/(w,t)`.
  * `(P/s)/(P/s,(q+1)/(4s))=P/(P,(q+1)/4)≥P/(P,X_d)`.
  * `(P,X_d)` divides `X_D−X_d=(D−d)/4`, which is >0 iff `R>1`.
  * `r(D−d)<D²<P<16P`. ✓ (It holds with room to spare.)
* Divisor chain: `q_{d'}=q_d·d/d'`, so r and H drop, z=P is fixed, and the step is outside all three rows of (2),
  since those keep or raise H. ✓
* Q-exchange (swap `(s,t)↔(u,v)` in the lower row): the diagonal becomes Q with opposite q, `w=sB` and the same r. ✓
* M-bridge: `MB<w<2MB` and `0<r<8MB`, so `16r²<p` once `32MB<√p`. `B|4u−1` is solvable because i runs over B
  consecutive values. ✓

**§6 common CRT.** The key point is that `B≡4M−1 mod 4M²` makes `a=(B+1)/(4M)≡1 (M)` for **every** column. Then
`B(p+4P)=M(4ap+R)`, and `M²|p+4P` becomes `M|4p+R`. That condition does not depend on B. ✓
* `MR≡−p mod 4K` gives `K|X_D`, so every `B=b₀e` with `e|T` divides `X_D`. `SV|K/B` divides `P=X_D/B`, by pairwise
  coprimality of `b₀,S,T,V`.
* `R≡1 (4)` is forced. S may be even, and the 2-power part of `4K` is then still compatible.
* Column count: there are at most `4M²` classes of (residue mod `4M²`, sign), giving `≥2^n/(4M²)=exp(cL/l)` B's.
* `b₀` lies in one reduced class mod `4M²` with one sign. Avoiding the primes of the `X_d` costs `p^o(1)`.
* The R band gives `p^(.47−.048−o(1))=p^(.422−o(1))` primes under GRH. The error is `p^(.235+o(1))`. ✓

**§6 Fourier coverage.**
* Fourier coefficient of a random subproduct: `ν̂(ψ)=∏(1+ψ(π))/2`.
* By Cauchy–Schwarz and independence, `E|ν̂|≤(∏E|(1+ψ)/2|²)^{1/2}=((1+Re Eψ(π))/2)^{n/2}=(1/2+o(1))^{n/2}`.
* The `o(1)` is uniform over nonprincipal ψ on `(ℤ/M)^*×{±1}`. These are characters of conductor dividing Mp, on
  primes of size `L^10`. GRH gives `L^{5}·L^{2}` against `L^{10}`. ✓
* `2φ(M)(.55)^{n/2}→0`, since `M≤exp(L/(10⁵l))` and `n/2≈L/(2000l)`. Repeats among the draws have probability
  `O(L²/L^{10})`. Markov's inequality and inversion then give `≥2^n/(4φ(M))` per class. ✓
* V is chosen before R and `V|X_D` for all R, so the coverage is uniform in R, as claimed. Note that this step needs
  GRH **at conductor ≍Mp for primes of size (log p)^10**. It has no unconditional fallback (F5).

**§6 thinning, which makes w high for every s.**
* If `s|(P,X_d)`, then `s|(MR−d)/4`, so `s≤D/4`. Without thinning this only gives `w≥p^(.498−o(1))`, so the thinning
  is genuinely needed.
* A prime common to `(s,M)` would have to divide d and then p. So either `(s,M)=1`, or s cannot occur.
* Each pair `(d,s)` with `s≥p^.45` removes `≤1+p^.47/s≤p^.02+1` values of R. There are `p^o(1)` such pairs, and the
  deletion does not depend on B.
* After thinning, `w=P/s>p^(.968−.45)`. ✓

**§6 terminal deletions (optional clause).**
* From `qB=pJ+(M/d)R`, `A|q` forces R into one class modulo `A/(A,M/d)`. That gives `≤1+p^.47M/A≤p^(.02+o(1))`. ✓
* Each additive shift is a positive integer `O(p)` and has at most 2 prime factors `>p^.47`. ✓
* Total: `p^(.4+o(1))·p^o(1)·p^(.02+o(1))` against `p^(.422−o(1))`.
* The fixed margin is `.002`. It depends exactly on `K≤p^.048` and on the PIVOT §4 count `p^(.4+o(1))`. That count
  is consistent with the Elsholtz–Tao `n^{2/5+o(1)}` Type II bound. ✓ (Fragile but correct; F4.)

**§7 test (15).**
* Sufficiency: the site `(s,t,u,v,w)=(BC,J,h,JC,B)` has diagonal `4BCJ−1=m`, `w=mh−pJ=B` and `r=1`. ✓
* Necessity above the cutoff:
  * `(J,m)=1`, because `(B,J)=1`. This gives `4JZ=B+im` and `4Bz*=J+jm`, with i,j≥0 since `m>B,J`. `i=0` fails by
    parity and `j=0` fails by coprimality.
  * The identity `(BJ−ij)m=Bj+Ji−2BJ` holds. AM–GM gives `ij≤BJ`. If `ij<BJ`, the left side exceeds
    `BJ(B+J)≥` the right side.
  * So `ij=BJ`, with AM–GM equality and `(B,J)=1`. Hence `i=B`, `j=J`, and `4J,4B|m+1` gives `4JB|m+1`. ✓
* `Q+1=4JX_d`, so Q pays iff `B|X_d`, which §6 excludes through `b₀`. ✓
* (16): `Q=h(4JBC−1)` gives `h≡1 (4J)` and `X_d+j=BhC`. The argument reverses, and the shift is `4BCh−p=d+4j`. ✓

## 2. Independent replays (my code, not the author's; `ulimit -v 1000000`, one process)

1. **Author script** (`ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z122_floor.py`):
   it passes in 0.06 s and prints `paid at d+4j = 83`.
2. **§7 example from `p,M,B,R` only**. I used Miller–Rabin rather than the author's Lucas test.
   * I recomputed `D,P,J,q,Q`, all signs and both rows for **every** `s|gcd(P,X_d)`, together with the REM (3) floor.
   * I factored `Q=17²·249607·5545049` and tested **every** divisor `m≡3 (4)` of Q by brute force on REM (1) at `R=1`
     (∃ `Z|U²` with `m|p+4Z`).
   * Exactly one divisor pays: `m=Q/289=1384083045743`. It satisfies (15) and has χ=−1.
   * So the example is not only valid: it is the **unique** paying divisor of Q. This settles the note's "no claim that
     an easier payment is absent", but only for divisors of Q.
3. **Random toy stress of §§5.1 and 7.**
   * Setup: 400 primes `p∈(10⁶,4·10⁶)`, `p≡1 (8)`, and every admissible `(M≤39, B<600, R<60)` satisfying (11). This
     gave 195 packets.
   * For every signed `d|M` and every s, all identities, signs and floors hold.
   * (16)⇔(existence of a proper m with (15)) holds in all cases.
   * Over 629 proper divisors m: (15) always implies payment, and above the cutoff payment implies (15).
   * 78 divisors pay, and 73 of them are **below** the cutoff without (15). The cutoff in "necessity" is therefore
     essential, as stated.
   * Every paying m had χ=−1.
4. **Toy run of the §6 CRT logic** (sizes not asymptotic).
   * Setup: a random 430-digit `p≡1 (8)`, `M=3·7·11`, `S=40`, T made of 18 primes, V made of 14 primes. This gave 10
     B's, 3 R's and signed d∈{3,7,11,231}.
   * Verified: (11) for all 30 (B,R) pairs, `K|X_D`, `SV|P`, `B∤X_d`, `D²<P`, all 120 rectangles and their floors.
   * Every one of the 240 classes in `(ℤ/231)^*×{±1}` is represented by a divisor of V, and hence of `X_D`.
   * This exercises only the congruence and coverage logic, not the analytic counts.

**Not checked:** the analytic counts in §6 beyond the hand verification above, REM §4 activation, the PIVOT §4
terminal count, and the GRH input (all taken as stated). No Lean.

## 3. Critique and required fixes

* **F1 (§0 R2 result).** "A proper factor there can pay at a different shift" reads as if it held at the §6
  selection, and it does not.
  * Rewrite it as: "In §5's algebra, a proper `m|Q` pays iff (16), at shift `d+4j≠D`. One exact instance is given; it
    is not forced in §6."
  * Also say that (16) is **independent of R**. It is ordinary Type II solvability with `Bh` dividing a denominator,
    so the large common R list cannot help. §7's own Gap paragraph says this, but §0 does not.
* **F2 (§0 label and §7 example).** The example is an exact finite computation, so per AGENTS it is CERTIFIED, not
  EVIDENCE. This is also how the §4 path is labelled.
  * Use: "CERTIFIED (author script and independent Opus-C replay, `REVIEW_FLOOR_OPUSC.md` §2). It is the unique
    paying `m≡3 (4)` divisor of Q. It says nothing about asymptotic instances."
  * Update the Review line, which currently says "§§5–7: none".
* **F3 (§6 theorem header).** It says "§1 activation"; that should be REM §4.
  * Add the PIVOT §4/§3 terminal count, which the optional clause uses, and PNT, which the S and M examples use.
  * This brings the header in line with the §0 R2 label.
* **F4 (§6 deletions).**
  * State in one sentence that `(s,M)>1` makes `s|MR−d` impossible. That is why the bound `1+2p^.47M/s` is valid.
  * Say that the optional clause relies on a fixed `.002` exponent margin, which comes from `K≤p^.048` and the
    `p^(.4+o(1))` terminal count. A weaker terminal bound, for example ET's Type I `3/5`, would kill the optional clause
    but not the main theorem.
* **F5 (GRH scope).** State that the Fourier coverage step itself, and not only the prime counts, uses GRH for
  characters of conductor `≍Mp` on primes of size `(log p)^10`. There is no unconditional replacement. The label is
  already "rel. Dirichlet GRH (Lean-checked, unrefereed)", so this is a clarity fix, not a downgrade.
* **F6 (§5 and triage, form).**
  * The "moves" and "connect" statements describe reachability in an author-defined graph, in which any signed
    divisor of the current product is a legal step. They carry no monotone quantity and no payment content.
  * Recommend triage **NULL/DATA** for R2 explicitly, not merely "scoped constructions". The R2 result line should not
    suggest progress toward forcing payment.
  * The test (15) is the coefficient-J generalisation of DUAL §11 and the `Z57_BFII` Type II tuple, and its
    sufficiency is the standard Elsholtz–Tao Type II parametrisation. Make the prior-art sentence definitive rather
    than "provisional".

**Falsifier screens (F1–F4 in the note).** These are adequate.
* Signed M and B need negative characters, so they are unavailable for odd squares.
* C in the example is odd (2011748613), with no 8-numerator claim.
* There is no composite or 4545 inference.
* (15) is not asserted at the ★ controls.

**Bottom line.** §§5–7 are correct as scoped. The common-CRT trick, `a≡1 mod M` for every column, is neat and sound.
The cofactor thinning genuinely forces `w≫√p` for every s. The Fourier coverage and the terminal deletions hold with
the stated, thin margins. The construction does not move ES. It produces many signed descendants at one p with full
small-modulus coverage, but the single remaining R-residue condition, (16), is untouched by every free parameter.
