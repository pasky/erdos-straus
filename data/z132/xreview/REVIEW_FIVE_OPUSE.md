# REVIEW_FIVE_OPUSE — hostile cross-lab review of z132 FIVE at `df7bb0aa9`

Reviewer: Claude Opus (Pi side-agent z132-rfivee), independent of the Astra author.
Object: `git show df7bb0aa9:notes/z132/FIVE.md` (the §5 extension is new in `19688fb61..df7bb0aa9`; the diff touches only the
note, with no scripts or data). Dependencies read: ISLAND @`0cb4014ca` §§1–4, PUSH @`1a8d3708c` §§1, 5–6, z113 TRYHARD §2 NF1.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and scope only. I found no mathematical error in §§1–5. There is no
CLAIMED proof of ES: every prime in the family is paid explicitly by (4), and the result is conditional on Schinzel H on a
density-zero polynomial family. **Triage: NULL for STATUS, as the author proposes.** At most one FRONTIER §6 clause, merged
into the existing ISLAND/PUSH line: an isolated debt-three lock does not stop credit transfer into a payment.

## 1. What was replayed (scratch `mktemp -d`; uv + sympy; one process, all runs <90 s, <1 GB)

| # | check | result |
|---|---|---|
| R1 | Symbolic: (1), (3), (4), `e=4G(d−z)−p`, `5de−(d−z)=5G/s`, the criterion (2) on the family (`L=5`, `J=20sz²`, `5GJ=B(dY−M)`, `25G−B=5sMd`), `J(5GL−YB)=(2MB)²` | all identically 0 |
| R2 | Symbolic: §3 substitutions `Rd=Y+P`, `5R²U=Y²+(RQ−2)Y+1`, `Qm=Y²+TY+1`, `5RQp=(Y+P)(Y²+TY+1)−RQ`, `P−T=Q+1` | all 0 |
| R3 | Symbolic §4: `dH(d)+1=5k`, `H(d)=Y`, minimal polynomial `RD²−PD+1`, `U≡(Q−1−D)/(5R)`, `H≡−1/D`, `p≡4sdU (mod k)` | all 0 |
| R4 | Symbolic Links: `A+V=ed`, `FAV=x′` with `F=5s, A=U, V=(d−z)/5` | 0 |
| R5 | §1 criterion vs brute-force splitting of `n/(pC)` (all divisors δ of `(pC)²` with `δ≡−pC (n)`). (a) 603 `(p,m,y)` with the full residual hypotheses (`p≡1 (40)` prime `<2·10⁵`, `m≡11 (20)`, `(m,6)=1`, all primes of m `1 (5)`, `6|d`). (b) 6 prime instances of family (3) with `y≤6000`, `p` up to `2.3·10¹⁶` (residual hypothesis on `(5p+1)/6` false there, but `m≡11 (20)`, `M≡14 (20)` hold) | (a) 0 mismatches, 0 completions on both sides. (b) brute = criterion = {the (4) denominator `G(d−z)`} in all 6 |
| R6 | Full §5 local preparation at `J=5`, `N=1`, `j=1`, `Z=31·8731` (8731 > 93²). 2-, 3- and 5-adic Hensel roots as written (2: `s(3−4s)=1`; 3: `s=1,z=3`, `v[…]=1`, `v≡−1`; 5: `2s(31−20s)=1`, `s≡3 (25)`); `s=1/72, z=0, a=6` at the other primes ≤100; `s=1,z=r,a=r` mod `r³` at `r|Z`; then CRT, prime `s` (328 digits) | For 4 progression members (`p` has about 4250 digits): `p≡1 (5040)`, `m≡11 (20)`, `W₀≡11 (20)`, `6Z|d`, `3Z|U`, `5p+1=6ZW₀m`, `M≡14 (20)`, `y≡±3 (10)`, `Y<m`, `y≡1 (3Z)`, `s|y−1`, `(G,y)=1`, all eight (8) quotients integral, `5|d−z`, `e|U+(d−z)/5`. The tower: `3q<√h`, `3q|d_h`, `3q|U`, `y_h²≡9 (20)`, levels `5k_h=1+d_h y_h²` with `0<k_h<p`. No list value divisible by any prescribed prime. **No fixed prime divisor** at any unprescribed prime `<1500` |
| R7 | §4/§5 lock on that instance: all 34,992 budget entries `(a₀,v₀ | 18sZ²; b,c,f,g; δ)`, with the residue `−V/(p^δA) mod k` | No residue `<Y` at all, so no rival `h<y`. The own lift `F=G, u=dy` checks |
| R8 | Irreducibility over ℚ in `a` (sympy `factor_list`) of p, m, d, U and all (8) polynomials, at `J=5, s=125003, z∈{1,2,3,7,10}` and `J=7, s=343019, z∈{1,4}` | all irreducible |

