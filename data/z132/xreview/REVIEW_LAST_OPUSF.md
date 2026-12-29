# REVIEW_LAST_OPUSF — hostile cross-lab review of `notes/z132/LAST.md` §§8–10 at `036f59453`

Reviewer: Claude Opus (side agent z132-rlastf), independent of the Astra author. Object: `git show 036f59453:notes/z132/LAST.md`;
the only change in `dd02ffa60..036f59453` is this note (+87/−1: §0 third Result, Label sentence, §§8–10). No scripts or data
ship with the commit.

**Verdict: ACCEPT-WITH-FIXES** (form and scope only; no mathematical error found in §§8–10).
**Triage:** BARRIER-SCOPED (off-level recycling) is right; at most one FRONTIER §6 line, merged with the z132 off-level
recycling line. STATUS delta none is right. No CLAIMED proof, no major flaw.

## 1. What I checked, and how
| item | method | result |
|---|---|---|
| (10) identity and its equivalence with CHARGE §1 `k \| p/α+4Gu²`, `d=(u,x/G)`, `h=u/d` | hand | ✓ `(h,b)=1 ⇔ a=(ah,ab)`; `p≡4Gab mod k` gives both tests |
| "ES completion at direct x ⇔ debt-one lift" (used in §10) | hand: `k/(px)=1/y+1/w` ⇒ coprime `y₁w₁\|px`, `k\|y₁+w₁` (as `(k,px)=1`); p in one of them ↔ Type I, neither ↔ Type II | ✓ |
| Table rows 1–3: k, x, `pGac=pC`, third denominators, h, (G,a,b,c), `(h,b)=1`, directness, merging over v,w | hand + exact replay | ✓ (k values: `4x₀−p=z`, `4Cz−p=z+16`, `4CZ−p=z+16(n+2)=Z+64C`) |
| `(C,Z)=1` via `nZ−64C=p`; oddness of `C,x₀,Z` from `n,z≡3 mod 8` | hand | ✓ |
| §8 common slot: Type I `b(4Gac−1)=p(c+ah²)`; (11); the three vanishing cases → rows 1,2,3 | hand line by line | ✓ (needs `≪U⁶<n`, given) |
| §9 row 1 congruences II/I, all equalities, `b−16h²a≠0` by parity; count incl. rounding | hand | ✓ rounding term is controlled since a nonempty class forces `X/(Ga)≥z/(1+U²)`; total `X^{1−ε+o(1)}U³` |
| §9 row 2: factor-splitting existence when `(C,z)>1`; `p≡−64C mod k`; (12); counted case `X^{1+o(1)}/U`; exact case `U²⁴<k`, sign/parity, `h=4v₀`, `v₀=1` | hand | ✓ (existence of a split γAB·z₁z₂z₃ is prime-by-prime; non-uniqueness only overcounts) |
| §9 row 3: largest of six factors `≫X^{1/6}`, `k=Ly+M₀`, `k \| L^{deg F}F(−M₀/L)`, the four II zero-placements, I zero only at y∈G | hand | ✓ (II: `Ga²h²=64C²` ⇒ `G=w²`, `u\|w`, `w/u\|(C,Z)` ⇒ row 3; I at y∈C: `16C=Ga²h²Z` ⇒ `Z\|C`, contradiction) |
| §10 integral slots: neighbour's integral third ⇒ ES triple ⇒ excluded; p-unit vs p-multiple slots distinguished | hand | ✓ (`pC` = static label `r=n`, `g=n>X^ε`, (2) first line) |
| §10 rational slot: `RY′≡1 mod p`, `Y′≡C`, the three `4p/R` expressions, `4x′−4p/R≥2`, `Y′<p` | hand | ✓ all three expansions recomputed; nearest integers `p, p+16, p+16n` are `1 mod 4` as `p≡1 mod 8`; actually `≥3−o(1)` |
| §10 nonvacuity: B composite at `O_H(√β𝒱)`, n a `3 mod 8` prime of B, `z=17q·B/n≡3 mod 4`, `min>X^β` | hand at exponent level | ✓ sketch level, like UNLOCK §3 |
| §2 static line of (2), used for `pC` | parametrization `r=4Gac−1, rb=pc+a, kc=a+b`, the congruences mod g, the `a=16c ⇒ r≡7 mod 8` case | spot-checked only; dyadic counts **not** re-audited |

