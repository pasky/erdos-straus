# Hostile cross-lab review (Opus 5.5) of z136 SQUARE — `notes/z136/SQUARE.md` at `8d0be388c`

Reviewed: `git show 8d0be388c:notes/z136/SQUARE.md`, which has §§0–4 only. The diff `fe0055107..8d0be388c` touches only this note
(138 lines; commits `8d416a5bc`, `8d0be388c`) and has no scripts or data. Author: Astra. Context read: RECUR §§0–4 (z135),
OPPOSITE §§0–1 (z134), SCARCITY §2 (the `p≡−3 mod 44` line).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording and scope only. I found no mathematical error in §§0–4. Nothing here is
claimed about ES (no CLAIMED proof). Triage **BARRIER-SCOPED** agreed, STATUS delta **none** agreed.

## 1. Line-by-line checks (by hand)

**§0 (static exit).**
* `w=pC/a′≡−1 (s)` holds because `4C≡1`. The reduced numerator·denominator of w divides pC: prime by prime,
  `ν(a′)≤2ν(C)` gives `ν(a′)−2min(ν(a′),ν(C))≤0`.
* The three denominators sum to `(1+s)/(pC)=4/p`, and they are integral because `gcd(a′,s)=1` (as `gcd(C,s)=1`).
* Converse: if p does not divide uv, then `u+v≤C+1<s`, so p is used. Orienting p upstairs gives `a′=Cv/u₁`, which divides C².
* The F1 reciprocity holds for every prime `r|C`, including `r=2` (then `s≡7 (8)`). This gives `(a/s)=−(p/s)`, so a hit
  forces `(p/s)=−1`.
* The repeated-q sentence imported from RECUR: I checked only the valuation `2+|2−l|≤ν_q(C)`. It follows from `ν_q(C)≥4` and
  `l≤ν_q(C)`. I did **not** check what "pays a repeated q" means as a solution structure. That is RECUR's claim, and RECUR's
  cross-lab review is still owed.

**§1 (cofactor retention, the main result).** Checked fully.
* Sufficiency (2): `4x−p=V+m′` and `4/p−1/x=1/(pGm′)+1/(pGV)`. Also `S′|S⇒m|m′|x`, and `S′≥7`.
* Necessity, set-up: `H<KS`. The identity `k=nm+V` holds. m and S are odd, and `m>X/T>W≥V`, so `n≥1`.
* Normalization: `gcd(n,S)=gcd(H,S)` since S is odd. Moving it leaves x, Sm and k unchanged. `(k,px)=1` holds via
  `gcd(4x−p,x)=gcd(p,x)`.
* (3) is re-derived. `AUjn<2H` holds. The branch `U=jV` forces `j=1`, then `n=1` and `V|H`, which is exactly (2) with
  `S′=S_norm|S_orig`. My bound `m≤2HV+4H²` agrees with the note's.
* (4) is re-derived via `Sk−np=4VH`. The case `j=0` gives `d=n` and `m=4nGV`, which is even, so it is impossible.
* The case `j<0` identity is re-derived, as are `m≤V(4H³+H)` and the `T²W` count.
* The case `j>0` identities `mr=Gv(nv+Vj)`, `rd=H(nv+Vj)` and the divisibility in (5) are re-derived. The size bound in (5)
  is re-derived from `Gvnj<4VH²` (strict).
* The split at Z balances: `W²T⁵/(XZ)=Z`. When `Z<1`, the leftover is O(1) per (H,V), which `T²W` absorbs. Summing over
  `TW` pairs (H,V) gives exactly (1).
* Exponents: at `T=W=X^{3/11}` the three terms are `X^{9/11}`, X and `X^{10/11}`. At `T=X^{3/7}` they are `X^{6/7}`, X and
  `X^{5/7}`. So the power saving with ε is correct.
* Guard: `m≥20V²H⁴` kills all three remainder branches.
* RECUR specialization: `n=E`, and `(s,E)=1` because a common prime would divide p. In RECUR's units at `δ<1/4`, the three
  terms of (1) are below p (δ<1/3, 3/11, 2/7).
