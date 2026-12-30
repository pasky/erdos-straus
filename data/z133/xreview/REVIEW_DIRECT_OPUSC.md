# REVIEW_DIRECT_OPUSC — hostile cross-lab review of z133 DIRECT §7 at `daa9aac62`

Reviewer: Claude (Opus, side agent z133-rdirectc). Author lane: Astra. I read the note with
`git show daa9aac62:notes/z133/DIRECT.md` and the diff with `git diff 68806a906..daa9aac62`. The diff touches only
`notes/z133/DIRECT.md`: the §0 "Result §6" sentence and the new §7 with its "Remaining gap" paragraph. No scripts or data
changed. Earlier reviews cover the rest of the note: [REVIEW_DIRECT_OPUS](REVIEW_DIRECT_OPUS.md) (`21c3fc3d7`, §§1–5 at
`fd1fde549`) and [REVIEW_DIRECT_OPUSB](REVIEW_DIRECT_OPUSB.md) (`9834599b1`, §6 at `68806a906`). Both are on sibling
branches.

## Verdict: **ACCEPT-WITH-FIXES**. Triage **NULL** (agreed); STATUS delta none (agreed)

I found no mathematical error in §7, relative to the stated inputs. The three points I was asked to check all hold:

* **(a) The sign is prescribed before the bank cut.** It depends only on fixed data, in this order: g, then the pool C,
  then ψ, then the draw of P (giving P_fix), then condition (11) on q, then the banks.
* **(b) No conditioning is needed, and the saving matches TENSOR.** (9) holds for the target −1 on the **unconditioned**
  μ₀, with the same `n^{−δ+o(1)}` bound as §6. The §6 deletion (10) is not needed.
* **(c) The tied target −1 works.** The ψ-value bookkeeping in the last paragraph of §7 is exact. Toy replays confirm both
  directions: −1 is reached when (11) holds, and the hole appears exactly when (11) fails.

All required fixes are about form and scope. There is no CLAIMED proof of ES and no claim of one, so no alert was sent.

## 1. Line-by-line check of §7

### 1.1 At most one exceptional character, and it is quadratic

* **Setup.** C is the set of primes `r≡3 mod 8` in `(R,2R]` split for `−pg`, with `R=a^30` and `a=w^1.2`. Its density c
  in that prime class is at least 1/2, by the §6.1 pigeonhole. I checked this: at `r≡3 mod 8` we have `(−1/r)=(2/r)=−1`,
  so exactly one of `−p` and `−2p` is a QR ✓.
* **Mean of each character.** Every χ∈𝒟 has mean o(1) on the whole class. The conductor is `≤n^55`, so `log(fR)=O(a)`.
  The GRH error `√R·a²=a^17` is much smaller than `R/log R≍a^30/log a`. Twists mod 8 stay nonprincipal because the
  conductors are odd (no prime factor `≤Z`) ✓.
* **Pairwise inner products.** Two distinct primitive characters have a nonprincipal quotient on the lcm, so the pairwise
  inner products are o(1) by the same bound ✓.
* **Centering.** `‖1_C−c‖²=c(1−c)` ✓. The projection on ψ is `c·avg_C ψ̄ − c·o(1)`, of modulus `>.9c−o(1)` ✓.
* **Two exceptions are impossible.** With two near-orthogonal unit vectors Bessel gives `2(.9c)²≤(1+o(1))c(1−c)`, so
  `c≤1/2.62≈.382`. That contradicts `c≥1/2` ✓. I replayed the inequality numerically on c∈[.5,1].
* **Centering is essential.** Without it the bound would be `1.62c²≤c`, which allows c up to .617, and c can be larger.
  The note centers correctly.
* **The exception is real.** If ψ is exceptional, so is ψ̄ with the same modulus. So ψ=ψ̄: it is real, primitive and
  nonprincipal, hence quadratic ✓.
* **No conductor-p input.** Tags satisfy `r≤2R<Z<` every prime of f, so `|ψ(r)|=1`. No estimate at conductor p is used,
  as stated. None would be available at length `R=a^30`, which is why ψ cannot be excluded ✓.

### 1.2 Coverage by even tag products

* **The draw.** The Hoeffding test at .95 applies to characters of mean modulus `≤.9`. The real and imaginary gaps are
  ≥.05/√2. The failure probability is `exp(−c₁j₀)` with `j₀/log n=10⁹ log a→∞`. The union over `≤n^110` characters is
  fine ✓.
* **Each nonexceptional transform.** The coefficient is `∏(1+χ(r))/2 + ∏(1−χ(r))/2`. Its modulus is
  `≤2exp(−.05J/4)` by `|(1±z)/2|≤exp(−(1∓Re z)/4)`. The total over `≤n^55` characters mod d is o(1) ✓.
