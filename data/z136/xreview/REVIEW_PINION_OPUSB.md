# REVIEW — z136 PINION (commit 4db91b85e), independent hostile review B (Opus)

Target: `git show 4db91b85e:notes/z136/PINION.md`. The diff fe0055107..4db91b85e adds only that note plus two z135
xreview files. PINION ships no lane scripts or data, so the only inline code is the §2 Python replay.
Reviewer: Claude Opus (other lab than the Astra author). Mode: hostile, line by line on §§1–7, with independent replays.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions (§3 construction, §4 choices, §5
list, §6 ratio rigidity, §7 single-slot rigidity, asymptotic deletion). The fixes are about scope and wording.
**Triage: BARRIER-SCOPED / METHOD-CX** (one FRONTIER §6 line). STATUS delta: none. Agreed. No claim of an ES proof or
disproof, and none is implied.

## 1. What I checked, and how

### Replays (uv, `ulimit -v 2000000`, `timeout ≤60`, mktemp scratch; each run took under 1 s)
* **§2 inline script**, extracted verbatim and run: all asserts pass. It confirms that `(442,8489,970071986)` is the only
  sorted `8/3361` triple; that the three doubled slots (X R=175, Y R=687, X R=64551) have no (3) neutral word; that each
  has exactly one plus-overlap y (`y=1`, so no distinct roots); and that each has exactly two paid words ≡−1, namely the
  displayed one and its inverse. I also checked the script's logic. The Y, P and F digit lists implement (3), (3) with u
  and n swapped, and paid digits respectively. The `8/p` enumeration correctly uses the unreduced split
  `(Ry−Z)(Rz−Z)=Z²` and is exhaustive for the smallest x in `(p/8,3p/8]`.
* **§2 mixed-gcd example**: p=73369 is prime (trial division), U+V=71, Z=18360p, B(w)=204, C=90p. `w≡−1 (71)`.
  `r²≡s²≡−M (71)`. Both individual costs divide Z. The other two slots 449018280 and 19809630 are integral.
* **★ solubility in §4**: the identity `4/p=1/(km)+1/(pk)+1/(pkm)`, with `m=(p+1)/ℓ` and `k=(ℓ+1)/4`, follows from
  `ℓm=p+1`. I checked it by hand and numerically (p=4201, ℓ=11). So "soluble" is legitimate.
* **Toy instance of the §3 shape** (D=4, L=7, (a,b,c,d)=(11,19,13,41), b and d classes as §4 prescribes,
  `t≡1/D (n)`, p=36306035115881 prime). The script asserts (5), `pU+t=nV`, the `2/p` donor, the `4/p` triple and the X
  and Y row identities. At both rows it asserts `w≡−1`, `r/s=w`, `r²≡s²≡−M`, both individual costs dividing Z, price 2
  and the (1) slots. It also asserts `p≡−1/K (n)`, `R₀=2AVt−p=(pV+t)/U` and `R₀(nL−1)=Lp²+2p+n`. All pass. The toy
  shows the identities only. Its sizes are far from the asymptotic regime, so isolation is not tested there.

### By hand (all lines of these sections)
* **Rows and (1).** X/Y/S budgets give `4/p−1/x=R/Z`. Price one ⇔ `ab|Z` and `R|a+b`, using (R,Z)=1 and
  `(a+b,ab)=1`. The converse "reduced denominator of the second = price" is correct.
* **(3)** (§1): the per-prime cost `|j|+(|n+j|+|u|)/2` under the parity constraint, its minimum
  `ceil((|u|+|n|)/2)`, and the n=0, u odd exception `(|u|+3)/2`. The paid specialisation (only singletons need n≠0) and
  the price-two remark (z=2, |u|=3 ⇒ |n|=1) are correct. So is the plus-overlap swap, including the repeat cost
  `1+|2−|u||` and the existence condition `z+|u|≥3`. The `4/M` price-two condition `ν₂(M)=1−z` is also correct.
* **(4)**: `H≡1`, `|ν_q(H)|=z` at odd q (including p on X), the dyadic count `ceil((d−ν₂(C))/2)`, and the fact that
  ν₂(C) is the triple's common 2-valuation (exactly one of a, b, a+b is even). The S-row Jacobi argument and the
  `2T+1<R` variant are correct.
