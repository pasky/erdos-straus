# BACK — the inverse image of a paid reset

## §0

Result: Outside `≪X/(log X)²` integers `p∈[X,2X]`, no small-width PIVOT (7) chain of length `J≥C√(log log X)` with the aggregate factor budget (3) reaches defect `≤H=exp(ηJ²)`, even testing fresh diagonals `E≥√p/H` from (4) with coefficients `≤H` in absolute value; §6 gives a separate Type I exit with `v∤q` on a progression.  Label: PROVED (elementary except for Mertens and Brun–Titchmarsh; prime-density and infinitude interpretations use the fixed-AP PNT).
Scope: §1 gives the exact reverse test at prescribed p. §§2–5 are an obstruction to programming endpoints, **not** to the long drops of [PIVOT §7](../z121/PIVOT.md) themselves. No prime bands, sign, fresh-factor hypothesis, or bound on the initial level. The last five multiplier pairs need no factor budget. The constants are unspecified; `J≤2 log log X` eventually, so the length range needs `log log X ≥ C²/4`. Shorter paths, high factor counts, fresh sites with smaller E, links with larger coefficients and ordinary ES remain open.
Review: [Opus cross-review](../../data/z122/xreview/REVIEW_BACK_OPUS.md) at `d8566614b`, ACCEPT-WITH-FIXES (R1–4 applied, including the coprimality repair in §6; independent finite checks in review §4).
Triage: BARRIER-SCOPED
STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | In §1, `N ≡ −1 mod 4gk`, `N ∣ gp+k` force Jacobi `(p/N)=−(gk/N)=−1` by reciprocity. The §6 family has a negative sign too. No mixed solutions are excluded. |
| F2 numerator eight | No extra even factor in the multiplier D is required. The endpoint would need it for eight ([EISEN §6](../z114/EISEN.md)); no inference at 131 or 241. |
| F3 composites | The negative estimate counts integers, with no inference of Type II even at a nonsquare such as 4545. |
| F4 restricted zeros | In fact PIVOT (7) forces `4^J ∣ g` at a direct terminal. This is not ★ nor all Type II. No positivity claim at the 14 ★ zeros, 3361 or the López-line zeros. |

**Screen.** The divisor in §1 really has a tied modulus. Counting many near misses cannot buy it. We vary p only to disprove universality of this construction; even restricting to soluble hard primes costs nothing at the scale of the obstruction (e.g. impose also `p ≡ −1 mod 11`, yielding ★ with letters `1,(p+1)/11,3`). No conclusion on any one proposed counterexample to ES.

## 1. Reverse programming at one p

Here p is prime. Use positive integers, with lowercase letters at the current site:

    q = 4st−1,   w = qu−pt,   r = 4vw−q,
    a = vδ,      q′ = δ(4uv−1),   u′ = q/a,   t′ = 4t,   w′ = r/v.       (1)

These are PIVOT (7). An arithmetic step requires `a|q` and `q′ ≡ −1 mod 4t′`. The width guards below are additional. Write g for the **new** level `t′`, k for the desired **new** width `w′`, and N for `q′`. To program a terminal `r′=1` choose `4|g` and `k,v,δ` first. The exact test, without presupposing a solution, is

    ak ≡ 1 mod g,     N | gp+k,
    N ≡ −1 mod 4gk,   N ≡ −δ mod 4a.                                  (2)

Indeed `j=u′` satisfies `Nj=gp+k`, `aj=q≡−1 mod g`. In particular `(j,g)=1`, `j≡−k mod g`, and the two ties on `N+1` (including `4k | N+1` for the terminal) give `4gk | N+1`. Conversely recover

    j=(gp+k)/N,    q=aj,    u=(N+δ)/(4a),    t=g/4,
    w=(δj+k)/4,    r=vk,    D=(N+1)/(4gk),    v′=gD.

All integrality conditions follow by substitution; e.g. `w=qu−pt`. The penultimate least-v test is exactly `(v−1)k<δj`; `p>16w²` is `(δj+k)²<p`. Test any desired signs and earlier steps separately. We obtain `p=4Djk−(j+k)/g`, giving denominators `Djk,pgDj,pgDk`. At J steps `g=4^J t₀`; there is no freedom to cancel that factor by splitting a common gcd out of the endpoint.

