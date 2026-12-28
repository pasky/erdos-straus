# Hostile cross-model review: `notes/z123/COST.md` at `34d4884b9`

Reviewer: Opus 5.5 (Claude), side session `z123-rcost`. Author: Astra (GPT). Diff `d9d8e4c6e..34d4884b9` touches only
the note (78 lines). There are no scripts or data, so there is nothing to replay from the lane.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor: positioning, clarity and scope. I found no mathematical error. I
found no CLAIMED proof of ES and no major flaw.
**Triage: BARRIER-SCOPED (agree), plus a partial donor supply.** STATUS delta: none (agree). For FRONTIER the §3
obstruction should be **one §6 line merged with the existing fixed-menu/specialization lines** (z56 `Z56_FAMTRY.md`
Prop 2.2, z74 fixed polynomial menus, B1 Mordell–Schinzel instance). It shares their root cause, specialization to the
square class 1, so it should not get a new §3/§4 entry.

## 1. What was checked and how

| item | method | outcome |
|---|---|---|
| (1): `Ls=1+(L−1)h`, parity, `s<h` | by hand | ✓ |
| continuants K(2d,2,…,2)=h, K(first deleted)=L, K(last deleted)=s | by hand + script (L≤8, d≤6) | ✓ |
| (2)→ `pa+b≡0 (h)` and `pb′+a′≡0 (h)` in all three alternatives, lift to `2h` by parity | by hand (alt. 2, 3: multiply by L, invertible mod h since h≡1 mod L) | ✓ |
| (4): `H_p F = G H_p` exactly | independent exact script, L∈{2,4,6,8}, d≤6, primes p<4000 p≡1 (4), all three alternatives: 1732 instances | 0 failures |
| orientation of `U_a` | same script | `U_L=U`, `U_s=rev U` (with `d=1` both coincide) |
| "last two tests Fricke-symmetric, first need not" | same script | ✓ (alt. 1 with d≥2 never has `G=rev F`) |
| prefix/suffix sign claims below (4) (second column `ε(a,h)`, lower left `−εa′`, first row `ε(h,b′)`, lower left `−εb`, then `εpb′`, `εpa`) | exact script, 1335 checks | ✓ |
| (3) and its second inequality via `h=(p+1)/2` | by hand | ✓ (p≡5 (8) gives 1, p≡9 (16) gives 2) |
| ★ remark: `p=(4d−1)k−1` is (★) with `u=1` (`n=4uBC−u−B`) | by hand | ✓ |
| (5) for d≤39, **and at t=1 (d=1/2)** with real exponents `F=(½,1,1,1,1)`, `G=(4,½,1,1,1)` | exact script | ✓. This is a useful non-vacuity check of §3: the identity holds at t=1 with positive *non-integral* exponents, as the lemma predicts. |
| §2 no-internal-O argument (middle A-run of F has length 1 in both orientations) | by hand, from the verified tapes | ✓ |
| §2 no-internal-E argument (alt. 1 only, B-runs of F both 1) | by hand, rel. SWITCH §2 leg-end letters | ✓ (depends on `U_L=U`, see F2) |
| §2 loan: C of cost 2, `D=C^((r−1)/2)`, costs `<r`, sum `r+1` | checked against LOAN §2 hypotheses (read) | ✓; a direct corollary of LOAN §2 |
| §3 continuant sign identities `F₂₁=(−1)^k K(full)`, `F₁₂=(−1)^k K(interior)` | by hand for k=1 + script, 300 random rational lists (incl. zero/negative entries) | ✓ |
| (6) from `H_t F H_t⁻¹=[[F₂₂,F₂₁/t],[tF₁₂,F₁₁]]` | by hand | ✓ |
| continuity lemma (PD propagation) | line by line, by hand | ✓ (wording fix F3) |
| t=1 contradiction, free-group form and domination form | by hand: `H₁AH₁⁻¹=B⁻¹`, `H₁BH₁⁻¹=A⁻¹`; ⟨A,B⟩ free, no −I | ✓ |
| Consequence: rational→polynomial, `P(p)−P(1)∈ℤ` when denominators divide M and `M∣p−1`, identity polynomial in t, Dirichlet | by hand | ✓ |

Replay script: `/tmp/costrev/check.py`, `check2.py`, run with `uv run --offline --no-project`, `ulimit -v 2000000`,
`timeout 90`, one process, under 2 s. They are not committed, because the task permits only this file. Their content is
summarized in the table.