* **§2**: alternatives 1–3 and their converse, including the case split for z≥2 when u₂=0 (excluded because ν₂(C)≤1
  forces z≤1 there). "One low overrun": h=0 ⇒ k=0, h=1 fails by `|n|=z`, h≥2 ⇒ `w/H` pays. I checked each digit.
* **§3**: the identities in (5), the donor, the half-integrality of AVt/2 (A, V, t odd, U even), and both overlap rows.
  At n, `(pD)²≡1/U²≡−2A`. At L, b's class gives `D²a²/c²≡−1/b`, and `V≡−U` gives `s²≡` the same.
  `4D|U` funds both costs, and the word overruns the dyadic budget by exactly one 2. `4/w` funds a single root 2.
* **§4**:
  * L's classes give n≡23 (32), p≡9 (32), n≡−1 (3), n≡2 (q), n≡1 (L) (from the mod-L² lift), and p≡1 (840).
  * The least nonresidue is ℓ, by reciprocity.
  * t's classes are `−2U (L)`, `U (q<ℓ)`, `U/3 (ℓ)`, and the 3/6 (mod 9) choice gives `3∥pn+1`. Of the three values
    t≡0,3,6 mod 9 exactly one gives 9|pn+1, so one of 3 or 6 always works. The text's "3 or 6" means "the right one".
  * For all four tails I verified odd parity, coprimality to the step and the residues, including the use of (7):
    `V≡(L−K)/D` and `p+L≡(KL−1)/K` mod n.
  * (6): the free exponents `(i−2j+l, 2j+k−3l)` vanish only on the all-equal tuples. The bad-pair count is
    `O(L^{1.05+o(1)}) ≪ L²`.
* **§5, per row**:
  * X at L and Y at n: size arguments.
  * Y at L: (6), then the equality `(−1)^{j+h}2^{…}F=−1` and the valuation bound `E−1+log₂H₀<2E+1`.
  * X at n: the G-size dichotomy against `n/(2H₀)`, the substitution `A≡−1/(2U²)`, and the exponent bookkeeping
    `(2E+1)j+(3E/2)i+(E/2)h`. Only `j=0, i=±1, h=−i` survives, since `E−1+log₂H₀<3E/2`. The 3-part then forces
    `W=(pU/t)^i`.
  * S rows: all three cases, including `ν₂(4u²c)≤4+2ν₂(g)<3E/2+ν₂(g)`.
* **Asymptotic tail check (deletion)**:
  * The two non-largest groups have product `≤T^{2/3}≪P/Δ`, which holds even for the Y-at-n tail `T≍Pn`, since
    C≥1000B. So the "+1" term is absorbed.
  * The groups need not be coprime: their product still divides T.
  * Root classes `≤2^{ω(R′)+1}=L^{o(1)}`, even though n is composite.
  * The reciprocal sum is `L^{−.01}+log P/R′`.
  * The data count is `≤H₀³` (generous). The deleted total is `(P/Δ)L^{−.0097+o(1)}`, against the
    `(P/Δ)L^{−.002}` primes of (8). The margin is fine.
* **§6**: the three residual forms X_s/Y_s/S_s from reducing `(4r−ps)/(pr)`. I re-derived these: p∥r splits into S_s or
  Y_s according to whether `p|4r′−s`, and p²|r gives S_s. I also checked (10) (b|d_yZ, a|d_zZ, R|d_y(a+b)), `B(w)|gZ`
  with g≤H⁴, and the α, β, J setup. Then each case:
  * U/V on Y/S/X, including `U|sβ` impossible.
  * pU/t on X/S, using p≡−n mod Ut.
  * pV/t on S/X: the V-reduction `gL(psJ+βt)≡gU(β−α) (V)` via `pL≡−1` and `Lt≡U`, then α=β and
    `R=s(2AVt−p)`, giving the original half slot. (The Y_s subcase with R=sL forces s=1 by reducedness. This is
    harmless.)
* **§7**:
  * The gcd claims `gcd(R,pαN)|β` for all three base rows.
  * The table identities `Jp≡c` and `4αJN≡G`, and that the parenthesis `c_i a+Jb` is nonzero.
  * Both multipliers in (12) and every sign and size exclusion.
  * Half slot: i=0, then i=1 with b large, then (13). The divisibility `bk|gα(J−egn)(LJ−eg)` holds even without the
    factor A: multiply `bk|gαAVt` by `4AU²e²g²` and use `egp≡−J (bk)` with `4A²U²Vt=(p+n)(pL+1)`.
  * The p²-coefficient `JαL−egβ(nL−1)≢0 (L)`, the identities `b²k=gAtθ` and `j²kθ=e²gAU²t`, and the bound
    `gcd(θ,t)|(α−β)nU`, which forces α=β=1. Recovering b and a fixes the ratio pV/t.
