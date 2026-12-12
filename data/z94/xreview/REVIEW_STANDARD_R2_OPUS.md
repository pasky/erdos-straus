# Cross-lab hostile review R2 (Opus) — z94 STANDARD `c2f2f2e0d..b07e21cf5`

Reviewer: Claude Opus (cross-lab; author Astra). Range: the single commit `b07e21cf5` (`notes/z94/STANDARD.md` +47/−7: new §§8–9,
§0 R2a line, R1b fixes). I audited the note at that commit. Earlier reviews: `REVIEW_STANDARD_OPUS.md` (§§1–5) and
`REVIEW_STANDARD_R1B_OPUS.md` (§§6–7).
Dependencies of §8 and of the §9 "distinction": the polynomial-triple exclusion along a sterile profinite point π
(z86 `WILD` §4, *Construction*), which rests on ET Prop. 1.9, Dirichlet and the z80 `R17_WALK` sterile-line existence. That paragraph
is the unconditional part of WILD §4. The withdrawn single-coordinate claim (WILD §4B) is correctly **not** used.

**Verdict: ACCEPT. No errors found. Triage NULL / STATUS delta none remains correct.** §8 and §9 are PROVED relative to the stated
inputs. One optional wording point (O3) and one optional addition to §0 (O4). Nothing is CLAIMED and no positive source is asserted.
§8's primes are soluble by construction.

## 1. Previous fixes
* R1 and R2 (first review) are still in place.
* O1: the 241 row is now marked "only a control: 8/241 has no triple at all" ✓.
* O2: "Gram rank" versus ambient dimension ℤ⁴ is now explicit ✓.
* The R1b §0 line now says "CERTIFIED, two implementations sharing SymPy divisors", which is accurate.
* The Review line cites both earlier reports correctly.

## 2. §8 setup, sign lemma, scale lemma — verified
* Definitions: `n/m=1/x+1/y` with `gcd(m,n)=1`. The quantity `4/p−n/m=4δ/(p(p+δ))` is strictly increasing in `δ`, so the two
  rankings agree exactly ✓.
* **p-adic test `D|p²`** ✓: `gcd(D,m)=gcd(pn,m)=gcd(p,m)∈{1,p}`. If `G=1`, then `D|pm ⇒ D|p`. If `G=p`, then `D/p | gcd(D,m)=p`.
  Conversely, `p|D ⇒ p|m`, which gives integrality.
* Identities ✓: `ef=p²+4gD`, `g|x²` (from `g|x(x+y)−xy`), `en=4h+D`, `δ=4egD/((p+e)²+4gD)`, and also `ey−px=gD`.
* **Sign** ✓. For `x<p`, `gcd(p,e)=1` and odd `ℓ|g ⇒ ℓ|x ⇒ e≡−p (ℓ)`. Reciprocity with `e≡3 (4)` gives `(ℓ/e)=(ℓ/p)`, and
  `(−1/e)=−1` together with `−4gD≡p² (e)` gives `(g/p)=−(D/e)`.
  **O3 (optional wording):** "g even ⇒ `e≡7 mod 8`" holds only for `p≡1 (8)`. That covers all hard p, but in general `e≡−p (8)`,
  which still gives `(2/e)=(2/p)`. The lemma itself is valid for every `p≡1 (4)`. My replay covered 11 988 random pairs over 300
  primes `p≡1 (4)` (both residues mod 8): all identities, the sign lemma, monotonicity and the `D|p²` ⇔ third-denominator test hold.
* **Scale** ✓: `4xy/(x+y)≥2x` gives `e≤p+o(1)`, and `egD=δ(p+e)²/(4(1−δ/e))≤(1+o(1))C`.
* The "greedy pair `D=2, g=1`" side remark is consistent with §9's `4s+1=3e`: at `e=3`, `s=2`. Replay over 500 primes `p≡1 (8)`
  always gave `(g,D)=(1,2)` with `xy` odd.

## 3. §8 counterattack (sterile profile) — verified, including the sign
* **Exclusion of close paid pairs** ✓. Bounded `e,g,D` plus `D|p²` force `D=1`. Then `x=(p+e)/4`, `y=(px+g)/e`, `z=pxy/g` is a fixed
  polynomial triple, which is impossible along `p→π` (WILD §4 Construction). **Solubility** ✓: `p≡−1 (ℓ)` for a fresh `ℓ≡3 (4)`
  gives `(a,pa,p(ℓ+1)/4)` with `a=(p+1)(ℓ+1)/(4ℓ)`, the same device as WILD §4A. The least nonresidue is q, by reciprocity at all
  smaller primes since `π=1` there.
* **Version 1** ✓.
  * Residues: `(e/q)=−(−1)^{(q−1)/2}` and `e≡3 (4)` give `(q/e)=−1`, so `(−q/e)=+1`. Hence `−1/(4q)` is a square mod e.
  * Integrality: `x` is odd, `q|x` (since `p+e≡π−π`), and `p≡1 (e)` gives `4h≡1/(4q)`, so `e | 4h+r²`.
  * Exact content: `r∤x` since `r∤e+1`, so `gcd(h,n)=1`, the content is **exactly** `q`, and `D=r²`.
  * Sign: negative, `(q/p)=−1`, as the lemma requires for square D.
  * Ranking: the L gaps are distinct and of order `1/p²`. Choosing C larger than L times all their constants makes each of the L
    pairs beat every paid pair by a factor greater than L.
