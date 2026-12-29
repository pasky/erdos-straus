# Hostile cross-lab review B of `notes/z132/LAST.md` (Opus, at `b8edad98c`)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show b8edad98c:notes/z132/LAST.md` (the whole
diff `471e59584..b8edad98c` is this one note; no scripts or data were committed). Cited dependencies were read only as far
as used (SCARCITY §1, CHARGE §1, SMALL §1 via JOIN §3, UNLOCK §0, FRONTIER §4 F1–F2).

## Verdict: **ACCEPT-WITH-FIXES**

Every deduction in §§1–4 holds. I re-derived each identity, congruence, nonvanishing claim and exponent by hand (§A
below), and replayed all of them on every ES solution of every Mordell-class prime `p≤10^5` satisfying (1) (§B): 0 failures.
I found no proof gap. The fixes are about wording and scope: one overclaim in §0 (§C1), one sentence that reads as a false
min-debt claim (§C2, with a counterexample), missing non-vacuity and accessible-scale statements, and incomplete input
lists. Triage **BARRIER-SCOPED** agreed. **STATUS delta: none** agreed. This is not a claimed proof of ES and nothing here
needs escalating.

## A. Line-by-line check (hand)

**§1.** Mordell classes are `≡1 mod 8`, so `p+16≡1 mod 8` and a launch `r≡3 mod 4` has complement `≡3 mod 4`. Both are
`≤(p+16)/3<p` ✓. `x=(p+r)/4` is even iff `r≡7 mod 8` ✓. Writing `x=2b` gives `p+16=8(b+2)−r`, so `r|b+2` ✓, and
`1/(2pc)+1/(bpc)=(b+2)/(2pbc)=r/(px)` ✓. The CHARGE §1 data `T=p, G=1, u=2` give `d=(2,x)` and debt `2/(2,x)` ✓.

**Face dictionary.** If a denominator `w` has `p∤w`, its label is `r=4w−p`. If `w=pm` with `p∤4m−1`, it is static with
`r=4m−1`. If `p|4m−1`, it is inverse with label `(4m−1)/p`, and `(r,p+16)=(r/p,p+16)` because `(p,p+16)=1` ✓. In the
static case the branch `p∤uv` of the two-divisor criterion dies because `u+v≤uv+1≤(r+5)/4<r`, so only `r|pc+a` remains.
The note leaves this to SMALL §1; it is correct.

**§2 direct.** Let `y=du, z=dv` with `(u,v)=1` and `uv|px`, where `p∤x` since `x<p/2`. Also `(r,x)=(4x−p,x)|p`, so
`(r,x)=1`. This gives `x=Gab` with `r|a+b` (when `p∤uv`) or `r|b+pa` ✓. Then `Gab≡−4 mod g`, and both congruence triples
follow ✓. In the degenerate cases:
* `Ga²=4` gives `p+16=r(4Gaj−1)` with `Ga∈{2,4}`, a `7 mod 8` complement ✓.
* `b=16a` gives `p+16=16(4Ga²+1)−r` ✓.
* In case 2, `r|4Ga²+1` because `b+pa≡b(1+4Ga²) mod r` and `(r,b)=1`. The note does not state `(r,b)=1`.

Since `g|a+b` or `g|b−16a≠0`, the larger variable is `≫X^ε` ✓. The count is `(X/A)(A/g+1)≪X^{1−ε}+X^{1−ε/2}` ✓.

**§2 static.** The relations `kc=a+b` and `0<k≤a+b≤ab+1` hold ✓, and so does `Gab≪X` ✓. The three congruences mod g
hold ✓. In the degenerate cases:
* `a=16c` gives `rb=c(p+16)` and `r=64Gc²−1≡7 mod 8` ✓.
* `Ga²=4` gives `rk=p+16` ✓. I re-derived it as `4Ga·rb=(r+1)p+16`.

For `a≤b`: `Gack≤2Gab` ✓. For `a>b`: `Gbck≤2Gab` ✓. Also `b≡(k−16)c` ✓, and `(k−16)²−64Gb²` is odd, so nonzero ✓. Each
of the five sub-counts recovers p from its fixed tuple ✓.

**§3 inverse.**
* `4Gab=pr+1` and `a+b=tr` ✓. The converse needs no coprimality ✓.
* `kr=4Ga²+1` and `k=4Gat−p` ✓. `k≡3 mod 4` ✓. `k≤p+2/r` ✓.
* Identity (3) ✓.
* `e≠0`. Here `t=(16−k)a` forces `k<16`, which is implicit. Then `p+16=(16−k)kr`, and `(16−k)k≡7 mod 8` for each
  `k∈{3,7,11,15}` ✓.
