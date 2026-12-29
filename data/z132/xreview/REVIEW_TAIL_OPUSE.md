# Hostile review E of z132 TAIL §8 at `130bcbeec` (Opus, cross-lab on Astra work)

Reviewed: `git show 130bcbeec:notes/z132/TAIL.md`, the diff `a45b7ba70..130bcbeec` (only that note: the new §0 "Result (§8)"
paragraph, the trimmed §0 "Result (§7)" sentence and the new §8). There are no lane scripts or data in that range.

**Verdict: ACCEPT-WITH-FIXES** (minor: form, scope and carried-over fixes). I found no mathematical error in §8.
**Triage:** NULL for STATUS, as the note proposes. At most, merge into the FRONTIER §6 tool line proposed for §7 by review D:
"per-relation power savings for affine label collisions (now any shift, slope ≤X^κ) do not sum over the ≍X^{1+κ}
relations needed for generic pairs; (10) open". STATUS delta: none. No CLAIMED proof. No major flaw.

## 1. Coverage

**Hand-checked line by line:**
* the §0 §8 paragraph and the Theorem statement with its two "In particular" consequences;
* all of §8.1:
  * the h=0 exclusion;
  * `h<p`;
  * `d|4a(e−f)`;
  * the identity `d(uT−vq′)=4pa(e−f)`;
  * (16), the bound `dz²/(nn′)≤4dL²` and the offset range (17);
  * the derivation of (18)–(19), with the integer `(vr₀−t₀)/D≡−C·inv_v(D)·inv_v(u) mod v`;
* all of §8.2:
  * the CRT localisation;
  * the j=1 Weil step, including the simple-pole and non-Artin–Schreier argument and the role of `λ∤P₀` when shifts repeat;
  * the j≥2 stationary-phase step, including exactness of the Taylor term for unit inverses, also at λ=2;
  * the constant term `Q(0)=−ξP₀`;
  * the Lagrange-interpolation root-class bound and its valuation inequality `B₀(r₀−1)<j₀−b₀`;
  * the step `⌊j/2⌋≥j/3`, the truncated gcd and the assembly of (20);
* all of §8.3:
  * both v-ranges, with every exponent margin;
  * the 18-fold and 21-fold Weyl–van der Corput recurrences under upper normalisation;
  * the completion step, the gcd and `|P₀|` bounds, and the Erdős–Turán frequency sum;
* all of §8.4:
  * the polynomial form of (21);
  * invertibility of the T coefficient;
  * the exceptional classes;
  * the `D²X^{1−ν}` uniformisation cost;
  * the square-sieve diagonal and off-diagonal, and the `1/9` threshold;
  * the final bookkeeping `X^{1−β+κ+o(1)}≤X^{1−β/2}`.

**Replayed** with `uv run --offline --no-project`, `ulimit -v 1000000`, `timeout 90`, one process and a `mktemp -d`
scratch directory. The script is in §5; it ran in under 90 s.
* **Exact identities of §8.1 and §8.4 on genuine pairs:** **1,441,555** genuine shared-z pairs at `p=1000003`, with
  `z<400`, `e≠f∈{1,2,3,5,6,7}`, `n,n′∈[50,2000)`, `a∈{1,2,3}`, `b∈{1,2,3,5}` and `h>0`. On every pair, exact rational
  arithmetic confirms:
  * `(u,v)=1` and `an′=d(bu+v)`;
  * `d|4a(e−f)`;
  * `d(uT−vq′)=4pa(e−f)` and (16);
  * the identity `az²/(du(bu+v))=dz²/(nn′)`;
  * `v|T−t₀` and `0≤k≤dz²/(nn′)+1` (max k = 1242 at this toy scale);
  * **(19)** with random `D=rs`, r,s primes in `[101,200)` not dividing abhd;
  * **(21)** `=(vz)²`, together with the simplification `v d u(bu+v)W/a=4pv[e(bu+v)−bfu]`.

  There were no failures.
