# BACK — the inverse image of a paid reset

## §0

Result: Outside `≪X/(log X)²` integers `p∈[X,2X]`, no small-width PIVOT (7) chain of length `J≥C√(log log X)` with the aggregate factor budget (3) reaches defect `≤H=exp(ηJ²)`, even testing fresh diagonals `E≥√p/H` from (4) with coefficients `≤H` in absolute value; §6 gives a separate Type I exit with `v∤q` on a progression.  Label: PROVED (elementary except for Mertens and Brun–Titchmarsh; prime-density and infinitude interpretations use the fixed-AP PNT).
Scope: §1 gives the exact reverse test at prescribed p. §§2–5 are an obstruction to programming endpoints, **not** to the long drops of [PIVOT §7](../z121/PIVOT.md) themselves. No prime bands, sign, fresh-factor hypothesis, or bound on the initial level. The last five multiplier pairs need no factor budget. The constants are unspecified; `J≤2 log log X` eventually, so the length range needs `log log X ≥ C²/4`. Shorter paths, high factor counts, fresh sites with smaller E, links with larger coefficients and ordinary ES remain open.
Review: [Opus cross-review](../../data/z122/xreview/REVIEW_BACK_OPUS.md) at `d8566614b`, ACCEPT-WITH-FIXES (R1–4 applied, including the coprimality repair in §6; independent finite checks in review §4).

**Round two (§§7–10, after `5e765f9f0`).** Result: At each sufficiently large hard prime the unscheduled tilted first step prepays the b-parts of both the I digit and the opposite II digit for any odd `1≤b≤p^.00001`. Two **separate** constructions supply a large prime on the respective inventories and nearby signed launches. On the I side the test within that class is equality to the prime, with agreement modulo δ (not necessarily its full power in N) and in Jacobi sign.
Label: PROVED rel. Lean-checked Dirichlet GRH (unrefereed; [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md)), Vaughan's identity, the second derivative estimate, Erdős–Turán, Mertens and the dimension-one lower linear sieve.
Scope: No final equality forced. **Assessment (heuristic only):** under §10's uniform residual-class model the fixed pins typically leave at most `p^(−.0077+o(1))` expected completions of (18); even one unpinned pair of dyadic bands would give order `1/log p`. The shared static price argument cannot combine even two small prices for `ℓ|f|bℓ` in these banks.
Review: [Opus round C](../../data/z122/xreview/REVIEW_BACK_OPUSC.md) at `22216907f` on `5e765f9f0..b262ade4b` (round-two §0, screens and §§7–10 only), ACCEPT-WITH-FIXES, R1–6 applied. Algebra, exponents, §7 example and independent toy replay (§1 of review); not a detailed audit of Vaughan log losses/separation, sieve or discrepancy constants, GRH errors beyond exponents, or sibling comparisons (review §4).

Triage: BARRIER-SCOPED (§§1–6,10); scoped pointwise partial supply (§§7–9, WAVES only)
STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | In §1, `N ≡ −1 mod 4gk`, `N ∣ gp+k` force Jacobi `(p/N)=−(gk/N)=−1` by reciprocity. The §6 family and the sign selectors in §8 use negative symbols. No mixed solutions are excluded. |
| F2 numerator eight | No extra even factor in the multiplier D is required. The endpoint would need it for eight ([EISEN §6](../z114/EISEN.md)); §7 uses only the factor four in the denominator tests. No inference at 131 or 241. |
| F3 composites | The negative estimate counts integers; §8 uses primality in the GRH characters and QR. No inference of Type II at 4545. |
| F4 restricted zeros | In fact PIVOT (7) forces `4^J ∣ g` at a direct terminal. §7 instead permits both I and II and moving levels. No positivity claim at the 14 ★ zeros, 3361 or the López-line zeros. |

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

## 7. Round two — two ways to spend the same first step

Use the letters of §6 without its size restrictions on r or w, with `p≡1 mod 8` prime. Choose an odd b and insist on two partial payments at once:

    T=4mt,    k=bz,    Nj=Tp+k,    (k,NTp)=1,
    N≡−p mod 4Tb,       j≡−1 mod 4Tb.                                  (15)

