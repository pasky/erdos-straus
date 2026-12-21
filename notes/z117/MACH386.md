# z117 MACH386 — what the internal constructions supply at one integer

## §0

Result: For the simultaneous log-tangent construction on the actual levels `1+hjn`, a congruence-preserving ordinary variation can put **only private primes** into a reduced coordinate denominator, with an exact converse. On a near-linear initial segment this misses even the López union at almost all primes, even with no size bound on the variation.

Label: PROVED (§1 elementary; §2 relative to Brun–Titchmarsh, Mertens and PNT in fixed progressions). Assessment for transfers. Source statements below are **unverified manuscript claims** unless explicitly marked otherwise.

Scope: Testing actual internal constructions of families 386 and 383, not their headline theorems. The obstruction is for a particular decoder, not a necessity theorem for ES or a theorem against arbitrary uses of log vectors. No ES proof or disproof.

Review: none on this text yet; live cross-lab review by RMACH386 (Opus) in progress.

Triage: BARRIER-SCOPED

STATUS delta: none

**Sources.** `openai/math` at `25d68c071b4859f800ddbe07a3d51f37830104d2`; references are to `preprints/<title-slug>/build/main.tex` by line. B, S, R = Dec 19 BSD, finiteness of Tate–Shafarevich groups, elliptic and symmetric-power RH. V, T, A = Dec 11 Vojta and strong Bombieri–Lang, Arithmetic tensor geometry, Adelic comparison for tensors and Hodge filtrations. No Dec 14 B/E/H/A results used. Read-only static inspection, no Lean build or external code execution. For the scope of the top-level checks (rel. Lean-checked comparator statements, unrefereed), see `lean/docs/{386,383}.md`, `../z113/LIT.md` §1 and the wave source index. I do **not** infer verification of a TeX intermediate statement from these checks. Neither §1 nor §2 assumes any manuscript result.

## 1. Making a tangent denominator into an actual divisor

### The input (V:5198–5250, 5316–5342, 5415–5454; unverified manuscript claim)

For fixed smooth projective pair with strict normal crossings, fixed model, embedding, finite exclusions and degree bound, outside a proper closed exceptional set V asserts an `F=K(x)`-basis of the log tangent space with archimedean norms `≤ exp(δ h_A(x)+C_δ)` for any fixed rational δ>0. At an excluded prime the vectors must be integral in the specified metric. At a good prime q one allows `q v` integral with reduction `c_q θ_w` **simultaneously** at all `w|q`, with one scalar in `F_q` for that vector. At a rational point over ℚ the Euler direction θ pairs with a log form by summing residues times contact orders; for ordinary differentials it is zero. It is the basis that is produced, not prescribed values of the scalars. No prime needs to be sampled here.

**Attempt.** Fix odd n and `h=1,4,8`. Put `t=hj`, `z_j=1+tn` for `1≤j≤J`. For h=4 a divisor `d≡−1 mod t` of `z_j` is exactly a (★) hit at j: the complementary factor also has residue −1, so

\[
 d=tu-1,\qquad z_j/d=tv-1,\qquad n=tuv-u-v.                  \tag{1}
\]

For h=8 this is the numerator-eight line. For h=1 use the stronger modulus `L_j=j` if `4|j`, `4j` otherwise for the López union `U_II` (`Z59_CONV2.md` Lemma 1(iii)); (1) is still necessary. The `U₇` modulus is `lcm(8,j)` (`Z60_LOPEZ.md` Lemma 7). We want to take **d itself** from an actual denominator of a short vector. This is stronger than asking if the primes generating a subgroup could produce the class.

Use the toric pair `(ℙ¹)^J` with zero and infinity boundaries in each coordinate, with the displayed point z. In log coordinates `v_j=δz_j/z_j`, the finite conditions with all primes good are exactly

\[
 qv_j\in\mathbb Z_q,\qquad qv_j\equiv c_q e_{qj}\pmod q,
 \qquad e_{qj}=\operatorname{ord}_q z_j.                       \tag{2}
\]

In particular `w_j=z_j v_j` is integral. Conversely (2) is elementary to impose. Even the standard unit basis in log coordinates satisfies it with all `c_q=0` and bounded log-tangent norm (trivial log tangent bundle, fixed J). So the global conclusion on this ambient already holds without giving any divisor. To keep the levels tied together, take a variation along the actual line `z_j=1+jX`, `X=hn`, namely `w_j=j δX`. More liberally, allow **every** variation satisfying just

\[
 w_{j+q}\equiv w_j\pmod q
 \quad\text{if }q\mid z_j,\quad 1\le j<j+q\le J.              \tag{3}
\]

This includes arbitrary integer-coefficient polynomial changes `w_j=P(j)`. Condition (3) is ours, **not** implied by V for arbitrary ambient directions.

### Exact projection (PROVED)

Call q private if it divides just one `z_j`. Define

