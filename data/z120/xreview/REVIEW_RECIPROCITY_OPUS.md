> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

I checked the four priority areas by reading and by independent replays. I found nothing fatal; the fixes needed are local or cosmetic.

# Review of z120 `RECIPROCITY.md`: automatic gates, refutation of the (19) test, the (32) repair, polynomial tests

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/RECIPROCITY.md`. All 731 lines read. The interfaces I looked at were WINDSEMI §§5, 7, 18 (from z116) and MINWIND §2 (from z115).

**Scope:** I gave full attention to Theorem A (§2), Theorem G (§§13–14), the projective lemma and (32) (§15), and the evidence in §§12 and 15. Theorems B–F (§§3–11) got outline reading with spot checks.

**Method:** I read everything myself and wrote my own replay scripts in a scratch folder (`/tmp/rv`). They compute everything directly from floor sums and from enumerations of the K₄ words, and use none of the repository's word engines. Memory was capped at 1.8 GB and every run stayed under 600 s. I built nothing in Lean, consulted no external manuscripts and used no other models.

## Verdicts

| Item | Verdict | Severity of findings |
|---|---|---|
| §2 Theorem A (both Hardy gates are automatic) | **ACCEPT** | cosmetic |
| §§13.1–13.3 Theorem G via the fifth (rational) shift, using (3) | **ACCEPT-WITH-FIXES** | local (clarity) |
| §13.4 Bombieri–Vinogradov-only transfer | ACCEPT by reading | — |
| §14 overdiscounting via the sieve with margin 7α−2 | **ACCEPT** by reading (very tight) | local (presentation) |
| §15 projective lemma | **ACCEPT** (independent replay) | — |
| §15 (32) | Assessment, correctly labelled open | adds a reviewer heuristic risk (below) |
| §12 and §15 evidence | **Reproduced** independently | — |
| Theorem C (§8) | ACCEPT-WITH-FIXES (partial check) | local (class scope) |
| Theorems B, D, E, F (§§3–6, 9–11) | UNCHECKED in depth; plausible | local (class scope) |
| §7 (conditional on Dickson), §1 cotangent and mixed-moment identities | UNCHECKED | low impact |

## 1. Theorem A (§2): ACCEPT

**What is claimed.** Take p prime ≡1 (8) and y with χ(y)=−1. Then R_y≥1/2 by itself forces H=−1 and j>0. In addition R_y=1 or R_y<3/4.

**Reading.**
- I re-derived (1) from W (5): Σσ=1−2H and j=H+Σ_odd z. At H=−1 these reduce to W (28).
- H≡−1 (4) gives Σσ≡3 (8).
- I re-derived the three reductions to linear inequalities:
  - j<0: y≥(4−8l)(−j).
  - j>0, mixed signs, n≥9: y≥(8l+12)j.
  - Σσ=−5 with n≤7: exactly one positive digit T, in an odd slot, so j≤T and l≤0. Both trace bounds then give 2j(E+2y−j)≤(4T+2)y.
- I did not recheck every coefficient (the 4S switch gains and the endpoint cases at n=9, 11, 19); the replay below covers them in range.

**Independent replay.** My code computes H from K, j=J_y(p), x, k=J_x(p) and E literally, with no Euclidean word.
- It runs every unit class of p modulo lcm(4y,8) with p≡1 (8), for all y≤800: 189,808 classes in total. Each class is tested at two levels p and p+2L, which also confirms that R depends only on p mod lcm(4y,8).
- The character is taken as a Jacobi symbol, so composite levels are included. I also checked H≡χ (4).
- **There were 0 violations of the gate and no R in [3/4,1).**
- Through y=240 my counts match the log exactly: 17,544 classes, 5,923 negative labels outside the gate, 433 passes, and the largest value 37/81 at y=17.
- The full negative signed moment at 193 is −6.18, inside the claimed (−7,−6).

**Cosmetic.** §12 says "strict positivity suffices by Theorem A". On K₄ words H=−1 already holds by §3.1, so W §18 suffices without Theorem A.

## 2. Theorem G (§13): ACCEPT-WITH-FIXES

I re-derived the algebra by hand:
- (20): vp+t=dx and up+w=cy.
- (21): Vp+T=(4gVw−1)(4gTVu−T−V) with g | N.
- The integrality in (24): x≡−T−V (mod 4V) because p≡1 (4) and d≡−1 (4V); x≡−V (mod T) because p≡−1 (T) and λ, e≡1 (T).
- The identity p=cd−4Tw.
- The side forms in §13.3: 4TVy=V(p+d), Vc=qn+T, 4VN=Qn−T−V.

The block's limiting value R_x→1−(1−1/T)(1−1/V) is correct. On the finite instance at 326802093697921 my independent check gives M=0.144385… for all four words, with no digit dividing N; that limit is 27/187.

**The bounds in (27).** No summand of A contains both d and x, so:
- A≤2^{J/2}·polylog, A₆≤2^J·polylog, and B₄≤polylog.
- B₄ is small because in each of the first four fibres a resonant word is fixed by g and nonresonant words are polylog. This holds in both ratio positions; I checked the reversed one too.

**Credited words.**
- E⊇{M≥b/2}, because R_y≤1/u+1/w (from W (29)) and K≥4/b.
- Resonant credited words number ≤2τ(N)(K+τ(N)), since T∤N and V∤N by (23).
- Block words with u|N or w|N number ≤2τ(N) and are deleted.

**§13.2 nonresonant count.** I re-derived the congruences in both cases:
- t free: 4vw≡s+1 and w≡su.
- u free: the allocation A|t, B|d with 4w(v+t)−s−1≡0.
- The five "nonzero rational multiple" bounds, and the three subcases of the u-free case. These give a^{−3/2}, a^{−1.075}, a^{−1.3} and a^{−1.7}, all at least as good as (25).

**Applicability.** The construction works in all six classes 1, 121, 169, 289, 361, 529 (mod 840):
- Each class is ≡1 (8).
- The conditions mod 11TV and mod Q are coprime to 840.
- p≡−1 (11) gives the peak at y=22: every such p equals 88t−23=(4t−1)·23−4t, which is (4) with u=w=1, v=6.

The failures therefore happen at **soluble** primes. That is correctly scoped and still refutes (19) as a universal sign test.

**Local fixes:**
1. **§13.2, t-free bullet.** "Thus a second digit is ≫√a" should spell out the case split: either v≫√a, or both u and w are ≫√a. It should also say which digit is summed harmonically and that the other two lie in classes fixed by it. As written, a reader summing v freely over [1,a] gets only a^{−1}. With the actual coupling it is fine: ≪Z³a^{−3/2}.
2. **Theorem G, last paragraph.** "This also excludes any matching or cross-shift charging inequality with bounded loss" is not a stated theorem. Either make it precise or label it Assessment.
3. **§13.4.** The claim that the polylog exponents do not depend on L is load-bearing. List the inputs explicitly: τ(N) by Markov, (25) via the Euler product over primes >Z^100, and the τ averages in §13.3. I agree with each of them.

## 3. §14 (overdiscounting): ACCEPT by reading

I checked:
- **Pin arithmetic.** gcd(x₀,210·c₀·t₀·l·u₀)=1. Each of the six classes is reachable: r+c₀≡0 (4) and x₀ is a unit mod 210. The pin is outside E (w|N ⇔ w|t₀u₀). A₆=O(1) at the pin follows from (28) together with p+c₀=4x₀w, v₀p+t₀=dx₀, h₀p+1=4x₀y and u₀p+w=c₀y.
- **The bound (31).** It is the AM–GM step on the first two summands of A followed by submultiplicativity, giving a factor 1/√2 per distinct prime of twcduvxy.
- **The root table**, by substitution into p=4xw−c and p=4u·td−d−4tw:
  - w row: −p at the soft roots is c, t/v, 1/h.
  - u row: 4w(t+v)−1, 4tw, t/v, d.
  - Hard values: 0, c₀, t₀/v₀, 1/h₀, −1.
- **The w-row "lose all" case.** Because the roots are strictly ordered (c>t/v>1/h, c₀>t₀/v₀>1/h₀), it forces c=c₀, h=h₀, t/v=t₀/v₀. Then u|u₀, which leaves only the pin itself, or u=1 with u₀|w, which is excluded.
- **The u-row value 4tw** never meets a hard value: hard values are ≡3 (4) or non-integral. The only soft–soft collision is t/v=d.
- **The identically-in-B matches** are complete: c when B=v, 1/h when B=t, t/v when B=u in the w row; d when B=t, t/v when B=w in the u row.
- **The B and C lists** give j_z+j_B+j_C=7, with j_z+j_B≥5, in all six assignments.

**Arithmetic.**
- The generic case gives X·Z^{−3−7α} against a population of X·Z^{−5}. With α=1−1/√2 the margin is 7α−2≈0.0503.
- Exceptional C lose at most one saving: 4α−1≈0.17>0.
- Exceptional B: Σ1/C² converges.

**Local fixes (presentation):**
1. The margin is only about 0.05 of a log power. State it numerically, and state that every other loss in (29) and its stages is (log Z)^{O(1)}. The argument is correct as written, but any missed generic coincidence would break it.
2. (29) is sketched, not proved in standard form (a Brun or fundamental-lemma variant with randomised soft activation). It is standard; cite a reference or present it as a lemma with stated hypotheses.

## 4. §15 projective lemma and (32)

**Lemma: ACCEPT.**
- I re-derived the cell structure. Cells are the words (gT,(G/g)U,gV,(G/g)W) for g|G, and gcd(TW,UV,TU,VW)=1.
- M is maximal at an endpoint g=1 or g=G, by monotonicity of (gT−1)/(gX₀+1).
- A cell pays iff one of T, V, W, U divides N. This matches MINWIND §2's four tests under the relabelling (u,v,w,t)↦(t,u,v,w).
- Two keys determine the cell (except that (a,b) also admits the reversal), giving L=Σq_i−5−[c≠d].
- **Independent replay:** cell sets, the endpoint maximum, the payment criterion and the formula for L all hold on every cell at 2521, 972721, 119959009 and 278893729 (4, 30, 88 and 132 cells). (32) at 278893729 is 45.532, matching the log.

**(32): open, correctly labelled.** I agree that §13 and §14 do not refute it:
- §13's block shares the fifth key, so its total mass is ≤1 per ratio position.
- Theorem F's block shares tw.
- §14's suppression comes from potential splittings counted in A, which L does not see.

**Reviewer heuristic, labelled as such and not a theorem.** An uncredited cell contributes at least min F²(2F−1)=−1/27 times 1/L, while a paying cell contributes +1/L. Heuristically there are about (log p)² credited words and about (log p)³ words in all. The uncredited ones have F≈1/(min digit), so their negative mass is also about (log p)² times a constant. So the sign of (32) looks like a competition at the level of constants. A §14-style bias (making N and the shifted forms rough, which kills the digit-divides-N credits) could plausibly move it. I suggest checking this heuristic before investing in (32).

## 5. Evidence (§§12, 15): reproduced

With an independent K₄ enumerator (divisors of (p+4tu−1)/4, plus reversals) and τ of products computed from merged factorizations:
- (19) and its r=0 variant match the log at 193, 241, 2521, 3361, 972721 and 973561.
- At **278893729** there are 290 words; (19)=+0.0115516 and r=0 gives **−0.0145164**, matching.
- Over **all 395 primes ≡1 (840) below 10⁶**, both are positive. The minima match the log: (19) 0.0153953 at 973561, r=0 0.0100208 at 972721.

## 6. Polynomial tests (B–F) and the six classes

**Theorem C.** On 90 small instances I checked §8.2 exactly with literal floors (composite levels allowed): H=−1, j=T−a, 4xy−1=hp, E_y=4yl+d+h, and both scores positive. d·|R_y−1/C| stayed bounded (≤10.8), consistent with (13).
- The bound "≤1/3" holds only asymptotically; at d≈19–43 R_y reached 0.364.
- I re-derived §8.4's two exclusion identities, N=t(du−w) and N=(4tu−1)(duv−s).
- The degree regimes are consistent: 2γ<ρ<(1−γ)/2 for two variables, which needs γ<1/5.

**Theorem E (17).** I checked by expansion: zR_y≈4vj/p, so |zwΔ|≈4(v/t+u/w)/p≤(j+k)/p.

**Local fix (class scope).** The §0 Result says (19) "fails in every hard class". That is true for G. But Theorems B, C and E are proved only for p≡1 (840); D needs p≡1 mod lcm(840,4b), and F needs p≡1 (4t) for the t used. The §0 sentence about polynomial minorants, and the WAVES line, should say "on p≡1 (840)", or add an extension remark.
- An extension looks routine: all six classes are squares mod 840 and ≡1 (8), and D's b are powers of two.
- **But F as written takes primes t≥5.** t=5 is incompatible with 169, 289 and 529 (≡4 mod 5); t=7 is incompatible with 121, 289, 361 and 529. Any extension must take t≥13 (also avoiding 11 when f=11).

## 7. Cosmetic

- Heavy symbol overloading hinders checking:
  - s is T/V in §13, (d+1)/4 in §8, and a key in §15.
  - d is 4vw−1, the shift in §8, and "a digit" in §14.2.
  - A and B are W's shears, the denominator A, the allocation in §13.2, and B₄ and digit B in §14.
  - Also L, T, h.

  A short notation table per section would help.
- §0's label line is long but accurate. "Review: none" is honest.

## Reliance and residual uncertainty

**Inherited as interfaces, not re-verified:** W §§5, 7, 18, (29); MINWIND §2; BLIND, STEER and Y79 (WILD_ES) for B and E; the clean-scale transfer (3); Linnik, fixed-AP PNT, Bombieri–Vinogradov. I did not independently verify:
- §1's cotangent and Parseval identities, and the bound Σ|b(a)b(1/a)|;
- §§4–5 (the random-path transfer and the two-sided transfer);
- §7;
- §8.4 in full;
- §9's seed-word signs and (15), for which only the script exists;
- §10's interior pin;
- the residue exclusions in §11.

The §§13–14 refutations are by careful reading plus algebra replays. They cannot be checked numerically, since they are asymptotic and (19) is positive throughout the tested range. My main residual risk is the 0.05 margin in §14, together with the sieve lemma (29) being only sketched.

**Overall:** no fatal or label-changing defect. Theorem A, the refutation of (19) in all six hard classes (§13 and, independently, §14), and the projective lemma stand. (32) stays open, and my heuristic suggests it is fragile.
