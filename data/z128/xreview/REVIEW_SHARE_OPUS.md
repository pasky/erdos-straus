# Hostile cross-model review — z128 SHARE (`notes/z128/SHARE.md` at `1606cfa22`)

Reviewer: Claude Opus (side agent z128-rshare), independent of the Astra author.
Object: `git show 1606cfa22:notes/z128/SHARE.md` (157 lines). `git diff 752b47eba..1606cfa22` touches only that note:
there are no scripts or data, so nothing computational in the note needs replaying.

## Verdict: **ACCEPT-WITH-FIXES** (form and scope fixes only; no mathematical error found)

Triage: I agree with **NULL** for STATUS, and STATUS delta none. Optionally, the §6 observation could go as one clause
merged into the existing FRONTIER §6 z120 "Returning from square multiples" / LIULIFT line. The observation: an almost-all
statement over the auxiliary prime W is blind to the at most `2p^(θ+ε)` primes W that could pay. This is the same root
cause as that line plus B6, so it needs no new line. No CLAIMED proof, and no major flaw.

## 1. What was checked, line by line (hand checks unless marked "replayed")

**§1 payments and exits.**
* Row II: from `x=Guv` we get `x+Gu²=Gu(u+v)` and `x+Gv²=Gv(u+v)`, hence `1/y+1/z=k/(pGuv)=k/(px)`.
  Row I: `x+pGu²=Gu(v+pu)` and `px+Gv²=Gv(pu+v)`, which give the same identity.
* Integrality: `4(x+Gu²)≡p+4Gu² (mod k)`, and similarly `4(x+pGu²)≡p(1+4Gu²)`. Also `(k,Ga)=1`, since a common prime
  would divide p while `k<p`.
* Hence `k | C+aW²` (II) and `k | C+paW²` (I), and `W²z = pGC(C+aW²)/k` (II), resp. `GC(C+paW²)/k` (I), is integral.
* If `W∤C`, every factor is a W-unit: `W>k`, `W>G`, `W≠p`. So z has reduced denominator exactly `W²`, and `W∤y`.
  This gives (2), with `W|C ⟺ W|x ⟺ W|p+k`.
* "Both multiples of p in II, exactly y in I": true, since `p∤Gv(pu+v)` because `v<p`.
* The REMDESC coordinates hold:
  * In II, `e=(x/G+u²)/k−ju`, so `a|e`, and `e=0 ⟺ W|C`.
  * In I, `t≡3 (4)`, and `4G(uV+te)=−4Gu²+t(p+k)=pt+1`.
  * `k=L_u` is the secondary label of REMDESC §1, as claimed.
  * `V>u` follows from sizes: `v≥p^(.6−4b−o(1)) ≫ u≤p^(.4+2b)`.
* **Replayed** (Python with sympy, `mktemp -d`, under 1 GB, under 120 s; script in the appendix): 28,713 instances, 18,179 of II
  and 10,534 of I. They range over 60 primes `p≡1 (8)` in `[10⁵,3·10⁵]`, `k≤200`, `G≤39`, `a≤11` and primes W in
  `[211,400]` with `k | P+4G(aW)²`. The following were verified exactly, with no failure:
  * `4/p=1/x+1/y+1/z`;
  * y and `W²z` integral;
  * `z∈ℤ ⟺ W|p+k`, with denominator exactly `W²` otherwise (91 hits);
  * `(−PG/k)=1`;
  * `χ(G)=−1` (I) and `χ(Gk)=−1` (II);
  * `(W/k)=(−k/W)`;
  * the REMDESC identities, with `0≤e<u`, `a|e` and `e=0 ⟺` hit.

**§2 scales and the side choice.**
* Vinogradov–Burgess: `1/4` divided by `θ` is `√e` exactly, so a ξ exists. Then `1/2 ≤ log(ratio) + mass + o(1)` gives
  `c₀>0`.
* The pigeonhole for `b₀` is sound, but only because of an unstated step (fix F2 below). `η<1/B` and `B≤p^κ` mean no odd
  prime `≤B` is negative, so `χ(b₀)=1` automatically. The BT cost uses the fixed modulus `4∏b`.
* The (3) bound depends on ε through B only, and so is η-free.
* All exponent inequalities in the table hold. In I, `4A⁴=4p^.012<p^.016`, `A⁶=p^.018<p^.04` and `G,a≤p^.006`. In II,
  `κ/50<κ/10`, `.03κ<κ/4`, `r≤p^(κ/2)<p^κ<q`, and in both sides `k≤p^(θ+ε/2)`. Also `k≡3 (4)` is forced by `k≡−p (4)`.

**§3 letters.**
* I: a subset of negative primes with mass in `[η,η+1/3]` exists, and `G=lg≤p^(κ+.003)<A²`.
* II: the `g`/`b₀g` switch works because `(b₀/q)=−1` and `χ(b₀)=1`, and the map is injective because `b₀∤g`.
* The mass and Markov arguments for g and d are correct: `E log g ≤ (.01+o(1))log A` and `E log d ≤ .1 log D`. So are the
  positivity of the twisted Euler products (`2/w<1` for `w≥3`) and the requirement that ρ be small.