Here z is a new letter. In fact (15) forces `T≡1 mod b`: multiplying the two classes gives `k≡p(1−T) mod 4Tb`, and `b|k`, `(b,p)=1`. The identities of §6 give a fork on the **opposite** diagonal as in [EVEN §1](EVEN.md) (comparison at `48181c76a`; rederived here, not using its supply). Take

    q*=j,    t*=mt,    v*=1,    u*=(N+1)/4,    w*=(j+k)/4,    r*=k.

Indeed `ju*−pt*=w*`. We have `k≡1 mod 4`, so `ka−w*=t*` at some positive integer a iff `k|j+T`. The launch and this fork have **the same** live Type I digit:

    I:    k | w+δt   ⇔   k | j+T   ⇔   4Tk | p+N   ⇔   z | (p+N)/(4Tb).
    II:   4Tk | j+1  ⇔   z | (Tp+N)/b.                                    (16)

For I use `4m(w+δt)=δ(j+T)+k`, `j(p+N)=p(j+T)+k` and (15). In particular `b|j+T` since `T≡1 mod b`, hence `b|w+δt` since `(b,4m)=1`. For II use `N(j+1)=Tp+N+bz` and `(N,z)=1`. Beyond the defining launch identities, both criteria need only (15) and `δ|N`. The I denominators are §6's. In II put `G=(j+1)/(4Tk)` so `p=4GNk−(N+k)/T`; the denominators are `GNk,pTGN,pTGk`. These are classical Type I and II cuts, not an implication from either partial digit alone. The reversal of EVEN matters: (15) makes the I test on N and the II test on j live even at `m∤(p−1)²`.

