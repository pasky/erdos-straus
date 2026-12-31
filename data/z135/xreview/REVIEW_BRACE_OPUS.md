# Hostile cross-lab review: z135 BRACE (Opus 5.5)

Object: `notes/z135/BRACE.md` at `e8f791111` (diff `f5a0ead89..e8f791111` touches only this note; no scripts/data).
Author: Astra. Reviewer: Opus 5.5 (other lab). Internal only.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES; no major flaw found. Triage METHOD-CX is OK; STATUS delta none is OK.

## 1. What I checked line by line (by hand)

**§1 setup / exit.** The identities `R/Z = 4/p − 1/x` with `x=N, pN, Z` on X, Y, S hold. The exit formulas
`y=Z(1+w)/R, z=Z(1+1/w)/R` hold. For the converse, take `d=Ry−Z` and `dd'=Z²`. With `g=(d,Z)`, `a=d/g`, `b=Z/g` we get `a|g`, so `ab|Z`.
This silently needs `(R,Z)=1`. That holds on all three faces for `R<p` (on Y also for `R≥p`), but it should be said.

**Polarity.** Both reciprocity identities `(q/R)=(p/q)` (from `p≡−R` or `p≡−1/R mod q`) hold. So do `p²≡1 ⇒ p≡−1 (mod q)` and `q≡3 (4)`. The S payment by `w=p` at label `q≤N_X<p` holds. The "more generally" mutual-exclusion statement holds for `q<p`.

**Same-face descent.**
* `C|2N` follows from `B(w)|4N²` (checked prime by prime). So do `4D | R−S` and `S | κCjt`, and (a) holds with rational `λ=u/j` (`λS²=tS` integral).
* c<0 step: `P'=κBuQS−P` is the Vieta conjugate. `AP P'=BQ²−λS²<AP²`. It keeps `(S,P')=1` and parity.
* c>0 step: I verified the displayed identity `Ac²+BQ²=λSd=λKcQd+λd²` (`K=κABj`) by substitution.
* Invariants `d≡S (4)`, `(d,ABcQ)=1`, `4|κABcQ` are preserved. `c≠0` because `S≥3`, `(S,P)=1`.
* The descent is correct. It is **unconditional**: no failure hypothesis is used, and composite labels are allowed.

**Opposite-face descent.**
* `RS=1+κCj` holds, and so does (b).
* Positive `c` is impossible: `APc=a−BQ²<a<P`.
* The flips decrease `P+Q`, keep each coordinate `≡ ±` an original one mod `κj`, and keep `(AP,BQ)`.
* The terminal case gives `κj|C`, hence `j|D`. With `κ=4` it even gives `4j|D`. The terminal case also gives `B=Q=1`, `a=1`.
* `G,U,V,m`: I checked `4GU²+1=RS`, `4GUV=pS+1`, `S|U+V` (using `4GU(U+V)≡0`, `(4GU,S)=1`) and `GUm=(p+R)/4`.
* The sum of the three reciprocals is `4/p` (one denominator divisible by p, so the payment is Type I as claimed).
* The example `p=17,R=3,S=7,w=20 → 5,510,30` is correct.
* The converse holds: residual `H/(N_XN_Y)`, `N_Y=SN_X−H`, `(H,S)=1`, so `H|N_X²,N_Y²`, and `4H` is an enlarged word with `F=RS`.

**"In particular" (unenlarged words at most once over prime labels).** The same-label case uses `(AB/R)=−1` and the identity `(q/R)=(q/p)`. The 2 case needs `R≡7 (8)`. Polarity then excludes it. Correct.

**F1 remark.** Coprime odd squares give `(G/S)=+1` against `4GU²≡−1`. This matches VEER §4.

**§3 incidence.**
* Substituting (2) gives `(−1)^f g^{2f+Σc} ∏q_i^{d_i−(Bc)_i}`. So (3) is sufficient, and it is exact given §5.
* Veto: `(Bᵀd)_j = s c_j + 2 > h`.
* Repair: two lines through a point.
* (4) follows from (3) applied to `r²/M`. Cauchy gives `Σ(E|z|)²+Σ(E|y|)² ≥ (1+h²)/n`, attained by the uniform law on the n integral roots. The pooled sums `h²/(nt)+1/(n|𝓡|)` hold.
* VEER (8) for prime R has threshold `1/s=1`, and `(h²+1)/n>1` holds.

**§4 programming.**
* `v_q=1` on the designated face and `q∤` the other face (needs `x_q≠±1`).
* `R≡1 mod q²` elsewhere gives `x_q+1≢0`.
* `(M/R)=(−R/M)=(x_M/M)=−1`, so g exists.
* Odd N: `p≡1 (8)`, `R≡3 (8)`. No prime `≤w` divides N, and w is the least nonresidue.
* ★: `4·1·((p+1)/w)·((w+1)/4)−1−(p+1)/w=p`.
* Private primes `≥T⁶` cannot divide two budgets.
* The modulus sizes are as stated: `log ≈ s⁸ ≪ log T = s¹⁰`, and (5).
* `(F,A)=1` holds by the listed avoidances.
* Overlap: X and Y meet under the **same** condition `(y−y')/(x−x')∈𝒜`. This has probability `(1−1/t)n/t→1` since `t∼n`. Each q lies in `t` cells.

