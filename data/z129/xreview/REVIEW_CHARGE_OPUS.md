# Hostile cross-lab review: z129 CHARGE (Opus)

Object: `git show 8c30c331b:notes/z129/CHARGE.md`. The diff `99168bf2a..8c30c331b` contains only this note (two commits,
`2f6ed7e40` and `8c30c331b`), with no scripts or data. Reviewer: Claude Opus (side agent z129-rcharge), hostile, cross-lab
to the Astra author. Scope: §§0–4 in full. Inputs I read: SWAP §§1–4, DEFECT §§1–4, SCARCITY §1 and REMDESC §1 (state
definition) at `99168bf2a`.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error in §§1–4. The two lock lemmas (§1 with a ceiling, §3 unrestricted) are correct and elementary.
I checked them line by line and ran exhaustive toy tests; there were no counterexamples. The §2 adaptation of SWAP and the
§4 adaptation of DEFECT §3 are sound at the exponent level. Nothing claims ES, and nothing needs a CLAIMED flag. The fixes
are about scope: the note does not say that its "old minima" are inflated free parameters. At every such p a level of the
**same shape** built from the least root is locked at a polylogarithmic minimum, or pays outright. So neither "drop" lowers
any minimum that matters (F1 below). Triage NULL is correct.

## 1. Line-by-line checks

**§1 (ceiling lock).** p≡1 (4) and t≡3 (4) give k≡3 (4). Let `G d² h² ≤ (Gd)² h² ≤ C²W²`.
* Type I is excluded because `0<1+4Gu²<k`.
* Type II gives `k | 4(Gu²−U²)`. The condition D≤C gives `4U²=4D²W²<k`, so `|Gu²−U²|<k/4` and therefore `Gu²=U²`.
* Hence G is the square of the integer `b=U/u`. From `d|x/b²` we get `bd|(U,x)=D`, so `h≥W`.

Correct. The note does not say that D≤C is used exactly for `4U²<k`; this is harmless.

**§3 (unrestricted lock).**
* `x≡−R (k)` holds since `p≡−4R`. `(x,k)=1` since `p∤k`, so G, d and v are units mod k.
* II: `Gd(dh²+v)≡0`. I: multiply by v, using `4dh²·x≡−4Rdh²`. Both parts of (3) are correct.
* In I, `v=4Rdh²` would give `R|x`, so `U|x/g` and `W=1`. Correct.
* The dichotomy: II gives `v≥k/2` or `d≥k/(2W²)`. I gives `v≥k` or `d≥k/(4RW²)`. Hence `d≥k/(8RW²)` covers both. Correct but loose.
* Case 1 uses `d≤x/v≤2x/k`, so `4Gu²=4xdh²/v≤16x²W²/k²`.
  * I is impossible.
  * In II, `|Gu²−R|<k` gives `Gu²=gU²`. Comparing squarefree parts gives `G=gb²`, `bu=U`, and then `bd|D`, `h≥W`. Correct.
* Case 2 uses `Gv²=xv/d≤x²/d²`.
  * Multiplying (3) by Gv is valid and gives the displayed congruences.
  * Both terms of (2)'s second line are exactly what is needed: `Rh²≤4R²W²` for II and the sum for I.
  * In II, `Gv²=Rh²` gives `G=gb²`, `bv=Uh`, so `x/g=b²dv=bd·Uh` is a multiple of U. This contradicts W>1. Correct.
* The minimizer statement is correct: every minimizer is Type II with `Gu²=R`. The ES corollary via SCARCITY §1 is correct.
  The case `k|a+b` gives II with `G=x/(ab), u=a`, since `p+4ca²≡4ca(a+b)`. The case `k|4a²c+1` gives I. Both have debt 1.
  Since `x<p`, the case `p|x` does not arise.

Remark the note omits, useful for scoping: from `tx=p(t+1)/4+R`, every prime of g, and of D, divides `(t+1)/4`. So the lock
lives only where g and D are bounded by the tiny cofactor, and `W≥U/((t+1)/4)`. The case W=1 is exactly the classical
large-level Type II identity. The lemma is a rigidity refinement of that family.

