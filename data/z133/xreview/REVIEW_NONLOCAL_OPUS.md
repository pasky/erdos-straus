# Hostile review — `notes/z133/NONLOCAL.md` at `e8a64ac87`

Reviewer: Claude Opus (Pi, side agent z133-rnonlocal), cross-lab review of Astra work.
Object: `git show e8a64ac87:notes/z133/NONLOCAL.md`; `git diff 64dabdfcc..e8a64ac87` touches only that note
(81 lines; no scripts, no data).

**Verdict: ACCEPT-WITH-FIXES** (fixes are scope/form only; no mathematical error found).
**Triage: NULL agreed. STATUS delta: none agreed.** No CLAIMED proof, no claim of ES for any family.

## 1. What is claimed

1. §1 (PROVED rel. Weil etc.): for `p^{10ε}≤K≤p^{1/2−10ε}`, `H=⌈p^{1/4+ε}/√K⌉`, all but `≪_ε K p^{−ε}` of the
   `k∈[K,2K]` satisfy `|Σ_{j<J} χ(r+kj)|≤H p^{−c}` (`c=ε²/100`) for **every** reduced `0<r<k` and every `J≤2H`.
2. §2 transfer: for good `k≡3 mod 4`, `X=(p+k)/4=bEx`, `(b,x)=1`, the z in the class `−px/b mod k` with `(z,x)=1`,
   `χ(Ez)=−1` give primitive opposite-sign z102 rows with charge `n=bz`, and there are `≫H/log p` of them in `0<z≤kH`.
   Exact identity (4); payment ⇔ `z|E` (Type I).
3. (5): `W(⌈p²/K⌉) ≫ p^{3/4−ε}/√K`.
4. Gap (Assessment): the supply never forces `z|E`; at `E=1` it provably misses.

## 2. Line-by-line audit of §1 (the averaged Burgess twist)

All steps re-derived by hand.

* **Shift step.** Shifting `j↦j+ab`, `ab≤2AB`, changes a J-term sum by ≤`2ab≤4AB≤Hp^{−2c}/5` ✓ (A chosen exactly for
  this). Averaging over b and extracting `χ(ka)` (k,a<p) ✓.
* **Counting large starts per a.** With `Σ_{j<J}|Σ_b χ(z_j+b)| ≥ (4/5)BHp^{−c}`, `J≤2H`, and threshold `Bp^{−c}/4`:
  `N·B + 2H·Bp^{−c}/4 ≥ (4/5)BHp^{−c}` ⇒ `N≥0.3·Hp^{−c}` ✓ ("≫Hp^{−c}" is right; the note does not show the 0.3).
* **Discard `a|r+kj`.** At most `1+2H/A ≍ p^{2c+ε/4}` = `o(Hp^{−c})` since `H≥p^{6ε}` ✓. `gcd(r+kj,k)=gcd(r,k)=1`
  so the retained fractions `(r+kj)/(ka)` are reduced ✓.
* **Rational reconstruction.** Numerators ≤`2K(2H+1)`, denominators ≤`4KA`; `2UV ≍ K²HA ≍ K p^{1/2+7ε/4−2c}/20 ≤
  p^{1−8ε}<p` ✓, so equal residues ⇒ equal rationals ⇒ equal (denominator, numerator); a prime `a|ka` has `≤ω(ka)`
  choices, then k, r (=numerator mod k), j are determined ✓. Multiplicity `p^{o(1)}` per start ✓.
* **Moment.** Standard Burgess lemma `Σ_z|Σ_{b≤B}χ(z+b)|^{2s} ≤ (2s)^s pB^s + 2s√p B^{2s}` (Weil on non-square
  products; `B<p`) ✓. `B^s≥√p` at `s=⌈2/ε⌉` ✓, so large starts `≪_s p^{1/2+2sc}` ✓.
* **Tally.** bad pairs `≤ p^{1/2+(2s+1)c+o(1)}/(AH)`, `AH≍H²p^{−2c−ε/4}/20 ≥ p^{1/2+2ε−2c−ε/4}/(20K)` ⇒
  `K p^{−2ε+ε/4+(2s+3)c+o(1)}` exactly as stated ✓. With `s≤2/ε+1`, `(2s+3)c≤4ε/100+5ε²/100<ε/10`, so exponent
  `≤−1.65ε<−ε` ✓. Bad k ≤ bad pairs ✓.
* **Both signs.** `r+kj<2K(2H+1)<p` so no zeros; `|S|≤Hp^{−c}<H` ⇒ both signs in the first H terms ✓.
* The lower bound `K≥p^{10ε}` is never used (for `K<p^{ε}` plain Burgess gives no exceptions anyway); harmless.
* The remark "disjointness alone would lose a factor A" is correct: without amplification one gets bad pairs
  `≲p^{1/2+…}/H`, which beats `K` only for `K≳p^{1/4}`-ish; amplification gives `p^{1/2}/(AH)`.

