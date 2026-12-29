# Hostile cross-lab review: z132 TAIL §7 (commit a45b7ba70)

Reviewer: Claude Opus (side agent z132-rtailc). Author: Astra. Object: `git show a45b7ba70:notes/z132/TAIL.md`. The diff
`65863a2cc..a45b7ba70` touches only this note: the new §0 "Result (§7)" paragraph and the new §7 (§§7, 7.1–7.3). There
are no scripts or data.

**Verdict: ACCEPT-WITH-FIXES (minor; all form and scope, no mathematical error found).**
Triage: unchanged NULL for STATUS. §7 is an unconditional technical lemma (PROVED rel. classical analytic inputs). Its
use is conditional and only per parent. It does not move the generic collision target (10). No CLAIMED proof. No major flaw.

## 1. Coverage

* **Checked line by line by hand:** the §0 §7 paragraph, the lemma statement (11)–(12), the Application, and §§7.1–7.3.
  This covers the elimination, the integrality of (14), the size of u, the choice of the derivative order k (20 or 19), the
  near-resonance in the unequal case, the differencing margins, Erdős–Turán, the floor-to-residue total variation, the
  square-sieve mean and diagonal, and the coefficient bookkeeping.
* **Replayed** with `uv`, `ulimit -v 1e6`, `timeout 90`, a single process and a mktemp scratch directory (script
  reproduced in §5). I brute-forced 717 genuine small-scale pairs (11)–(12) at `p=1000003`, `n∈[200,420)`,
  `e,f∈{1,2,3,5,6}` and assorted coefficient tuples with `h≠0` and `h=0`. For `h≠0`, `DW(n)=4p(aB²en′−bA²fn)` holds
  exactly. So does `D|` the numerator of (13), and `Δ_u(n)=(hBz−bnc₀)²` held in every case, with max `|u|=77` at this
  toy scale. For `h=0`, both §7.1 congruences held, and the eliminated integer was never zero outside the excluded case.
  0 failures. I also recomputed `D₁(.25)=.40343`, `D₁(.18)=.51134` and `.25ℓ−.0001=.17319>.173`. The exponent margins are
  `.02/2¹⁸=7.63·10⁻⁸>10⁻⁸`, `38β+10⁻⁸=4.8·10⁻⁸<.01`, `d·disc ≤ X^{2·10⁻⁹−10⁻⁸}=X^{−8·10⁻⁹}≪X^{−β}` and
  `10κ=10⁻¹⁰<β/2`.
* **Not checked:** §§1–6 (pre-existing at 65863a2cc, outside this diff), except where §7 uses them: the §3 pair count,
  (4) and (7). I did not check the conditional inputs inherited from THREE/SIDESTEP/INTERSECT/MESH/MANY/REACH/COVER/
  CHARGE/HARMONIC. There is no Lean formalization. The toy replay checks algebra only and says nothing about the
  asymptotic sieve.

## 2. Substance, step by step

**(13)/(14) elimination: correct.** We have `aB²n′(z²+4pe)≡0` and `bn((Bz+c₀)²+4pA²f)≡0 mod nn′`. The second holds because
`A²(z′²+4pf)=(Bz+c₀)²+4pA²f`. Their difference expands exactly to `hB²z²−2bBnc₀z−bnc₀²+4p(aB²en′−bA²fn)`, and with
`x+h/b=an′/b` the last term is `DW(n)`. Multiplying by h and completing the square gives (14), using
`bn(bn+h)=abD`. `Δ_u` is integral whenever n′ is. `|T−W|≪H³L³`, so `|u|≤X^{4κ}` is generous. Fixing (n,u) leaves at
most two z because h≠0 and B≥1, and z′ is then determined.

**§7.1 (h=0): correct.** The two congruences mod `d=(n,n′)` follow, using `d|n` and `d|n′`. The eliminated integer
`K²+16peB²c₀²` is positive if `c₀≠0`. If `c₀=0` it is `K²`, which is zero only when `A²f=B²e`. Squarefreeness then gives
`e=f, A=B, z=z′`, which is exactly the excluded case. The divisor bound and the root count per n are both `X^{o(1)}`. At
primes q of pe, `q²|n` would force `q²|4pe`. The 2-adic analysis is bounded. The case is also elementary for
**same-parent, same-j** collisions: then `n=n′`, and `n|4p(e−f)` with `(n,4p)=1` and `|e−f|<E_*<n` forces `e=f`. The real
content of the per-parent claim is therefore `j≠j′` (h≠0). This simplification is optional.