**Not checked:** ISLAND's rigidity at the tower levels (it needs `p` astronomically large; I only checked its hypotheses
and that (2) holds numerically at the R6 instance, `log₁₀`: 4086 < 4256). The §4 nonsquare prescriptions at fresh
primes (not needed in R7, since no small residues occurred). The irreducibility of the R6 polynomials themselves (their
coefficients are too large; the generic argument and R8 cover them). Primality under H, which is untestable. I did not
re-review ISLAND §§2–3 line by line.

## 2. Line-by-line findings on §5 (and the parts of §§3–4 it modifies)

**Admissibility (H).** The local data are consistent (R6). The 3-adic change is needed and correct: the bracket is
`≡−1 (3)` identically and the derivative of `v·bracket−1` is `≡−1`, so the root is simple. It gives `v₃(5U)=1` (`Md≡0 (9)`,
`z=3`), so `3|U` exactly once, with `U₀` a 3-unit and `y≡1 (3)`. This is exactly what makes `3|U` for the debt-three link.
At `r|Z`: `d≡5U≡r (r²)`, `m≡−1`, `p≡−1/5`, and the (8) values are `≡(5c−b)/(5(b+c))`, nonzero **iff `r>5J`** (see
F1). For the fixed-divisor argument at `ℓ>D_*`, the leading coefficients are units off `30Zbs z(b+c)`. When `ℓ|s` or `ℓ|z`,
the reductions (`5p≡ma−1`, `m≡−1` or `4sa²−1`, `5U≡a²+z`) are nonconstant or nonzero, and the case `ℓ|s` and `ℓ|z` together
is equally harmless. R6 confirms this to 1500. **Sound.**

**Irreducibility.** I verified the cubic perturbation `c=5c′/b−1` with `|c|≤5J` and `|c|≥1/J`, intervals of radius
`1/(2J)` at `−P,−T,0`, endpoint magnitudes ≥ the stated bounds, which exceed `5JRQ` once `Q=4sz²>4000J³`. A rational root
would have denominator dividing b, so it would sit at distance ≥`1/J` from an integer center. The center values `cRQ`,
`Q+1+cRQ` (nonzero since `|c|≥1/J>(Q+1)/(RQ)`) and `(5c′/b)RQ−1` are nonzero. Capelli applies via the negative real root
near `−P`; the root near 0 may be positive, but one negative conjugate suffices. The quadratics and the linear `d` are fine.
**Sound** (R2, R8).

**Inactivity through price J.** The quotients `(bp+c)/(b+c)` are prime with `b+c≤J+1≤2J | N`. Their symbols are `+1`
because all integers ≤2J are QRs mod p (`p≡1 (8)`, `p≡1 (ℓ)`). NF1 (both types coincide since `p≡1 (4bc)`) needs
`Q≡−1 (4bc)`, which forces `(p/Q)=(−bc/Q)=−1` (I rechecked the reciprocity signs prime by prime). Multiples of `(5,1)` are
excluded since every odd divisor of `6ZW₀m` is `1` or `3 (5)`. **Sound.**

**Large-level lock (§4 modified).** The budget `a₀v₀|18sZ²` and the constant factor `(6Z)^{b−f}(3Z)^{c−g}` are right. In
the II square test, valuations are ≥−1 at 3, at `r|Z` (exponent 2 in the budget, 1 in `6Z`) and at s, and ≥0 at 2. So no
rational square `<1` arises, and `κ=1` is the own lift. In the I test, `v₂≤−1`. The conjugate test still works:
`D₊∈(Q−½,Q)`, `D₊/D₋=RD₊²>4(Q−1)²`, `|U₋/U₊|∈(Q−2,2(Q−1))`, `|i|,|j|≤2`. **Sound** (R3, R7).