**§5 genericity.**
* (6) follows from `N≡x^δ/4 (mod L)`. I re-derived the exponent bookkeeping of (7): the q exponent `(h−1)k` and the g exponent `−(n+2)k` are right.
* Height `exp(O(s⁷))<T`, so the squared congruence is a rational equality. That forces `m=0`, then `k=0` (oddness), then `e=b=0`, `d=Bc`, trivial F-part, and finally `f=±1`, `Σc=−2f`.
* At labels in 𝒬, (8) has height `exp(O(s³))<U`.
* Counting: there are `exp(O(s³))` tests, each with `O(L)` bad pairs, out of `φ(L−1)²` pairs.
* S face: the primes of `(L+1)/4` are all residues mod L (`L≡3 (8)`), and only `L^{o(1)}` x values are bad.

**§6 sieve.**
* `D₀≤F^{4/5}`. Rounding is absorbed since `AD₀≤Y^{.81+o(1)}`.
* There are at most 4 residues for `a_i`, with harmonic weight `1/H+(log Y)/L`.
* The prefactor is `e^{O(s²)}` against `e^{−s³}`, so the discarded fraction is `o(1)`.
* Words of pattern (3) have `a_i=1` for `i≠0`, so they are never discarded. The argument covers every doubled word: either all non-eliminated groups are `≤H` (handled by §5) or p is discarded.

## 2. Independent replays (uv, `ulimit -v 1e6`, `timeout 45`, `mktemp -d` scratch, one process each, all <10 s)
1. **Countertest at 649321.** I extracted and ran the inline script: it gives sizes `39,14,9; 8,48,18` and all assertions pass.
   I also checked the following:
   * `p≡1 (840)` and `S=79·77`;
   * `17·191` divides `N_X(79)` and `N_Y(6083)`;
   * `F=36498=6S`, with `RS∤F`;
   * `17·191² | N²` on both faces;
   * `4·4·6835·6−4−6835=p`.

   So the countertest is now **independently replayed**, with the same divisor-residue method but my own reading of its equivalence.
2. **Reduced descent statements.** I checked all coprime squarefree `A,B<40` and all `P,Q<40` with `(AP²,BQ²)=1`: 291,733 words in total.
   * Same face: no two labels `R>S`, `≡3 (4)`, dividing F, coprime to 4C, with `4D|R−S`. **0 hits.**
   * Opposite faces: there are 1,348 coprime pairs with `RS|F` and `RS≡1 (4D)`. **All** have `F=RS` and `κj|C`.
3. **§3 incidence on PG(2,2) and PG(2,3).**
   * PG(2,2): I enumerated all `c∈[−2,2]^7` with `Σc=±2`. There are 658 doubled patterns.
   * PG(2,3): I enumerated all `c∈[−1,1]^13`. There are 49,400 patterns.
   * In both, **no** pattern avoids a point exponent of size 2, and the repair set is all n points.

## 3. Required fixes (by location)
1. **§0 Label**: change "§§2–6 PROVED relative to Dirichlet GRH" to "**CONDITIONAL on GRH** (Dirichlet L-functions) plus …". GRH is a hypothesis, not a published theorem, and AGENTS labels reserve "PROVED rel." for theorems. Keep §1 as PROVED elementary.
2. **§0 Label, countertest**: replace "no independent replay yet" with a pointer to this replay (§2 item 1).
3. **§1 Exit converse**: state `(R,Z)=1` (automatic for `R<p` on all faces; on Y for every R).
4. **§1 Theorem**: say explicitly that the same-face statement and the descent need no failure hypothesis and allow composite labels. Only the "in particular" uses failure, polarity and prime labels.
5. **Notation (form)**: several symbols are overloaded across sections. Disambiguate at least the §1 symbols versus the §§4–6 symbols:
   * `B`: cost, squarefree part, incidence matrix, ★ parameter;
   * `S`: face, second label;
   * `Y`: face, size;
   * `H`: `exp(s³)` and `(RS−1)/4`;
   * `D`: `C/(C,2)` and `Z/M`;
   * `F`: `AP²+BQ²` and `N/P`;
   * `u`: quotient, private primes `u_j`, ★;
   * `U`: `exp(s⁴)` and `U=j`.
6. **§0 Result**: define "hard" as `p≡1 mod 840`, as constructed.

Optional:
* The §2 sentence "no pooled version of VEER (8) … fixed positive lower bound" is a comparison statement. Say what the pooled `d_l` is (1), or mark it Assessment.
* GRH may be removable with Linnik/Gallagher-type lower bounds, but this is not needed.

## 4. Coverage and what was NOT checked
* Checked: every main deduction of §§1–6 by hand, at the level of orders of magnitude for the constants in §§4–6, plus replays 1–3.
* Not checked:
  * the SS8 Lemma 2.3 "supplements" claim;
  * VEER (8) itself (relied on the prior VEER review);
  * the z84 GRH literature report;
  * the ANCHOR comparison in the Gap paragraph;
  * priority;
  * any end-to-end instance of §§2–6 (the scales `exp(s¹⁰)` make it infeasible);
  * explicit constants in the `O(·)` bounds.
* No cross-face claim was found beyond X/Y. S-face collisions and noncoprime X/Y pairs are correctly left unclaimed, and the 649321 countertest shows that the coprimality hypothesis (more precisely `RS|F`) is needed.

**Triage:** METHOD-CX. One FRONTIER §6 line, merged with the VEER/ANCHOR pooling dead end. The §1 descent lemma is a scoped prescribed-p tool. STATUS delta: none.