**Choice of derivative order: correct and essentially forced.** With `p=X²⁰` we have `W^{(k)}≍p/x^{k+1}=X^{19−k±o(1)}`.
At k=19 we would get `λ≳1` with no saving. At k=21 we would get `λ≈X^{−2}`, so after 19 differencings `1/√λ` exceeds M.
k=20 lands in `[X^{−1.01},X^{−.99}]` even after the factor `i d^{19}≤X^{4.8·10⁻⁸}`. After 18 differencings with
`J=X^{.02}`, the second derivative lies in `[X^{−1.01},X^{−.63}]`, so `M√λ+1/√λ≤M X^{−.30}` (`1/√λ≤X^{.505}≪M≈X^{.99}`).
Fixed sign and bounded ratio, about `2²¹` over a dyad, are inherited by integrating over the shift box. The recursion
`|S_q/M|²≪1/J+max|S_{q+1}/M|` gives `X^{−.02/2¹⁸}`. Taking the max over shifts instead of the average is valid. The
equal case `B²e=A²f` uses k=19 with the mean-value factor `20|h|/b`, nonzero because h≠0. This is the reason h=0 had to be
split off: there W≡0.

**Rational resonances: none.** The only danger is a zero of `W^{(20)}` inside the dyad in the unequal case. That would need
`(1+h/(bx))^{21}=A²f/(B²e)`. The right side differs from 1 by at least `1/(H²E_*)=X^{−2κ−o(1)}`. The left side differs from
1 by `O(H L/X)`. So there is no zero, and the "relative shift O(H/N)" argument is right. W is rational with denominator
`nn′`, but this is irrelevant: the van der Corput bounds hold for the real-analytic phase.

**Rounding: correct.** `⌊W⌋≡j mod d` iff `{W/d}∈[j/d,(j+1)/d)`. So the total variation is at most `d·disc`, and the
endpoint convention and negative W are harmless. Fix a non-exceptional class `n≡l mod d`, meaning `rs∤n(bn+h)`, with
`r>H` making `a,h` units. In that class `Δ_u mod r` is affine in `⌊W⌋ mod r` with unit slope `hD`. The centered test
therefore has exact mean 0 under a uniform residue, since there are `(r+1)/2` squares including 0, and CRT makes the
product mean 0. The exceptional classes have mass `O(1/r+1/s)`, which gives the `X^{−β}` term.

**Square sieve: correct.** The diagonal is `≤1/π(band)=X^{−β+o(1)}`. A success gives an average `≥(r−1)/(2r)≥1/3`. Hence
each `(coefficients,u,e,f,dyad)` has `≤X^{1−β+o(1)}` successes, and the total is `X^{1−β+10κ+o(1)}≤X^{1−β/2}`. Counting
all n in the dyad, including those with non-integral n′, is legitimate for an upper bound.

**Application: correct with wording fixes.** The identity `a₀jn′−b₀j′n=4jj′h₀−a₀j+b₀j′` checks, and the heights fit. The
cost is `≤2L·X^{1−β/2}` parents. If `a₀c′=b₀c` and `a₀j=b₀j′`, then `h=0` and `n=n′`, which is covered by §7.1. The
per-parent "distinct z, no second relation" follows with `a₀=b₀=1, h₀=0`. The `v>.25` and `v>.18t` deductions from (7)
and `Δ≤I` check, using `D_t(v)=tD₁(v/t)` and `θ<t/2`.