* **(20) at prime powers j≥2:** 228 tests with `m∈{1,2}` (`B₀=4,8`), `λ∈{2,3,5,7}`, `j∈{2,…,6}` (`λ^j≤20000`),
  random D, shifts (repeats allowed) and ξ, including `λ|ξ` and `λ²|ξ`, and random l. I checked:
  * `Q(0)=−ξP₀` exactly;
  * the normalised complete sum is at most the root fraction of Q mod `λ^{⌊j/2⌋}`;
  * that fraction is at most `B₀λ^{−(j₀−b₀)/B₀}` (or 1);
  * the sum is at most `B₀ v^{−1/(3B₀)} gcd(v,ξP₀)^{1/B₀}`.

  There were no violations; the largest ratio to the last bound was 0.10.
* **Numerical constants:**
  * `.02/2^18=7.63·10⁻⁸>6·10⁻⁸`;
  * `ρ/2^21=4.77·10⁻¹⁹>4·10⁻¹⁹>ν`;
  * `(.001/3−.000005)/2^22=7.83·10⁻¹¹>7·10⁻¹¹`;
  * `B₀(2β+ρ)=4.19·10⁻⁶<5·10⁻⁶` (the `|P₀|` exponent);
  * the small-v derivative upper exponent `−.981<−.97` and the second-derivative upper exponent `−.61`;
  * the large-v differenced-phase exponent `≈−2.001<−1.9`;
  * `5β<ν` (needed for `D²X^{1−ν}≤X^{1−β}`) and `κ<β/2`.

**Not checked:**
* the j=1 Weil step numerically (a classical theorem);
* the discrepancy claims of §8.3 numerically, which is infeasible at the real scale;
* explicit implied constants or an onset (none is claimed; p must be astronomically large, since `X^β=p^{5·10⁻²⁴}`);
* §§1–7 (already covered by reviews OPUS, OPUSB, OPUSC and OPUSD, which I did not redo), except to confirm that their fixes
  are still unapplied (F5).

## 2. Substance: the §8 argument

**8.1 (shift absorption).** This is correct.
* **h=0.** `gcd(n,n′)≥n/a≥X^{1−κ}/L`, that gcd is prime to p (it is `<p`) and it divides `4(e−f)≠0`. This is
  impossible.
* **Removing the shift.** The key gain is that `T≡C·inv(u) mod v` absorbs the shift exactly. The remainder
  `v·az²/(dv·u(bu+v))=dz²/(nn′)` is O(dL²), so only `X^{κ+o(1)}` offsets k remain, independent of `v=h/d`. For fixed
  `(a,b,h,e,f,d,k,u)`, z is determined.
* **(19).** I re-derived it independently. Write `t₀=vr₀−Dm`. Then `⌊(W−t₀)/v⌋=⌊W/v+Dm/v⌋−r₀`, so
  `T≡v(⌊D(W/(vD)+m/v)⌋+k) mod D`, and only `m mod v` matters. The replay confirms it.

**8.2 (20).** This is correct, and the design is careful in two places.
1. **The pole at 0.** Using the I=∅ pole at 0 sidesteps cancellation among repeated shifts `s_I=s_{I′}` of opposite
   parity. For `λ∤P₀` no other term has a pole at 0, so ξR has a genuine simple pole and Weil applies.
2. **The constant term.** The constant term of `Q(y)=(ξR′+l)∏(y+s_I)²` is `−ξP₀`, because `s_∅=0` kills every
   other product. The Lagrange argument then bounds the root classes at precision `r₀=⌈(j₀−b₀)/B₀⌉`. With B₀+1 nodes,
   distinct mod `λ^{r₀}`, each summand has valuation `≥j₀−B₀(r₀−1)>b₀`, which contradicts `v_λ(Q(0))=b₀`.

The stationary-phase reduction to roots of Q mod `λ^{⌊j/2⌋}` is the standard one. It is exact for geometric expansions
of unit inverses, with no division by 2 at λ=2. The `λ|ξP₀` cases at j=1 and `b₀≥j₀` at j≥2 are absorbed by the gcd
factor.