**Links.** `e=(M+1)/5≡3 (4)`, `A+V=ed`, `gcd(U,x′/F)=U`, and the second denominator `pFAd=5px`. The tower hypotheses of
ISLAND §1 hold: `m=h` composite allowed, `(y,h)=1`, `y²≡9 (20)`, (2) at `U=p^.24`. The levels are distinct by squarefreeness.
The chain count is right: at the largest prime h, `2^{2j−1}` vertices give `2^{2j−1}−1` internal moves plus the move into
(4), which is `2^{2j−1}` strict moves. The counts `2^{2j−1}` of h, and the claim that every `3q` divides `d_h` and `U`, are
right. **Sound.**

## 3. Challenges and debate (substance)

1. **The chain is engineered, and the payment is independent of it.** Every p in the family is already ES-paid by (4),
   whatever happens on the chain. The "transfers" exist because the local prescription `5U≡r (r²)` *plants* `Z|U`, and
   `3|U` comes from the 3-adic change. The construction thus shows that the ISLAND notion (no shared denominator) and the
   credit notion (debt divides the next gcd) separate, even on one shift. It is not a descent mechanism that pays a prime.
   The note's disclaimer paragraph ("two different links into (4)…") says this, but not that `Z|U` is imposed by fiat.
2. **The price of the payment is huge.** (4) is NF1 Type II with parameters `(d,a,b,c)=(5s, U, (d−z)/5, d)` (I checked:
   `pd+U+(d−z)/5=4·5s·U·d·(d−z)/5`, using `ed=U+(d−z)/5`). It lives on the shift `dp+U`, of NF1 price `Ud≍p`. "Only `5p+1`
   active through price J" is therefore consistent, but it should be juxtaposed explicitly with the price `≍p` of the exit.
   This bears on any reading of "bounded price" or "fixed easy exit". The note states only the level `e≍p^{1/3}`.
3. **Density.** The family is a degree-6 polynomial image in one variable, so it has density zero among the primes, even
   under H. The §0 scope paragraph should state this, because §5 advertises "for any fixed count".
4. **Falsifiers F1–F4 in §0** still apply to §5. §5 adds no new numerical prediction: the 409, 2521, 3361 and 4545 cases are
   untouched.

## 4. Required fixes (by location)

- **F1 (§5 Theorem, first sentence).** "all greater than `max(J,11)`" is too weak. The proof needs `r>5J`, so that
  `0<|5c−b|<r` makes the (8) values units at `r|Z`. It also needs `r∤N`, r larger than every prescribed prime
  (`>max(100,D_*)`), and `r≠s`. The statement should say so.
- **F2 (§0 "Extension").** The counts must be disentangled. There are `2^{2j−1}` isolated exact debt-three vertices, one per
  h, each crediting into (4). Separately, only at the largest prime h, there is a chain of `2^{2j−1}` strict moves
  `3q_max>…>3>1`. "For any fixed count" should read "for counts `2^{2j−1}` (hence ≥ any prescribed count)". "On the same
  shift" should be "on the shift `5p+1`".
- **F3 (§0 Label/Review).** Record that §5 rests on ISLAND §§1–3, whose own `Review:` line is still "none" (at `0cb4014ca` and
  at HEAD). Update FIVE's Review line to point to this file, and note that ISLAND's cross-review is still owed.
- **F4 (notation, §§1–5).** `J` (the price ceiling) clashes with `J` in (2). `h` (a divisor of Z) clashes with `h` (the debt)
  in (6)–(7). `c` (the shift) clashes with `c` (the cubic constant) in §3. `R` is reused (the note flags this), and `U` is
  ISLAND's debt bound in the dependency. Rename, e.g. `Π` for the ceiling and `μ` for the divisors of Z.
- **F5 (§5 "Changing §3").** State the H list explicitly: `p, m, W₀, U₀` and (8); W, U and (5) are dropped. Give
  `D_*=16+6·#{(b,c)}` (64 at `J=5`). State that the fresh nonsquare primes of §4 are also coprime to `szZB₀` and avoid the
  `≤D_*` root classes.
- **F6 (scope, §0 or after Links).** Add challenges 1–3: `Z|U` is planted locally, the exit has NF1 price `Ud≍p`, and the
  family has density zero. One sentence each.

No other changes are needed. The mathematics of §§1–5 stands as written, with labels as given (§§1–2 PROVED elementary,
§§3–5 CONDITIONAL on H plus the stated classical inputs and ISLAND).