**Significance (challenge).** The affinely related parent pairs number about `X^{1+O(κ)}` out of `X²`. Heuristically their
contribution to (10) is negligible anyway. So §7 removes no part of the real burden of (10), and the note says so ("thin
part"). As the note also says, a Dirichlet approximation yields height-T relations only with error `X L/T`, far above H.
The genuine gain is the per-parent distinct-z statement, and that gain is conditional on §3. Like everything here the
lemma is wildly ineffective: the band `X^β=p^{5·10⁻¹¹}` needs `log p≫10¹¹` before PNT in the band says anything.

## 3. Required fixes (by location)

1. **§0 "Result (§7)", second sentence.** "many **distinct** choices of z, with no such affine relations even between them"
   should say three things. The z's at one parent have no relation of height `≤X^{10⁻¹¹}` (=H), which is not the
   `X^{10⁻¹²}` parent height. The statement is per parent, not a global distinct-z count. "Many"
   (`L^{A(v)−δ−o(1)}`) is conditional on the §3 inputs. As written, this "In particular" sits under the PROVED label.
2. **§7 Application, "and the same order of input b after (4)".** This is inaccurate. The loss is
   `≤X^{1−β/3}·L^{Δ+o(1)}≤X^{1−β/3}L^{3+o(1)}=O(X^{1−β/4})` input b. It is still negligible, but state it that way.
3. **§7.2, "coefficient factors … between `H^−1` and `O(H³E_*)`".** In the equal case the factor is `20aB²e|h|/b≤20H⁴E_*`.
   This is harmless at these margins, but should be corrected to `O(H⁴E_*)` (or "`X^{O(κ)}E_*`").
4. **§0 Review line.** Update it from "none" to cite this file and any second review.

**Optional:**
* In §7.1 or the Application, note that the same-j, same-parent case is elementary (`n|e−f`).
* Repeat "no effective onset" for §7, since the prime band in §7.3 is far more ineffective than the §§1–6 constants.

## 4. Labels and scope

"PROVED rel. van der Corput second-derivative test + differencing, Erdős–Turán, PNT, divisor bound" is accurate for the
lemma, which also uses CRT and elementary root counts. The application is correctly labelled conditional. The scope
statements disclaim the generic, large-height and (10) estimates and ES. They are honest and need only fixes 1–2. The
falsifier screens F1–F4 are not affected by §7, which makes no finite-instance or parity claim.

## 5. Replay script (verbatim, run in a mktemp directory)

```python
import random, math
from fractions import Fraction as F
p=1000003
found=0; bad=0; maxu=0
for n in range(200,420):
  for e in (1,2,3,5,6):
    roots=[z for z in range(1,2*n) if (z*z+4*p*e)%n==0]
    for z in roots:
      for (a,b,h) in [(1,1,1),(1,1,-2),(2,1,3),(1,2,5),(3,2,-1),(1,1,0),(2,3,0)]:
        if (b*n+h)%a: continue
        n2=(b*n+h)//a
        if n2<=0: continue
        for (A,B,c0) in [(1,1,0),(1,1,3),(2,1,1),(1,2,-1),(3,1,2)]:
          if (B*z+c0)%A: continue
          z2=(B*z+c0)//A
          if z2<=0: continue
          for f in (1,2,3,5,6):
            if (z2*z2+4*p*f)%n2: continue
            if h==0 and e==f and z==z2: continue
            found+=1
            D=n*n2
            if h!=0:
              W=F(4*p*a)*(F(B*B*e,n)-F(A*A*f)/(n+F(h,b)))
              assert D*W==4*p*(a*B*B*e*n2-b*A*A*f*n)
              num=h*B*B*z*z-2*b*B*n*c0*z-b*n*c0*c0+D*W
              assert num%D==0; T_=num//D
              u=T_-math.floor(W); maxu=max(maxu,abs(u))
              Delta=a*b*D*c0*c0+h*D*(math.floor(W)+u-W)
              if Delta!=(h*B*z-b*n*c0)**2: bad+=1
            else:
              d=math.gcd(n,n2); K=c0*c0+4*p*(A*A*f-B*B*e)
              if (2*B*c0*z+K)%d or (K*K+16*p*e*B*B*c0*c0)%d: bad+=1
              if K*K+16*p*e*B*B*c0*c0==0: bad+=1000
print("pairs",found,"bad",bad,"max|u|",maxu)   # -> pairs 717 bad 0 max|u| 77
```
