# Hostile cross-lab review: z121 ESCAPE (Astra) — Opus, 2026-12-28

Author pins reviewed: `dcdfff38b` (§§0–7, `git diff 11bdbc0f9..dcdfff38b -- notes/z121/ESCAPE.md`) and
`f4bafc860` (adds §8 only, `git diff dcdfff38b..f4bafc860`). Final verdict is on **`f4bafc860`**. Input for §8:
`notes/z121/REM.md` §3 at `a9ee07be0`. Ordinary Erdős–Straus. No lane scripts or data exist for ESCAPE; all
replays below are mine (toy-scale, exact integer arithmetic, `uv` + sympy, <1 GB, one process, scripts in §6).

## 1. Verdict

**ACCEPT-WITH-FIXES** (fix F1 is substantive and is required before export; until it is made, the §2 Theorem as written
contains a **false** sub-claim, so the label PROVED cannot stand on the Theorem as stated).

* §1 (identities, two-window remark, mod-80 positive case), §3 positive minimum at r=5, §8 (both Type I splits and
  the Type II payment on REM's family): **correct**, independently checked.
* §2 Theorem: the "least defect is r" claim and the obstruction at the `v=t=1` minima look sound (modulo F3, a
  local error with a working repair); but the claim "**the complete list at that minimum is v=t=1, q=mℓ, m|L**" is
  **false** whenever L has a divisor `m≡13 mod 16`, and "at **every** minimum all tests fail" is then unproven. Cause:
  a sign error in the B-small branch of the small-side lemma (§3) hides a zero case, and §4 then dismisses that case
  with an argument valid only in the A-small branch.
* Triage BARRIER-SCOPED / STATUS delta none: appropriate, **after** F1. No claim of ES, no major claim, no service
  error.

## 2. The decisive defect (F1/F2): extra minima at defect r with v=4s, t=(q+1)/(4s)

**Sign error (§3, B-small branch).** From `4B=r+hℓ` one has `hℓ≡−r mod B`, so `h(q+1)≡h−rm`, `h(q+ρ)≡ρh−rm` and the
integral quotient is

    c = (h−rm)(ρh−rm)/B,      not   (h+rm)(ρh+rm)/B.

(The congruence `m|ρ(c+ρh²)` and the count are unaffected.) With the correct sign c **can vanish**: `h=rm` gives
`rA=4(q+ρ)` (case (c)), and `ρh=rm` gives `rA=4ρ(q+1)` (case (b)), now with **B** small. The note says the zero cases
arise only with A small.

**Consequence (§4, case (b)).** §4 dismisses `ρ=r` in (b) by "A=4(q+1)>q+r, whereas (b) arose with A small". That is
false for the B-small branch. Directly: (b) at ρ=r is `A=4tv=4(q+1)`, i.e. `v=4s`, `t=(q+1)/(4s)`,
`w=(q+r)/(16s)`. It is a site iff `16s | q+r` and `q | pt+w`. Under (4) the latter holds automatically for every
`m|L` (mod m: `(4+r)/(16s)≡0`; mod ℓ: `−(r/4)/(4s)+r/(16s)=0`), and `A≡−ρ mod m` gives exactly `m|L`. With
`r≡1, ℓ≡11 mod 16` the condition `16|q+r` is `m≡13 mod 16`. Guards hold: `2w<q`, and `⌈q/(4w)⌉=⌈4sq/(q+r)⌉=4s=v`,
so v is minimal. `χ(q)=−1`. These are genuine signed minima at defect r with **both exponents ≠1**.

**Replay (exact, toy scale).** Full enumeration of all sites with `q=mℓ`, `m≤ℓ^{0.8..0.9}`, all `ρ≤r`, all `t|(q+1)/4`,
all `4v|q+ρ`, guard `2w<q`, with p mod q fixed by (4). r=113 (`≡1 mod 16`, `L=117=9·13`), ℓ≡11 mod 16, ℓ≡−2 mod r:

| ℓ | least ρ | sites (m,t,v,w) at ρ=113 |
|---|---|---|
| 24971 (m≤9000) | 113 | (1,1,1,·),(9,1,1,·),(13,1,1,·),(117,1,1,·) **and (13,81156,4,20296),(13,40578,8,10148),(13,20289,16,5074)** |
| 32203, 53899 | 113 | same pattern, extra s=1,2,4 at m=13 |
| 81019 | 113 | extra (13,263312,4,·),(13,37616,28,·) (s=7) |

So the least defect r is confirmed in these toys (no lower ρ), but the minimum list is wrong. Also checked: at
`(13,81156,4,20296)`, `4B−r=13ℓ`, h=m, and the note's c is non-integral (`4354116/81184`) while the corrected c is 0.

**Why it matters.** At these minima `S'=4(q+1)p+r` and the test modulus of (2) is `16(q+1)r`; their labels
`Q',F',rF'` and f/g labels differ from §§5–6 (only q and the a,b lifts mod 4q coincide). Nothing in §§5–6 covers them.
A descent that may *choose* its minimizer is therefore not refuted when such m exist. I found no payment at them either
(q and Q' fail (2) by an easy residue check, given `p≡1` at the fixed primes); the sieve of §6 very likely extends,
but that is unproven. The rough cofactor of L in §4's sieve has uncontrolled residues mod 16, and for every ℓ≡3 mod 4
some class `−r/ℓ mod 16` is bad, so this cannot be removed by a residue choice alone.

## 3. Required fixes, by location

* **F1 (§2 Theorem, §4 "Only (a) remains").** Either (i) state the complete list as the `v=t=1, m|L` sites **plus**
  `v=4s, t=(q+1)/(4s)` for `m|L, m≡−r/ℓ mod 16, 16s|q+r` (empty iff no such m), and extend §§5–6 (S', the new
  F', rF', Q', f, g labels) to them; or (ii) scope the Theorem to "at every **v=t=1** minimum", and say explicitly that
  the forced-exit rule "*some* minimum pays" is not refuted when L has a divisor in the bad class mod 16; or (iii)
  restrict to L with no divisor in that class and prove such r exist (the present sieve does not). Adjust §0 Result
  ("where all tests fail") and §7 accordingly.
* **F2 (§3 small-side lemma, B-small).** Replace `c=(h+rm)(ρh+rm)/B` by `(h−rm)(ρh−rm)/B`; add the zero case
  `h=rm`→(c), `ρh=rm`→(b) with B small; restate "(b),(c) arise with A small" accordingly.
* **F3 (§5 table, row rF).** `rp=q·(rF)−4rsw`, so `N=4rsw`, not `4sw` (symbolic check). Then `(N,B)=r≠1` and the
  C-pivot step "(N,B)=1" fails for rF; the X-pivot j=(A+B)/N is `1/(rs)`, the j=0 C-case also gives `D=sw`. Repair
  (checked): all three rF cases reduce to `sw | (wW)²` or `sw | C_{rF}` (or `D=sw|C_{rF}²`); the reserved prime π of s
  kills them, since `F≡−1`, `W≡−1`, `rF+1≡1−r mod π`, and `π∤w(r−1)`. Write this out.
* **F4 (form, §8).** §0 does not mention §8; add it to Result/Scope/Label (separate elementary PROVED item, REM family
  only). Equation numbers (7)–(9) in §8 collide with §4's (7); renumber, and cite "REM (7)" unambiguously.
* **F5 (minor).** §3 "Actual positive minimum": say it shows only ρ=1 is absent and a ρ=5 site exists (it does not
  list all ρ=5 minima; in my r=5 toy, ℓ=20359, the list was m=1,9 with v=t=1, consistent).

## 4. What was checked, and how

Independently checked (by hand and/or exact replay):
* (1) all six identities; (2) both II and I constructions; `(S,4ρ)=1` at v=t=1; the two-window/ρ=1 Type II remark.
* §1 positive case: reciprocity step, residues `{31,39,71,79}`, p classes `{9,41,49}`, the full mod-80 table (brute
  force).
* §2 splitting lemma (`j/N` splits iff opposite divisors; lowest terms for p∤j) and the three pivot remainders.
* §3 (4)⇒ least nonresidue ℓ and signs on multiples of ℓ; all of (5); A-small branch incl. c, (b),(c), positivity
  and `m|ρ(c+h²)`; the exceptional-set count; r=5 example incl. ρ=1 exclusion and the two contrast variants.
* §4: (−r/ℓ)=−1 from (7); (b) for ρ<r (x≡13, y≡9, j≡15 mod 16); (c) for all ρ≤r incl. r|z; the (b) ρ=r gap (§2).
* §5: rows Q, F, g (e, rg=Q+4e, e≡1/(2m), e≠1, r∤sw); X-pivot both cases incl. the AM-GM root comparison; C-pivot
  `j=N,i'=B`; Y-pivot identities, discriminant claims, Pell count; rF error (F3).
* §6: fixed-part valuations, R≡p/1 at q, R≡ℓ^{−δ} elsewhere, entire-or-none tests at q,f,a,b,S (incl. `cr|C_a`,
  `c'|C_b` exclusions), the shape of the partial-factor sieve and the Mertens comparison `(T/M)V ≍ T/(φ(M)logT)∏(1−K/(l−1))`.
* §8: all identities symbolically; the equivalence (8) and its size hypothesis; the split (9); the REM application
  congruences (`w≡−1 mod 20`, `4|a`, e=1, `Y≡va mod 4v`, `u≡0 mod 20`, `Q≡−1 mod 80v`); exact replay at v=11,
  f=2591, p=135405601 (only the planting pins imposed): the three triples (8),(9),II are distinct and each sums to 4/p.
  §8 is consistent with REM §3's scope (REM excludes only small Type II diagonals; here both diagonals grow with p).

Not independently checked: the BV/fundamental-lemma bookkeeping of §§4,6 beyond plausibility (dimension, level,
uniformity of constants in r,ℓ,M); the claim that (2) exhausts SHORTCORE (19a) and the OVERLAP §12 reading; screen
F4's "14 (★) prime zeros" data claim; existence of r in §4's sieve (standard, not replayed).

## 5. Debate / challenge notes

* The §0 sentence "there are arbitrarily large prime minima … where all the tests fail" is true for the v=t=1
  minima if §§5–6 hold, but the Theorem's universality ("at every minimum") is what a minimum-descent would need to
  hit; F1 is not cosmetic.
* §1's "one of q,Q itself pays" is a genuine two-factor rule, but only under `q≡7 mod 8, p≢1 mod 80`; the note's own
  §3 contrasts show both side conditions are needed. Fine as scoped.
* §8 is an elementary positive observation (REM's terminal family is paid by Type I/II using the large diagonal Q),
  not a refutation of REM; triage NULL/METHOD-CX-level, no STATUS impact.

## 6. Replay scripts (run with `uv run --offline --no-project --with sympy python …`)

`sites.py` (exact site enumeration):
```python
import sys
from sympy import isprime, divisors
def pmod(r, ell, m):
    q=m*ell; pl=(-r*pow(4,-1,ell))%ell
    return (1+m*(((pl-1)*pow(m,-1,ell))%ell))%q
def run(r, ell, mmax):
    res={}
    for m in range(1,mmax+1,4):
        q=m*ell; p=pmod(r,ell,m); ts=divisors((q+1)//4)
        for rho in range(1,r+1,4):
            for v in divisors((q+rho)//4):
                w=(q+rho)//(4*v)
                if 2*w>=q: continue
                for t in ts:
                    if (p*t+w)%q==0: res.setdefault(rho,[]).append((m,t,v,w))
    return res
r,ell,mmax=map(int,sys.argv[1:4]); assert isprime(ell)
for rho,l in sorted(run(r,ell,mmax).items()): print(rho,len(l),l)
```
Runs: `113 24971 9000`, `113 32203 4039`, `113 53899 6099`, `113 81019 8450`, `5 20359 4000`.

`rem8.py` (§8): picks f prime `≡−1 mod 16, ≡−5 mod v, ≡1 mod 5, >80v` (v=11), `w=(f+5)/(4v)`, `a=(w+1)/5`, p prime
`≡−5/(4v) mod f`, `≡1 mod lcm(80v,4a)`; checks `qQ=4vp+5`, e=1, `D|XY`, `qa|wY`, `4·5·f·4v·(u/20)=5+f+4vp`, and that
`(X,pY,XY/D)`, `(pY,wY/(qa),wY)`, `(5f d, 20v p d, 4fv p d)` with `d=u/20` each sum to `4/p` (Fractions).

## 7. Recheck of author pin `7974f64bf` (supersedes `f4bafc860`) — Opus, 2026-12-28

Reviewed `git diff f4bafc860..7974f64bf -- notes/z121/ESCAPE.md` (author fixes for F1–F5). As instructed, I rechecked only
the substantive fixes F1–F3 and the scope wording. **Final verdict on `7974f64bf`: ACCEPT**, scoped as now stated: the
least defect is r over all signed sites with `q≤H` and both exponents free; the exit obstruction (2)–(3) is claimed and
proved only at the `v=t=1` minima. The rule "some minimum pays" is explicitly **not** refuted when L has a divisor
≡13 mod 16. Label PROVED (rel. the listed inputs) and triage BARRIER-SCOPED / STATUS delta none are appropriate.

* **F2 (§3, B small): fixed.** `c=(h−rm)(ρh−rm)/B`, with `hℓ≡−r mod B` stated. The zero cases `h=rm`→(c) and
  `ρh=rm`→(b) now arise with either side small. The counting for nonzero c is unchanged and correct.
* **F1 (§§0, 2, 4, 7): fixed by scoping.** The (b), ρ=r family is derived correctly: `A=4(q+1)`, `v=4s`,
  `t=(q+1)/(4s)`, `w=(q+r)/(16s)`, and `m≡13 mod 16` by (7). The converse is right:
  `16s(pt+w)≡4p(q+1)+q+r≡4p+r≡0 mod q`. The bound `4s|r−1` follows from `4s|q+1` and `4s|q+r`. With s=1, sites exist
  exactly when L has a divisor ≡13 mod 16, matching my toy replays (s∈{1,2,4,7} with r−1=112). Together with (a) and the
  exclusion of (c) for all ρ≤r and of (b) for ρ<r, this is the complete minimum list outside the exceptional ℓ. The
  Theorem bullets, the paragraph after the Theorem, §0 Result/Scope and §7 now consistently restrict the failure
  claims to `v=t=1` and name the uncovered selector loophole. (Optional nit: the Theorem could say "occur exactly
  when L has a divisor 13 mod 16" rather than "may occur"; §4 already says this.)
* **F3 (§5, row rF): fixed.** `N=4rsw`. X pivot: Q and g fail by parity (r and 4qe+r are odd, 16a²d is even). For F
  and rF the condition reduces to `sw|X²` with `X_F=su` and `X_{rF}=wW`. At rF the reserved prime π of s is excluded
  via `4w≡r−1`, `F≡−1`, `W≡−1 mod π` (checked). The one-sided case gives `j=1/(rs)`. C pivot: for j=0, `D=sw|C²` is
  killed by w's prime at F and by π at rF (`rF+1≡1−r`). For positive indices, `N|BC` gives `4sw|C_{rF}` at rF, again
  killed by π. The other rows have `(N,B)=1` (checked: r, 4sw and 4qe+r are coprime to 4, 1 and 4 respectively). The
  Y-pivot discriminant bound still holds with the new N (`4qr<8rsw−1`).
* **F4/F5:** §0 now carries §8's label and scope. §8 is renumbered (8)–(10), with no clash. The §3 r=5 paragraph is now
  explicitly an existence statement. Not otherwise re-audited.

I did not recheck anything else; §§1, 6 and 8 are textually unchanged apart from scope words and numbering. The
"not independently checked" list in §4 above still applies. The §0 line "recheck pending" can now point here.