\[
 D_j=\prod_{q\mid z_j,\ q\ \mathrm{private},\ q\nmid e_{qj}}q,
 \qquad L=\operatorname{lcm}_j z_j,\qquad D=\prod_j D_j .
\]

The possible tuples of positive reduced denominators in (2)–(3) are **exactly** `∏_j {d:d|D_j}` (denominator of zero = 1). Already line variations give them all, and the allowed line parameters are exactly `δX∈(L/D)ℤ`.

*Proof.* By (2) a prime occurs to at most the first power, and only if `c_q e_{qj}≠0 mod q`. If q is shared, q does not divide X and all contact indices form one arithmetic progression of step q. There are two successive contacts i and i+q. Write `a=z_i/q`, `b=z_{i+q}/q=a+X`. They cannot both vanish mod q. At an index with leading quotient a, (2) gives `w_i≡a c_q e_{qi} mod q`. If a is nonzero then the order is one, otherwise the right side is zero. Thus always `w_i≡a c_q mod q`, and similarly at b. By (3), `X c_q≡0 mod q`, hence `c_q=0`. This excludes every shared q. For the line, `δX=w_1` is integral; at each q dividing `z_j` the index j is a unit. The conditions require divisibility of `δX` by the full q-part of L except for the one power allowed at a private prime in D. These conditions suffice since the single nonzero component of `qv mod q` at such a prime can always be matched by choosing `c_q`. To get any tuple take `δX=L/∏_j d_j`. ∎

Thus a private *simple* contact imposes no ordinary congruence on its one coordinate, but a shared contact is not free fuel for a joint construction. Dropping (3) does allow shared primes, with the zeros of `c_q` selecting whole simultaneous groups. Neither (2) nor the short basis asserts a particular selection. Taking gcds with arbitrary unrelated entries, or choosing a sparse rather than consecutive level set, is not excluded. We do not apply a fixed-variety height theorem uniformly in J.

**Size check (PROVED rel. PNT).** Every q≤J/2 prime to X is shared. Hence `log(L/D) ≥ ϑ(J/2)−log X` where ϑ is the prime log sum. A nonzero line variation has `max |v_j|≥(L/D)/(1+X)`. For `J/log X→∞` this excludes even a polynomial bound in X in these coordinates. The next obstruction survives *arbitrarily large* vectors, including those engineered to choose any subset of the available primes.

## 2. A long menu makes this decoder fail almost always

**Theorem (PROVED relative to the classical inputs in §0).** Fix `C>0` and `0≤α<2 log 2−1`. For all but a relative density zero set of primes p, for **every** `J≥p/(C(log p)^α)` and `h=1,4,8`, there is no denominator `d>1` from (2)–(3) at any index j with `d≡−1 mod hj`. This includes the weaker requirement mod j alone in the all-level h=1 test. The same holds relative to any fixed reduced prime progression, in particular `1 mod 840`. Even allowing a divisor of a reduced denominator makes no difference. This is an upper bound on the **method's successes**, not an averaged proof of ES. Compare the small-factor tilt of `../z108/STANDARD.md` §§6–11: the object constrained here is **not the least ES denominator** but the tied factor `tu−1`.

*Reduction.* In (1), `d≤2p+1`: this is immediate for `t≤2`, and for `t≥3` divide `1+tp` by at least `t−1`. All prime factors of a candidate are `>J/2`. Hence at large p the candidate is prime, with

\[
 v=(p+u)/d\le 2p/J+2,\quad u=(d+1)/t,\quad
 p+v=u b,\quad b=tv-1,\quad p+u=v d.                       \tag{4}
\]

We show that almost no prime admits (4) with `v≪(log p)^α` and d prime of this size. No upper bound on t is needed.

*High factor count.* Let `X<p≤2X`, `L=log X`, `λ=log L`, `V≍L^α` sufficiently large to bound v, and ω count distinct prime factors. Choose `1<β<2` with `I(β)=1−β+β log β>α`. For fixed `1≤v≤V`, the number with `ω(p+v)≥βλ` is at most

\[
 X L^{-1-I(β)+o(1)}.
\]

Indeed, the sum of `(β−1)^{ω(r)}` over squarefree `r|p+v` is `β^{ω(p+v)}`. Under these normalized weights the expected log r is at most `((β−1)/β)log(3X)`; a fixed positive fraction of the weight therefore lies below `√(3X)`. For these moduli Brun–Titchmarsh applies to `p≡−v mod r` (nonunit classes cannot occur); the weighted prime count is `≪_β (X/L)∏_{q≤√(3X)}(1+(β−1)/(q−1))≪_β X L^{β−2}`. Divide by `β^{βλ}`. Summing over v costs `O(V)`, still `o(X/L)`.

*Low factor count.* Put `s=β/2<1`. Count pairs in (4) weighted by `s^{ω(ub)}`. Fix the smaller factor `a=min(u,b)≤√(3X)` (ties can be counted twice), and fix v. The two forms to sieve in the other variable m are