**Exact replays** (`uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout ≤170`, one process, scratch `mktemp -d`; scripts in the appendix):
* **R1, full graph at small p** (`comp.py`, H=8): all vertices of shape (10), every direct `k<p`, both types, `h≤8`, at the 8
  primes `24481…150721` with (1) and a split `min(n,z)>100` (20 ordered splits). **Zero** vertices other than the row triple
  share a nonintegral row denominator (§10 rational-slot claim, exact). Components there have 3–7 vertices when n<z and up
  to 200+ when z is small: exceptions at tiny sizes, expected since `U=8≫X^ρ`.
* **R2, large p** (`big.py`, H=8, seeds 1,2): 140 primes `p=nz−16∈(10¹⁴,10¹⁶)`, n prime `3 mod 8` in `(10⁷,10⁸)`, z either
  such a prime or `(3 mod 8 prime ~10³⁻⁴)(1 mod 8 prime ~10⁴⁻⁵)`; all 420 ordered splits with `min≥10³`. Checked at each
  row level: minimum h exactly 2/4/8, no Type I lift, a single triple, and the exact table parameters; the common slot over
  all `Gac=C, h≤8`; and no ES completion at `x₀, Cz, CZ, pC` (divisor test on `N²`). Result: 44 failing splits, **all with
  `min(n,z)<10⁴`**; **0 failures among the splits with `min(n,z)≥10⁵`** (≈300). This is EVIDENCE only: the theorem's
  regime `U=X^{ε/100}≥8` begins only at `X>8^{10⁴}`.

**Not checked:** §§1–7 beyond the §2 static step above; the quadratic-order count (7); the §§5–7/§10 sieve constants beyond
exponent level; the δ-dependence claimed for "sufficiently small fixed power (depending only on H)" in the nonvacuity
paragraph; priority.

## 2. Substance: the sharpest claims, and what could fail
1. **"Whole component with exactly three triples."** Correct as defined. The closure is: integral row denominators can be
   shared only via a neighbour's x or `pY` slot (an integral third slot is ES, excluded by §9 and (2)); `x′=x₀,Cz,CZ` pin
   `k′`, handled by §9; `Y′=C` is §8, exact for **all** k; a rational third slot forces `Y′=C` by §10, exact. I tried and
   failed to break each link: (a) a Type I third argument `Gbc/h²` is a p-unit, but it is integral only for an ES triple;
   (b) a factor split when `(C,z)>1` exists; (c) the `+1` rounding in the §9 counts is absorbed as shown above; (d) the
   `4x′≥N+3` step needs `4p/R` within `o(1)` of `N≡1 mod 4`, true in all three rows since `n,z>X^ε`.
2. **"Unrestricted direct minima exactly 2, 4, 8."** True only once `U≥8`, i.e. `X^{ε/100}≥8`. For smaller X row 3 is not a
   vertex and the minimum at its level is not determined by the theorem. The note says "no effective onset" but should
   say this explicitly (F3).
3. **"Rebounds change the label twice, then stop."** Within the graph, yes. "Stop" is relative to the vertex class: triples
   of shape (10) with a **direct** p-unit slot and **reduced** debt `≤X^{ε/100}`. A walk through a non-direct triple, a
   debt above U, a partial factor match, or a release of every denominator is not excluded. §8's last sentence says so; §0
   and the heading do not (F1, F3).
4. **Exceptions.** The theorem is "for every split with `min(n,z)>X^ε`, outside `O_ε(X^{1−δ})` primes with (1)". It says
   nothing about splits with a small part. In the §5 family that leaves the splits `m∈{q,17q,B,17B}` uncovered (q fixed), so
   §10 covers only launches with both parts `>X^β` (F5).
5. **Significance.** This rules out one recycling heuristic ("keep a denominator, change k, accept moderate debt") from the
   launch at r=z. It gives no lower bound on solutions and no insolubility: the §10 family is soluble by the planted
   UNLOCK §2 payment. BARRIER-SCOPED is the right class. It is not BARRIER-BROAD: the move class is narrow and the walk
   model is ad hoc.