* (4): `u(16v−u)|s`, u is odd, and `u(16v−u)≡−u²≡7 mod 8` ✓.
* (5)(i) ✓. (5)(ii): `g|(k−16)²+4Gt²` ✓. The count is `(X/A)(A/D+K)` with `K≍XA/(RT)`, which gives `X/D+X²/(RT)` ✓.
  (5)(iii): `G` is fixed modulo `rg`, with count `RAT·(X/(ATRD)+1)` ✓.
* (6) ✓. For `J<0` and `g>16` the right side is negative ✓.
* The Pell form `[l(Jg+8)]²−lGJ(a−b)²=l(64l+J)` ✓. There are at most τ(N′) ideals of norm N′. The generators in a
  polynomial box number `O(log X)`, because `|ξ|,|ξ′|≤X^C` and `|ξξ′|≥1` confine `log|ξ|` to an interval of length
  `O(log X)`, and the unit is `≥` golden ratio ✓.
* The tuple count `X²R/(D²A)` ✓. At `J=0`: `G(a−b)²=16lg−1` and `|a−b|≪√R` ✓.
* `f` is integral. Its derivation uses `(g,a)=1` to cancel g in `g(st+(k−16)e)≡0 mod a`; this coprimality is unstated but
  true, since `(a,r)=1`. Then `a·f≡lt((k−16)e+st)≡0` ✓.
* The closed form of f: I verified it by reducing it to `4Gae=s+kl(k−16)`, which follows from (3) and `krs=kl(p+16)` ✓.
* `e|f²−16sltf+s³lt²` ✓. Both nonvanishings via (4) ✓.
* The ranges of e and f ✓. The `|e|` simplification uses `X^{1+2η}/R≥X^η` ✓. Because f is a nonzero integer, the empty
  case `F<1` causes no `+1` loss ✓.
* (8) ✓. I get `X^{3+5η}A³/(RD⁴)+X^{2+4η}R²/(AD⁴)`, inside the stated `X^{6η}` ✓.
* **Conclusion.** The case split T, R, A-large, A-small and remaining is exhaustive ✓.
  * The first term of (8): `X^{6+9η}R²/D^{10}≤X^{1+11η−10ε}` ✓. **This is the only place `.70` is used.**
  * The extra bound `X/D+XA²/R` ✓.
  * The second term `≤X^{.7+8.5η−4ε}` ✓.

**§4.**
* The case split is exhaustive ✓.
* Below the strip, `RAT≤R²T²≤X^{1−6θ}` ✓.
* Above it, `(X/D)√R≤X^{1+θ}R^{−1/2}` ✓.
* `b|sa²−16lta+lt²`, via `glt≡a mod b` ✓. It is nonzero by (4) at `z=t/a` ✓.
* The count `XRTA/D²≤X^{2+6θ}/R²≤X^{1−2θ}` ✓.

## B. Replay (independent Python, written from scratch)

Scratch `/tmp/lastrev.YjFBKr/replay.py`, reproduced in the appendix. It ran under `ulimit -v 3000000` as one process in
73 s. It enumerates **all** solutions `x1≤x2≤x3` of `4/p` via `x1∈(p/4,3p/4]` and divisors `d≤m` of `m²` with
`d≡−m mod n`. Each solution is verified exactly with `Fraction`. Each denominator is classified into a face. On each face
the parameters are rebuilt from the actual solution, and every identity, congruence and nonvanishing statement of §§2–4 is
asserted. On the inverse face this covers (3), `e≠0`, (6), the Pell form, `J≥0` at `g>16`, the integrality and closed
form of f, `e|…`, the §4 dividend and the (5)(iii) congruence.

Coverage, and what it showed:

* **Primes.** All 273 Mordell-class primes `≤10^5`. Of these, 205 satisfy (1) and the other 68 have a `7 mod 8` divisor of
  `p+16`. For the 68, the §1 triple was checked exactly at every such divisor.
* **Denominators.** 12,790 direct, 8,668 static, 8,456 inverse and 8,456 unlabelled (p-free with `r≥p`).
* **Checks.** 226,415 identity/congruence checks, with 0 failures.
* **Large gcds at accessible scale** (allowed by the asymptotic statement):
  * inverse `p=14401, r=3327=3·1109, g=1109≈p^.73`, with `G=11, a=368, b=2959, t=1, l=3`. This is outside both (2) and
    the (9) strip;
  * static `p=40609, g=625≈p^.61`;
  * direct `p=8761, r=131=g≈p^.54`, a full launch, with `p+16=67·131`, both factors `3 mod 8`.

  Only 6, 10 and 6 primes respectively have `g>p^.4`. This data cannot test the asymptotic regime, but it shows that the
  theorem is numerically vacuous at accessible scales.

