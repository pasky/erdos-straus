# Hostile cross-lab review of z132 LAST (Opus) — `notes/z132/LAST.md` at `b8edad98c`

Reviewer: Claude Opus (cross-lab vs Astra author). Object: `git show b8edad98c:notes/z132/LAST.md` (the only file in
`471e59584..b8edad98c`; no lane scripts or data exist). Read-only; no changes to the work.

**Verdict: ACCEPT-WITH-FIXES (minor, form only).** No CLAIMED proof, no major flaw. Triage BARRIER-SCOPED and
STATUS delta none: **agreed**.

## 1. What was checked by hand (line by line)

**§1 launch.** `r≡3 mod 4`, `r|p+16` ⇒ `r≠p+16` (≡1 mod 4), `r≤(p+16)/3<p`. With `r≡7 mod 8`, `x=(p+r)/4=2b`,
`8b≡p≡−16 (mod r)` ⇒ `r|b+2`; `1/(2pc)+1/(bpc)=r/(2bp)=4/p−1/x`. ✓ Under (1) all launches are `≡3 mod 8`, x odd. ✓
The CHARGE "debt 2/(2,x)" sentence was *not* re-audited (context only; the theorem does not use it).

**Two-divisor criterion, coprime form.** Re-derived for the three faces: `(r,N)=1` holds at direct (`N=px`, `(r,x)=(p,x)=1`,
`(r,p)=1`), static (`N=p(r+1)/4`, p∤r) and inverse (`(Y,r)=1`). So a common factor of the two divisors can be divided
out, which gives a coprime pair with `ab|N` and `r|a+b`. The parametrisations `x=Gab` (cases `r|a+b` or `r|b+pa`), the static
`r=4Gac−1, rb=pc+a, k=4Gab−p, kc=a+b` (checked: `kc=b(r+1)−pc=a+b`), and the inverse `4Gab=pr+1, a+b=tr` are
correct. Static: `ab+1≥a+b≥k>0` ⇒ `Gab≤(p+1)/3`. ✓

**§2 direct.** Congruences mod g in both cases ✓. Degeneracies: `Ga²=4` ⇒ `p+16=r(4Gaj−1)`, `4Gaj−1≡7 mod 8` ✓;
`b=16a` ⇒ `p+16=16(4Ga²+1)−r` and `r|4Ga²+1` ⇒ cofactor `16m−1≡7 mod 8` ✓. "At least one of a,b exceeds X^{ε/2}": case 1
because `0<a+b<g`, case 2 because `|b−16a|<g` forces `b=16a`. ✓ Counting `(X/L)(L/g+1)=X/g+X/L` ✓. *Gap in exposition:*
`r|4Ga²+1` in case 2 is asserted, not shown. It holds because `b+pa≡b(1+4Ga²) mod r` and `(r,b)=1` (a prime `q|r,b` would divide
`pa`, and `q<p` with `(a,b)=1`).

**§2 static.** `a≡16c`, `64Gc²≡1`, `Ga²≡4 (mod g)` ✓. `a=16c` ⇒ `r=64Gc²−1≡7 mod 8`, `r|p+16` (using `(r,c)=1`) ✓.
`Ga²=4` ⇒ `p=kr−16` ✓ (`b=kc−a`). a≤b: `Gack≤2Gab`. a>b: `Gbck≤2Gab`, and `g|(k−16)c−b` is nonzero unless `a=16c` ✓. Small-variable
forcing: `|(k−16)c−b|<g` when all three variables are below `X^{ε/3}`. `(k−16)²−64Gb²` is nonzero because k is odd ✓. Every branch recovers p. ✓

**§3 inverse.** Checked: `r|4Ga²+1`, `kr=4Ga²+1`, `k=4Gat−p` (from `4Gatr=4Ga²+pr+1`), `k≡3 mod 4`, `k≤p+2/r`,
`4Gat∈[p+1,2p+1]`. (3): `ge=krt−(p+16)a=(k−16)a+t` ✓. `e=0` ⇒ `p+16=(16−k)kr` with `k∈{3,7,11,15}`, product `≡7 mod 8` ✓.
(4): roots lie in (0,16). `u(16v−u)` is prime to v and divides `s` (odd), so u is odd and the divisor is `≡7 mod 8` ✓.
(5), three bounds: the class of t mod g (`4Ga` is a unit mod g) ✓. `g|(k−16)²+4Gt²` and a mod kg ✓. The `+1` terms give `K·X/A=X²/(RT)` ✓.
`4Gab≡1−16r mod rg` with a,b units ✓.
(6): `G(a−b)²=Gt²l²g²−pr−1` with `pr=slg²−16lg` gives `Jlg²+16lg−1` ✓. `J<0` is impossible once `g>16` ✓.
Pell identity `[l(Jg+8)]²−lGJ(a−b)²=l(64l+J)` expanded ✓. **Pell count audited.** (d,N)=(lGJ, l(64l+J)) is fixed by the tuple
(s,l,t,G), so the count is uniform. Square d: factor pairs of `N>0`. Non-square d: an element of O_K of norm N with both
embeddings ≤X^C. There are ≤τ(N) ideals of norm N, and for each ideal `O(log X)` generators, since `|α|∈[X^{−C},X^C]` and
every unit >1 is ≥ the golden ratio ✓. `(X′,Y′)` determines g, then a,b,p ✓. J=0: `Gt²l=s` (divisor-many) and `|a−b|≤4√r` ✓.
Tuple volume `(X/D)(R/D)T·X/(AT)` ✓.
f: integrality via `g(st+(k−16)e)≡0 mod a` with `(a,g)=1`, then `e(e−16lt)≡−slt²` ✓. Closed form of f verified symbolically
by hand (reduces to `4Gae=k²l−16kl+s`) ✓. `e | f²−16sltf+s³lt²` ✓. Non-vanishing via (4) at `e/(lt)` and `f/(slt)` ✓.
Recovery `e→a→k→g→p` ✓.
(8) sizes: `|e|≤X^{1+2η}A²/(RD)` requires `T≤X^η, R≤X^{1+η}, A≥1` ✓. After AM-GM the mixed and `R²T²` pieces are
absorbed within `X^{6η}` ✓. **Conclusion exponents.** `A≤X^{1+η}R/D²` ⇒ `X^{6+9η}R²/D¹⁰≤X^{1+11η−10ε}` ✓. The extra
bound `X/D+XA²/R` ✓ (the divisor g of `(k−16)a+t=ge≠0`). The second term is `≤X^{.7+8.5η−4ε}`, so the stated `.70+9η` is
correct, if loose. All A-ranges are covered: (7) | extra bound | (8) ✓. **0.70 is where `D¹⁰≥X^{7}R²/X^{8}` with
`R≈X` binds; method limit, not sharp.**

