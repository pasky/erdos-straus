# Hostile cross-lab review: z128 DEFECT at `0d875105d` (Opus, reviewer B)

Object: `git show 0d875105d:notes/z128/DEFECT.md` (95 lines, the whole diff `752b47eba..0d875105d`; no scripts or data in
the diff). Author lab: GPT (Astra). Reviewer: Claude Opus. Scope: §§0–3 in full, with priority on §3.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every identity, gcd claim and sign claim in §§1–2 was
checked by hand and replayed exactly on random toy instances. §3's analytic chain closes with the stated exponents. The
required fixes are about scope and wording. Two statements in §0/§1 read stronger than what is proved: "A BANK root" and
"a strict decrease in r". There is also one citation that does not resolve in this tree. **Triage: NULL** (concur); no
STATUS delta and no FRONTIER entry. No CLAIMED proof, and no major flaw.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §1 hypotheses (1): `X` integral, `(Gd,k)=1`, root orientation | hand; replay | ✓ |
| §1 supplies: `(G/k)=(p/G)`, root existence at `k≡−p mod 4Gd`, χ(k)=−1 | hand (Jacobi reciprocity); 3000 random instances, composite G, d>1 | ✓ (0 bad) |
| §1 rich start: `F≤exp(.00002J)`, "at least half the G" | hand (PNT; toggle bijection) | ✓ |
| §2 q, C, t integrality; `kC=X+Gd²h²`, `kt=I+dh²`; identity (3) and its reduced numerator | hand; exact `Fraction` replay | ✓ |
| §2 `I′`, `k′=4GdhI′−p`, `X′`, `k′≡3 (4)`, root mod `k′`, `C′=Gdh`, identity (4), reduced numerator, exact credit `dh` | hand; replay | ✓ |
| §2 REM link: `q=4st−1`, `w=dh²`, the v window, `m∣Q`, `4mw<r≤8mw`, `r=qQ−4vtp`, `w′=dhb²`, `r′=4w′−m≡1 (4)`, `r′/r<b²/(mh)`, sizes `p^{.3+o(1)}`, `p>16max(w,r)²` | hand; replay (except asymptotic sizes) | ✓ |
| §2 signs: `χ(q)=χ(G)χ(k)=−1`, `(G/m)=1`, `χ(m)=−1`; consistency with REM (2) `χ(q)=−(w/r)` at both sites | hand; replay | ✓ |
| §2 as a REM §1 reset (`U=S=Gdh, T=1, W=V=w′, B=1, I=I′, 4z≡−p mod m`); REM (3) floor at `t′=1`; `b=1` variant `v′=G ⇒ r′=1` | hand; replay | ✓ |
| §2 BANK-floor remark (`Gku, Gu²=o(p)`) | hand vs BANK §8 | ✓ |
| §3 single-prime GRH bound `O(L^{−9})` with the twist ramified at p | hand (smooth explicit formula, `√Y log(pAGY)/Y`) | ✓ |
| §3 product equidistribution: `(L^{−9})^J=p^{−.045+o(1)}`, moduli `≤p^{.021}`, J−2 draws, repeats `O(J² log L/Y)` | hand | ✓ (minor wording F4) |
| §3 coprimality: `δ_l`, small primes (Mertens, odd Bonferroni at `100 log L`), medium primes `O(L^{−4})`, large primes (`J!(O(log L/Y))^J≤p^{−.095+o(1)}`, the CRT count, `O(p^{−.004})`) | hand, each exponent recomputed | ✓ (minor F6) |
| §3 Fourier coefficient formula `∏|cos(2πj z_r (Nm/r)^{−1}/r)|` | hand (CRT); exact replay over all 2⁵ signs, 1740 (instance, j) pairs | ✓ (0 bad, tol 1e−9) |
| §3 retained-factor mixing: `P≤p^{.0125+o(1)}`, `.045·7/8=.039375`, `(1/√2)^{J/8}=e^{−.0433J}≤e^{−.04J}`, the `o(J)` primes dividing j, Markov and the union bound `e^{−.015J}`, Erdős–Turán `O(e^{−.005J})` < width `e^{−.0011J}` | hand | ✓ |
| §3 Limit: minimum lift `h≤k exp(O((log L)²))` with `(h,X)=1` | hand vs RETUNE §3 (at `75851eccb`) | ✓ |
| F1–F4 screens | read | ✓ adequate |