**Verdict on §1:** correct. It is a standard Burgess-amplification + Farey-spacing argument (I did not do a priority
search; similar "Burgess for almost all moduli / all residues" lemmas plausibly exist — the note's "No priority claim"
is appropriate). Ineffective constants; "No effective onset" is accurate.

## 3. Audit of §2 (arithmetic transfer)

* `gcd(k,X)`: `gcd(k,4X)=gcd(k,p+k)=gcd(k,p)=1` ⇒ `(k,bx)=1`, `(k,p)=1` ✓, so (3) is a single reduced class mod k.
* `4dxy=4Xy=(p+k)y` ⇒ `n=ky−px=bz` ✓. `4XY−p(X+Y)=dn=b²Ez` ✓; mod p ⇒ `χ(xy)=χ(Ez)` ✓.
* Primitivity: a common prime of x,y divides `bz`, excluded by `(b,x)=(z,x)=1` ✓. `(z,y)|px` and `p∤z` (`z<kH<p`)
  ⇒ `(z,y)=1` ✓; `(b,y)=1` since a prime of b dividing y divides `px`, hence x ✓. So `(n,xy)=1` ✓.
* `p∤y`: `ky=px+bz`, `p∤b` (b|X, X<p) and `p∤z` ✓. `x<y` from `y>px/k` ✓.
* (4) `4/p−1/X−1/Y = b²Ez/(p b²E²xy) = z/(pExy)` ✓; lowest-terms numerator `z/(z,E)` ✓; payment ⇔ `z|E` ⇔
  z102 `n|pdxy` ✓; triple `(X,Y,pExy/z)` with p in the third slot only: Type I ✓.
* **Supply.** Möbius over `t|x`: since `(t,k)=1`, multiples of t in `{r+kj: j<H}` are `t·{r'+kj'}` with
  `r'≡r/t mod k` reduced and `j'` an **initial** block of length ≤`H/t+1≤2H` ✓ — this is exactly why §1 is stated for
  every r and every J. Error `τ(x)Hp^{−c}=Hp^{−c+o(1)}` vs main `Hφ(x)/(2x)≫H/log log p` ✓. The "all-residue" feature
  is genuinely needed and genuinely proved.
* **Masked support.** The masks (`z≡class`, `(z,x)=1`, `χ(Ez)=−1`) are all handled by the Möbius/sign split; the
  payment mask `z|E` is (correctly) *not* claimed. I find **no overclaim relative to the masked support** in the
  body. The §0 Result sentence is looser than the body (fix F1).
* **(5).** With `b=E=1`, `x=X`: `z≤kH≤2√K p^{1/4+ε}+2K ≪ √K p^{1/4+ε}` (as `K≤p^{1/2−10ε}`), `y=(pX+z)/k ≤ p²/(4K)+p/2+2H ≤
  ⌈p²/K⌉` ✓, `χ(xy)=χ(z)=−1` ✓, `(X,y)=1` from `(z,X)=1` ✓. So `W≥X/z≫p^{3/4−ε}/√K` ✓. It is only a lower bound on a
  max over **all** d (W uses the reduced y); no baseline is given. The natural baseline (Burgess on one fixed k needs
  progression length `p^{1/4+ε}`) gives `p^{3/4−ε}/K`, so the averaging gains `√K`. Not a record; NULL triage fine.
* **Gap.** Correct: at `E=1`, `z|E` forces `z=1`, contradicting `χ(z)=−1`; in general ≤`τ(E)` admissible z per choice
  against a power-size supply. The sentence "one cannot infer occurrence by averaging over k, …" is an Assessment,
  not a proved barrier, and should read as such (fix F4).

## 4. Independent replay (exact, small p; illustrative only)

Scratch `mktemp -d` (`/tmp/tmp.JfT6smdXOE`), `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`,
`timeout 300`, one process, ≈1 min. Script in Appendix.

* `p=1000000009` (`≡169 mod 840`, a Mordell class), `K=64`, `H=23`.
* §1 illustration: all 3794 reduced pairs `(k,r)`, `64≤k≤128`: **0** constant-sign initial H-blocks; max over J≤2H of
  `|partial|/H` = 1.174 (asymptotic `Hp^{−c}` bound is of course not visible at this size).