**Not checked:** I did not re-audit the upstream inputs: the EISEN §§6,8–10 realization and winding normalisation, the
SWITCH §2 portal lemma, LOAN §2 or SPLICE §1. I only checked that their stated hypotheses are met. I did not compute m or
r at any prime; no dual graph was built. I made no literature search beyond the repository's FRONTIER.

## 2. Substance, line by line

**§1 supply.** This is correct, and it is exactly EISEN §9 specialised to the explicit HJ list `U=(d,1,…,1)`.
* `h/L=[2d;2,…,2]` and `h/s=[2,…,2,2d]` have only even digits.
* `L·s≡1 (h)`, so `a′=a⁻¹`, `b′=b⁻¹` as EISEN §9 requires.
* The winding `L/2=(n+n′)/2` with `n=n′=L/2` agrees with EISEN (6).

I checked identity (4) directly, so it does not depend on EISEN §9's derivation. Only realisation as a directed based
return uses EISEN §10, which works for any γ∈C.

Every exponent in (4) is a positive multiple of 1 (a positive multiple of 2h divided by 2h), so all of them are ≥1.

Consistency with F1, which the note understates: odd winding occurs iff `L≡2 (4)` iff `h≡3 (4)`. In **all three**
alternatives the class of p mod h is then `−1`, `−L²` or `−L⁻²`, i.e. −1 times a square, so its Jacobi symbol is −1. The
note mentions only the first alternative.

**§2.**
* `m≤2` on p≡9 (16) is correct.
* "r>1 ⇒ m=2" is correct, since m=1 would be an odd return.
* The no-O-visit argument is complete. A split of F needs both pieces to start and end with A and to contain a B. F has
  two B-runs, so the cut must fall in the length-one middle A-run, which is impossible.
* The no-E-visit argument is correct for alternative 1 given SWITCH §2. An O→E leg ends with B on f, and an E→O leg
  starts with B, which forces a B-run of length ≥2.
* Loan paragraph: this is LOAN §2 applied verbatim. Its hypotheses are two nonempty directed returns, each of cost `<r`,
  with costs summing to `r+1`. Concatenating C with itself at O gives a directed return, and its tapes stay positive and
  normalized (the A-runs merge at the seam).
* "At least one negative letter survives" is correct, for this reason: `D P⁻¹ C` has winding 1. It is nontrivial, since
  winding 0 ≠ 1. If it reduced to a positive word it would be Type II (LOAN §2 "Two loans", SPLICE §1), contradicting
  r>1.
* The caveats in this paragraph are honest. The construction is not a shortening, and no disjoint second loan is
  claimed.

**§3 continuity lemma.** This is the real content of the note, and it is correct.
* The set of t where both continuant matrices are PD is open. It is also closed: at a limit point both matrices are PSD.
  The interior principal block of a PSD tridiagonal matrix with nonzero off-diagonals is PD, by the null-vector
  propagation argument. That argument needs `k,l≥1` so the interior is nonempty, and it works as written. Hence
  `F₁₂,G₁₂≠0`, so by (6) `G₂₁,F₂₁≠0` (here t>0 is used), so both full matrices are nonsingular, hence PD.
* PD gives positive diagonal entries, so every exponent is >0 on I.
* At t=1, integrality plus positivity gives exponents ≥1. Then `G=φ(F)` with `φ:A↦B⁻¹,B↦A⁻¹` is impossible between
  reduced words in the free group ⟨A,B⟩. In the domination form, a continuant with all digits ≥2 strictly exceeds its
  interior continuant, which needs exponents ≥1, not merely >0.
* Non-vacuity: (5) at t=1 gives positive non-integral exponents satisfying the identity. So the lemma is sharp in the
  sense that integrality is what fails, not positivity.

I stress-tested the lemma on the k=l=1 slice. There `v′=(4uvw−u−w)/t`, `u′=vw/v′`, `w′=vu/v′`. Any attempt to push an
exponent through 0 continuously makes `u′` or `w′` blow up. This matches the lemma and contradicts nothing.

**§3 Consequence.** This is correct.
* A rational function that is integral at infinitely many integers is a polynomial: the proper part tends to 0 but takes
  values in `(1/D)ℤ`.