* **Version 2, prescribed-content rounding** ✓.
  * Residues: `c≡7 (16)` gives `b=(c+1)/8` odd, and `b` is prime to q since `π_q≠1`. `(−q/c)=1`, and `4gr²≡−1 (c)` is solvable.
  * Congruences on e: `e≡3 (8)` (since `4gr²+1≡5`, `c^{-1}≡7` mod 8), `e≡−1 (b)`, `e≡−π (q)`, and `(e,g)=1`. Then `qb|x`, so
    `g=qb²|x²`, and `4h≡1/(4g)≡−r² (e)`.
  * `r∤x` because `r∤b`.
  * Size of D: `D=r²<e/2` because `4g>2c`.
  * Optimality: among all `y'` with `g|x+y'`, the signed gap is `e−4h/n'`, which is strictly increasing in `n'`. At `n−1` its absolute
    value is `(e−D)/(n−1)>D/n`. So the pair is the nearest from both sides, even if multiples of g are allowed as contents.
  * Uniformity: `D/e<c/(4g)→0`.
  * Distinct r give distinct e, hence distinct x.
* **Screens** ✓: `x` odd, `n` odd, `y` even. `ey=px+gr²` makes `x,y` p-units. The third slot `pm/r²` is nonintegral since
  `gcd(r²,m)|gcd(D,m)|p` and `r≠p`.
* **Replay at concrete primes.** I cannot test the asymptotic exclusion itself; I checked all the algebra. Setting: q=73, three
  nonresidue choices of `π_q`, with p chosen by CRT and SymPy primality to meet the finitely many congruences used.
  * Version 1 (three r per instance, p up to about 10¹⁹): I checked `q|x`, integrality, content exactly q, `D=r²`, `x<y`,
    `(g/p)=−1`, the miss, the parity shape and p-unit status.
  * Version 2 (two r per instance, p up to about 10⁴²): all of the above, with content exactly `qb²`, plus `e≡3 (8)`, `e≡−1 (b)`,
    `e≡−π (q)`, `D<e/2`, and the exact gaps at `n−1, n, n+1` (strict optimality).
  * 0 failures.

**Label wording (§0 R2a)** ✓. "Arbitrarily many best sign-filtered harmonic approximations … miss" is correct as stated: paid pairs lie
in the negative-content class, and L constructed members of that class beat all of them, so the top-L members of the class are unpaid.
The dependency list "rel. Dirichlet, ET Prop. 1.9 and z80 sterile-line inputs, via z86 WILD §4" matches WILD's own labels.
"Scope: method test, not a prime exception" is accurate.

## 4. §9 jump and the fixed-strip distinction — verified
* **Jump** ✓.
  * Gap: for the first `y`, `s=ey−px=gD∈[1,e]`. Then `e | 4s+1` (from `ef=p²+4s` and `e|p²−1`). With `e≡3 (4)` the quotient is
    `≡3 (4)` and `<5`, so it equals 3.
  * The negative prime: a negative prime `r|g` is odd since `(2/p)=1`. It divides `x` and `4s=3e−1`, hence `3p+1`. Then
    `(r/p)=(p/r)=(−3/r)` forces `r≡2 (3)`.
  * Triple: `(ab, aK, pK)` with `K=(3p+1)/4=rb` (odd since `p≡1 (8)`) and `a=(r+1)/3` is exact.
  * The note correctly says this changes slots rather than paying the pair.
* **Replay.** Over every `p≡1 (24)` below 6·10⁴ and every `x∈(p/4,p)` with `e|p²−1` (8811 pairs, 444 with negative content):
  `4s+1=3e` always, and every negative prime factor of `g` satisfies the derivation and gives an integral triple.
  * Worked examples: `p=1129, e=235 → (341,1639,11,16)`, then `r=11`, `K=847=7·11²`, triple `(308,3388,1129·847)` ✓. `p=2521`: `K=31·61`,
    both primes `≡1 (3)` ✓.
  * Unplanned check: one of my Version-2 primes, which is only a finite approximation to π, had negative first-y content `g=17` at the
    constructed x, and indeed `17|3p+1` there. Consistent with the jump.
* **Distinction** ✓. In a fixed `C/p²` strip, `e,g,D` are bounded. Every fixed prime other than q is eventually a residue, so
  negativity forces `q|g`. Then `q|x`, so `q∤e`, and eventually `p≡1 (e)`, giving `e|p²−1` and `p≡1 (24)`. The jump with `r=q` would
  then give a fixed polynomial triple, which is excluded. If `q≡1 (3)`, the derivation already contradicts `r≡2 (3)`; either way no
  such pairs exist eventually. So the §8 counterattack cannot be transplanted to "first y at each x" inside fixed strips. The
  stated open point (moving outside every fixed strip, no general source of the negative divisor) is honest.
* **O4 (optional):** §0 lists only §8 in the R2a line. Consider adding "§9 jump: a negative-content first-y pair with `e|p²−1`
  pays via `3p+1` (PROVED, elementary)", so that the PROVED label in §9 is visible in §0.

## 5. Not checked
* Correctness of the z80 sterile-line existence and of ET Prop. 1.9, which are taken as reviewed inputs.
* `EXTREMAL_ES.md` §1 beyond the greedy-pair arithmetic.
* External literature, and Lean.
* The asymptotic exclusion can't be replayed at finite p; my replays verify every algebraic and congruence step at concrete primes.

Scratch scripts are in `/tmp/opusrev/` (`r2.py`, `r2c.py`, `r2j.py`), not committed per the brief. Each run took ≤ 90 s under
`ulimit -v 2·10⁶`.

## 6. Promotion
Accept §§8–9 as PROVED rel. the stated inputs, triage NULL / METHOD-CX. At most one FRONTIER §6 line, merged with the STANDARD line
from the first review, e.g. "sign-filtered best-pair (Farey) descent: arbitrarily many nearest negative-content square-defect pairs
miss on sterile soluble primes; unrestricted first-y negative pairs jump via 3p+1 (z94 STANDARD §§8–9)". No STATUS change.