* **Exactly one ψ-term.** Each character mod d is induced by exactly one primitive. So when `f|d` exactly one term comes
  from ψ ✓.
* **Its sign.** The ψ-coefficient is `∏((1+ψ(r))/2)+∏((1−ψ(r))/2)∈{0,1}`, since `ψ(r)=±1`. It is nonnegative ✓. At
  classes x with `ψ(x)=1` it adds `+coef≥0`, so those classes are hit. At `ψ(x)=−1` they may be missed, which is why the
  claim is restricted ✓.
* **Same checks as §6.1.** d is Z-rough and the tags are units mod d. For non-squarefree `d_*` the primitive inducing
  characters still have all prime factors >Z, so they lie in 𝒟 ✓.

### 1.3 Condition (11) and the target −1

The goal is to show that if `f|d_*`, then `ψ(−1/(c q_* P_fix))=1`.

* Every odd S⊆A has `ψ(∏_S q)=(ψ(−1)ψ(P_fix))^{|S|}=ψ(−1)ψ(P_fix)=ψ(q_*)` ✓.
* TENSOR §9 covers the entire inverse image of the class `c q_*` mod `d_*`. That inverse image is nonempty, so some odd
  S has `∏_S q ≡ c q_*` mod `d_*`. Hence `ψ(c)=1` once `f|d_*`. As the note says, `f|B` is not enough ✓.
* Therefore `ψ(−1/(cq_*P_fix))=ψ(−1)·ψ(c)·ψ(q_*)·ψ(P_fix)=ψ(c)=1`, using `ψ=ψ^{−1}` ✓. So an even E solves
  `t/(P_fix∏_E r)≡cq_*` mod `d_*` for `t=−1`, and the §6.2 completion gives one actual odd S modulo B ✓.
* **Label congruence.** `P_var≡1 mod 8` is a product of an even number of primes `≡3 mod 8`. Hence
  `m≡P_fix∏_S q≡−1 mod 4g` for odd |S| ✓. The divisibility `m|b²+4pg` holds because m is a squarefree divisor of
  `P∏_A q` ✓.
* **Implicit consistency.** I add an observation the note does not make. Under (11) every odd product has a fixed ψ-value.
  So for a non-exceptional B with `f|B`, TENSOR §9's "entire inverse image" conclusion **forces** `f|d_*`. The note's
  case "`f∤d_*`, no new restriction" is therefore consistent but empty whenever `f|B`. This is not an error; see fix 6.
* **Size checks.** `f≤n^55<X^.9<q`, so `ψ(q)=±1` ✓. `t>f` ✓.

### 1.4 Admissibility of (11) at the destination

I checked this against KIT §1's proof and CUT §2 at `daa9aac62`.

* **Joint equidistribution.** The condition is `ψ(q)=s` with f odd, coprime to P, to 4g, to p and to every launch t
  (`t>L⁸≫f`). The joint modulus is `f·8L³²`. It is still `X^{.034+o(1)}`, and the relative GRH error is
  `X^{−.466+o(1)}`, as the note says ✓. Combined with any test character, ψ is nonprincipal. It stays nonprincipal after
  the conductor-p split twist because the conductors are coprime and `f<p` ✓. So the split main term halves.
* **Dropping launch primes.** Dropping t with `(t+1,f)>1` avoids interaction with CUT's exclusions `m≢−1 mod r` at
  `r|(t+1)/4`. Its reciprocal cost is `≪ω(f)/Z=o(1)` ✓. It is not strictly necessary, but it is harmless.
* **Discrepancy.** CUT handles the root discrepancy over all split q and subtracts the failures, "without requiring joint
  equidistribution". So an `o(1)` exceptional fraction of all split q is still `o(1)` against the halved good population ✓.
* **The bank bounds.** The overlap upper bound `O(2^J/R)` per q is unchanged. `∑|A_i|≫ND` loses only a constant ✓.
* **The diffuse branch.** The sentence "There is no change in its diffuse analysis … deletes b before requiring q" is
  **asserted, not checked here**. I did not re-run CUT §§3–4 under (11). §7's claim is conditional on a resulting bank
  existing, so it does not need this sentence, but the §0 wording "admissible" leans on it (fix 3).

### 1.5 Multiplicity count on μ₀

The TENSOR §9 exception is a set of `≤Y n^{−1+o(1)}` integers, independent of μ. With multiplicity `≤n^{1−δ}` and
incidence total `≫YD₀/(P₀l²)` it costs `n^{−δ+o(1)}`, since `P₀/D₀` and `l²` are both `n^{o(1)}` ✓.

* **Inheritance from TENSOR §9.** I checked that the §9 proof uses only that the bank consists of distinct primes
  `>X^.9`, with a partition fixed before B. It uses no distributional property of A. So it applies verbatim to
  ψ-restricted banks.