* (5): bounding the second moment over **all** integers of the dyad legitimately bounds it on the squarefree subset.
  Cross terms are `O(ww′/X)` each, `O(D²/X)` in total.
* "Extra exclusions in II cost a bounded factor": χ-negative `w≤D<p^κ` have mass `<η<1`, so the factor is at least `e^{−2}`
  and independent of η. This is the reason II imposes `χ(w)=1` on d.
* The reciprocity step needs `k≡−p (4G)`, `k≡3 (4)` and `p≡1 (4)`, and then gives `(G/k)=(G/p)`. So `(−PG/k)=−(P/k)χ(G)=1`
  on both sides, and the r sign follows from the product. Root count `2^{ω(k)}`, and the `(W/Q)` half-split since
  `(−1/Q)=−1`, are both correct.

**§4 conditional mean.**
* (7) still holds with the `(W/d)` factor, because `(W/d)` is fixed under the conditioning.
* (9): the `a/φ(a)` expansion restricts to `(f,d)=1` because the a-classes are units, with error `R(d)log Z/Z ≪ R(d)/d`.
* Upper bound: BT on r gives `≪1/φ(4Ga)`. With (9), (6), `Σ1/φ(G)≪L` and bounded q mass this is `≪L³` for every W, since
  non-unit W gives `E=0`.
* Lower bound: BV level `m≤4A⁴<p^(.4s)≤x^(.4)` on every dyad of the r band, so the main mass is `log 2/φ(m)`. The bad set is
  W-independent.
* `ΣB²/(Ga)≪L^8`, because roots force `GW` to be a unit at `[d,d′]`, and `∏(1+6/w)` gives three cases per prime of weight
  `2/w`.
* The τ-weighted Cauchy step is correct.
* Deleting `χ(r)=−1` in II: swapping to BT on q in a class mod `4Ga` gives `Σ_{r neg ≤p^κ}1/r<η`, hence `O(ηL³)`. The
  q band ratio depends only on ε.
* The quantifier order is consistent. II's lower-bound constants (`c₀`, B, `b₀`, M, ρ) are η-free, so η is chosen last.
  I's constants may depend on η, which is then fixed.

**§5 variance.**
* Coprime `Q_i,Q_j` (whose primes all exceed D) give conditional independence given `W mod [d_i,d_j]`, so the complete mean
  of `F_iF_j` is 0.
* Otherwise the mean equals `E[I_iI_j]−E[μ_iμ_j] ≤ E[I_iI_j]`, because `E[I_iμ_j]=E[μ_iμ_j]`. The note says "at most",
  which is correct.
* A shared large prime ℓ forces `Ga²≡G′a′² (ℓ)`, and `Ga²≤A⁶<r<q` gives equality. Then d is fixed by (4) since `D<4Ga`.
  So only II pairs sharing exactly one of q, r survive. Their cost is
  `Σ1/φ(4Ga)²·L^{O(1)} ≪ A^{−1+o(1)}L^{O(1)} = o(1)`, the BT band for q being ε-bounded.
* Interval transfer: there are `p^(θ+ε/2+o(1))` indices, since k fixes `d,q,r` (r is the unique prime of k in
  `(p^s,p^(2s)]`) and `Ga|x` leaves divisor-many choices. The error is `p^(2θ+ε+o(1))` with `2θ+.01≈.3133<.35` (computed).
* Chebyshev gives `O(Y/L³)` exceptional integers. Distinct k at a fixed W holds again via r.

**§6.**
* `Σ|C_W|/(W−1)≫L³` is correct.
* The digits `W−k ≥ W−p^(θ+ε)` lie at the top of their intervals, so every `n<p^.35−p^(θ+ε)` avoids all lists while the
  CRT product is `≤exp(−cL³)`. Correct.
* The fixed-B product bound is correct.
* **Key self-assessment, verified:** each `p+k` (`k≤T`) has at most 2 prime factors `>p^.35`. So at most `2T=o(Y/L³)` primes W
  can pay at any `k≤T`, and they all fit inside the exceptional set. The theorem therefore says nothing about any W that
  could pay. This is correct, and it is the decisive caveat (fix F1).

**Screens.**
* F1: correct. I needs `χ(G)=−1` and II needs `χ(Gk)=−1`, and both are forced by root solvability. At `n=m²` the Jacobi
  symbol on units is identically 1.
* F2 is correct but obscure (fix F5).
* F3 and F4 are acceptable.

## 2. Challenges raised and their resolution
1. *Does a negative `r` break the lower bound in II?* No. It is deleted via the q-side BT, at an η-free cost.
2. *Is `χ(b₀)=1` justified?* Only implicitly, through `η<1/B`. This is a fix, not an error.
3. *Is the quantifier loop between η and I's constants circular?* No: see §4 above.
4. *Do pairs with the same k but different `(G,a)` get double-counted?* No: the r-congruence makes `Ga²` rigid.
5. *Is `p≡1 (8)` used?* No. §§1–5 need only `p≡1 (4)` (both reciprocity steps). The restriction is harmless but should be
   said.
