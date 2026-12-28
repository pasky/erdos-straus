# Opus hostile review: `notes/z122/RESCUE.md` at `c770876b9`

Reviewer: Claude Opus (side-agent z122-rrescue), cross-lab review of Astra work. Read via `git show c770876b9:notes/z122/RESCUE.md`.
The lane commit contains only the note: no scripts and no data. Range `b417d43b5..c770876b9`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical flaw in §§1–5, and there is no CLAIMED proof of ES. The fixes concern labels, scope and wording (§3 below).
**Triage:** I agree with BARRIER-SCOPED (defect resets) and STATUS delta none. It belongs in the single REM/PIVOT reset line of FRONTIER §6, merged with REM §7. It does not need a line of its own.

## 1. What I checked, line by line (by hand)

* **(1)**: `t, q=(p+4sw)/d, Q=(pv+W)/s, qQ=bp+r, p+dr=4wW`. I also checked `qu−pt=w`, so the REM and ESCAPE letters agree with F=d.
* **Projection bullets.**
  * Activation `p>16·max(w,r)²` follows from `w≤2p^.49, r<3w`.
  * v is minimal and REM (3) is at its floor: J₀=w and r<3w<4w.
  * `(w,t)=1 ⇔ (w,u)=1` follows from `(d,u)=1`.
  * `B/A≫p^{1.019}`.
  * The **(15) size obstruction** holds: `m≥4B−A`, then `n<p` and `B | gn+A ≤ Ap < B`.
  * The II direct cut holds: `n+r≡0 mod b` with `n+r<b`.
  * The I direct cut holds: `h=4rzn−p`, `h≪sd²`, `r|p+h`, and then `4w | p+dr`. This gives `p^{3ε+o(1)}` lost w.
* **§2 static denominator.** A completion is forced to be Type II: three multiples of p are impossible, and none of uv, st or Q is divisible by p. Prop 1.7 of ET then gives `p^{.4+o(1)}`. Injectivity of w↦q is trivial (q is linear in w). For w↦Q, v is distinct because the jump of f is ≫p^.02.
* **§2 direct denominator.**
  * X_q, Type II: `Δ=hq−X_q=sw`, `a≤J≪d`, `Δ≡aJ mod q`, and this is excluded by `d²=o(Δ), Δ=o(q)`.
  * X_q, Type I: G | X², (4), q | G+4Δ², `q(4hΔ−M)=4XΔ−G`, `G | (4hΔ−M)²`. The square is nonzero (otherwise Δ≪d) and smaller than G.
  * **Reuse** case (`X=hq`): `N=4h−d≥1` (d odd; N<0 needs 16hsw>p), `Δ=4hsw`, `NaJ≪d³`, M≪d⁴, square ≪d⁴s²Z² < G≫p/d³. All correct.
  * X_Q, Type II: excluded by `Q>X_Q+1`.
  * X_Q, Type I: I checked `k−p²/Q=4G/Q≤1+o(1)` and the exact formula for `4sdw−p²/Q`. Since k≡3 mod 4, k would have to lie in {4sdw, 4sdw+1}, which is impossible. Correct.
* **§2 inverse denominator, (5).** I checked the derivations of k, `4Dac=p+k`, `4Dc²(kj−1)=(p+k)²`, `k | p²+4Dc²` and k≤p.
  * j=Q: `Dc²k≪p^{.49+2ε}` gives `p^{.25+o(1)}`.
  * j=q: the three ranges give at most `p^{.47+ε+o(1)}`. The identity `I=c[(4sw−k)k−d]/(p+k)` holds, `|I|≪p^.14`, and `(4Dc²−d)a=cp−I` leaves divisor-many choices.
  * The total §2 loss is O(p^.48), below the supply `Z/(d log²p)`.
* **§3.**
  * `χ(q)=χ(ds)χ(w)`, and the sign is a translated character on the index.
  * The second-derivative sizes and the normalised savings (≈p^{−.235}, p^{−.255}) check out. The Taylor error is ≈p^{−.089}.
  * The block length p^.29 matches the hypothesis of UNWIND §12.2. The main term of (6) is `1/(8m)`.
  * The class choice at l gives `l|r, l∤b`. The inclusion–exclusion over e|u is sound, with tail `τ(u)p^{−.000009}`.
  * Summing all l−3 classes gives `≫Z/(d log p log log p)`.
* **§4 lemma.**
  * **2,3-adic bookkeeping.** All entries of (7) are units at 2 and 3, `3∥r`, `3∤b`, and exactly one v-lift mod 9 is bad.
  * **Small-prime local densities.** At most 3 w-classes and 3+1 v-classes are lost, and something survives at 5.
  * **(6)-error sum.** `Σ n²·(Z/dn)p^{−.00013}≪(Z/d)p^{−.00011}`.
  * **Large-prime splits.**
    * Raw r-count losing d, hence the split at p^.04.
    * The l-index-class split, with `λ≍|h|pdl/Z³` and normalised error ≤p^{−.15}.
    * The v-range `p^.51/d` above p^.04.
  * **Count.** `Z/log⁹p`.
