# REVIEW_TOWER — cross-lab hostile review of `notes/z111/TOWER.md` (z111-tower, Astra) by RTOWER (Claude)

Reviewer role: independent paired audit, no co-authorship. Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.
ES remains OPEN; nothing reviewed here decides ES, its IE₁ provability, or nonresidue existence in U.

## Final verdict

| pin (full author SHA) | content | verdict |
|---|---|---|
| `e41eb07db2efc4765356394c5abb6f8732f4b595` (Pin 1 = **final author SHA**) | `notes/z111/TOWER.md` §§0–3: rotating divisor test, finite coprime family (U), infinite family (IE₁) | **ACCEPT rel. inputs, BARRIER-SCOPED**; no STATUS change |

The lane ended early: the solver's provider returned `Codex error: Request blocked.` at 01:22:23 UTC (`D/ALERT-z111-tower`);
the director wrote `TOWER.done` at 01:23 UTC naming the 01:00 pin as final. I verified that the solver worktree HEAD is exactly
`e41eb07db2efc4765356394c5abb6f8732f4b595`, that its tree is clean apart from the untracked `.pi/` lock, that the scoped diff
since base is the single file `notes/z111/TOWER.md` (+128 lines), that `git diff --check` is clean, and that the committed blob
equals the text I reviewed (sha256 `f00f2a3a…fabc84`). There is exactly one pin; nothing later exists to review.

## Pin 1 — `e41eb07db2efc4765356394c5abb6f8732f4b595`

**Claims.** Under the (not known consistent) hypothesis of an odd all-squares prime P in a signed U-model:
(1) `P=αᾱ` in `R[i]` with `α₂=1`; (2) for `N=2^r`, primitive t of odd norm prime to P, every positive divisor h of
`d=Re(α t^N)` is `±1 mod 2N`, in particular `a=Re α` has no ordinary divisor >1; §2 for ordinary H,N there are H pairwise
coprime positive `D≍√P`, `D≡−1 (2N)`, all divisors `±1 (2N)`, P square mod D, `(D,H!)=1`; §3 (IE₁, rel. Wilmers) an H-indexed
family with infinite H, `D₂=−1`, all divisors `h₂=±1`, each with a prime divisor `q₂=−1`, `H<q<P`, P square mod q.

**What I checked independently (line by line).**
* (1): the ray class group of ℚ(i) modulo `2^j` is `(ℤ[i]/2^j)^×/⟨i⟩`, a 2-group; D of ARTIN §1 has no nontrivial finite
  2-quotient when k is quadratically closed, so `δ|T=1` and the generator is a unit mod `2^j`; the unit stabilises for `j≥2`.
  `(α)≠(ᾱ)` are the two maximals over P (split reduced fibre), so `u=α/ᾱ` has a simple zero at `(α)`.
* §1 algebra: `d≠0`, d odd, `(d,PL)=1`, the root `s/L^{N/2}`; cover (3) is the fibre over `−u` of `[N]` on the norm-one torus
  (finite étale over `ℤ[1/2]`-algebras), a domain after adjoining i by Eisenstein at `(α)` in the valuation ring `R[i]_(α)`,
  hence connected over A; 2-power Galois closure since `ū=u⁻¹`; the dyadic fibre at `u₂=1` is `{ζ:ζ^N=−1}` with action
  `ζ↦ζ^{χε}`, so stabilisers have `χ≡±1 (2N)` (coupled to `χ mod 4`; two dyadic points, each with field `ℚ₂(ζ_{2N})⁺`). FIBRES §6
  applies to the point `z=t̄/t` mod h (h odd, prime to P; the sign of the A-unit is harmless because −1 is allowed). (2) follows.
* §2: list invariant under append-0/translate; `T²≡1 (4)⇒T^N≡1 (2N)`; `T≡1 (L₀)`; determinant identity (6); `u≡−1 ⇒ q|a`;
  a common divisor is ordinary because (6) is ordinary and nonzero.
* §3: overspill choice of H below the least divisor >1 of `|a|` when that lies in C (otherwise no divisor >1 of a lies in C);
  primes of C remain prime in R; exponent laws only inside C; binomial tail bound `2·2^k/k!`; LE₁ for the least divisor
  `≡3 (4)`; irreducible ⇒ prime by Bézout. `P<D^{2+ε}` is trivially true (`P<4D²`).

**Replay (independent, reviewer-coded, `D/RTOWER-scratch/pin1.py`, exact integers, uv + sympy, <1 s; not part of the proof).**
List construction for `H≤5`; identity (6) and the congruences `T^{fe}≡1 (2N), (L₀)` for `H=3,N=4,f≤4`; the shadow statement
`h | Re(t^N) ⇒ 2N | h∓1` (sign coupled to `h mod 4`) on 1424 prime divisors, `N≤16`, no failure; ordinary control
`2113=33²+32²` (`α≡1 mod 32`, `3·11 | a`) showing (2) is false for ordinary primes at fixed dyadic level, so the all-squares
input is used essentially (finite-level screen passed).

