# REVIEW_SHELTER_OPUSQ — hostile review of SHELTER §11 (height loss without BP)

Reviewer: Claude Opus (side agent z136-rshelterq), independent of the author (Astra).
Object: `notes/z136/SHELTER.md` §11 and its §0 "Supplement §11" line at `1e807a840`, plus the proposed FRONTIER line from the
parent. §10 assumed as previously reviewed (N, O). No §11 scripts or data exist in `fe0055107..1e807a840`.

**Verdict: ACCEPT-WITH-FIXES** (wording and scope only; I found no mathematical gap). **Triage: BARRIER-SCOPED** (agree), no
STATUS delta. **Label:** PROVED, elementary (divisor bound, Mertens, Chebyshev upper bound for primes on Y). The last
paragraph is PROVED rel. Dirichlet GRH via §10. No CLAIMED proof of ES and no major flaw.

## 1. Line-by-line check

**Setup.** `N=(R+1)/4,(R+p)/4,(pR+1)/4` are integers because `R≡3, p≡1 (4)`. `Z=pN,pN,N` matches the §5 budgets. We have
`gcd(N,R)=1` on all faces: on X it divides p, and `p∤R` since `R≤2T≤p` and `R≢p (4)`. Also `p∤N` on every face (S: `N<p`;
X: `p|N⇔p|R`; Y: obvious). ✔

**Reduction.** `4N≡1,p,1 (R)`, so `D≡c/(4m)` and `w=D^e v≡v(c/(4m))^e`. All denominators (primes of pm, and 4m) are units
mod R, so `w≡−1` is equivalent to `R | num(1+v(c/(4m))^e)`. The dividend is a positive rational, hence its numerator is a
nonzero integer, of height `≤p^{O(1+E+F)}` (with m ≤ p², respectively ≤ P² on Y). ✔ The map from (m,v,e,R) to (R,w=(N/m)^e v)
covers every word, so it bounds words with multiplicity, not just labels. ✔

**Bound (5).** Divisor bound: `τ(n)≤exp(O(log X/log log X))` for `n≤X`, with `log log X≥log log p`. ✔ Counting v: primes
above `√log p` have `∑|v_q|≤F log p/(½ log log p)`. Signed weak compositions into `k=ω(pm)≪log p/log log p` parts give
`2^k·C(S+k,k)=exp(O((1+F)log p/L))`. ✔ Primes up to `√log p` contribute `exp(O(√log p·log(F log p)))`. This is
`exp(o(log p/L))` for `F≤L²`, and also `p^{o(α)}` in the growing regime, because `√log p·L≪log p·L^{−1/4}≤α log p`. ✔ There are
`2E+1` choices of e. ✔

**Fixed A: allocation.** Split `v_q(w)` into a floor/ceiling parts of the same weak sign. Then the weighted mass is
`∑|alloc|log q=∑_{q|N}|v_q(w)|log q≤A log p`. Copies with `|alloc|>4A/δ` have log mass `<(δ/4)log p≤½log N`, using
`N≥T/4≥p^δ/4` (S), `≥p/4` (X), `≥pT/4` (Y). That leaves `≤8A/δ+1` groups, so one group has `log D≥ρ log p` with
`ρ≍δ²/A`. ✔

The support condition holds: if `v_q(v)≠0` for `q|D`, then not all copies of q carry e, so `q|m`. Primes `q∤D` keep `q|m`,
and p is in the allowed support on S and X; on Y, `rad B(w)|N`. ✔ `B(v)≤B(w)`: the other allocations have the same sign, so
`|v_q(v)|≤|v_q(w)|`. ✔ The case e=0 also works. ✔

**Fixed A: sums.**
* S: `∑_{m≪Tp^{−ρ}} p^{o(1)}≤T^{1−ρ+o(1)}`, since `p^{−ρ}≤T^{−ρ}` and `p^{o(1)}=T^{o(1)}`.
* X: `p^{1−ρ+o(1)}≤T^{1−η}` when `T≥p^{1−η}` and `η=ρ/4`.
* Y: the dividend is independent of p given m (c=1, and v is supported on m). `4m|pR+1` fixes p mod 4m, giving
  `O(P/m+1)` choices of p. The total is `P^{o(1)}(P log P+PT P^{−ρ})≪(P/log P)T^{1−η}`, using `T≥P^δ`.

All three ✔. The phrase "after decreasing ρ below δ" is unnecessary but harmless.

**Growing A.** `α=(A/L)^{1/4}→0` and `α≥L^{−1/4}`, so `α log p≫log log p`. ✔ The smooth-row count is
`∑_R∑_{q^j|N,q≤p^α}log q≤T∑log q/(q−1)+3π(p^α)log p≪Tα log p+p^α log p`. Each smooth row costs `≥(δ/2)log p`, so there
are `≪_δ Tα+p^α=o(T)` smooth labels. The count of R with `q^j|N` is one class mod `q^j` (mod `4q^j`), and p is invertible
there since `q<p`. ✔

