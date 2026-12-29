# REVIEW_RELAY_OPUSB — hostile cross-lab review of z129 RELAY (`a25cbebb2`)

Reviewer: Claude Opus (independent; author lab: Astra/GPT). Object: `notes/z129/RELAY.md` at `a25cbebb2` (the only file
in `99168bf2a..a25cbebb2`; no scripts or data), with its interface [CHARGE §3](../../../notes/z129/CHARGE.md) at `8c30c331b`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3 or in the CHARGE §3 lock it uses. One scope sentence
is false as written (fix 1). The rest is interface, definition and comparison hygiene. **Triage: NULL** (agree). **STATUS
delta: none** (agree). No CLAIMED proof of ES; the ES consequence is weaker than the known 3/4 interval bound.

## 1. What I checked, and how

| item | method | outcome |
|---|---|---|
| §1 arithmetic of table (1): integrality of C, `x=GdC`, `k≡3 (4)`, `0<k<p`, `d=(u,x/G)` literal, the 3-term identity, `(h,j)=1` | by hand; exact `Fraction` replay on 4175 random small table arrows (`arrow.py`) | correct |
| CHARGE §3 lock (both cases, both types, the nonvanishing in I, the `G=gb²` steps) | by hand, line by line | correct; uses only p prime, k odd, `0<k<p`, `W>1` (via `(x,k)=1`) |
| lock vs brute force | `lock.py`: 40 random `(p,k,t,g,U)` satisfying CHARGE (2), `t∈{3,7,11}`, p≤1.6·10⁶. Exhaustive min debt over **all** `G|x`, both types, all `u≤W·x/G`; direct search for `k/(px)=1/y+1/z` | min = W in all 40, every minimizer II with `Gu²=R`, (g,U) attained, no ES at x |
| lock at RELAY table arrows | `arrow.py`: 30 arrows with `h>1` where CHARGE (2) holds (small m) | min debt = h, no ES at x, in all 30 |
| CHARGE (2) "by size" in RELAY's regime | by hand: `R≤Z^.06Y⁴`, `x/k≤(m+1)/4≤Z^2.002`, so LHS ≤ `Z^{6.2}` vs `k≥p/Z^{2.002}`, p>Z¹⁰⁰ | holds |
| F1 screen | by hand: `(−p/m)=(G/m)=1` for odd squarefree G, `m≡−1 (4G)`, by Jacobi reciprocity | correct |
| (4) upper bound; lower-bound sieve, local factors `δ_l`, Mertens product | by hand | correct as sketched |
| (4) error bookkeeping (T(q), Cauchy, V⁴ moment, BV with maximal endpoint, BT) | read-through, exponents checked (`q≤Z^.11≤(Z²)^{1/2}`, `l≤Z^.008<Z^.01≤G`) | plausible; constants not audited |
| disjointness at fixed r | by hand: `4Gd²h²<Z<r` fixes `Ga²`, squarefree G fixes (G,a), then `s<4Gd` fixed by `sr≡−1` | correct |
| moment and Markov exponents | by hand: worst `D=Y`: `JΛ_max/b²≈U^{−η}(log)^{3B}`, `J²/b²≈U^{−2η}(log)^{2B}`; transfer `Z^{O(J)}=exp(O(U^{1−η}))=H^{o(1)}` | correct; the choice `L⁴=UY` is the optimum of `J≤min(L³/Y,U/L)` |
| adaptive continuation (§3) | by hand: conditioning on all digits at primes ≤Z; successor private digits at `r′≠r_i` CRT-independent of `A_i`; enlarged list is M-free, `Z^{O(1)}` in size, closed under succession | correct, no union over itineraries needed |
| compactness claim of §0 Scope | by hand plus `compact.py` (5 RELAY-regime arrows, `m≈10³–10⁴`) | **claim false**, see fix 1 |

Scripts were run in a `mktemp -d` scratch (`/tmp/relayrev.u7BE6k/`, not committed) with `uv`, `ulimit -v 2000000`,
`timeout 90`, one process, <10 s each. The brute force used is also described in the table, so it can be replayed.