**§4.** T and R discards ✓. Below the strip `RAT≤R²T²` (a≤tr/2) ✓. Above the strip: `D≥RX^{−θ}≥X^{.5+3θ}`, so (7) applies,
with degenerate term `X^{1+θ}/√R` ✓. `b|sa²−16lta+lt²` (multiply `pr+1` by `lt²`, `glt≡a mod b`), nonzero by (4) at `t/a`
✓. Cost `≤X^{2+6θ}/R²≤X^{1−2θ}` ✓.

**Quantifiers.** The exceptional set is the union over polylog many dyads and over the three faces of the tuple images
(each tuple gives ≤1 prime). δ(ε) can be taken `≈ε/100`. (1) is used **only** to exclude the listed degeneracies, so the
proof is per-solution and the order of quantifiers ("except O(X^{1−δ}) primes, every paid r") is correct. Non-vacuity:
p with (1) have density `≍(log X)^{−c}` among Mordell primes (prime factors avoid 7 mod 8 and the mix 3·5). This is far above
X^{1−δ}; in the replay 288/386 Mordell primes <150000 satisfy (1).

## 2. Independent replay
A 115-line Python script (scratch `mktemp -d`, uv, `ulimit -v 1e6`, 2.3 s, not committed) covered the 386 Mordell primes <150000
and all coprime two-divisor solutions on:
* inverse faces at all `r≡3 mod 4` <160 and all `r=d·l≤4000` with `d|p+16`, `l≤15` odd: **6,879 tuples**;
* static faces at `m<120`: **3,559**;
* direct faces at `r<400` and at all `3 mod 4` divisors `d<p` of p+16: **17,928**;
* the 214 §1 payments at `7 mod 8` divisors.

Each tuple was checked against every identity and congruence of §§1–4: k, (3), (4), J≥0 for g>16, (6), Pell, f
integrality and closed form, `e|`dividend, §4 `b|`, the static and direct congruences, and the non-vanishing claims under (1).
**0 failures.** The degeneracies are real: 22 inverse `e=0`, 143 static and 234 direct degenerate tuples occur, **all** at primes
violating (1). So (1) is genuinely needed and correctly excludes them. Example of large small-scale overlap:
`4/14401=1/4048+1/32549+1/172495638832`, inverse label `r=3327=3·1109` with `g=1109≈X^{.73}`, and p+16=13·1109 satisfies (1). This does not
contradict an asymptotic `X^{o(1)}`-loss statement but shows the bound is not vacuous at small X.

## 3. Required fixes (by location)
1. **§0 Result**: "all ES labels" → "every direct, static or inverse label (JOIN §3) of every ES solution". Denominators
   prime to p and ≥p/2 are not labels.
2. **§2 direct**, sentence "r has only divisor-many choices since it divides a+b or 4Ga²+1": add the justification
   `b+pa≡b(4Ga²+1) mod r` and `(r,b)=1`. The same fact is used for "r|4Ga²+1 by the original congruence" in the `b=16a` case.
3. **§0 Label**: also name the coprime two-divisor criterion (re-derivable, since `(r,N)=1` on all three faces) and say that §1's
   debt sentence relies on CHARGE §1 and is not used in (2).
4. **§3 Conclusion**: say that `.70` is the method's balance point (`X⁶R²/D¹⁰` at `R≈X`), not a claimed threshold. Optionally
   record the second-term exponent `.7+8.5η−4ε`.
5. **§0 Review** line: cite this review. Optionally add a non-vacuity remark ((1) has density `(log X)^{−c}`, which beats X^{1−δ}).

Optional: state that (1) enters only through the degeneracies, so the counts hold for all p on non-degenerate tuples.

## 4. Not checked
Not checked: the CHARGE debt claim in §1; the SCARCITY, SMALL and JOIN texts beyond what I re-derived; whether the F1–F4 screens
are complete; priority/literature; any computation at asymptotic scale (the replay checks algebra only, not the counts). No
Lean.