Take `D=q>p^α`, `e=v_q(w)`, `|e|<A/α`, `F≤A`. The exponent in (5) is `O((1+A+A/α)/L)`, which is `o(α)` because `1/L`,
`A/L=α⁴` and `A/(αL)=α³` are all `o(α)`. This matches the note's `A/(α²L)=α²→0`. ✔ The sums are `Tp^{−α(1−o(1))}=o(T)` (S),
`p^{1−α+o(α)}=o(T)` (X), and `P^{1+o(α)}log P+PT P^{−α+o(α)}=o(PT/log P)` (Y). On X this needs `T≥p^{1−α/2}`, which is
exactly what the enlargement `α≥2log(p/T)/log p` provides. It keeps `α=o(1)` iff `T=p^{1−o(1)}`, and enlarging α only
lowers E. ✔ Uniformity in T over `[p^δ,p/2]` holds, since `p^α/T≤p^{α−δ}`. ✔

**Last paragraph.** Removing `o(T)` labels for X and for S from §10's `1/8+o_δ(1)` event (T in `[p^δ,p/2]`, which includes
`p^{1−o(1)}`) preserves `1/8+o(1)`. ✔ It correctly declines the extension to Y at every prescribed prime. ✔

## 2. Replay (independent, one process, sympy, <45 s, `ulimit -v 2e6`, mktemp scratch)

Script (not committed; logic summarized): for each R in the dyad, enumerate **all** words w supported on the face's Z with
`∑|v_q|log q≤A log p`, and keep the ones with `w≡−1 (R)`. For each hit, build the floor/ceiling allocation and check **every**
allocation group (not only the largest) for:
* `D|N`;
* `rad B(v)|pm` (resp. m on Y);
* `B(v)≤B(w)`;
* the divisor test `R|num(1+v(c/4m)^e)`.

Also check the half-mass claim at `|e|≤4A/δ` with `δ=log T/log p`. Results, all with 0 violations:

| face | p | T | A | words | labels / all |
|---|---|---|---|---|---|
| S | 10009 | 1000 | 1.5 | 14 | 6 / 250 |
| X | 10009 | 2500 | 1.0 | 10 | 5 / 625 |
| Y | 1009 | 200 | 1.0 | 0 | 0 / 50 |
| Y | 1009 | 100 | 1.6 | 64 | 4 / 25 |
| S | 1009 | 300 | 2.0 | 28 | 9 / 75 |

This checks the reduction identity and the allocation lemma exactly on small cases. Such small p say nothing about the
asymptotics.

## 3. Required fixes (wording; no change to the mathematics)

1. **§11 "Eliminating…", sentence "for the proof use just the integer exponent `e=v_q(w)`".** This contradicts the
   Fixed-A paragraph, which uses floor/ceiling allocations of `v_q(w)/a` and not `v_q(w)`. Rewrite it as: e is an integer
   allocation; `e=v_q(w)` only in the growing case with `D=q`.
2. **§11 reduction.** State why every denominator is a unit mod R: `gcd(N,R)=1`, with `R<p` used on X. Also state that
   the dividend is nonzero.
3. **§0 Supplement §11.**
   * Replace "Almost all those labels miss even much larger costs" by the exact scope: cost `≤p^{A(p)}` with
     `A(p)=o(log log p)`; S at all `p^δ≤T≤p/2`; X only at `T=p^{1−o(1)}`; Y only on average over `p∈(P,2P]`.
   * State that fixed-A X needs `T≥p^{1−η(A,δ)}`.
   * Label the final GRH corollary "PROVED rel. Dirichlet GRH via §10".
   * Add "Chebyshev/PNT upper bound" to the inputs for Y.
4. **Optional.** Give the explicit exceptional rate in the growing case, `O_δ((A/L)^{1/4}+…)`, and drop "decreasing ρ below δ".
5. **Context, for priority.** At A=2 (all payments have `B(w)|Z≤p²`), the result gives an unconditional `T^{1−η}` count of
   paying labels per dyad. For `T≳p^{3/5}` this is weaker than the Elsholtz–Tao bound `f(p)≪p^{3/5+o(1)}` (each label is a
   distinct first slot, by §5), so it is new only as a statement about supported −1 words, or about small dyads. Add one
   sentence so that nobody reads it as a new payment bound. I did not check whether E–T's Type I/II divisor arguments
   already give the A=2 specialization.

## 4. Proposed FRONTIER line: ACCEPT-WITH-FIXES

Its substance is correct. Suggested wording:
> SHELTER §11 (PROVED, elementary, no BP): for each large prime `p≡1 (4)` and dyad `T<R≤2T`, `R≡3 (4)`, `p^δ≤T≤p/2`, labels
> with a supported `w≡−1 (R)` of cost `≤p^A` (A fixed) number `≪T^{1−η(A,δ)}` on S, and on X when `T≥p^{1−η}`. On Y the
> same holds on average over `p∈(P,2P]`. With cost `p^{A(p)}`, `A(p)=o(log log p)`, almost all labels miss on S, on X at
> `T=p^{1−o(1)}`, and on Y on average. Exceptional paying labels are not excluded.

Why: "full-scale X" is ambiguous between `T≥p^{1−η(A,δ)}` (fixed A) and `T=p^{1−o(1)}` (growing A). The dyad and residue
conditions belong in the line.

## 5. Coverage

**Checked:** every step of §11; the §0 Supplement §11 line; the proposed FRONTIER line; the §5 budget formulas (as stated)
and their interface; an exact small replay of the reduction and allocation.

**Not checked:**
* §10 itself (assumed);
* the Mertens and Chebyshev constants beyond order of magnitude;
* asymptotic numerics;
* priority against Elsholtz–Tao and the classical literature;
* other sections and other notes.