**8.3 (discrepancy of `F_D`).** This is correct in both ranges.
* **Small v.** The inverse phase is constant on classes mod v. The 20th index-derivative magnitude lies in
  `[X^{−1.01},X^{−.97}]`. I checked both ends:
  * lower end: `X^{20+38β}/(16XL)^{21}`;
  * upper end: `−1+21κ+ν+38β+.019`.

  The dominance of `(e−f)/u^{21}` over the shift correction `f·21v/(bu)/u^{21}≤E_*X^{−.998}/u^{21}` uses `e≠f`, which is
  exactly where the shared-z, different-correction hypothesis enters. The 18 differencings give second derivatives in
  `[X^{−1.01},X^{−.61}]` with fixed sign and bounded ratio, by integration.
* **Large v.** 21 differencings with shifts `D h_i≤DX^ρ` make the real phase `O(X^{−2})`. Stated as X^{−1.9}, this is
  even conservative, and it holds without using `v>X^{.001}`; that bound is needed only for the completion. Completion
  over the full period, with `(v,D)=1` transporting additive characters, then gives a normalised
  `≤X^{κ−7·10⁻¹¹+o(1)}` even for `v` up to `X^{1+κ}L`. The final `X^{−ρ/2^{21}}` is dominated by the `1/J` diagonal
  terms, as stated.
* **Short intervals.** The upper normalisation, `M=10XL/(dDv)` and `10X`, legitimately handles short u-intervals coming
  from the n′-size constraint. Any piece shorter than J is trivially `≤J≪MX^{−.3}`. The note correctly says the
  discrepancy is absolute, not relative.

**8.4 (square sieve).** This is correct.
* The T-coefficient `vdu(bu+v)/a` is a unit mod r off the `r|u(bu+v)` classes, since `r∤abhd⇒r∤v,d`.
* Under exact uniformity of `T mod D`, `E[U_rU_s]=0` exactly, by CRT and the `(r+1)/2` squares-with-zero count.
* The deviation is at most `D·disc` per class, so `D²X^{1−ν}≤X^{1−β}` in total, by `5β<ν`.
* Exceptional classes cost `O(XLX^{−β})`, and the diagonal costs `X^{1+o(1)}/π(band)`.
* At a genuine square every admissible `U_r=(r−1)/(2r)`, so `Ū≥1/3`.
* Total: `X^{1−β+o(1)}·X^{κ}(k)·X^{o(1)}(d,e,f,dyads)≤X^{1−β/2}`.

**Consequences.**
* **Menu.** The menu claim (`≤X^κ` relations, chosen a posteriori) follows from uniformity: `X^{1−β/2+κ}L^{O(1)}≤X^{1−β/3}`.
* **Prescribed parent differences.** The §7 identity gives `jn′−j′n=4jj′(c′−c)−j+j′`, so `a=j`, `b=j′≤L`, and h is
  of size up to ≈`4L²X`. That is within the theorem. This consequence is correct.

**The mathematical risk is low.** The weakest link is presentational, not logical. §8.3 states the van der Corput
recurrence only by reference to §7.2 ("as in §7.2"). A reader has to reconstruct the fact that the h=0 diagonal at each
level supplies the `1/J` term. A one-line display of `|S/M|^{2^q}≪J^{−1}+max|S_{h⃗}|/M` would close this.

## 3. Critique and challenge (scope)

1. **The result is strictly per relation, and the note is honest about that.** By Dirichlet, any pair `(n,n′)` satisfies
   a relation with `a,b≤Q` and `|h|≪XL/Q`. Covering generic pairs with `a,b≤X^κ` therefore needs `≍X^{1+κ}` relations.
   Against the saving `X^{β/2}=X^{5·10⁻²³}`, this loses by `X^{1+κ−β/2}`, which is far worse than the trivial `X^{1+o(1)}`
   count. The heuristic truth per relation is `X^{o(1)}`. No improvement of β short of `β≈2` would let the per-relation
   bound be summed, and a uniform-in-h bound cannot exploit cancellation over h. §8's last paragraph says this. §0 should
   say it too (F2).