* §2: every `k≡3 mod 4` in the band, every `d|X`, `b|d` with `(b,x)=1`, every admissible z in the first H terms:
  **11078 rows, 0 failures** of: `n=bz>0`, `x<y`, `(x,y)=1`, `(n,xy)=1`, `χ(xy)=−1`, `p∤y`,
  `4XY−p(X+Y)=b²Ez`, exact Fraction identity (4), payment ⇔ `z|E`, and for the 12 paid rows the Type I triple
  `(X,Y,pExy/z)` sums exactly to 4/p with p only in the third slot.
* Supply at this size: 2 of 1362 choices have **zero** admissible z in the first H terms (e.g. `k=71, x=1851852,
  b=5, E=27`, `φ(x)/x≈1/3`). Not a counterexample (statement is asymptotic, ineffective) but confirms "No effective
  onset" is a real limitation.

## 5. Required fixes (all form/scope; none changes the label)

* **F1 (§0 Result).** Replace "just below the square root" by the explicit range `p^{10ε}≤K≤p^{1/2−10ε}` and block
  length `H≍p^{1/4+ε}/√K` terms (`≍√K p^{1/4+ε}` in integers). State that the transfer covers the rows with
  `4X−p=k` (k good, ≡3 mod 4), `X=bEx` **with `(b,x)=1`**, and that it supplies rows/classes, never payment. Clarify
  or drop "including the last large one".
* **F2 (§0 Label).** Name Burgess's moment lemma (from Weil) and rational reconstruction; PNT can be Chebyshev. Say
  (5) is PROVED rel. the same inputs; Gap remains Assessment. Fill `Review:` with this file.
* **F3 (§2 (5)).** Add the one-k Burgess baseline `p^{3/4−ε}/K` (gain `√K`) and state that W ranges over all d, so (5)
  is a lower bound only, not compared with `d>1` rows.
* **F4 (§2 Gap).** "one cannot infer" → "this note gives no way to infer" (Assessment, not a barrier).
* **Optional:** show `N≥0.3Hp^{−c}` and the `2UV<p` inequality explicitly in §1; note the unused `K≥p^{10ε}`.

## 6. Coverage / not checked

Checked: every displayed inequality and exponent in §1; every identity, coprimality and sign claim in §2; (5);
Gap logic; F1–F4 screen text (no assertions at 8/131, 8/241, 105, 4545, 409, 2521, 3361 — none made). Cross-checked
row conventions against `notes/z102/RECORD.md` §§1,7 and `notes/z108/RECORD.md` §3 (2).
Not checked: literature priority of the averaged-Burgess lemma; `notes/z99/RECORDS.md` and z129 CHARGE beyond the
conventions quoted; whether elementary `d>1` rows already beat (5) at budget `p²/K`; any effective constant.

## Appendix: replay script (`replay.py`)

```python
import math
from fractions import Fraction
from sympy import isprime, divisors
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
cls={1,121,169,289,361,529}
p=10**9
while not (isprime(p) and p%840 in cls): p+=1
K=64; H=math.ceil(p**0.25/math.sqrt(K))
worst=0; const=0; pairs=0
for k in range(K,2*K+1):
    for r in range(1,k):
        if math.gcd(r,k)!=1: continue
        pairs+=1; s=0; m=0; signs=set()
        for j in range(2*H):
            c=leg(r+k*j,p); s+=c; m=max(m,abs(s))
            if j<H: signs.add(c)
        worst=max(worst,m/H); const+= len(signs)<2
chk=fails=pay=0
for k in range(K+(3-K)%4, 2*K+1, 4):
    X=(p+k)//4
    for d in divisors(X):
        x=X//d
        for b in divisors(d):
            E=d//b
            if math.gcd(b,x)!=1: continue
            r=(-p*x*pow(b,-1,k))%k
            for j in range(H):
                z=r+k*j
                if z==0 or math.gcd(z,x)!=1 or leg(E*z,p)!=-1: continue
                y=(p*x+b*z)//k; Y=d*y; n=4*d*x*y-p*(x+y)
                ok=(p*x+b*z)%k==0 and n==b*z>0 and x<y and math.gcd(x,y)==1 and math.gcd(n,x*y)==1 \
                   and leg(x*y,p)==-1 and y%p and 4*X*Y-p*(X+Y)==b*b*E*z
                rem=Fraction(4,p)-Fraction(1,X)-Fraction(1,Y)
                ok=ok and rem==Fraction(z,p*E*x*y) and (rem.numerator==1)==(E%z==0)
                if rem.numerator==1:
                    W=rem.denominator; pay+=1
                    ok=ok and W==p*E*x*y//z and W%p==0 and X%p and Y%p
                chk+=1; fails+=not ok
print(p,pairs,worst,const,chk,fails,pay)
# output: 1000000009 3794 1.174 0 11078 0 12
```