* **§4 application.**
  * The 4-term identity holds with G=(R−1)/4, as does `wW=su+G(4su−p)`, and the coordinates are polynomially bounded.
  * Hu Thm 1.1 with k=3 and k=4 (`F_k(N)≪N^ε`, N=pG≤p^{1+δ/2}, as audited in HU §1) gives `p^{δ/2+o(1)}` primes, which is within the lemma's p^δ.
  * The consequences hold, under the condition: no REM (1) reset at a divisor m>1 of qQ reaches defect ≤p^{δ/2} (m shares a prime with q or Q), and the labels d, rd, 4va−1, 4ta−1 behave as stated.
* **§5.** From SHORTCORE (19a) I checked `4ABm | S(p+m)` and `(S,4AB)=1`. The case p|m gives `M≡−1 mod 4AB`, which is excluded by (15). The case p∤m gives `m≡−p mod 4AB`.
  * (8) gives a genuine Type I triple.
  * The count for g≤p^.15 is `p^{.45+3ε+o(1)}`.

## 2. Independent replay (exact arithmetic; uv, ulimit 2 GB, one process)

Script `data/z122/xreview/rescue_shadow.py` and output `rescue_shadow.out` are left **uncommitted** in worktree `/home/pasky/projects/math/erdos-straus-claude-agent-worktree-0061` (the task allowed committing only this review).

* **(A1)** 316 079 small sites (p≈10⁵, p≡1 mod 24, d∈{3,7,11,19}, all s≤40 dividing X_d): (1), Δ=sw, the `4sdw−p²/Q` formula, the REM 4-term identity and wW. **0 failures.**
* **(A2)** (5) and the I identity on all actual pY_q pivots that occur (5 instances): 0 failures.
* **(A3)** (8) on 40 instances: 0 failures.
* **(B)** §4's 2,3-adic claims on 6 690 random sites: 0 failures.
* **(C) Shadow (EVIDENCE only, not the theorem's regime).** At p=10000000033, d=3 or 7, s=1, I ran every pivot test (via the opposite-divisor criterion) at q and Q, and both direct cuts on all divisors of qQ.
  * On 60 + 13 signed sites with A>1 and **Z=p^.33**, no test passes.
  * At **Z=p^.49** (60 sites) nothing passes either. At this size, however, the (15) size margin and the X_Q margin fail at **every** site, so these sites verify nothing; they only confirm that the regime is asymptotic.

## 3. Required fixes (by location)

1. **§0 Label (CONDITIONAL clause).** Name the actual hypothesis as `notes/z108/HU.md` does: "CONDITIONAL on OAI26 Thm A (K=Q, r=1; Lean statement replayed, unrefereed) via Hu Thm 1.1 at k=3,4". Note too that the campaign's quoted STATUS clause covers only f₃. k=4 lies within Hu Thm 1.1 as audited, but HU did not replay it.
2. **§0 Scope / §1: numerical vacuity is not stated.** Add: d≡3 mod 4 with d≤2p^ε and ε=10⁻⁶ needs p≳1.5^{10⁶}. Even for the margins alone, the X_Q margin `s(4sw+dr)/v≍Z²/p` (p^{−.02}) needs p beyond about 10⁷⁷ at d=3 (it fails at every site of the replay at p≈10¹⁰, Z=p^.49). No onset is given. This mirrors REM §2's disclaimer.
3. **§0 Result and §1 second bullet: the size triviality of the (15) failure.** The failure is automatic for **any** site with b/r>p+1, so it carries no arithmetic content. Say so in §0 rather than listing "no (15)" alongside the forced features. The note already says it in §1 ("size obstruction for the whole reduced inventory"), but the headline overstates it.
4. **§0 Result: wording.**
   * "large primes of all the site variables" → "all primes of the nine numbers (7)". u, w, W and r themselves keep the factors 3, 2, 2 and 3.
   * "all sufficiently low defects" → "every entry of every positive site of defect ≤p^{δ/2}".
5. **Notation.**
   * The note's (2) (the pivots) collides with "tests (2) of ESCAPE" in the same bullet and in §2's first line ("passing any test (2)"); disambiguate.
   * Write "REM (15)".
   * The letters h, Δ, G, M, I, A, B are each reused with different meanings; add a one-line notation warning.
6. **§1, "Basic size".** Distinctness of q is trivial (q is linear in w). The derivative argument is what proves distinctness of v, and hence of Q; reword.
7. **§4 proof: the order of constants.** State explicitly that ζ is small in terms of ε. The d-sieve's level p^{ε/2} needs `(ε/2)/ζ` large, and δ=ζ/4 must keep `p^{δ−ζ+ε}` negligible. Also drop or explain the vacuous parenthetical "(if l|d then l∤w)": d already avoids every forbidden prime.
8. **§0 Review line.** Update it to cite this review.

## 4. Coverage and what I did not check

* **Not independently verified:**
  * the UNWIND §12.2 short quadratic twist bound (I checked only that its hypotheses are met);
  * ET Prop 1.7 (`f_II(p)≪p^{2/5+o(1)}`), taken as it is used across the campaign;
  * Hu and OAI26;
  * the fundamental-lemma constants of the dimension-2 and dimension-7 lower sieves (I checked dimension, level and error-sum exponents only);
  * REM §4's activation theorem and REM §7's invariant (used as cited, both previously Opus-reviewed);
  * full uniformity of the Erdős–Turán constants beyond exponent arithmetic.
* **Read only:** the "Gap" and next-lead paragraphs of §5, and the screens F1–F4, are commentary. I assessed them only for overclaiming and found none: ES is stated as open.
* **Replay limits:** the replay covers identities and a small-size shadow only. No asymptotic statement is testable.