2. **The §0 §7 scope sentence was deleted.** The sentence "No large-height or generic-collision estimate" was removed from
   "Result (§7)", and nothing equivalent was put back for large *slope* height (`a,b>X^κ`) or generic pairs. "Small slope
   height" in the §8 paragraph is only implicit.
3. **The application is conditional, but §0 does not say so.** The "In particular" about (10) under the weighting of
   §§4–5 is an application to a conditionally constructed family. The §0 §8 paragraph carries only the PROVED label, with
   no "application conditional as in §7" clause.
4. **Notation inside §8 collides and could mislead a checker:**
   * `l` is both the residue class `u≡l mod D` and the linear coefficient in (20), and the two meet in the sentence
     "Replacing y by l+Dj";
   * `r₀` is both the modular quotient in §8.1 and the precision in §8.2;
   * `b₀` (a valuation) sits next to b (the slope);
   * j is the prime-power exponent, the progression index and §7's multiplier;
   * `m=21` collides with §3's m medium primes;
   * D=rs collides with §2's D;
   * M is both the normalisation and the §6 mass;
   * R(y) collides with `R_e(z)`.

   Each of these is local, but the first two are in the same paragraphs.

## 4. Required fixes (by location)

* **F1 (§0 "Result (§8)").** Add: "the theorem is unconditional; its application to the weighted family of §§4–5 and to
  (10) is conditional as in §7". Add "elementary prime-power root counting (Taylor/Lagrange)" to the relative-to list.
* **F2 (§0 "Result (§7)" / "Result (§8)").** Restore a scope sentence, e.g.: "No estimate for slope height `>X^κ`, for
  generic pairs or summed over shifts; covering generic pairs needs ≍X^{1+κ} relations against an X^{β/2} saving. (10)
  stays open; the §1 counts, (3) and the §6 threshold are unchanged."
* **F3 (§8.2–§8.3, notation).**
  * Rename the linear coefficient in (20), e.g. ℓ₁ or σ, so that it differs from the class `l`.
  * Rename the §8.1 quotient `r₀` (e.g. `ϱ`).
  * Optionally rename the exponent j in §8.2 (e.g. `λ^μ`).
* **F4 (§8.3).** Display the iterated van der Corput inequality once, with the `1/J` diagonal term and the upper
  normalisation, instead of "as in §7.2".
* **F5 (carried over, still unapplied at `130bcbeec`).**
  * Reviews C and D: §7.2 "`O(H³E_*)`" should be `O(H⁴E_*)`.
  * Review C: §7 Application, "the same order of input b" should be `O(X^{1−β/4})`. The same remark applies to the §8
    removal of parents.
  * Review C: §0 "Result (§7)" per-parent and height wording.
  * §0 "Review: none" should cite OPUS, OPUSB, OPUSC, OPUSD and this file. The other-lab requirement is met, since these
    are Opus reviews of Astra work.

**Optional:**
* say in §8.4 that the sieve is Heath-Brown's square sieve in second-moment form;
* in §8.3 note that the large-v phase bound is `O(X^{−2})` without using `v>X^{.001}`.

## 5. Replay script (run from a `mktemp -d` directory)