**Coverage and limits.** Independent of the author: all of §§1–3 as deductions from the cited inputs (one reviewer, one
pass plus a second pass at closure). **Not** re-audited: z110 `FIBRES` §§1–2,6 (2-divisibility of Pic on 2-covers and the
composite-quotient norm argument), `QUAD` §§10–11, `ARTIN` §§1–2, `UNITS` §1, `BRAUER`, Wilmers' initial segment; these
carry the whole all-squares content and have their own z110 cross-reviews. No same-engine replay exists because the note
has no computation; no Lean. No literature priority was checked (the note claims none).

**Scope judgement.** BARRIER-SCOPED is correct. All conclusions are images of true ordinary statements under the shadow
`P↦1, α↦1`, except the positivity of `D` (actual order of α). No contradiction with the all-squares hypothesis, no ES or IE₁
decision, no nonresidue theorem, no STATUS change. It is a further constraint on a hypothetical model, in the same family as
z110 `QUAD` §§15–20 and `FIBRES` §§5–6; merge into the existing FRONTIER all-squares test line rather than a new entry.

## Outstanding issues (none blocking)
* m1 (§2): say why `T≡1 (2)` gives `T²≡1 (4)` in `ℤ[i]` (`T=1+2c ⇒ T²=1+4c(1+c)`).
* m2 (§3): state the second case explicitly (least divisor of `|a|` not in C, or `|a|=1` ⇒ no divisor >1 of a lies in C);
  avoidance and coprimality both use it.
* m3: none of §§1–3 can contradict the hypothesis by itself (shadow-consistent); the note's Boundary says this.
These were posted in `TOWER.review` at 01:06 UTC; the solver was interrupted before it could act. They are editorial.

## Leads inventory (`D/TOWER.leads`, 12 lines; identical copy in `D/incident-TOWER/`)
| lead | status in note | reviewer assessment |
|---|---|---|
| A1 signed specialization + additive relation | not in note | proposal only, no assertion; nothing lost |
| A2 / A2a quaternion matching, simultaneous P-neighbours | not in note | no theorem asserted; A2a's "ordinary Gram / ordinary conjugates" sentence is unproved and unreviewed |
| A3 Prüfer 2-ladder in `Pic R[√−P]` | not in note | fallback idea; needs a well-founded descent U does not supply |
| A4 convex small subring | not in note | gaps listed by author; nothing asserted |
| A5 principal relations in `R[√−P]` | not in note | only the trivial norm bound (`N(x+y√−P)` ordinary ⇒ `y=0`) is established |
| A6 / A6a rotating divisors, IE₁ family | **pinned** (§§1–3) | reviewed above, ACCEPT |
| A6b `q₂=−1` gives an intersection with `χ=−1` | not in note | correct as an obstruction remark; no result |
| A7 detect quaternion type by a moving quadratic character | not in note | author retired the narrow linear menu on scratch evidence (`spin.py`, p=10009, uncommitted); EVIDENCE only, **not replayed by me**, not a no-go theorem |
| A8 signed moving factorization | **not in note — most valuable unpinned item** | see below |

**Missed result: A8 (unpinned, unreviewed).** Author's lead: for `α=x+y√P`, `m=|x²−Py²|` odd, prime to P, `(x,y)=1`, and
a factorization `m=d₊d₋` such that `−x/y` is an N-th power mod `d₊` and `x/y` one mod `d₋` (`N=2^r`),
`odd(x₂±y₂) ≡ sign(x±y√P)·d_± (mod 2N)`; hence for a prime m with two unit squareclasses and `m₂≠1` one side is trivial.

> **Reviewer-originated reconstruction — NOT a reviewed result, NOT counted in the coverage above; needs an author note and an
> independent review (director notified through `TOWER.audited`).** With `gcd(d₊,d₋)=1` one has `(α)=(α,d₊)(α,d₋)` in
> `S₊=A[v]`, `v²=P`. In `T_±=S₊[Z]/(Z^N∓v)` the evaluation ideals over `(α,d_±)` are `(β_±)C_±^N` by FIBRES part 1;
> put `γ_±=Norm_{T_±/S₊}β_±` (units over W at 2 as in QUAD §15). At the + branch `T₋` becomes `ℚ₂(ζ_{2N})` and is totally
> complex, so `γ₋` has odd part 1 and positive sign there; symmetrically for `γ₊` at the − branch. The absolute norm
> `N(γ₊)=d₊·u·w^N`, `u=±2^aP^b`, then gives `odd(γ₊)₊ ≡ sign₊(γ₊)·d₊ (2N)`. Apply QUAD (14) with `f=1` to
> `α/(γ₊γ₋)`, whose ideal is an N-th power. This yields the displayed congruences and agrees with (14) at ordinary q.
> For a prime m with two squareclasses and `m₂≠1`, FIBRES §6 puts its decomposition group in one conjugate of the dyadic
> image, so one of `d_±` is m for every N, and `x=c, y=1` would force `c=±(2^j−1)`: e.g. `P−c²` is not such a prime for
> even ordinary `c≠0`. I did not check the W-normalisation of `β_±` or the hypothesis `gcd(d₊,d₋)=1` against the author's
> intended statement. Like Pin 1 it is a constraint on a hypothetical model, not a contradiction.

## Reviewer conduct
No edits to the solver worktree; no private sessions read; other lanes not read. One provider error observed on the solver
side (above) and announced; none on the reviewer side. Feedback channel: `D/TOWER.review` (R0 00:50, R1 01:06 UTC).