* Side remark, not in the note: at a *prescribed* prime the guard holds for RECUR's sizes roughly when `δ<1/7`, since
  `p^{1−δ}>T^{6}`. The authors may wish to state this.

**§2 (divisor budget across wraps).**
* (6): t divides N in RECUR, and `N<10X`. The bound `m≤6X/s+O(1)` is loose but true.
* The exponent arithmetic in (8) and Markov is right: `λβ=1+2^{8/3}+5ε/3` leaves `X L^{−1−5ε/3+o(1)}` bad pairs, which is
  `o(π(X))`.
* Both inner sums in (8) are right. BT is applied modulo sd over the range sM, and `log(M/d)≍log M` because `d≤M^{.1}`.
* The Rankin truncation is right: `σ=Av/(2log D)` gives `D^{−θσ}=log^{−θA/2}D`, the Euler product is `exp(O(v))`, and the
  large-prime part is `log^{o(1)}`.
* The `ω(N)≥cL/w` count is right: `X(w+O(1))^k/k!` with `k=cL/w` is `X^{1−c+o(1)}`. Each N gives `X^{o(1)}` choices
  (p,s,a).
* The SCARCITY example: `p≡8 (11)` gives `a=9=C²` at `s=11`, and 8 is a non-residue mod 11, consistent with F1.

**§3 (small primes).**
* (9): I first suspected a failure but it holds, because `log log y=log w+O(1)`, not w. The large primes cost
  `exp(O(Z log w))` and the small primes `exp(O(Zλlogλ))`. Both are `exp(o(w))=L^{o(1)}` since `Z=w^{(1−ρ)a₀}`, `(1−ρ)a₀<1`.
* D₀ removal: Rankin at `1/log y` gives `exp(−w³/K₀+O(log w))`, which is `≪L^{−B}`.
* Shiu applies to `τ(C²)` on `4C≡1 (d)`, `d≤S^{.01}`. Passing from φ to the identity in (9) costs only `O(w)`.
* Hölder handles the small-S dyads: `log(S)^{O(1)}=exp(O(log w))`.
* The dyad bookkeeping holds: `Σ1/log M=O(w)`, plus `O(w⁴)` small dyads.
* Markov with `(1−ρ)(3+ε)>3` is right.

**§4 (three-prime family).**
* (11) covers RECUR §2's choice at fixed δ. RECUR has `t∈[6T,24T]`, `r_i∈(jX′,(j+1)X′]`, P's primes in `[L^B,2L^B]`
  (so `K₀>B`), and `U≥T^{(1−α/8)/3}`.
* Counting:
  * There are `≤τ(C²)` values of a.
  * BT modulo t gives `(X/T)L^{−1+o(1)}`.
  * In (12), `b|C` fixes `r₃ mod 4b` with `b≤X^θ≤U^{1/2}`, so `log(U/b)≍L`.
  * The Cauchy bookkeeping for exceptions is right (`log S≍L` since `s≥r₁r₂r₃`).
  * `ΣP τ(P)/P≪log²y`.
* Varying T: the nonfirst-representative identity `a−j=Gl(l−4jv)` holds, and so do the negative and zero cases, with
  `a=Gh²+j(4Ghv+1)`. The count is `Ghjv≤SX^{−η}`. For a first payment, `u|C` and e has `O_η(1)` choices, so `τ(C)` turns
  `L^{−3+2}` into `L^{−3+1}`.
* RECUR fits the extra hypotheses: `a≤6T^{1−α}` and `s≥6T^{1−α/8}`, so `a≤sX^{−7αδ/8}`; and `a=(qh)²e`.

## 2. Replays (mktemp scratch `/tmp/sqrev.bMD1GY`, uv, `ulimit -v 1000000`, each run ≤2 s, one process)