## 3. Required fixes (by location)
* **F1 §0, Result (§§8–10).** Replace the garbled sentence ("exactly three rational triples, sharing any denominator, even
  the nonintegral one") with the exact statement: "Let the vertices be all triples (10) at direct `0<k<p`, both types, with
  reduced debt `h≤X^{ε/100}`, and join two vertices when they share a denominator (integral or not). For primes in the
  Mordell classes satisfying (1), outside `O_ε(X^{1−δ})` of them, and simultaneously for every split `p+16=nz`,
  `n,z≡3 mod 4`, `min(n,z)>X^ε`, the launch triple at `k=z` lies in a component of exactly three triples (levels `z`,
  `z+16`, `z+16(n+2)`, minimum debts 2, 4, 8 once `X^{ε/100}≥8`). None of its integral denominators lies in an ES
  solution." Replace "at almost all primes subject to supplying the indicated large split" accordingly.
* **F2 §0, Label.** Name the inputs of the component theorem: CHARGE §1 (= SWAP (1)) lift parametrization, the two-divisor
  criterion (ES completion at x ⇔ debt-one lift), the first line of (2) (§2 static) for `pC`, and the divisor bound.
  Nonvacuity: §§5–7, hence UNLOCK §§1–4 and the sieve at careful-sketch level. "Review: none" should then become this file.
* **F3 §8.** Heading: qualify "then stop" (e.g. "…then stop, within direct small-debt triples"). State `U≥8`, i.e. X large in
  terms of ε, for row 3 and the "2, 4, 8" claim. Rewrite the RAW/REMDESC comparison sentence ("where even Type II has
  connectedness" does not parse).
* **F4 §9, first row.** "Equality `Gb²=4h²` gives `h²|G` … impossible since G,b are odd" → "gives `b|2`, so `b=1` and
  `G=4h²` is even, impossible". (Optional: in the third row, Type I with y∈C, conclude directly from `16C=Ga²h²Z` that
  `Z|C`.)
* **F5 §10, Nonvacuity.** Say that in the §5 family only splits with both parts `>X^β` are covered (not `m∈{q,17q,B,17B}`),
  and that the coexisting planted payment makes every such p soluble, so the isolated component has no insolubility
  meaning. The last sentence ("not a consequence of the bounded-multiplier exclusions alone") is correct: z+16 and
  z+16(n+2) need not share a factor with p+16.

No fix affects the deduction. Once F1–F5 are applied, I see no obstacle to the stated label.

## Appendix: replay scripts (abridged; core logic exact)
```python
# chk.py core (also used by big.py)
def lifts(p,k,H):                      # all (type,G,a,b,c,h), h<=H, at direct k
    x=(p+k)//4; out=[]
    for G in divisors(x):
        for a in divisors(x//G):
            b=x//(G*a)
            for h in range(1,H+1):
                if gcd(h,b)!=1: continue
                if (b+h*h*a)%k==0:   out.append(('II',G,a,b,(b+h*h*a)//k,h))
                if (b+p*h*h*a)%k==0: out.append(('I',G,a,b,(b+p*h*h*a)//k,h))
    return out
def es_with(p,d):                      # 4/p-1/d = m/N = 1/y+1/w ?  ⇔ ∃ D|N², N+D≡N+N²/D≡0 mod m
    ...
# big.py: p=n*z-16 prime, p%840 in Mordell classes, assert (1); for every ordered split (nn,zz) with nn,zz≡3 mod 4:
#   rows (zz,2),(zz+16,4),(zz+16(nn+2),8): min h over lifts(p,k,8) == predicted, no Type I, one triple, table params;
#   common slot: all G·a·c=C, h<=8, b=(pc+h²a)/nn, 0<k<p, (h,b)=(h,c)=1 ⇒ one of rows 1–3;
#   no ES completion at x0, C*zz, C*Z, p*C.
# comp.py: V = all (10) triples over every k<p (k≡3 mod 4), both types, h<=8; index by denominator (Fraction);
#   assert each nonintegral row denominator is contained only in its own row triple; BFS component size.
```
Commands: `comp.py 8 24481 35401 47881 78241 93601 118801 126961 150721`; `big.py 1 60`; `big.py 2 80` (seeds, prime count).