**§2.**
* `t x₀=p(t+1)/4+W²` is correct, and `D=1` follows from W being rough.
* (1) holds since `4C²W²≍p^.94<k₀≍p/t`.
* (2) holds with the larger left side `≍t²W⁸=p^{.56+o(1)}`.
* The partner bound `W(k₀−W)>x₀≈(t+1)k₀/4` holds since `W≫t`.

The adaptation of SWAP:
* t must be excluded from {ℓ, t_SWAP, f}. This matters because `(p/ℓ)=−1` too, so `t=ℓ` is possible otherwise. It must also
  be excluded from B. The note does both.
* W is a unit at t, and Z is not sieved at t. This is needed, since `M+W²≡0 (t)` can happen in our class. `t∤k` is handled
  by inclusion–exclusion.
* All moduli stay below `p^{2ρ}`.
* Only k-roughness, W-roughness and sign rank are used downstream; Z-roughness is not. I find no gap.

The recipient:
* `(V,k)=1` always, since `q|V,k ⇒ q|p`. So "not dividing k" is vacuous.
* `d=(PW/G)(r,V)` is correct.
* The `(r,V)=1` sieve cost is `2^s`, with surviving fraction at least `2^{−s}`. That gives `r≤k p^{o(1)}` and `r≤Wp^{−ρ/2}`
  eventually. The onset is astronomical, at about `log log p≳3·10^{10}`; the note gives no onset.
* Credit PW is at most C.

Optional: the exact-credit sieve is unnecessary. SWAP's `r<k/2` already gives credit `PW(r,V)` with W dividing it, below C.

**§4.**
* m≡3 (4) makes H integral. `m|4p+b²` gives `m|p+Hb²` and `m|p+4H²b²`, since `4H≡1 (m)`.
* `x₁=HI`, `(b,I)=1` and `D=H` all hold, so `W=b`.
* `k₀,k₁≡3 (4)`, with `k₀≍p/t` and `k₁≍p/m=p^{.95}`.
* (2) at k₁ has left side `≍H⁶b⁸=p^{.7}`.
* The orientation `t∤4H−1` holds for one root, since both failing would force `t|2`.
* The prescriptions at 2 and 3 are possible (H odd; H≡2 (3)).

The sampling:
* The exponents check: `.0225`, `.00625`, `.0196875`, `φ(PM)p^{−.0197}→0` and `(1/√2)^{J/8}=e^{−.0433J}`.
* The primes of P dividing j number `o(J)`, and the Markov and Erdős–Turán orders are correct.
* The conditioning order matches DEFECT §3, with N=1 and J halved.
* `b/H<8e^{−.001J}≤e^{−.0008J}` needs `J≳1.04·10⁴`, so `log p≳10^8`. This is not stated.

Compactness:
* At k₀ we have `2x₀/k₀≈(t+1)/2<H`, so no compact II state exists.
* At k₁ we have `2x₁/k₁≈(m+1)/2≈2H`, while a minimizer has `Gu≥Hb`. So no minimizer is compact.
* Compact states at k₁ that are **not** minimizers are not excluded (see F3).

## 2. Hostile findings (falsifiers and plausible failure points)

**F1 (major scope omission, required fix): the old minima W and H are inflated free parameters.** Let t be the split prime
(≤L⁸ under GRH; at hard primes t≥11). Let `w≤(t−1)/2` be the least positive root of `4w²≡−p (t)`, and take
`k=(p+4w²)/t`. Then (2) holds trivially, since every quantity is polylogarithmic. By §3 this same-shape level either pays
(W=1) or is locked with exact unrestricted minimum `≤t/2=(log p)^{O(1)}`.

That minimum is far below both §2's old W (`p^.07`) and §2's recipient debt r (`≍p^{.07−ρ}`). It is also below §4's H and
b (`p^{.05}`). So no CHARGE comparison lowers a minimum over levels at p, nor even over locked levels of the same shape. The
pair is engineered in the same way as SWAP and DEFECT (cf. DEFECT §3 Limit). Since k₀ has no compact II state, there is also
no comparison with REMDESC chamber minima Δ.

Toy confirmation: the script `cheap.py`, run on 667 hard primes in `[10⁸,10⁸+4·10⁵]`.
* Least t: at most 71.
* 218 primes pay at the least-root level.
* The other 449 have exact min debt equal to the least-root W (at most 31), verified exhaustively; 77 of them also satisfy (2).