| check | range | result |
|---|---|---|
| §1 finite guard plus sufficiency: exact test `∃u,v|px` coprime with `k|u+v` | all primes 3–6000; S odd ≤15, V even ≤12, K=2 | 61,685 tested x; 986 paid; 331 of form (2); 655 non-(2) payments, **all** with `m_norm≤20V²H_norm⁴` (max ratio `m/(V²H⁴)=8.44`, p=401); no form-(2) x failed to pay |
| same, at the guard scale | primes 20000–60000; S≤9, V≤8, K=3 | 218,490 tested; 635 paid; 631 of form (2); 4 exceptions, all inside the guard (max ratio 0.70) |
| §0 static exit ⇔ a′ criterion, and F1 | p≡1 (8), p<3000, every s≡3 (4) below p | 36,292 pairs; 1,420 hits; 0 mismatches; 0 hits with `(p/s)≠−1` |
| §4 nonfirst-representative identity | s≡3 (4) <1200, every `a′|C²` with `a′∉{a,a(s+1)}` | 1,301 cases; 0 violations of `h>0`, `a=Gh²+j(4Ghv+1)`, `Ghjv≤a/4` |

The small-scale exceptions show that the exceptional set in (1) is real and that the guard really is needed. They do not test
the asymptotic counts.

## 3. Required fixes (by location)

1. **§0 Result line.** The phrase "forces a simple static class" is imprecise. §1's conclusion (2) is a Type II payment at the
   slot x. It *implies* a static payment at the label S′ but is not the §0 class at slot pC. Write "forces the explicit Type
   II family (2)".
2. **§1, last paragraph, "first representative V/4".** This is literally true only when `4|V`. §1 assumes only that V is even.
   For `V≡2 (4)` a static payment at S′ still exists via `a′=VC′=GV²|C′²`, but V/4 is not an integer. Restrict to `4|V`
   (as at RECUR) or say "a representative ≡V·4⁻¹ (mod S′)". Also note that §0's class uses `p≡1 (8)`, which §1 does not
   assume.
3. **§2, "Even for a freely chosen new N".** This overreaches as written. (7) applies only to N of the form (6) at a
   statically paid label with a the least positive representative. Say so.
4. **§2/(7), "almost every prime".** State the quantitative exceptional bound the proof gives: `≪X L^{−1−c(ε)}` primes for
   the first bound, and `X L^{2−(1−ρ)(3+ε)+o(1)}` for the second.
5. **Notation.** X is both the dyad scale and RECUR's slot "X" ("At that projected X", "Keeping the large cofactor at X").
   Rename one of them, for example "slot x_R".
6. **§4, "all signs".** This is undefined in SQUARE. Specify that it means the quadratic symbols of the r_i (and P) at p.
7. **§0 repeated-q sentence.** Mark it as imported from RECUR §0, whose cross-lab review is owed, or prove it. SQUARE's own
   theorems do not depend on it.
8. **Review line.** Point to this file.

Optional:
* At a prescribed prime the §1 guard covers RECUR's projection for `δ<1/7` roughly. Say whether that gives a pointwise
  `E=1` necessity there.
* Merge the §1 FRONTIER §6 line with OPPOSITE's cofactor line, which has the same root cause and the same form of (2).

## 4. Scope and labels

* The label "PROVED §1 relative to the divisor bound" is correct.
* §§2–4 are PROVED relative to Mertens, BT and Shiu. I verified how each is used and that its hypotheses hold, but not proofs
  of the imported theorems. "PNT in fixed progressions" is needed only for the Dirichlet-density remark.
* The scope is correct: all of these are upper bounds on the reach of a method plus a finite guard. None is an ES supply.
  F1–F4 are consistent; no divisibility by 8 or scaled-solution claims are made.

## 5. Not checked

* RECUR's analytic supply (§§1–2, GRH, van der Corput) and its "repeated-q" payment semantics.
* OPPOSITE §§2–5.
* Novelty and priority against the literature.
* Whether the exponents in (7) are sharp (the note does not claim they are).
* Full proofs of the Shiu, BT and Rankin truncation lemmas; I checked only their applicability and the exponents.
* No numerical test of (7), (10) or (12): they are asymptotic and not feasible at this scale.