## C. Required fixes (by location)

1. **§0 Result, "all ES labels".** This is an overclaim. The direct face requires `r<p`, so the larger p-free denominator
   of every Type I solution is on no face. Its label has `r≥p` and it is not covered: §2 uses `x<p/2` (`Gab≪X`, `(r,x)=1`).
   Replay: exactly one such denominator per inverse-face solution (8,456 each). Say "all labels on the three faces of JOIN
   §3 (not the larger p-free denominator of a Type I solution)".
2. **§1, "all such launches then have debt two".** This is true only for the `G=1,u=2` lift, not for the minimum debt.
   At `p=8761` (which satisfies (1)) the launch `r=131` is **paid** directly by `(2223,148694,901874862)`. Rephrase.
3. **§0 Label.** The inputs list is incomplete. Add the two-divisor criterion (SCARCITY §1 / SMALL §1, including the static
   size argument) and CHARGE §1 for the §1 debt.
4. **§0 Scope.** Add that the set of primes satisfying (1) is not shown to exceed `X^{1−δ}`. Heuristically it has
   `≍X/(log X)^{3/2}` primes (all prime factors of `p+16` in `{1,3}` or `{1,5} mod 8`). Either cite a lower bound
   (UNLOCK §§2–4 style) or state it as unproved non-vacuity. Also add "numerically vacuous at accessible scales", citing §B.
5. **Unstated facts** (one clause each):
   * `(r,b)=1` in §2 case 2;
   * `(g,a)=1` in the integrality of f;
   * `k<16` in `e≠0`;
   * the static `p∤uv` branch.
6. **Garbled sentences.**
   * §3: "For a square coefficient factor the nonzero right side over the integers" is missing its verb. It should say
     that the right side factors over ℤ with nonzero right side.
   * The F2 row.
   * §4 end, "large exact divisors": "exact divisor" suggests a unitary divisor. Write "labels `r|p+16`, `r>X^θ`".
7. Optionally, note that `.70` comes only from the first term of (8). The direct and static exponents match the generic
   heuristic `Σ_{g|p+16, g>X^ε}1/g`, while the inverse exponent is weaker than that heuristic.

## D. Triage and placement

BARRIER-SCOPED. Put it in one FRONTIER §6 line, merged with the UNLOCK `p+16` obstruction line (same root: reuse of a
divisor of `p+16`). No STATUS or TARGET change.

## E. Not checked

* I did not reprove the cited lemmas beyond the statements used.
* The asymptotic regime cannot be reached numerically.
* There is no lower bound for the (1)-set, and I did not check priority.
* No Lean.
* The replay covers `p≤10^5` only.

## Appendix: replay script (core)

```python
# usage: uv run --offline --no-project python replay.py 100000
# spf sieve; solutions(p): for x1 in (p/4,3p/4]: n/m=(4x1-p)/(p x1) reduced; d|m^2, d<=m, (m+d)%n==0 -> x2=(m+d)/n>=x1, x3=(m+m^2/d)/n
# per denominator w (others y,z; d=gcd, u=y/d, v=z/d):
#  p∤w, r=4w-p<p: direct. case p|uv: a=u/p,b=v,G=w/(ab); assert r|b+pa, r|4Ga^2+1, g|4Ga^2+1, g|Gb^2+64, g|b-16a, b!=16a
#                   else a=u,b=v: assert r|a+b, g|Ga^2-4, g|Gb^2-4, Ga^2!=4!=Gb^2
#  w=pm, r=4m-1, p∤r: static. c=u/p (assert p|u), a=v, G=(r+1)/(4ac), b=(pc+a)/r, k=4Gab-p; assert kc=a+b, 0<k<=a+b,
#                   g|a-16c, g|Ga^2-4, g|64Gc^2-1, a!=16c, Ga^2!=4; if a>b: g|(k-16)c-b !=0, g|(k-16)^2-64Gb^2
#  else inverse r=(4m-1)/p: a<=b, G=Y/(ab), t=(a+b)/r, k=(4Ga^2+1)/r; assert k=4Gat-p, k%4==3; e=((k-16)a+t)/g==klt-sa!=0;
#                   (6); Pell form if J>0; J>=0 if g>16; f integral, closed form, f!=0; e | f^2-16sltf+s^3lt^2 !=0;
#                   b | sa^2-16lta+lt^2 !=0; 4Gab ≡ 1-16r mod rg
```