**Not checked.** I did not re-prove REM §4's activation and compulsion theorem or UNWIND §9; I used them as black boxes
and checked only that hypotheses (11) and `p>16w²` hold. I did not re-derive the GRH explicit-formula bound beyond the
standard shape. JOINT §18 was compared but not re-reviewed. Asymptotic sizes cannot be tested numerically (§4 below). The
toy replay uses `m` with 3 prime factors and the least of the 8 roots `b`, not the §3 sampling. The script lived in
`mktemp -d` scratch (`/tmp/defect_rev.*`, ~1 s, <1 GB) and is not committed, as instructed.

**Replay summary.** 300 random instances with `p≡1 (8)` in `[10⁷,10⁹]`, prime `k≡3 (4)` with χ(k)=−1, `G>1` in 134
of them, `d>1` in 103 and X even in 131. Each instance had `m=r₁r₂r₃` in the class `4Gdh₀−1 mod 4Gdk`, with `(h,X)=(m,X)=1`.
That gave 15 900 exact assertions, with **0 failures**. Every sign-choice root `b=1+N[(z−1)/N]_m` satisfies `m∣4Gp+b²`
and `(b,Gd)=1`.

## 2. Hand-checks of the sharpest claims (selected)

* **t integral.** `(Gd,k)=1` because `gcd(X,k) | gcd(p,k)=1` (k<p). So `Gd | kC=Gd(I+dh²)` gives `Gd|C`.
* **(3) reduced.** `(h,G)=(h,I)=1` from `(h,X)=1` and `GI|X`. `gcd(h,t)|I` by `kt=I+dh²`, so it is 1, and `h<p`.
* **(4) reduced and exact credit.** If `g|b` and `g|I′` then `g | mI′−dhb²=p`, and `b<p` forces g=1. So
  `gcd(u′,X′/G)=dh·gcd(b,I′)=dh`, even if `(h,b)>1`. The condition `(b,d)=1` is never used; it is harmless.
* **χ(m)=−1.** Each `r|m` has `(−Gp/r)=1`, so the Jacobi symbol `(−Gp/m)=1`. Then `(−1/m)=−1` since `m≡3 (4)`. Next
  `(G/m)=(m/G)(−1)^{(G−1)/2}=(−1/G)²=1`, using `m≡−1 mod G` and `(m−1)/2` odd. Hence `(p/m)=−1=χ(m)`.
* **Redundancy (cosmetic).** Under (1), `χ(k)=−1` is *equivalent* to `χ(G)=1`. The root gives `(−pG/k)=1`. `k≡−p mod G`
  gives `(G/k)=χ(G)`, and `(−p/k)=−χ(k)`. Hence `χ(k)χ(G)=−1` for every admissible G at a given k, so one hypothesis can
  be dropped or marked as implied.
* **Large-prime coprimality.** The point mass is
  `J!(C log L/Y)^J=exp(J log J−20J log L+O(J log log L))=p^{1/200−20/200+o(1)}`. Conditioning multiplies by
  `φ(M)≤kp^{o(1)}`. Then `(1+p^{.1+o(1)}/(kl))·kp^{−.095+o(1)} ≤ p^{−.085}+p^{−.005+o(1)}` for `l>p^{.01}`, with at most 100
  such l. ✓
* **Small-prime survival.** For `l=2`, `δ₂=1/2` because `2|4Gd`. Without this, the formula `1/(l−1)` would give a zero
  factor. For `l≥3`, `1−δ_l≥1/2`, and the product is `≫1/log L` by Mertens. No factor vanishes. ✓

## 3. Required fixes (by location)

**F1. §0 Result: "A BANK root" overstates the input.** The theorem needs (1): `k≤p^{.01}`, `Gd≤exp(.0001J)=p^{o(1)}`
and χ(k)=−1. BANK §8 gives levels `k≤p^{θ+ε}`, `θ=1/(4√e)≈.15`, and in its large-ℓ branch k can exceed `p^{.01}`.
Its G range up to `p^ε` exceeds `exp(.0001J)` in general. §1 already says "BANK-type starts… does not require the
specific large alphabet". §0 must match. Suggested Result: "A root at any start satisfying (1) (`k≤p^{.01}`,
`Gd≤exp(.0001J)`; e.g. the §1 supplies, *not* general BANK §8 levels) can be lifted…".

