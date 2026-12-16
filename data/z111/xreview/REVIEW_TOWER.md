# REVIEW_TOWER — cross-lab hostile review of `notes/z111/TOWER.md` (z111-tower, Astra) by RTOWER (Claude)

Reviewer role: independent paired audit, no co-authorship. Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.
ES remains OPEN; nothing reviewed here decides ES, its IE₁ provability, or nonresidue existence in U.

## Verdict table (updated through all pins)

| pin (full author SHA) | content | verdict |
|---|---|---|
| `e41eb07db2efc4765356394c5abb6f8732f4b595` | §§0–3 rotating divisor test, finite coprime family (U), infinite family (IE₁) | ACCEPT rel. inputs, BARRIER-SCOPED |

## Pin 1 — `e41eb07db2efc4765356394c5abb6f8732f4b595`

**Claims.** Under the (not known consistent) hypothesis of an odd all-squares prime P in a signed U-model:
(1) `P=αᾱ` in `R[i]` with `α₂=1`; (2) for `N=2^r`, primitive t of odd norm prime to P, every positive divisor h of
`d=Re(α t^N)` is `±1 mod 2N`, in particular `a=Re α` has no ordinary divisor >1; §2 for ordinary H,N there are H pairwise
coprime positive `D≍√P`, `D≡−1 (2N)`, all divisors `±1 (2N)`, P square mod D, `(D,H!)=1`; §3 (IE₁, rel. Wilmers) an H-indexed
family with infinite H, `D₂=−1`, all divisors `h₂=±1`, each with a prime divisor `q₂=−1`, `H<q<P`, P square mod q.

**What I checked independently (line by line).**
* (1): the ray class group of ℚ(i) modulo `2^j` is `(ℤ[i]/2^j)^×/⟨i⟩`, a 2-group; D of ARTIN §1 has no nontrivial finite
  2-quotient when k is quadratically closed, so `δ|T=1` and the generator is a unit mod `2^j`; the unit stabilises for `j≥2`.
* §1 algebra: `d≠0`, d odd, `(d,PL)=1`, the root `s/L^{N/2}`; cover (3) is the fibre over `−u` of `[N]` on the norm-one torus
  (finite étale over `ℤ[1/2]`-algebras), connected by Eisenstein at `(α)`, 2-power Galois closure since `ū=u⁻¹`; dyadic fibre
  at `u₂=1` is `{ζ:ζ^N=−1}` with action `ζ↦ζ^{χε}`, so stabilisers have `χ≡±1 (2N)` (coupled to `χ mod 4`). FIBRES §6 applies to
  the point `z=t̄/t` mod h (h odd, prime to P). (2) follows.
* §2: list invariant under append-0/translate; `T²≡1 (4)⇒T^N≡1 (2N)`; `T≡1 (L₀)`; determinant identity (6); `u≡−1 ⇒ q|a`.
* §3: overspill choice of H below the least divisor >1 of `|a|` when that lies in C (otherwise no divisor >1 of a lies in C);
  primes of C remain prime in R; exponent laws only inside C; binomial tail bound; LE₁ for the least divisor `≡3 (4)`;
  irreducible ⇒ prime by Bézout.

**Replay (independent, `RTOWER-scratch/pin1.py`, exact integers, uv/sympy, <1 s).** List construction for `H≤5`; identity (6)
and the congruences `T^{fe}≡1 (2N), (L₀)` for `H=3,N=4,f≤4`; the shadow statement `h | Re(t^N) ⇒ 2N | h∓1` (sign coupled to
`h mod 4`) on 1424 prime divisors, `N≤16`, no failure; ordinary control `2113=33²+32²` (`α≡1 mod 32`, `3·11 | a`) showing (2) is
false for ordinary primes at fixed dyadic level, i.e. the all-squares input is used essentially.

**Coverage and limits.** Independent of the author: all of §§1–3 as deductions from the cited inputs. **Not** re-audited:
z110 `FIBRES` §§1–2,6 (2-divisibility of Pic on 2-covers; composite-quotient norm argument), `QUAD` §§10–11, `ARTIN` §§1–2,
`UNITS` §1, `BRAUER`; these carry the whole all-squares content and have their own z110 cross-reviews. No Lean, no
computation is part of the proof.

**Scope judgement.** BARRIER-SCOPED is correct. All conclusions are images of true ordinary statements under the shadow
`P↦1, α↦1`, except the positivity of `D` (actual order of α). No contradiction with the all-squares hypothesis, no ES or IE₁
decision, no STATUS change. Minor wording items m1–m3 are in `TOWER.review` [01:06]; none blocks.

## Outstanding issues
None blocking at Pin 1.