**Cheapest overlap.** The two classes in (2) are compatible iff `δ≡1 mod 4d`, `d=(a,k)` (given `ak≡1 mod g`). Their joint modulus is `4gk·a/d`. At `g=4,8`, any odd k allows `v=k,δ=1`; the second class then costs nothing, but the divisor in the first is still needed. This choice has old defect `k²` and `u=gD`. After even **one** earlier step u must be odd, as must v. Then `N≡−1 mod 8` forces `δ≡5 mod 8`, so `δ≥4d+1`, and the extra modulus factor `a/d` exceeds `4v`. Assessment: cheap overlap is not an iterable replacement for the fractional-part window.

There is a similar asymmetric Type I attempt. Drop the new tie on N and replace the first congruences in (2) by `ak≡p mod g`, `N≡−p mod 4gk` with `(p,g)=1`, keeping `N | gp+k, N ≡ −δ mod 4a`. These are again equivalent to the corresponding last factorization with `aj≡−1 mod g` (now `pj≡−k mod g`). Then `x=(p+N)/4` gives denominators `x,pjx/k,jx/g`. The extra congruence is compatible only if `δ≡p mod 4d`, and if `k<p` then `k|j+g` since `N(j+g)=g(p+N)+k` and `(N,k)=1`. We do not obtain this divisor either. The obstruction below concerns (1), not this change of sheet.

## 2. A restriction with no scale schedule

Let `X→∞`, `L=log log X` (natural logs). There are absolute `c,η>0`, C large, such that for each `J≥C√L` at most `X exp(−cJ²)` integers `X≤p≤2X` have the following configuration. In particular even the union over J has density zero among the primes in any hard class.

* A chain of J steps (1), with `0<w_i<√p/4`, `0<r_i<4w_i` at sites `0≤i≤J`, and

      ∑_{0≤i<J−5} ω(a_i) ≤ η J² / log L.                                (3)

  Here `ω` counts **distinct** prime divisors. No restriction on powers, reuse across steps, or sizes of the individual `v_i,δ_i`; no requirement on signs, strict drops, or the choice of `t₀`.
* Put `H=exp(η J²)`, `q=q_J, u=u_J`. A new positive site, not required to use (1) or keep any letters, has diagonal `E≥√p/H`, defect `1≤R≤H`, and

      E | A qu + B q + C′ u + D ≠ 0,    |A|,|B|,|C′|,|D| ≤ H.               (4)

  The coefficients are arbitrary integers. In particular **`r_J≤H` itself is excluded** outside this exceptional set: `q_J>√p` below and one takes `E=q_J`. No sign or width guard at the new site is needed.

In PIVOT §7, `ω(a_i)≤2` before the sign adjustments and `≤4` after them (the factors `λ_i,λ_{i+1}`), and `J≍L`. The theorem applies if one changes any of the CRT and rounding choices within the displayed hypotheses. In contrast, the theorem says nothing against the actual endpoint bound `r_J≪p^.4`, which is much larger than H. The point of (4) is to allow a completely new split and even a change of the level from `t_J`, not just the inverse image (2).

## 3. Size growth and the actual CRT index

Use `Z_i=√p/(4w_i)>1`. Since `r_i=v_i w_{i+1}<4w_i` and `q_i<4v_i w_i`,

    Z_{i+1}>v_i Z_i/4,    q_{i+1}≥4u_i v_i−1>pt_i/w_i,
    v_{i+1}>4t_i Z_i Z_{i+1},    Z_{i+2}>t_i Z_i Z_{i+1}².

Use inequalities only when the indicated indices exist. As in PIVOT §7, `Z_3>4`, `J≤2L` eventually; more precisely `log Z_i ≫ 2^i (1+log t₀)` for `i≥3` since `Z_3>4t₀`. Also

    v_{i+1} > 3 a_i u_i v_i/(16w_i) > (3/4)t_i Z_i² a_i,                 (5)

using `q_{i+1}≥3a_i u_i`. Hence, for `i≥2`,

    ∏_{j<i} a_j ≤ a_{i−1} (16/3)^{i−1} Z_i,