```python
from fractions import Fraction as Fr
from math import gcd, floor
import random, cmath
random.seed(1)
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
p=1000003; es=[1,2,3,5,6,7]; cnt=0; kmax=0
def divs_in(N,lo,hi):
    out=[];i=1
    while i*i<=N:
        if N%i==0:
            for t in (i,N//i):
                if lo<=t<hi: out.append(t)
        i+=1
    return sorted(set(out))
primesD=[q for q in range(101,200) if isprime(q)]
for z in range(1,400):
  for e in es:
    for f in es:
      if e==f: continue
      Ns=divs_in(z*z+4*p*e,50,2000); Np=divs_in(z*z+4*p*f,50,2000)
      for n in Ns:
        for n2 in Np:
          for a in (1,2,3):
            for b in (1,2,3,5):
              h=a*n2-b*n
              if h<=0: continue
              d=gcd(n,h); u=n//d; v=h//d
              assert gcd(u,v)==1 and a*n2==d*(b*u+v) and (4*a*(e-f))%d==0
              q=(z*z+4*p*e)//n; q2=(z*z+4*p*f)//n2; T=a*q-b*q2
              assert d*(u*T-v*q2)==4*p*a*(e-f)
              C=4*p*a*(e-f)//d
              W=Fr(4*p*a,d)*(Fr(e,u)-Fr(b*f,b*u+v))
              assert T==W+Fr(v*a*z*z,d*u*(b*u+v)) and Fr(a*z*z,d*u*(b*u+v))==Fr(d*z*z,n*n2)
              t0=(C*pow(u,-1,v))%v if v>1 else 0
              assert (T-t0)%v==0
              k=(T-t0)//v-floor((W-t0)/v); assert 0<=k<=Fr(d*z*z,n*n2)+1; kmax=max(kmax,k)
              r,s=random.sample([r for r in primesD if (a*b*h*d)%r],2); D=r*s
              m=(-C*pow(D,-1,v)*pow(u,-1,v))%v if v>1 else 0
              F=(W/(v*D)+Fr(m,v))%1
              assert T%D==(v*(floor(D*F)+k))%D                      # (19)
              assert Fr(v*d*u*(b*u+v),a)*T-4*p*v*(e*(b*u+v)-b*f*u)==(v*z)**2   # (21)
              cnt+=1
print("pairs",cnt,"max k",kmax)
def Q(y,xi,l,s):
    P=1
    for t in s: P*=(y+t)**2
    S=0
    for i in range(len(s)):
        pr=1
        for j,t2 in enumerate(s):
            if j!=i: pr*=(y+t2)**2
        S+=(-1)**bin(i).count('1')*pr
    return l*P-xi*S
viol=tests=0; worst=0
for m in (1,2):
  B0=2**(m+1)
  for lam in (2,3,5,7):
    for j in (2,3,4,5,6):
      vv=lam**j
      if vv>20000: continue
      for _ in range(6):
        D=random.choice([q for q in (11,13,17,19,23) if q%lam])
        hs=[random.randint(1,4) for _ in range(m)]
        s=[D*sum(hs[i] for i in range(m) if I>>i&1) for I in range(2**m)]
        xi=random.randint(1,vv-1)*random.choice([1,lam,lam*lam]); l=random.randint(0,vv-1)
        P0=1
        for t in s[1:]: P0*=t*t
        assert Q(0,xi,l,s)==-xi*P0
        tot=sum(cmath.exp(2j*cmath.pi*((xi*sum((-1)**bin(I).count('1')*pow(y+s[I],-1,vv) for I in range(2**m))+l*y)%vv)/vv)
                for y in range(vv) if not any((y+t)%lam==0 for t in s))
        norm=abs(tot)/vv; j0=j//2
        sp=sum(1 for y in range(lam**j0) if not any((y+t)%lam==0 for t in s) and Q(y,xi,l,s)%lam**j0==0)/lam**j0
        b0=0; t=xi*P0
        while t%lam==0: t//=lam; b0+=1
        rootbd=B0*lam**(-(j0-b0)/B0) if b0<j0 else 1
        bound=B0*vv**(-1/(3*B0))*gcd(vv,xi*P0)**(1/B0)
        tests+=1; viol+= norm>sp+1e-9 or sp>rootbd+1e-9 or norm>bound+1e-9; worst=max(worst,norm/bound)
print("prime-power tests",tests,"violations",viol,"max ratio",worst)
```

Output: `pairs 1441555 max k 1242`; `prime-power tests 228 violations 0 max ratio 0.1001`. The constants of §1 were
evaluated separately with plain arithmetic.