**Not checked:** the absolute constants and the log powers B in (4); Bernstein's moment inequality (I take it as
standard); Liu II §§6.3, 9.5 (I did not consult them; RELAY's transfer is self-contained); the SCARCITY §1 two-divisor
equivalence, except numerically through the direct `1/y+1/z` searches above; any regime with p near Z¹⁰⁰.

## 2. Substance: the main deductions

**Arrow arithmetic (§1).** It is sound. `C+dh²=jk` gives the identity `4/p=1/x+1/(pGdj)+h²/(pGCj)`. In
`mC=pj+dh²`, `m≡−1` modulo every prime of j, so `(h,C)=1` forces `(h,j)=1`. Hence `h=1` is an ES solution. For `h>1`
the lock applies with substitution `t=m, g=G, U=u=dh, R=Gu², D_CHARGE=d, W=h`: (1) gives `p=mk−4R`, `G|x`, G squarefree,
and `(u,x/G)=d(h,C)=d`.

**CHARGE §3 lock.** I re-derived it fully. The key steps are `(x,k)=(p,k)=1`, `x≡−R (k)`, the two dividends (3), the
case split `v≥k/2` or `d≥k/(8RW²)`, and the `G=gb²` endings. The type-I dividend cannot vanish, since `v=4Rdh²` would
give `U|x/g`. In case 2, `bv=Uh` gives `x/g=U·bdh`. All of these are correct. Brute force agrees in 70/70 cases. The lock
is the strongest point of the result: "exact unrestricted minimum" is literally true.

**Probabilistic part (§§2–3).** This is the standard 3/4 architecture: three harmonic variables s, a, G give mass L³,
divided by D. The disjointness and conditional-independence claims hold. The successor moment carries the factor
`Pr(A_i)` exactly as stated, because `r′≠r_i` and every other digit involved is at primes ≤Z. The induction "every actual
successor lies in the enlarged list" is valid, since the enlarged list only weakens conditions. The online,
any-itinerary claim follows. I consider §3's adaptive argument correct and cleanly done.

**Power exponent.** `(3−α)/4−η` is right and optimal for this architecture (balance `L³/Y=U/L`).

**Significance (Assessment).** Arrows depend on the donor only through the integer D, and a terminal arrow `D→1` exists
for every D off the same exceptional set. So for ES every itinerary collapses to its last arrow; the note says so. The
genuine content is (i) intermediate levels whose **exact** unrestricted minimum is prescribed, with no ES completion at
those x, and (ii) the coprimality chaining (2). Together they show that no almost-everywhere obstruction to
exact-debt descent exists. This is consistent with almost-all ES and says nothing pointwise. NULL is the right triage.

## 3. Required fixes (by location)

1. **§0 Scope, "does not … give compact REMDESC states": false as written.** Every table lift has `Gu²≤Z^.07` and
   `Guk≈p·Gdh/m≤p·Z^{−.96+o(1)}`, so `Gu²+Guk=o(p)`. SWAP §1's floor construction (`j=⌊(x/G+u²)/(ku)⌋`, `v=jk−u`,
   `e=(x/G−uv)/k`) then gives a state `4G(uv+ke)=p+k`, `k|u+v`, `0≤e<u<v`, G squarefree. That is REMDESC §1's
   compact II format at `t=k` (REMDESC additionally assumes p≡1 (8)). `compact.py` exhibits five, e.g.
   `p=196729369, k=5891, G=1, u=12, v=4094233, e=9`. Replace it with what is actually not given: no control of the
   remainder e, no REMDESC move or mark structure, no compact *start* in REMDESC's sense.
2. **§1 interface paragraph.** State the CHARGE §3 substitution explicitly (as in §2 above). Note that CHARGE §3 uses
   only that p is prime, k is odd, `0<k<p` and `W>1`, not CHARGE §1's Mordell-class standing hypothesis; RELAY works at
   all p≡1 (4). Display the size check `64(x/k)²R²W⁴+4R²W²≤Z^{6.2}<p/Z^{2.002}≤k`.
3. **§1 definitions.** Define "arrow D→h" and "the direct debt graph" before using them. An arrow is a direct level k
   with a lift with `D|d` and debt equal to the exact minimum h over all lifts at k. Define "released" as (2). Say
   precisely which arrows are "obtained by §§2–3", namely §3's enlarged list: a, G, s pairwise coprime and coprime to
   `2D·rad h`, the ranges of (1), and the first two tests of (3). This is a proper subset of table (1), which does not
   require `(G,D)=(a,D)=1` or conditions on s.
4. **Comparison (missing).** Add two or three sentences:
   * The terminal arrow gives ES off `H exp(−(log H)^{(3−α)/4−η})`. This is strictly weaker than the known interval bound
     `H exp(−c(log H)^{3/4})` (FRONTIER "Exceptional set", (D)30; K-R-K; Trybushnyi), and α→0 merely re-derives the
     3/4 architecture with an η loss.
   * Relation to LIULIFT §6's `(2−α)/3`: there are three harmonic variables here instead of two.
   * Relation to CHARGE §§2,4: those are pointwise, jointly chosen and GRH-conditional; RELAY is unconditional, almost-all
     and online.
5. **§1, "two displayed integral slots have common divisor DaG".** This is ambiguous. It is true for x and `pGdj`, with
   common divisor `Gd=GDa`. It is false in general for `pGdj, pGCj`, whose gcd is `pGj(d,C)`. Name the slots.
6. **Notation.** U, D, W and N are reused: `U=log H` against CHARGE's U; D as incoming debt against `D_CHARGE`; W as
   `rad(Mh)` against CHARGE's debt W; N as the success count against `N=2DWa` in §2. Rename them or add a symbol line,
   since the interface depends on reading CHARGE's symbols correctly.
7. **§0.** State that the implied constants depend on α, η and are ineffective (Siegel via BV), that `H≥H₀(α,η)`, and
   that exceptions are counted among primes p≡1 (4) in any window of H consecutive integers. Clarify "keep the same lift".

Optional: §2's error paragraph is a dense sketch. A two-line summary of the chain (`ΣT(q)²/φ(q)≪L^{O(1)}`,
`ΣE(q)≪L^{−A}`, Cauchy) before the details would help a referee.

## 4. Labels, scope, falsifiers

* Label "PROVED rel. BV, BT, Mertens, divisor bound, CHARGE §3": appropriate once fix 1 is made. CHARGE §3 is elementary,
  and this review independently verifies it, so it may be cited as cross-reviewed for §3 only, not for CHARGE §§2,4. Add
  Jacobi reciprocity (F1 only) and Bernstein/Rosenthal (moment) if you want the dependency list exhaustive.
* Falsifier screens F1–F4 are accurate. F1 is verified above. Nothing is asserted at 131, 241, 4545, 409, 2521 or 3361.
* No priority claim; none is needed.