by bounding each earlier `a_j` by `(4/3)v_{j+1}` and telescoping the first Z inequality.

Fix `m=J−5`. Given the prefix multipliers through `a_{m−1}` (including the splits), propagate **only** the integrality of divisions from `q₀,u₀∈ℤ`. At step i the attainable `q_i,u_i` lie independently in single progressions of moduli `P_i,Q_i`, initially 1. For a nonempty step impose `a_i|q_i`, then use (1). Thus

    b_i=(P_i,a_i),   n_i=a_i/b_i,
    P_{i+1}=4a_i Q_i,   Q_{i+1}=P_i/b_i,   P_i Q_i=4^i S_i,    S_i=∏_{j<i} n_j.

Every `a_i` is odd, so the inherited part `b_i|S_i`, and `a_i|S_{i+1}`. No coprimality between different multipliers was assumed. In particular for `2≤i≤m−2`,

    n_i n_{i+1} ≥ a_{i+1}/S_i ≥ (3/4)(3/16)^{i−1} Z_i,                   (6)

by (5), `a_i≥a_{i−1}`, and the product bound. At least one of two successive fresh parts has enormous size, even if a large factor was deliberately carried through a reset.

Moreover `Z_{m+1}≤X^{1/32}` by four squarings to J. Thus `S_m≤(16/3)^m Z_m Z_{m+1}≤X^.1` by `a_{m−1}<(4/3)v_m`. Both `q_m,u_m` exceed `X^.4`: for u use `u_m>√p t_m Z_m/v_m` and `v_m<4Z_{m+1}`. Both moduli are smaller, so dyadically counting the two progressions in `q_m u_m=pt_m+w_m≤3X t_m` gives at most

    O(X t₀ log X / S_m)                                                   (7)

pairs. Here `log t₀≪2^{−J} log X` by growth. The estimate uses the product cutoff (sum the interval lengths for u against q dyads), not a square box of side `X t_m`.

## 4. Paying for the previous tie

For each fixed `t₀` we claim, summing over **all feasible** prefixes with (3),

    ∑ 1/S_m ≤ exp(−c₁ J (J+log t₀)).                                    (8)

The extra input not used by (7) is the inverse congruence: `a_{i−1} u_i≡−1 mod 4t_{i−1}` and `4a_i u_i=q_{i+1}+δ_i` give

    a_{i−1}(δ_i−1)+4a_i ≡ 0 mod 16t_{i−1},          1≤i<m.               (9)

This constrains the new factors **given the previous ones**. Every `a_i` is prime to `4t_i`.

Here are details of the weighted sum; constants in all `O` bounds can be taken independently of small `η≤1`. Put `M=⌊η J²/log L⌋`. List `m_i=ω(a_i)`, costing at most `(M+1)^J` lists. By (6), among disjoint consecutive pairs in `[⌈J/2⌉,m−1]` mark one index i per pair with

    log n_i ≫ 2^{J/2}(1+log t₀).

There are at least `J/6` marks for large J; allow all `2^J` choices. At each mark, some exact prime power `l^e` of `n_i` exceeds `(4t_{i−1})^8`, since `ω(n_i)≤M≤4L²` and `J≥C√L`.

Enumerate forward. Given the earlier choices, take the inherited part `b_i|S_i` with at most `m_i` distinct primes. There are at most M primes available. With a bound B on each exponent of `S_m`, the number of choices including splitting `b_i` between `v_i,δ_i` is at most `((M+1)(B+1)^2)^{m_i}` (ordered slots with blanks suffice). The fresh part `n_i` is a product of at most `m_i` prime powers, likewise split; allow up to `B+1` choices of the split per power. A power slot including a blank costs at most

    1+∑_{l≤X² prime, e≥1} l^{−e} ≪ L

with the weight `1/n_i`, by Mertens. This enumeration may overcount, since a prime may occur in both parts. Retain the actual gcd condition in defining a valid prefix, but drop it for these upper bounds.