* **Why ψ does not break the TENSOR estimate.** The constancy of ψ on even products makes the prime coordinates `z|f`
  exceptional in §9's prime test, and makes characters of conductor `f≥n^20` exceptional in the composite test. These
  are `O(ω(f))` primes or `≤U/f` multiples. They are absorbed in the exceptional count; they do not contradict it ✓.

### 1.6 Remaining-gap paragraph

It is correctly labelled as a heuristic, "not an impossibility theorem". The sibling TENSOR §10 (`f0cc18dc8`, not an
ancestor of `daa9aac62`) gives a METHOD-CX for the fixed-P rule (3). That rule does not apply to DIRECT's variable-tag
labels, as TENSOR §10 itself says. Nothing in §7 is affected.

## 2. Replays (scratch dir from `mktemp -d`; one process, `ulimit -v 2000000`, each run <45 s, sympy via uv)

* **Sign mechanism, toy version.** Moduli `B=f·z` with real primitive ψ=(·/f), for `(f,z)=(77,13),(7,11),(105,13),(19,23)`.
  I used `P_fix∈{1, a prime with ψ=−1}` and 6 tags, all with `ψ=+1` or all with `ψ=−1`; these are the worst cases, with
  coefficient 1. There were 7 bank primes q. Exhaustive subset enumeration gives:
  * with (11), −1 is reached in all 13 configurations;
  * with the opposite sign, −1 is missed in all 13.
  At `f=77` the reached set is exactly the index-2 coset (360 of 720 units).
* **Bessel threshold.** `2(.9c)²>c(1−c)` holds on c∈[.5,1]. The break-even point is `c=1/2.62`.
* **§1 lift algebra.** I enumerated 2711 instances with p in the six classes mod 840 near 10⁶, g=1,2,
  `m|b²+4pg`, `m≡−1 mod 4g`, and `0<k<p`. In every instance I checked integrality of k, `k≡3 mod 4`, `x=HI`,
  `m|p+Hb²/g`, `g|x`, `k|p+4gu²` and `(I,b)=1` (assertions, none failing). Minimality was not checked.

## 3. Not checked

* CUT §§3–4 under (11), i.e. the diffuse branch.
* The GRH, ERH and Hecke inputs themselves.
* TENSOR §§7–9 beyond the interface. They are reviewed in REVIEW_TENSOR_OPUSC, ACCEPT-WITH-FIXES.
* §§1–6 of DIRECT beyond what §7 uses, already covered by reviews A and B.
* The Hughes machinery, minimality via CHARGE §3, and effective onset.
* Whether a ψ actually exists for some p.

## 4. Required fixes (by location)

1. **§0 Label.** "§6 additionally on TENSOR §§7–9" should read "§§6–7". Name §7's extra use of CUT §2 joint
   equidistribution modulo `f·8L³²`.
2. **§0 Scope.**
   * The destination is also modified: a special P (§6.1) and, for §7, ψ-restricted q by (11). The banks are therefore
     not KIT §1's original bank law.
   * §7 gives only −1 (more precisely, targets with `ψ(t)=ψ(−1)`), not full-group coverage.
   * Carry-over fixes from REVIEW_DIRECT_OPUSB that are still unapplied at `daa9aac62`:
     * "Not simultaneous in the banks" holds for §§1–5 only;
     * "concentrated case" should read "banks outcome";
     * the R-name clash between §3 and §6;
     * `Z^−900` should be `Z^−500` or o(1) in (10).
3. **§7, "admissibility" paragraph and the §0 Result line.** State that the diffuse-branch sentence is unchecked here, or
   justify it with an exact CUT §§3–4 pointer. Phrase §7's claim as "in the banks outcome of the modified destination,
   with no claim that it occurs".
4. **§0.** Add a separate "Result §7" line instead of appending §7 to "Result §6".
5. **§7 Claim.** Define "no bridge" as "(8) misses −1 at every μ₀-supported B". Say that §7's P is a fresh draw passing
   the .95 tests. If §6's full-unit (9) and §7 are both wanted for the same P, require both the §6.1 and §7 tests in one
   draw; the union bound still works.
6. **§7 last paragraph (optional).** Note that under (11) TENSOR §9 forces `f|d_*` for non-exceptional `f|B`. The
   `f∤d_*` case then arises only when `f∤B`.
7. **§0 Review.** Update it from "none" to cite REVIEW_DIRECT_OPUS, OPUSB and this file. Note that §7 relies on TENSOR §9
   at `4fa180a40`, which is reviewed (REVIEW_TENSOR_OPUSC, ACCEPT-WITH-FIXES).

## 5. Triage

**NULL.** This is a conditional bridge in the banks outcome that removes §6's conditioning for the −1 target. It does not
change the open alternative, which is high multiplicity. For WAVES, merge it with the §6/TENSOR §8–9 line: the root cause
is the same, low-multiplicity earlier mass. STATUS delta none.