**F2 (required): §0 "has debt ≤Wp^(−ρ/2)" reads as a minimum.** It is one exhibited lift per type. The recipient minimum is
not computed and not locked; §2's last paragraph says the latter.

**F3 (required): Scope "In §4 even the recipient is noncompact" overstates.** What is proved is that no k₁ minimizer is
compact. Compact II states with debt in `[b,(2+o(1))H)` are not excluded.

**F4 (required, wording): §3's "no compact Type II state at all" needs `W>2x₀/k₀≈(t+1)/2`.** The note's `p^{o(1)}<W`
states this, but the dependence should be explicit. At toy scale it fails. Script `compact.py`: of 1,059 §2-shape locked
toys, 123 have compact II states, typically the minimizer itself with e=1, e.g. `p=40059377, t=11, W=2`. Restricted to
`W>2x/k`, 0 of 549 do.

**F5 (required): §4 never states the class of p.** It should say "sufficiently large hard p" or "p≡1 (4)". It should also
state the astronomical onset (as above), as DEFECT §0 does.

**Not failures, checked and fine:**
* The lemma is sharp-ish: without (2) the conclusion does fail. For instance `p=30013, t=19, U=23` has a II lift with
  debt 4<23. In 16,768 sampled instances that violate (2), 64 have debt<W.
* Both types are genuinely covered: Type I is excluded in both cases of §3.
* G need not be squarefree.
* The F1 screen for odd squares holds: a prime t≡3 (4) cannot have `(−s²/t)=1`. §3 itself is a one-x statement and is
  harmless at any odd n with `(x,k)=1`.

**Optional:**
* Strengthen §4: every k₁ minimizer has credit `b′H`, a multiple of H. In the §2 old level the minimizer `G=1,u=W` is
  unique. The proof of §3 gives both; the toys confirm the first.
* Notation: t means both SWAP's and CHARGE's prime in §2 ("outside its original J"), and b means both the §3 square root
  and the §4 debt.
* The label could add "Linnik/GRH split-prime supply" to §4. It is covered by "Dirichlet GRH as above".

## 3. Replays (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each run under 4 s, one process; not committed)

Core method: the lifts with debt ≤W are a finite set. They are the triples (G,d,h) with `Gd|x`, `h≤W` and
`gcd(h,x/(Gd))=1`, which is exactly `d=(u,x/G)` for `u=dh`. Test `k|T+4Gd²h²` for T=1,p. For ES at x, test independently
whether some divisor e≤N of N² satisfies `e≡−N (k)`, where N=px.

| check | instances | failures |
|---|---|---|
| §3 lock, exhaustive (p from 2·10⁵ to 4·10⁷, t≤39 odd, g∈{1,2,3,5,6,7}); includes g=2,3, 481 with D>1, W=2–4, t up to 27 | 10,275 | 0 |
| §3 corollary: no ES completion at that x (direct divisor test) | 1,200 | 0 |
| §1 ceiling lock, exhaustive with credit ≤C | 401 | 0 |
| §4 algebra (all identities, D values, ≡3 (4), range) | 3,400 | 0 |
| §4 exhaustive locks with (2): k₀ 672, k₁ 90; all k₁ minimizer credits multiples of H | 762 | 0 |
| §2/§3 no compact II state at k₀ when W>2x/k | 549 | 0 |
| F1 least-root locked levels at hard primes | 667 | — |

**Not checked:**
* No reproof of the GRH character estimate or the SWAP §§3–4 sieve and van der Corput (taken as reviewed rel. SWAP).
* No numerical test of the asymptotic regimes of §§2,4 (impossible).
* No toy of the §2 recipient (SWAP machinery).
* No priority search beyond a grep of FRONTIER, STATUS and z128.

## 4. Triage and master-file advice

Triage **NULL** is agreed. STATUS delta: none.

Optional: add one clause to the existing FRONTIER §7 "Repeat a whole-cofactor switch" bullet. Its credit-ceiling question
is answered for a different, noncompact old level: there is an exact unrestricted lock at `k₀=(p+4W²)/t`, the recipient is
under ceiling `p^.4`, and the recipient is not locked. It should add the F1 caveat: least-root levels of the same shape are
locked at a polylog minimum or pay. This is not a new row.