| fixed | `p` | `p+u` | additional restriction |
|---|---|---|---|
| `u=a` | `am−v` | `am+a−v` | `m≡−1 mod v` |
| `b=a` | `am−v` | `(a+1)m−v` | `v∣a+1` |

In row one `a=v` would give `p=v(m−1)` and then `v=1, d=p+1`, impossible. Thus outside primes dividing the nonzero integer `6av(a+1)(a−v)` in row one or `6av(a+1)` in row two, the roots of the two forms and 0 are three distinct classes. Both form roots are forbidden at primes up to `Y=X^{1/λ²}` outside this exclusion, since `p+u=v d` and d is large. Independently forbid also 0 at each such prime with probability `1−s`. Expected surviving weight times `s^{ω(a)}` majorizes the desired weight: only new small prime factors of m are charged.

For clarity, inclusion-exclusion through an even `k=2⌈50λ⌉` gives a uniform upper bound for the weighted count at fixed a,v of

\[
 s^{ω(a)}\,\frac{X}{a V_0}\,L^{-(3-s)+o(1)},\qquad
 V_0=v\text{ in row one},\quad V_0=1\text{ in row two},
\]

up to an absolute factor. Indeed `m≤3X/a`; for each chosen set of i primes the CRT count for each tuple of forbidden classes is `3X/(a V_0∏q)+O(1)`. Total rounding costs at most `(k+1)(3Y)^k=X^{o(1)}` before the fixed weight. The expected main product is `∏(1−(3−s)/q)`; by Mertens the sum of reciprocals kept is `λ+o(λ)`, since the omitted integer has size `X^{O(1)}` (split at `L²`). The truncation tail is bounded by `∑_{i>k}(4λ)^i/i!≤L^{-10}` at large X.

Row one sums over v at harmonic cost `L^{o(1)}`, and `∑_{a≤√(3X)} s^{ω(a)}/a≪ L^s` by the Euler product. In row two the analogous sum with the extra weight `τ_{≤V}(a+1)=#{v≤V:v|a+1}` is `≤L^{s+o(1)}`. Indeed every fixed positive integer power r of this extra weight has harmonic sum `≤L^{1+o(1)}`: for `a≤V^r` use the elementary divisor bound, and above it expand the r-tuples. For lcm `l≤V^r` the harmonic sum on `a≡−1 mod l`, `a>V^r` is `≪ L/l`. Summing the reciprocals of the lcms costs at most

\[
 \prod_{q≤V}\left(1+\sum_{k≥1}\frac{(k+1)^r-k^r}{q^k}\right)=(\log(3V))^{O_r(1)} .
\]

Use Hölder with exponents `r/(r−1),r` and the Euler product at `s^{r/(r−1)}`; let fixed r tend to infinity after taking the log-exponent limsup. Thus the total weighted bound is `X L^{-3+2s+o(1)}`. Removing the weight on `ω(ub)<βλ` gives

\[
 X L^{-1-[2-β+β\log(β/2)]+o(1)}=o(X/L)
\]

since β<2. PNT in fixed progressions gives the asserted relative statement. ∎

## 3. Falsifier checks

The screens are for *proposed implications* from supply to positivity, not counterexamples to the source theorems. Zero inputs are those of `FRONTIER.md` §4 items 1,2,14 and `data/z58/screens/`; they do not falsify an eventual assertion excluding them.

| gate | denominator test and ordinary meaning |
|---|---|
| F1 odd `m²` | The vector basis still exists. With the actual class modulus (not bare j for h=1), a hit d would have `(-t/d)=1` by `tm²≡−1 mod d`, but `(-t/d)=−1` by reciprocity: `d≡3 mod 4`, odd prime factors of t are squares mod d in Jacobi symbol, and `8∣d+1` when t even. |
| F2 `8/131,8/241` | h=8 gives the numerator-eight version of (1). Its absence is compatible with every tangent supply assertion. A uniform positive extraction fails. |
| F3 `4545` and composite zeros | No full Type II at 4545, hence no López or (★) extraction there; the 285 (★) composite controls kill h=4 extraction regardless of shortness. |
| F4 fourteen (★) primes; 3361 | At all 14 the same h=4 implication fails, not ES. At 3361, the `II₁ ∪ I_q` miss, **even the successful (★) line** loses both candidates by J=12. |

**3361 (PROVED by small enumeration).** The only unordered triple in (1) for h=4 is `(j,u,v)=(5,5,34)`; `z_5=99·679`, with `99=9·11`, `679=7·97`. The first cannot be a reduced denominator even without (3), and 7 is shared at 5 and 12. To replay the enumeration, `u≤v` gives `4u²−2u≤3361` and `j≤(3361+2)/4`. This checks a single input, not a new census:

```sh
uv run --offline --no-project python -B - <<'PY'
print([(j,u,(3361+u)//(4*j*u-1)) for u in range(1,30) for j in range(1,841)
       if (3361+u)%(4*j*u-1)==0 and (3361+u)//(4*j*u-1)>=u])
PY
```
