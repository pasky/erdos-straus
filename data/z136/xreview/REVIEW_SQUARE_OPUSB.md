# Hostile cross-lab review B (Opus 5.5) of z136 SQUARE — `notes/z136/SQUARE.md` at `7a1dec541`

Reviewed: `git show 7a1dec541:notes/z136/SQUARE.md` (249 lines, §§0–6). `git diff fe0055107..7a1dec541` touches only this
note (commits `8d416a5bc`, `8d0be388c`, `7a1dec541`); there are no lane scripts or data. Author: Astra. Compared against
`8d0be388c` §§0–4 and review A (`29a38324c:data/z136/xreview/REVIEW_SQUARE_OPUS.md`). Context read: HU §4 (Extension S),
the RECUR §0 header, the ALLOY §0 header, and the LIT_SCOUT §2 header (the campaign convention "PROVED rel. Lean-checked
Dirichlet GRH").

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §1, §1.1 or the §6 exit algebra. §§5–6 pass at the
level of a sketch audit. All fixes are form, scope and wording. **No CLAIMED proof**: the Gap paragraph is honest and ES
remains open. Triage: BARRIER-SCOPED for §§1–4, NULL for §§5–6. STATUS delta: none (agreed).

## 1. Strengthened §1, line by line (hand re-derivation)

**Set-up.**
* The three statements `k=nm+V`, `n≥1` (n=0 would make k=V even, but k is odd; n<0 would make k<0) and
  `gcd(n,S)=gcd(H,S)` all hold. Normalization leaves x, Sm and k unchanged.
* `(k,px)=1` holds. Normalized `H≤KT` and `m>X/T>W≥V`.

**Type II.** Unchanged from 8d0be388c and re-checked.
* `AUjn≤2H` holds.
* The nonzero branch of (3) gives `m≤max(2HV,4H²)`.
* The new absorption sentence is right: `X/T<m≪T(W+T)` gives `X≪T³W`, and that is exactly
  `T²W≪T^(7/2)W^(3/2)X^(−1/2)`. When X is larger the branch is empty.
* The zero branch gives `U=jV`, then `j=1`, `n=1`, `V|H`, which is (2). For this branch the ordering `U≤B` is not needed.

**Type I (new).**
* `R=(4Gd²+1)/k` is an integer. The reason: `p=4Gdv−k` gives `pd+v=v(4Gd²+1)−kd`, and `(v,k)=1`.
* `i=Rv−d` and `j=4Hd−nRv`.
* `Gdj=4GHd²−nRHm=H(Rk−1−nRm)=H(VR−1)`. Since `V≥2` and `R≥1`, **j>0 always**. This makes the old j=0 and j<0 branches of
  8d0be388c vacuous, which is a genuine simplification.
* `jk=4VHd−nv` re-derived.
* `rd=H(nv+Vj)` re-derived, using `4VHd−nvVR=Vj`. Then `mr=Gv(nv+Vj)` follows from `Gdv=Hm`.
* The new identity in (5) is right: `rRd=H(nRv+VRj)=H(4Hd−j+VRj)=d(4H²+Gj²)`.
* The bound in (5) is right: `Gv<4VH²/(nj)` gives `nGv²<16V²H⁴/(nGj²)` and `GvVj<4V²H²/n`.

**Finite guard.** `m>20V²H⁴`, with normalized H and m.
* It kills Type I, since r would be below 1.
* It kills the Type II remainder, since `max(2HV,4H²)<20V²H⁴`.
* It implies `m>V`, so `n≥1` is also guaranteed.
* The guard is therefore valid pointwise at a prescribed prime, for each x.

**RECUR pointwise clause.**
* `V,H≪p^δ` and `m≫p^(1−δ)` meet the guard iff `6δ<1−δ`, i.e. `δ<1/7`. Correct.
* Normalization only helps, since it lowers H and raises m.
* `n=E` and `(s,E)=1` hold.
* At `E=1`, the condition `4q²|H` is `16q²|s+1`.
* With `4|V`, the first representative at `S′` is `V/4`, since `S′≥4V−1>V/4`. Moreover `V/4|C′²=(GV)²`.

**The new count (1).** Fully re-derived.

*Case 1: `Gj²≤Z`.*
* r is a divisor of `4H²+Gj²`, which is independent of V. That is the key new idea.
* `Gj|4VH²−r` leaves `≤1+W·gcd(4H²,b)/b` values of V.
* The "1" term costs `T·#{Gj²≤Z}·X^o(1)=TZ·X^o(1)`.
* The W term:
  * `l|4H²` implies `B(l)|2H`, including at the prime 2, where `ν₂(2H)=1+ν₂(H)≥⌈ν₂(l)/2⌉`.
  * So `#{H≤KT}≤2KT/B(l)`.
  * `∑_{b≤Z}∑_{l|b}l/(bB(l))≪log Z·∑_l 1/B(l)`, and `B(fu²)=fu` gives `≪log³Z`.
  * The multiplicity of `b=Gj` is at most τ(b).
  * Total: `TW·X^o(1)`.

*Case 2: `Gj²>Z`.*
* The bound is `r≪(W²T⁴/Z+W²T²)·T/X=Z/W+W²T³/X`. I checked that `W²T⁵/(XZ)=Z/W` with `Z=W^(3/2)T^(5/2)X^(−1/2)`.
* The total over `TW` pairs (H,V) is `TZ+T⁴W³/X`.
* In both cases p is recovered from `(H,V,G,j,r,n,v)` through d, m and `S=4H−n`.

*Result.* `(1)=TW+T^(7/2)W^(3/2)/√X+T⁴W³/X` is correct.
* At `T=W=X^(2/7)` the three terms are `X^(4/7)`, `X^(13/14)` and `X`, so the threshold 2/7 comes from the last term.
* At `T=X^(3/7)`, `W=X^o(1)` they are `X^(3/7)`, `X` and `X^(5/7)`.
* Both stated savings are right. (Remark: "sufficiently small ε" is unnecessary; any fixed ε>0 works.)

**Sufficiency (2).** Re-checked, including `x<p`, which holds since `(S′+1)/(4S′)≤2/7`.

## 2. §1.1 (CONDITIONAL on HU Extension S), line by line

**Extension S as stated.** Extension S as stated in HU §4 covers ordered k-tuples of nonzero integers with any nonzero
numerator m over a fixed n and no vanishing nonempty subsum. The count is `≪_{k,ε}n^ε`, conditional on Hu Thm 2.1 (OAI26
Thm A, K=Q, r=1) and Hu's deduction of Thm 2.2. Repeated entries are allowed, so the "four identical terms" device (k=6)
is within the statement. SQUARE's dependency line matches HU's (including "priority not cleared"). No other claim in
SQUARE uses it.

**Type II identity.** `An/(HV)=1/(UjV)+1/(BjV)−1/(UB)` re-derived from `U+B=j(nm+V)` and `UB=mH/A`.
* The only possible vanishing subsums are `B=jV` and `U=jV`.
* `U=jV` is the (2) branch.
* `B=jV` is impossible outright: with `U≤B` it gives `U=jnm>jV`. So the swap is harmless.
* Pair products recover U, B and j, and factoring An recovers A, n, m and p. Correct.

**Type I identity.** `G/(VH²)=4/(uj)−1/(VHdj)−1/(Hdu)` with `u=nv` re-derived. The numerator is `jk−Vj=jnm`.
* Pair products recover d, j and u.
* Vanishing subsums need `l` copies with `1≤l≤3`; `l=4` is excluded because the total is positive.

**Degenerate cases.**
* *Second singleton* `j=lHd`: it gives `u(lGd²+1)=(4−l)VHd`, which is correct.
* *First singleton* `u=lVHd`: it gives `j(lGd²+1)=(4−l)Hd`, which is correct.
  * This case is in fact **impossible**: `Ru=4Hd−j` gives `j=Hd(4−lVR)`.
  * Since V is even and `VR=1+Gdj/H>1`, this forces `VR=2` and `l=1`.
  * Then `2GHd²=H`, a contradiction.
  * The note's divisor-count treatment is still a valid upper bound.
* *Combined case:* `Guj=(4−l)VH²` with d fixed by the sum. Correct.
* The result is `X^o(1)` per (H,V), hence `TW·X^o(1)`. Correct.

**Stale wording.** "Including the sign of j": §1 now proves j>0.

## 3. Review A's fixes (at 8d0be388c) in 7a1dec541

| A fix | status |
|---|---|
| 1. §0 Result "simple static class" | fixed ("explicit Type II family (2)") |
| 2. "first representative V/4" | fixed (restricted to `4|V`, `p≡1 (8)`) |
| 3. §2 "freely chosen new N" | fixed ("of form (6) at a paid s") |
| 4. quantitative exceptional bounds in (7) | fixed; I re-checked `X L^(−1−5ε/3+o(1))` and `X L^(2−(1−ρ)(3+ε)+o(1))` |
| 5. X/slot-x notation clash | fixed (section title; "projected slot x=mH") |
| 6. §4 "all signs" | fixed |
| 7. §0 repeated-q | partly: now cites ALLOY §1 (cross-lab reviewed) and gives the valuation `2+|2−l|`, which I re-checked. The semantics are still imported, not proved here. §6's "Two copies of 2 … cost 16m" also uses them |
| 8. Review line | fixed |
| optional: δ<1/7 pointwise | added and correct |

§§2–4 are otherwise unchanged except the `p≡1 (8)` restriction in (7), which is harmless.

## 4. §§5–6 (sketch-level audit; not covered by review A)

**§5.** The structure is sound:
* exponential failure per modulus beats the union over `b≤Y=2^((1−ε)J)`;
* the growth phase uses Markov at `2c/η`;
* the index-≤D characters give `Y·exp(o(J))2^(−n)→0`;
* the dense phase uses the `E` set argument, with a correct contradiction `3c²g/8<c²g`;
* the missing set contracts at rate `2c` per step;
* deletion is handled by the sublist union.

The GRH twist (by a nonprincipal character modulo `pbU`) is right. I did not check every constant.

**§6 exit algebra.** Hand-checked:
* the identity `4/p=1/(pC)+1/x₀+a/(pCx₀)` (it uses `x₀s−pC=a(4C−s)=a`);
* `D=E/gcd(E,C²)` (via `gcd(E,Cx₀)=gcd(E,mC²)`, `(m,E)=1`, 4|C, E odd);
* the bullet-1 payment `b|t+d⇒b|C`;
* the exact small part `b²` via Q's exponents;
* the lifts mod `(hj)³` that give (15);
* `h∥C`, `h∥x₀`, `j∥D`, `R=E(m+16)<p`, `64|s+E`.

**§6 supply.** Checked at sketch level:
* pool sizes;
* the A-class bookkeeping (E fixed mod `A/16`);
* the scale `F≥Z` (holds since `T≤p^(1/4)`);
* van der Corput / second-derivative bookkeeping;
* Erdős–Turán error versus main term (`A≤T^(.04α)`, `β>α+12γ`);
* the τ(t) multiplicity.

The iterated vdC "fixed fraction of the saving" was not written out by me.

**Substance concern (form-level).** The "Actual transfer at this p" paragraph overstates. The receiving rows exist for
*every* admissible `h′≤T^γ` coprime to PQU; the fact `h′|D` plays no role in the supply. The receiving row has a fresh,
uncontrolled `D′`. No state is carried between rows and there is no monotone quantity. The note concedes `D′<D` can fail,
but the heading and the §0 phrase "transferred" suggest an iteration that does not exist.

## 5. Replays (scratch `/tmp/sqrevB.eNHhLY` via mktemp -d; uv; `ulimit -v 1000000`; one process; each run ≤13 s)

| check | range | result |
|---|---|---|
| §1 every Type I solution: R integral, `i=Rv−d`, `j>0`, `Gdj=H(VR−1)`, (4), `r>0`, `mr`, `rd`, `rR=4H²+Gj²`, (5) bound, §1.1 Type I identity; every Type II: `AUjn≤2H`, (3), §1.1 Type II identity, nonzero branch `m≤2HV+4H²`, zero branch is (2); guard `m>20V²H⁴` never met by a non-(2) payment; form (2) ⇒ paid | primes 3–4000 (S≤15, V≤12, K=2); 20000–50000 (S≤9, V≤8, K=3); 3–1500 (S≤21, V≤24, K=2); `m>V` imposed (the §1 size hypothesis) | 225,563 slot tests, 2,721 paid; 2,120 Type I solutions, 37 Type II nonzero, 824 Type II zero; **0 violations**, 0 guard violations, 0 unpaid (2); max `m/(V²H⁴)` over non-(2) payments 8.44; first-singleton degeneracy 0 times (as proved above), second singleton 76 times |
| §6 exit: identity, `D=E/gcd(E,C²)`, `(m,E)=1` | `p≡1 (8)` <6000, `s≡15 (16)`, first representative `a≡4 (8)` (E odd) | 1,994 rows, 0 violations, 152 with D=1. (With E even the D formula fails, as expected: the note's E≡1 mod W is needed) |

Script hashes (sha256 prefix): `chk.py c2185b456ab7562a`, `s6.py d094ebc782a5fe6e`. Their logic is as described in the
table. They are not committed, per the instructions. The replays test the algebra and the guard, not the asymptotic counts.

## 6. Required fixes (by location)

1. **§0 format.**
   * Merge the two `Result:`/`Label:` lines and the `Extension:` line into the AGENTS §0 template, for example
     "Result (a) §§1–4 … (b) §§5–6 …".
   * Add a Scope sentence for §§5–6. It should say: these are prescribed-p rows only, at `p≡1 (8)`, relative to
     Lean-checked Dirichlet GRH. The residual D is uncontrolled. There is no ES supply at any p.
   * Give §§5–6 their own triage (NULL).
2. **§0 Result (b) and the §6 "Actual transfer at this p" heading.** Rephrase "transferred" as "re-imposed on fresh rows
   via (15)". State explicitly that the supply is independent of `h′|D`, that no state carries over, and that there is
   no iteration.
3. **§1.1.**
   * Delete "including the sign of j" (§1 proves j>0).
   * Optional: note that the first singleton case is impossible (`j=Hd(4−lVR)` forces `2Gd²=1`).
   * Say explicitly that Extension S counts ordered tuples with repeats (needed for the k=6 device).
4. **§5, "necessary upper cutoff (7)".** Write "almost-all upper cutoff (7)". (7) holds off an exceptional set, not at a
   prescribed p.
5. **§6, the "projection of RECUR remains real" paragraph.** Cite VEER §6/ALLOY §1 for the repeated-2 cost. Note that
   RECUR's cross-lab review is still owed, and that §6's own supply proof is independent of RECUR §2. The note says the
   latter; add it to the Label.
6. **Notation.** Rename in §5: E (set), H (subgroup), m (step count), W/U (reused from §1/§4). In §6: R (clashes with
   §1's R), the phase B in (17), and the shift j (clashes with (15)'s j).
7. **Review line.** Add this review B (`7a1dec541`, ACCEPT-WITH-FIXES; covers §1, §1.1, §0 delta, and §§5–6 at sketch
   level).

Optional:
* Drop "sufficiently small" in the §1 ε sentence.
* Merge the §1 FRONTIER §6 line with OPPOSITE's cofactor line (review A's suggestion stands).

## 7. Coverage and what was not checked

**Checked by hand:**
* §1 completely, including the new count (1);
* §1.1 completely, relative to Extension S as stated;
* the review-A fix ledger;
* the §6 exit algebra and (15)/(16).

**Checked at sketch level:** the §5 probabilistic combinatorics and the §6 analytic supply.

**Not checked:**
* the proofs of Extension S, Hu Thm 2.2/2.1 and OAI26;
* GRH and its Lean check;
* §§2–4 analytic estimates beyond the diff (relying on review A);
* the RECUR/ALLOY repeated-q semantics;
* full constants in the iterated van der Corput step;
* OPPOSITE's comparison claim (`T≤p^(1/5−ε)`).

No asymptotic count was tested numerically.