**Same p and N, both live (finite arithmetic example, not §8's size bands).** At `p=35397482660569≡169 mod 840` take `t=d=b=u=1`, `m=5`, `δ=29`, `N=551`. Two prime charges k in the **same class** `17749 mod 80·551` give opposite payments:

    k           j              (p+N)/(80k) or (j+1)/(80k)
    196129669   1284845461599  2256 (I only)
    944740309   1284846820239    17 (II only)

Check by division; `q=29j` has Euler sign −1 in both rows and `r=k<4w`, since `w=q−p`. Trial division through `5949578,14004,30736` checks the three primes respectively. No claim that these forks pass the small-r activation bound.

## 8. Two actual prime supplies at the prescribed input

**Theorem (inputs in §0).** Put

    P=p^.00001,      Z=p^.493,      Y=p^.499975.

At every sufficiently large hard prime p, prescribe **any** odd `1≤b≤P`. We can choose m,δ first, both primes, `m≍P^10`, `m∤(p−1)²`, `δ≍P^30`, and two options `1,L` for t, L prime `≍P^80`. In each of two separate constructions there are `≫p^.48` distinct `Z<N≤2Z` with `δ|N`, `N/δ` free of primes `≤P^20`, and a prime `Y<ℓ≤2Y` on the following actual inventory:

    first construction:  ℓ | (p+N)/(4Tb),  with t chosen from 1,L;
    second construction: ℓ | (Tp+N)/b,     with t=1.                      (17)

At each such pair N,ℓ select the class (21) modulo `16mLbN` of integers z, giving both digits (15). Use `|z−ℓ|≤p^.496`. The closest member is within `O(p^.494)`; also `≫p^.001` members have no prime factor `≤P^20`. **All** these z in the window give signed arithmetic launches of the §6 form with v least (not its width guard), and forks of §7 with `16(r*)²<p`. The latter need not have negative sign; activation if desired is [REM §4](../z121/REM.md). The first site's larger r need not satisfy that guard either. No PIVOT chain is needed.

The target z=ℓ already agrees with (21) modulo `16mLbδ`. This uses **one** copy of δ: roughness of `N/δ` does not exclude `δ²|N`, since `δ>P^20`. In the first construction it also has the correct Jacobi symbol modulo `N/δ`. The single outstanding test for it in either case is

    N/δ | (Tp+bℓ)/δ.                                                      (18)

Among the members of (21) in this window, I in (16) holds **only** for `z=ℓ` in the first construction. In the second, II holds **only** for `z=ℓ`. At that value the named cut does pay in each case if (18) holds; the other cannot, since ℓ cannot divide both `p+N` and `Tp+N` (`1<T<ℓ<p`). This does not exclude using the other cut at a different z. Thus the prime is supplied as a factor before testing (18), not postulated to exist. Neither a solution of (18) nor a solution via other z is asserted. For example, the elementary bound `N/δ≤2Z` and roughness still allow up to 2,500 prime factors with multiplicity. There is no lower bound for successful labels from their population.

**Programming.** Use primes on the indicated dyads with

    4m≡1 mod b,  δ≡p mod 4m,
    L≡1 mod 4bδ,     χ_p(L)=−1,
    e≡1 mod 4L,      χ_p(e)=−1,      e≍P^200.

These exist by the ordinary GRH prime count in progressions (for the sign apply `(1−χ_p)/2`, as in PIVOT §7: the modulus of the class is coprime to p, and at size B the error `O(√B log²(pB))` is smaller than the main term). There are many more choices for m than prime factors of `p−1`. Choose `d₀≪Lb` with `d₀δ≡1 mod 4L`, `d₀≡1 mod b`, prime to `mδ`: the first three positive lifts suffice. Impose

    N≡−p mod 16mLb,     N≡−δ mod 4m d₀ e δ,                              (19)
    ℓ≡p(1−4mL)/b mod 16mL,     bℓ≡−4mp mod δ,     ℓ≡1 mod b d₀ e.        (20)

Both systems give single classes modulo `M=16mLb d₀ e δ < p^.0042`, with the ℓ class reduced. For (19) the overlap is `4m`; in (20) the first quotient is integral since `b|4mL−1`, and a unit. Section 9 supplies the desired labels and primes with `ℓ|p+N` or `ℓ|4mp+N` respectively; (19) and `b|4m−1` give (17).

Choose the launch z by

    z≡ℓ mod 16mLb,     bz≡−Tp mod N.                                   (21)

The pin `ℓ≡1 mod b d₀ e` in (20) is bookkeeping to fix the class B in §9 before the sieve split. The b-component `z≡ℓ mod b` in (21) is likewise bookkeeping: for (15), `bz mod 4Tb` only needs `z mod 4T`. Neither extra restriction is needed by the two cuts.

This is one reduced class. Since `L≡1 mod 4bδ`, (20) supplies agreement in (21) modulo δ in both orientations, and `bz≡p(1−T) mod 4Tb`. Thus `j=(Tp+bz)/N` satisfies (15). In the first construction either t is available *before* (18): changing t multiplies the target class at N by L. We have `(L/N)=(N/L)=(−p/L)=−1` by (19), `L≡1 mod 4` and reciprocity. Hence choose t to make `(ℓ/N)=(z/N)`. The two symbols at δ already agree, so the symbols at `N/δ` agree too, without assuming δ divides N only once. Equivalently, writing `A=(p+N)/(4Tbℓ)`, the sign of A at N is negative: `4T²A≡Tp/(bℓ) mod N`, `N≡3 mod 4`, and `4T²A≡−1` is the full condition. Conversely (18) supplies all of (21) for z=ℓ. The closest-member bound follows from `16mLbN≪p^.49391`; the number of rough members follows from the dimension-one lower linear sieve at level `P^60` on the progression indices in the window (length `≫p^.002`, one class at each prime not dividing the step, none at the others, total floor error `O(P^60)`).

**Launching.** Take `d=d₀` or `d₀ e` and set

    q=dδj,    v=dm,    u=(N+δ)/(4dmδ),    s=(q+1)/(4t).

By (19) and (15) these are integral, `(q,v)=d`, and the two choices of d let us impose `χ_p(q)=−1`. Indeed `j≍Tp/Z` is positive and less than p. Substitution gives `4mw=δj+k`, `r=dk`, `16k²<p` and `r≪p^.503<4w` for large p (`w≫p^.507`). Finally in the first construction `A=(p+N)/(4Tbℓ)≪p^.499925=o(ℓ)`. The only divisor of `ℓ A` in the z window is ℓ. For the second construction choose the prime interval as in §9, with `‖Tp/(bℓ²)‖≥1/4` (distance to the nearest integer). If a different z pays II, then `z<2ℓ` is coprime to ℓ, so `(Tp+N)/(bℓz)` is integral. But it differs from `Tp/(bℓ²)` by `≪Z/Y² + p^.00015 p^.496/Y = o(1)`. This proves the claimed equivalence also in the second case. These are distinctions between an actual factor and a prime-like integer in the correct class; the latter need not be prime.

## 9. A near-product with a prescribed prime class

Here p does **not** vary in any estimate. Write `U=p` or `4mp`, and seek `N` satisfying (19) in `(Z,2Z]` with `ℓ|U+N`. In the first construction use the full prime interval `(Y,2Y]`. In the second, with `T=4m`, keep one subinterval of length `Y p^(−.0003)` on which `‖Tp/(bx²)‖≥1/4`: the decreasing function has size between constant multiples of `p^.00014` and `p^.00015`, crossing many half-integers in the middle half, and derivative `O(p^.00015/Y)`. For each prime (20) in the chosen interval, at most one N fits, since `Z<Y`. We sieve `N/δ`. For `a≤P^60`, `(a,M)=1`, count the pairs with `a|N`. The count is

    (1/a) · (Z/M) ∑_{ℓ} 1/ℓ   + O(π₀ p^(−.013) + aY p^(−.020) log² p),   (22)

where the sum and `π₀` are over the stated primes. To see the real and congruence costs together, split further by their reduced classes mod a. In each, `(U+N)/ℓ` must be integral and is prescribed mod `aM`, by (19) and `N≡0 mod a`; call the representative B. The exact count at ℓ is the difference (first minus second) of the floors of

    (U+2Z)/(aMℓ)−B/(aM),       (U+Z)/(aMℓ)−B/(aM).

Erdős–Turán through `p^.013` on each sawtooth gives (22), using the bound below. In particular there is **no** need to divide the main term by a second a for the prime-class split.

**Reciprocal phase check.** For `V=U+Z` or `U+2Z`, `1≤h≤p^.013`, in any one of these classes the prime exponential sum for `hV/(aMℓ)` is `≪Y p^(−.020)` (additive notation `e(x)=exp(2πix)`). Project additively to the class: it suffices to estimate `hV/(aM n)+α n` for arbitrary real α on primes in any subinterval. Here

    p^.49 < F=hV/(aMY) < p^.514.

Use Vaughan's identity on the von Mangoldt function, cutoffs `p^.065` for both short variables. The Type I sums have inner length `J≍Y/d`, `d≤p^.13`, with at most logarithmic weights after collecting the outer coefficients (`∑_{c|d}Λ(c)=log d`) and partial summation. The normalized second derivative bound on the inner variable is

    ≪ √F/J + 1/√F ≪ p^(−.10).

For Type II in dyads, lengths `J≥K≫p^.065`, `JK≍Y`, apply Cauchy in the J variable and van der Corput differencing in the K variable at shifts `1≤r≤R=⌊p^.048⌋`. The coefficients have squared means bounded by log powers by the ordinary divisor moments (one may bound them by `τ(n)log(2n)`). After squaring the normalized bound the diagonal costs `O(1/R)` up to logs. For each shift and shorter index, the longer-variable phase has second derivative of absolute size `≍(F r/K)/J²` (the linear term has vanished from that derivative); the cutoffs leave an interval. Thus the off-diagonal costs at most a log power times

    √(F R/(K J²)) + √(K/F) ≪ p^(−.08),

using Cauchy also for the shifted shorter coefficients. This gives `p^(−.024)` before log losses for the original sum. Removing prime powers and partial summation proves the assertion. These are absolute bounds on the full dyadic scale Y, uniform on any subinterval: the cutoffs shorten the inner intervals without changing the derivative bounds or increasing the lengths used in their estimates. No hypothesis on primes in short intervals is used for these exponential sums.

**Finishing (22).** GRH on the one progression mod M gives `π₀≍Y Δ/(φ(M) log p)` for the relative interval length `Δ=1` or `p^(−.0003)`. Summing the errors in (22) through `P^60` costs a power saving compared to `Z Δ/(Mφ(M) log p)` (use `.499975−.493+.0042+.0006<.013` and `.499975−.493+2·.0042+.0012+.0003<.020`). Apply the dimension-one lower linear sieve with densities `1/a`, level `P^60`, sieving primes through `P^20` not dividing M. The dimension bounds and product lower bound `≫1/log p` follow by Mertens. No sieved prime dividing M is needed by (19) and `δ>P^20`. This gives `≫ Z Δ/(M φ(M) log² p)` pairs. Each N supports at most two of the primes ℓ by size of `U+N`. This proves the claimed supply at both orientations.

## 10. Trying the shared-price exit on the new prime

Use the static projection in [ROUND §9](ROUND.md) (comparison at `750d33d82`, no reliance on its theorems). At a common odd modulus f prime to p, a price a requires `af≡3 mod 4` and

    y | ((af+1)/4)²,        4y≡−p mod f.                                 (23)

For either of the actual charges `bℓ` in (17), **at every f with `ℓ | f | bℓ`**, at most one price `a≤P^20` can satisfy (23). Thus even changing the rest of the price or passing to a proper subproduct retaining ℓ cannot supply the three-price exit there. Nothing excludes using divisors of b, a different actual charge, or other levels.

**Proof.** More generally let `N≡−S p mod f` be odd, `(N,S)=1`, and `min(N,f/N)≥(10 S A)^20`. Here `S=1` or `4m`, `A=P^20`: the first bound is clear and `f/N≫p^.006975` while `(10SA)^20≪p^.006`. Use `0<M<f`, `M≡−1/p mod f`, and `C=(NM−S)/f`. Then `M≥f/N`, `0<C≤N` and `(C,N)=1`. If (23) holds write

    4S y=N+i f,   4y*=M+j f,   y y*=((af+1)/4)².
    iM + jN + C = (S a²−ij) f + 2S a.                                 (24)

Here `i≥1` by oddness, `j≥0`. Two different prices with `j=0` are impossible: the common `M/4` would divide the square of the gcd of their two budgets, which divides the square of the price difference.

If two prices work, one has `j≥1`, hence `ij<SA²`, `i,j≤SA²`, `M≥f/(2SA²)` by (24). For both prices we now have `i≤3S²A⁴`, `j≤SA²`. Thus

    λ=S a²/i−j = M/f + O(3 S A² N/f)

is the same for both by the denominator bound. Next (24) gives

    M−λf + S(a/i)² N + (C−λN)/i = 2Sa/i.

Since `|C−λN|≤S/f+3SA²N²/f`, subtracting shows the two squared ratios `(a/i)²` differ by at most `10(A/N + A² N/f)`, less than `1/(3S² A⁴)^4`. Hence the positive ratios agree. Different prices therefore have different i, forcing `C=λN`. Since `(C,N)=1` this needs `N|i`, impossible. ∎

**Remaining gap (Assessment).** In the first construction the donor and actual prime are relatively close, agree modulo δ and in the quadratic quotient, and both partial cuts use the prescribed b. Write `D=(z₀−ℓ)/(16mLbδ)` for the closest member z₀ of (21). This is an integer with `|D|≤N/(2δ)` and `(Tp+bℓ)/δ+16mLb²D≡0 mod N/δ`; we need `D=0` for (18). The unsieved equality is precisely the missing single-integer divisor class, not a consequence of the prime count (22).

**Expected count (Assessment; heuristic only).** Suppose that, conditional on the pins and the known symbol, the residual class in (18) behaves uniformly among the remaining admissible classes. Model the chance per pair as order `δ/N` (at most a further factor two from fixing the Jacobi sign; ignore local-density fluctuations). Before the roughness cut, (22) at `a=1` gives order `Z Δ/(Mφ(M) log p)` pairs. Thus for fixed pins the model suggests order `Δδ/(Mφ(M) log p)` completions before that cut. Ignoring logarithmic factors and taking the full interval gives the scale `δ/(Mφ(M))`: for typical-size `d₀≍Lb`, `M≳P^400`, hence at most `p^(−.0077+o(1))`. This exponent is not uniform in `d₀`; even using only `d₀δ≥4L+1` gives `M≳P^370` and a model upper scale `p^(−.0071+o(1))`. With the first three lifts for `d₀`, even summing over the indicated pin choices (at most order `P^(1+10+20+50+120)` by the progression steps for `b,m,δ,L,e`) would still leave a vanishing model total. No independence across pairs is needed for summing expectations, but the per-pair uniformity is **not proved**.

Even without pins, in one full pair of dyadic bands, assuming independent uniformity of the shift modulo ℓ and of the final class, the chance of a multiple of ℓ in a length-Z interval is about `Z/ℓ`, giving order `Z/log p` pairs for prime ℓ, against a modeled `1/N` final probability: order `1/log p` expected completions for one fixed level. Thus the heuristic predicts *no* hit in the narrow bank, not a viable universal cover. A wider exit would have to release the pins and vary scales, for instance trying the two actual targets in (16) jointly rather than enforcing the I choice z=ℓ alone.