* **Parameters**: δ=.00001/C gives H²≤H₀ and H⁶=o(U) (U≍L^{.001}). The labels L≈p^{1/C} and n≤p^{B/C} lie in
  `[p^δ,p^{1/10}]`, and n≠L because n≡1 (L) and n>L.

## 2. Challenges raised and how they resolved
1. *Could A share primes with a tail, for example a|V?* Nothing excludes it, but it is harmless. The non-tail occurrence
   stays in W₀ with digit in {−1,0,1} and the tail occurrence goes to a T group. Neither (6) nor the deletion needs
   coprimality.
2. *Does (2) force w≡−1?* No: `r²≡s²` only gives w²≡1. The neutral test presumes a word, w≡−1. Consistent, but see F4.
3. *Does the §3 neutral y lie in §2's family `H^h w^{2k}`?* It must not, otherwise "one low overrun" would make the slot
   pay, contradicting §5. It does not: at X, `y=pt/(2A)`. The two sections are consistent.
4. *Deletion "+1" terms and non-coprime groups*: handled, see §1.
5. *(8) unweighting and the exceptional zero*: these are imported from CROSSPAY §3 / H4 Lemma 7b. I did not re-derive
   them. The exponents used (Siegel with exponent .001/B, giving L^{−.001}; L^{−.002} after log P) are internally
   consistent.

## 3. Required fixes (by location)
* **F1 — §0 Scope line.** "not all donors there or arbitrary new labels" reads as contradicting §3 bullet 3 ("No bound
  on the new labels"). Reword it, for example: "it does not exclude other states at p that retain no slot and no ratio
  of the displayed triple up to height p^δ, nor other donors."
* **F2 — §0 Result.** "no different low-price triple" and "factors of power height" are undefined. Replace them with the
  exact scope of §3 bullets 2–3:
  * no other positive rational `4/p` triple with every reduced denominator ≤p^δ retains a slot or a pair ratio up to a
    factor of height ≤p^δ;
  * at the six faces there is no other word of price ≤p^{2δ}, including the `R|e(a+b)`, e≤p^{2δ} test.

  Also say that the primes are those surviving the §5 deletion (infinitely many, ineffective).
* **F3 — Label.** §1's sentence "Every `8/p` triple doubled to `4/p` gets such a plus repeat at 2 in some presentation"
  rests on ALLOY §2's presentation table, which I did not re-verify. Either mark §1 "rel. ALLOY §2" for that sentence or
  give the short derivation inline.
* **F4 — Define "word" at first use.** §0 uses "word w≡−1 mod R", but §1 says "Take any word w, not necessarily paid".
  State once that a word is a positive reduced rational ≡−1 mod R (or −1 mod R′ in the e-variant). §3 bullet 2 is then
  unambiguous.
* **F5 — Review field.** Update it to cite this review and the companion one.

## 4. Optional (form)
* **Notation clashes.**
  * `b′` (the 3-exponent in §5) sits next to the prime b.
  * a, b are reused as word legs in §§6–7 next to the primes a, b, c, d.
  * e is used as the dyadic exponent in §5 and as the multiplier in §3/§7.
  * J has different meanings in §6 and §7.

  Rename some of these, or add a one-line notation note.
* **F1 screen.** "At a coprime odd square" is opaque. Say which square (a quadratic-residue condition on p modulo the
  letters?) and what is kept intact.
* **§4.** Write "choose t≡3 or 6 (mod 9), whichever gives 3∥pn+1".
* **§7.** Add the one-line derivation of `bk|gα(J−egn)(LJ−eg)` (factor A unnecessary) given in §1 above.

## 5. Not checked
* The analytic prime-count lemma behind (8): G0/G1, Deuring–Heilbronn and the CROSSPAY §3 adaptation. I checked only
  the exponent bookkeeping, not the lemma.
* ALLOY §2's presentation table (see F3).
* The comparisons to HELIX, BRACE, COVER and POTENTIAL.
* The cited NUMERATOR §7, beyond the replay's own exhaustive `8/3361` enumeration.
* Lean: none.
* §5 isolation was not tested numerically at real asymptotic sizes, which is infeasible. Only hand verification.