6. *Novelty compared with LIULIFT A:*
   * SHARE gains G on power scales, the II side and a nonempty supply at every large p.
   * It loses an exceptional set of only `O(Y/L³)`, against A's `O(Y/L^D)`.
   * Its W range is tied to `p^.35`–`p^.4`.

   The Comparison should state the loss as well (fix F6).

## 3. Required fixes, by location
* **F1 (§0 Result/Scope, required).** The §6 caveat must be in §0. State that, for each W, at most one `k<W` can meet
  `W|p+k`, and for all but at most `2p^(θ+ε)` primes W in the band none can. All potentially paying W lie inside the
  `O(Y/L³)` exceptional set. "Sole remaining divisibility" must not be read as near-payment.
* **F2 (§2, required).** State explicitly: "since `η<1/B≤…` and `B≤p^κ`, no odd prime `≤B` is χ-negative, so `χ(b₀)=1`."
* **F3 (§0 Label, minor).** Add "ineffective (BV via Siegel–Walfisz)" to the "no numerical onset" remark.
* **F4 (§6 last paragraph, minor).** Label the sentence "This identifies the order of selection that needs changing… fund W
  first…" as **Assessment**. It is a suggestion, not a proved statement.
* **F5 (F2 screen row, minor).** Say plainly that §§1–5 are numerator-blind. With 8 for 4, `8Ga|p+k` and
  `k|P+8G(aW)²`, the argument runs verbatim at `p≡1 (8)`, because `k≡7 (8)` gives `(2/k)=1`. It is harmless only because
  nothing is paid.
* **F6 (§1 Comparison, minor).** Note the weaker exceptional set compared with LIULIFT A (`Y/L³` against `Y/L^D`), and the
  restricted W band.
* **F7 (Scope, minor).** Say that `p≡1 (8)` is a hard-class restriction only, and §§1–5 use only `p≡1 (4)`.

## 4. Coverage pins and what was **not** checked
* All of §§0–6 were read and hand-checked as above.
* §1's identities were replayed exactly, at toy scale only.
* Not checked numerically:
  * the `L³` supply and exceptional-set asymptotics. These are infeasible at the needed scale, where `A=p^.003` or
    `p^(κ/200)`.
  * any explicit constants.
* Cross-references were skimmed only for consistency of the conventions used: LEAST §§1–2, REMDESC §§1 and 17, BANK §0/§8
  and LIULIFT §§0–3. I did not re-audit those notes.
* External priority was not checked; the note claims none.

## Appendix: replay script (run as `uv run --offline --no-project --with sympy python chk.py`, `ulimit -v 2000000`, `timeout 120`)
```python
import math
from fractions import Fraction as Fr
from sympy import factorint, primerange, jacobi_symbol as J
def sqf(n): return all(e==1 for e in factorint(n).values())
cnt=dict(II=0,I=0,hit=0)
ps=[p for p in primerange(10**5,3*10**5) if p%8==1][:60]
for p in ps:
  for P,name in ((p,'II'),(1,'I')):
    for k in range(3,200,4):
      x=(p+k)//4
      for G in [g for g in range(1,40,2) if sqf(g) and x%g==0]:
        for a in [a for a in range(1,12) if x%(G*a)==0]:
          C=x//(G*a)
          if math.gcd(k,G*a)!=1: continue
          for W in primerange(211,400):
            if (P+4*G*(a*W)**2)%k: continue
            u=a*W; v=Fr(C,W)
            if P==p: y=Fr(p*(x+G*u*u),k); z=p*(x+G*v*v)/k
            else:    y=Fr(p*(x+p*G*u*u),k); z=(p*x+G*v*v)/k
            assert Fr(4,p)==1/Fr(x)+1/y+1/z
            assert y.denominator==1 and (W*W*z).denominator==1
            assert (z.denominator==1)==((p+k)%W==0)
            if z.denominator!=1: assert z.denominator==W*W
            assert J((-P*G)%k,k)==1
            assert (J(G,p)==-1) if P==1 else (J(G*k,p)==-1)
            assert J(W,k)==J((-k)%W,W)
            if P==p:
              j=(x//G+u*u)//(k*u); V=j*k-u; e=x//G-u*V; assert e%k==0; e//=k
            else:
              t=(1+4*G*u*u)//k; assert t%4==3
              j=x//(G*u); e=x//G-j*u; V=j*t-u; assert 4*G*(u*V+t*e)==p*t+1
            assert 0<=e<u and (e==0)==((p+k)%W==0) and e%a==0
            cnt[name]+=1; cnt['hit']+=(p+k)%W==0
print(cnt)   # {'II': 18179, 'I': 10534, 'hit': 91}
```