**F2. §1 "a strict decrease in r" (and §0 "strict … step"): state against what.** The old site's v is deliberately
*not least*: it is taken in the class `4Iv≡1 mod m` above `q/(4w)+m`, which is needed for `m|Q`. Hence `r>4mw`. The
least-v defect at the old site is `<4w=4dh²`. But `r′=4dhb²−m>4dh²`, since `b²/h=p^{.1−o(1)}`. So **r′ exceeds the old
site's least defect by a factor `≍b²/h=p^{.1−o(1)}`**, and the decrease `r′<r` holds only against the inflated r. The
sentence "The first v below is not least" is present but its consequence is not. Add one line after "strict decrease
in r", and qualify §0's "strict … step" the same way.

**F3. Dangling master citation.** `RETUNE.md` (z128) is cited five times, two of them as links: §0 Scope, §1 twice, §2
(RETUNE §4) and the §3 Limit (RETUNE §3). It does not exist in the tree at `0d875105d`; it lives only on `side-agent/z128-retune` (`75851eccb`, unmerged).
Either land RETUNE before DEFECT, or pin the citations (`75851eccb:notes/z128/RETUNE.md`) until then.

**F4. §3, "the probability of any unit class modulo any such A… is `1/φ(A)(1+O(p^{−.02}))`".** This holds only when
no prime factor of A in `[Y,2Y]` can be drawn. Then the principal mean is exactly 1. That is true for the moduli
`M·a` actually used, since divisors of `kGdX` are excluded. For moduli containing drawable primes, such as `PM` in the
Fourier step, only the upper bound holds. That is what the text later uses ("counts units only"). State the
restriction where the estimate is first given.

**F5. §2, the RETUNE §4 sentence ("exposes precisely the residue test…").** RETUNE §4's test is for an h *inherited*
from the previous stage. Here h is chosen *jointly* with m (`h=(m+1)/(4Gd)`). The match is exact only for this
selected h, not for a prescribed h. Add the qualifier here; §0 already says it in general.

**F6 (minor). §3, small-prime Bonferroni.** Spell out that there are at most `exp(O((log L)²))` subset terms, each with
relative error `O(p^{−.02})`. The accumulated error is then `p^{−.02+o(1)}`. Currently only the moduli bound is said.

**F7 (recommended). Numerical vacuity, as REM §2 states for itself.** The saving `b/h≤e^{−.0008J}` drops below 1/2 only
when `J>866`, i.e. `log p/log log p>1.7·10⁵` (log p ≈ 2.6·10⁶). Even `J≥8` needs log p ≳ 1.5·10⁴. Add one sentence.

**F8 (cosmetic).** Mark χ(k)=−1 in (1) as equivalent to χ(G)=1 (§2 above).

## 4. Substance and debate

* **What is actually proved.** Pick m as a product of J GRH-equidistributed primes in a prescribed class. This
  *determines* h, and gives a CRT root b in a window `≍m e^{−.001J}`. The identities then turn the old reduced
  numerator `h²` into `b²`, with `b/h≤e^{−.0008J}`. The arithmetic of §2 is a tautological re-encoding once
  `m=4Gdh−1, m|4Gp+b²` are given. All the content is the short-root equidistribution of §3, which is JOINT §18's
  technique with the target `b≡1 mod Gd` and the extra digit mod k. The note credits this.
* **Why it is NULL, not progress.** h is inflated to `p^{.1+o(1)}` by design. The *minimum* lift at the old level is
  `≤k·exp(O((log L)²))`, which the Limit paragraph concedes. So the new cost `b=p^{.1−o(1)}` is larger than the old
  level's minimum by a power of p. The REM-defect "decrease" is likewise measured against an inflated v (F2). Nothing
  here approaches `b=1`, the payment, and §2 says so. I see no route by which iterating this lowers any minimum: each
  step re-inflates.
* **Is GRH necessary?** Yes, for this method. The twist `(−Gp/·)` has conductor ≍p, while the primes are at
  `L^{20}=(log p)^{20}`. No unconditional estimate controls such short character sums at conductor p.
* **Label.** "PROVED relative to Dirichlet GRH (Lean-checked, unrefereed…)" follows the campaign convention
  (`STATUS.md` uses "PROVED rel. Lean-checked Dirichlet GRH (unrefereed)"). The inputs listed are adequate. REM §4 is
  used as a black box for activation only, as stated.
* **Screens.** F1–F4 are fine. F1 is right: at an odd-square input the Jacobi symbol `(q/N)` is always 1, so neither
  signed diagonal exists.

## 5. Triage and master files

NULL (positive construction only), as proposed: at most a WAVES line. The line should say "selected lift; cost not
below the old level's minimum; r-decrease only against a non-least v; rel. Lean-checked Dirichlet GRH". No STATUS or
FRONTIER change is warranted, and none is proposed.