At a mark choose the large power slot (at most `m_i` choices). If `e≥2` its weighted sum is `≪(4t_{i−1})^{−2}` by using `∑_{l,e≥2} l^{−3e/4}<∞` (l prime). Otherwise, after fixing the other slots and the split, (9) fixes l in a single reduced residue class modulo `d=4t_{i−1}`. For l in v divide the congruence by four and invert the other factors of `v_i δ_i`; for l in δ use `(a_{i−1}+4v_i)δ_i≡a_{i−1}` whose right side is a unit. Thus

    ∑_{d⁸<l≤X² prime in that class} 1/l ≪ L/φ(d) ≪ L²/d

by Brun–Titchmarsh on dyads and Mertens. This estimate is uniform in the fixed other slots. It applies also to a prime in the inherited part: if earlier choices leave only that prime possible in the fresh slot, enlarging the sum to all primes in the class is still an upper bound. These step bounds can be multiplied by successive summation, since they are uniform in the previous valid choices.

Consequently the log cost is at most

    −∑_{marked i} log(4t_{i−1}) + O((J+M) log((B+1)(M+1)L)).              (10)

The saving is at least `c₂ J(J+log t₀)` with absolute `c₂>0`. To justify the exponent overhead, first take `log t₀>L³`; even `B=⌈4 log X⌉` suffices by §3 and the error `O((J+M)L)` is negligible. Otherwise take `B=⌈L⁶⌉`. If this bound fails, some fresh slot has exponent `>L⁶/J`, costing `≪exp(−c₃ L⁵)` by the geometric tail of `∑_{l≥2} l^{−e}`. Use the crude B and no marks for that exceptional sum, specifying the slot and paying `O((J+M)L)` on the log scale. This is negligible even for `log t₀=L³`. With `B=⌈L⁶⌉` the error in (10) is `O(J log L+η J²)`. Take η sufficiently small. This proves (8).

## 5. From pairs to all fresh large diagonals (4)

By (7)–(8) the number of possible pairs at m is at most `X t₀ exp(−c₄ J(J+log t₀))`, taking C sufficiently large. At each subsequent transition a pair has at most `τ(q)²` images, since `vδ|q`. For `Y=3X t_J` the sum of `τ(q)^4` over all `qu≤Y` is `≪Y(log Y)^{16}`. Here and below use the elementary fixed moment bounds `∑_{n≤Y}τ(n)^h≪_h Y(log(2Y))^{2^h−1}` for positive integer h, e.g. by `τ^h≤τ_{2^h}` (encode the membership of each exponent layer in a tuple of h divisors) and harmonic summation. Cauchy–Schwarz five times therefore leaves at most

    X t₀ exp(−c₅ J(J+log t₀))                                             (11)

pairs at J, increasing C if needed. Explicitly a bound N at m becomes `N^(1/32) (Y·polylog Y)^(31/32)`, so `c₅≍c₄/32` after absorbing `log(Y/(Xt₀))=O(J)` and `O(log log Y)=O(L)`. We fix a small initial upper bound on η, then `c₁` through `c₅` uniformly, then shrink η and finally enlarge C. No multiplier budget on these last steps was used.

For a proposed fresh site, put `z=ŝ ŵ` with hats on its letters. As in [REM §1](../z121/REM.md),

    z | ((E+1)/4)((E+R)/4),     4z ≡ −p mod E.

Thus the old width satisfies `w_J ≡ qu+4t_J z mod E`. Since `0<w_J<√p/4` and `E≥√p/H`, each z costs `O(H)` possibilities for the old width, hence for p. This uses the **large** diagonal guard and no assumption on new exponents. Put

    F_R(n)=∑_{E|n, E≥√X/H} τ(E+1)τ(E+R)       (n≥1).

For each `1≤R≤H` and fixed positive integer h,

    ∑_{n≤Z} F_R(n)^h ≪_h Z(log X)^{O_h(1)}         (1≤Z≤X³).             (12)

Indeed bound the h-th power by `τ(n)^{h−1}` times the sum of the h-th powers of the terms. Write `n=Ef`, use `τ(Ef)≤τ(E)τ(f)` and sum over f. The remaining harmonic sum over E costs a log power by Hölder and the fixed divisor moments on dyads (`R≤H=X^{o(1)}<E`).

For each fixed polynomial `P=Aqu+Bq+C′u+D` of (4),

    ∑_{qu≤Y, P≠0} F_R(|P|)² ≪ Y H² (log X)^{O(1)}.                       (13)