* The identity `H_t F=G H_t` then holds identically in t.
* If every coefficient denominator divides M and `M∣p−1`, then `P(p)−P(1)=Σc_j(p^j−1)∈ℤ`. So one success at
  `p≡1 (M)` gives integral exponents at 1, and the lemma applies on `[1,p]`.
* The surviving templates actually fail at **every** prime `p≡1 (M)`. "Sufficiently large" is needed only for templates
  that pay at finitely many primes.
* The exclusions are honest: factor-dependent choices (which include §1 itself), unbounded menus, and nonpolynomial
  loops.

## 3. Required fixes, by location

* **F1 (§3, priority and positioning; required).** At winding one, the Consequence is, via EISEN §6's Type II
  equivalence, a word-geometry form of the Mordell–Schinzel obstruction already listed in FRONTIER B1. Class 1 mod M is a
  square class. It sits beside z56 `Z56_FAMTRY.md` Prop 2.2, the z74 fixed polynomial menu lines and z117 CAT4 §12.
  * Say so.
  * Say that the genuinely new ingredient is **positivity transport to t=1** (the continuity lemma). That is what lets the
    obstruction reach returns of every winding, including even ones, which carry no ES solution and to which
    Mordell–Schinzel does not apply.
  * Mark it "priority unchecked".
  * Change "This is unconditional even for…" so that it does not read as a new barrier class.
* **F2 (§1, below (4); required, clarity).** State the orientation explicitly: `U_L=U=(d,1,…,1)` and `U_s=rev U`. So
  alternative 1 is `F=(U,·)`, `G=(·,U)`; alternative 2 is `F=(rev U,·)`, `G=(·,U)`; alternative 3 is `F=(U,·)`,
  `G=(·,rev U)`. The §2 E-visit claim depends on this (alternative 1 has F B-runs `1,1` only because `U_L=U`). "Write
  `U_a` for the corresponding list" currently leaves it implicit.
* **F3 (§3 proof; minor).** Replace "At a first failure" with an explicit open/closed argument. I is an arbitrary
  interval around the starting point, so the PD set should be shown clopen in I. The content is already in the text.
* **F4 (§0 Scope; required, scope).** Scope currently covers only §§1–2. Add the §3 scope: a fixed finite menu, fixed run
  counts per template, exponents in ℚ(t) evaluated at t=p only. Divisor-dependent choices (as in §1), multi-parameter or
  growing menus, and nonpolynomial loops are not excluded. Move this from the last sentence of §3 into §0.
* **F5 (F1 screen row; minor).**
  * "The specialization obstruction is stronger than a parity obstruction here" is unclear. Rewrite it as: §3 obstructs
    at a square class (`p≡1 mod M`) for every winding parity, whereas the F1 character argument constrains only odd
    windings.
  * Also note that **all three** alternatives with `L≡2 (4)` (the odd-winding cases) lie in a Jacobi-(−1) class mod h,
    not just `h∣p+1`.
* **F6 (§2 loan; minor).** Say that this is a direct corollary of LOAN §2, which at `r=3,m=2` already allows two copies
  of one degree-two return. The new inputs are only the existence of the donor and the power trick `D=C^((r−1)/2)` for
  general r. In "contrary to minimality", say "contrary to r>1".
* **Optional.** Commit a small exact replay script for (4)/(5) and the sign claims, like the one used here, and cite it.
  The current label PROVED needs no CERTIFIED part, but a replay makes the orientation and sign assertions checkable.

## 4. Falsifiers and labels

* **F1 odd squares.** The even constructions apply algebraically at odd squares (e.g. n=9, h=5, L=4, d=1). That is
  harmless, because even cost gives no ES solution. Odd windings from (2) lie in nonsquare classes. ✓
* **F2 numerator 8.** No claim about it. ✓
* **F3 4545.** The algebra of §1 and the §3 lemma are not prime-specific. The realisation (EISEN §§8,10) and the portal
  lemma are. The note's row is correct.
* **F4 restricted.** No ★ or `II₁` claim. ✓
* **Label** PROVED rel. EISEN §§6,8–10, SWITCH §2, LOAN §§1–2 and Dirichlet: appropriate. §3 itself is elementary and
  needs only Dirichlet; the inputs serve only to interpret "positive paired return". m is correctly distinguished from r
  throughout. There is no ES, eventual-ES or pointwise-r claim.