If `A≠0`, the multiplicity at a signed value n is at most `2τ(|A n+BC′−AD|)` by factoring `(Aq+C′)(Au+B)`. The zero product gives `|n|≤2H²` and contributes nothing. Apply Cauchy–Schwarz over `|n|≤4HY`, (12) with `h=4`, and the ordinary second moment over nonzero absolute arguments `≤6H²Y`, each repeated at most twice. If `A=0` and `|n|≥√X/H`, one of `|Bq|,|C′u|` is `≥|n|/3`. The other variable is at most `3HY/|n|` and determines this one. Now use (12) with `h=2` and dyadic summation. Smaller n cannot contribute.

Apply Cauchy–Schwarz to (11) and (13), multiply by `O(H)` for the widths and sum over `O(H⁵)` choices of R and coefficients. This gives at most

    X t₀ exp(−(c₅/2) J(J+log t₀)+O(J+L)+7η J²)

integers for each fixed `t₀`. Shrink η and enlarge C once more (the saving constants in (8), (11) can be fixed uniformly after the first smallness choice). Sum over `t₀≥1` by the convergent power bound. Finally take C large enough that `c C²>2` for the density assertion. This proves §2. ∎

The critical restriction is (9) on **unscheduled** factors, not the sparseness of any preselected set of bands. For a different use of sparse products `qu`, compare the parallel z122 FAN lane (not an input).

## 6. Break the shared label on the last move

Here p is prime, `p∤q`, `0<r<4w<√p`. Do **not** insist on `v|q`. Retain the old factorization but strip the common factor d, and choose a tilt δ:

    d=(v,q),   m=v/d,   δ|q/d,   j=q/(dδ),   T=4mt,
    k=r/d=4mw−δj,    N=δ(4uv−1),    Nj=Tp+k.

This is the Type I cut of [ESCAPE §1](../z121/ESCAPE.md) on the stripped data `(T,k)`; no new family of ordinary solutions is claimed. The exact test can now be performed at the **old width**:

    4Tk | p+N    iff    δ ≡ p mod 4m,
                        dδu + (p−δ)/(4m) ≡ 0 mod 4t,
                        k | w+δt.                                       (14)

Indeed `q/d` is prime to m and to `wt`, so k is prime to `4mδj`, and it is also prime to p since `k<p`. The first two tests give exactly divisibility by `4T`. Use `j(p+N)=p(j+T)+k` and `δ(j+T)=4m(w+δt)−k` to see `k | p+N` iff `k | w+δt`. If a prime ℓ divides `(k,t)`, then `ℓ|N` by `Nj=Tp+k`, so both sides of (14) are false. Otherwise `(k,4T)=1` and the tests combine. The denominators are `x,pjx/k,jx/T` with `x=(p+N)/4`. In particular δ need **not** be 1: the requirement `m | (p−1)/4` of the untilted test is replaced by a specific class of an actual divisor of `q/d`.

**Finite check (direct substitution and trial division).** Take `p=161569` (289 mod 840, trial division through 401) and

    (t,q,u,v,w,r)=(4,1935,334,35,14,25),
    (d,m,δ,j,T,k,N)=(5,7,9,43,112,5,420831).

Direct substitution gives `(p−δ)/(4m)=5770`, `dδu+5770=20800`, `w+δt=50`. The denominators are `145600,202310239040,55900`. Yet `v∤q` and even `7∤(p−1)²`. The example persists for primes `p≡161569 mod (840·1935·2240)` with `u=(4p+14)/1935`: the inputs to (14) retain their required residues, the progression is reduced, and `χ_p(q)=−1` by reciprocity (`1935^{80784}≡−1 mod 161569`).

**Gap and next bridge (Assessment).** Try choosing the **uncancelled** factor m and the divisor δ first, then varying d and j to synchronize `4mw−δj | w+δt` with the single u digit in (14). This does not require the terminal tie `N≡−1 mod 4T` of (1). In particular one can seek `m∤(p−1)²` unlike a shared-v exit, but one still needs the two divisibilities at the same launch. Neither that supply at prescribed p nor a continuation of the high-factor-count (1) chains to a terminal is established.
