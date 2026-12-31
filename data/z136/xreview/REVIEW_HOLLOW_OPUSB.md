# Hostile cross-lab review B: `notes/z136/HOLLOW.md` at `f16e27374` (Opus)

Reviewer: Claude Opus (side agent z136-rhollowb). Author: Astra. Object: `git show f16e27374:notes/z136/HOLLOW.md`.
`fe0055107..f16e27374` touches only this note (no scripts or data). Focus as instructed: §§5–8 (part D, new), the
changes since `c3a25df3b` (all §0 edits; §§1–4 edits only diffed against Opus A's fix list), the §6 polynomial box
lemma, and the §5 pinning. Context read: `Z66_UCOVER.md` §2–2.2, `notes/z78/WILD_ES.md` §6 (row table),
`notes/z99/ENDPOINT.md` §§0–1, review A (`644fb6806`).

## Verdict

**ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and none is claimed. I found **no mathematical error** in D. The §6 lemma is
correct line by line (every identity replayed symbolically). The §5 pinning is correct (hand check plus a numerical
replay). The Z66 → (3) translation in §8 is correct for all three generators, and so is the §8 row selection. All required
fixes concern scope, framing and labels. The main one is that D's oracle tells the tree nothing it does not already know
(F1 below). Triage: BARRIER-SCOPED, merged into B1, as the note proposes. STATUS delta: none (agreed).

## 1. Coverage

| item | how | result |
|---|---|---|
| §5 pinning: x=(Q+3)/4 least, k=3, b=1, h=3, D∈{r,r³,…,r^(2K−1)} first K, r least nonresidue, (2) nonsquare | by hand | correct (details §2) |
| §5 numerics, r=101, K=1, p≡−25/3 mod 101³, p≡1 mod 2⁶3³7³∏_{5≤q<101,q≠7}q | script, first 3 primes (158–160 bits) | least nonresidue 101; for both Q=(3p+4)/7 and Q=(3p+25)/28: Q≡1 (4), Q,x≡1 (3), no prime <101 divides Qx, 101∣Qx, the triple with D=101 is valid and sorted, `3y−Qx=101`, 101∣3p+25 |
| §6 box P and Q, all identities | sympy (exact rational identities) | all 14 identities = 0 (b f, a g, f g, contact 3, F(Hf+Ma); m a b, e S, J, m a Z, both (5), b Z, b J, MS display) |
| §6 degree bookkeeping, zero branches, (4) | by hand | correct (§3) |
| §8 Z66 generators → (3) | by hand against Z66 §2/§2.2 | correct (§4) |
| §8 row selection I1–I4, II1–II3 | by hand against WILD_ES §6 table | complete and correct (§4) |
| §7 freezing claim | argument level; Taylor/CRT residue step checked by hand on examples (r⁻¹ mod p, 3⁻¹, 25⁻¹ mod r) | plausible, correct at argument level; inversion paragraph not audited symbol by symbol |
| §8 Hilbert/derangement on R then P | by hand | correct |
| §0 edits since `c3a25df3b` | diff vs review A's fixes 1–7 | all seven applied |
| **Not checked** | — | Z66 Lemma 1 internals (relied on its own internal and Astra reviews); WILD3; §§1–4 mathematics beyond the diff (review A); ET Prop 1.9 / Schinzel unit-square obstruction; Hilbert irreducibility and Chebotarev (standard) |

Scripts were run once each from fresh `mktemp -d` scratch, under `timeout ≤60 s`, with single processes and well under
1 GB. The sympy check was `c.py` and the §5 replay `d.py`; their logic is described in the table.

## 2. §5 (pinning), hand check

Put w=3/7: then Q=1+w(p−1)=(3p+4)/7. At (2) we have 7Q≡−21 mod r, so Q≡−3 and r^n∣Q+3=4x. For w=3/28, Q=(3p+25)/28≡0. In
general the r-component is 1−28w/3, as stated. Q≡1 mod 4 makes (Q+3)/4 the least x>Q/4, and k=4x−Q=3. Q≡1 mod 3 gives
x≡1 mod 3, so b=gcd(3,Qx)=1, h=3, N=Qx and D≡−N≡2 mod 3. Because r≡101 mod 300, r≡2 mod 3: odd powers of r are ≡2 and
even powers ≡1. The profile is 1 at every other prime ≤r^(2K−1), so every divisor of N² below r^(2K−1)·(next prime) that
is ≡2 mod 3 is an odd power of r. Ascending lex at fixed x is ascending y=(N+D)/3, i.e. ascending D, so the first K D's are
those stated. Nonsquare at r: −25/3=−3·(5/3)², and (−3/r)=(r/3)=−1. Least nonresidue: p≡1 mod 8 and mod every q<r, and
(r/p)=(p/r)=−1. All of this is correct.

## 3. §6 (signed polynomial box lemma), line by line

* **H=0 branch.** e∣28t with (e,t)=1, and e odd, so e∈{1,7}. Both boxes need e≡199 mod 300, because 101²≡1 mod 300.
  Correct.
* **(4).** This is Mason–Stothers applied to U=V+W with W=U−V≠0. Then rad W ≤ 1+deg W−h, and W is nonconstant. Correct.
* **P.**
  * `A+B+D=2L−1`: a leading-coefficient comparison with e≤2ab≤mab/2. Since A+B>2L−1 is impossible, B≥L and A<B.
  * J=maH+MR^(L−1) and eS=J+NR^(L−1) hold (replayed). S is polynomial because (e,R)=1. J≠0 by parity, and S≠0 since
    3∤28 and 25∤28.
  * D+2A>E is forced: otherwise Nma²−Me would have degree <L and be divisible by R^L, hence J=0. So deg J=D+2A−L≤A−1 and
    A≥1.
  * The MS display holds identically (replayed). Its coprimality uses gcd(e,(N−M)a)=1 over ℚ[R]. This gives A≤E. Then
    deg Z=A−E=0, I=0 by degree, Z>0, m is constant, and Δ is constant.
  * The final factor NMa/Z+e has degree A≥1 and a positive constant term, yet it divides a monomial. Contradiction.
    Correct.
* **Q.**
  * f>0 and f≤F+2. The three contacts are nonzero (parity for the first two, AM–GM for the third) and pairwise coprime as
    stated.
  * From the contacts: j≤D+A, then C=0, B=j, deg f=A, D>A (j odd), N a f=M c, and finally constants. Then f∣M, c₀=N,
    a₀f=M and 4a₀N∣r^j+f. This needs f≡3 mod 4. That is impossible for divisors of 25; for M=3 it forces f=3, and then
    r^j+3≡4 mod 25. Correct.

## 4. §8: the translation to (3) and the row selection

* **(F)** (a,c,d,f′)→(a,b,d,e) gives mab=r^k e+1, with Z66's w as our c. The centre is −a/c≡−25/3, so 3a≡25b, with
  weights (3,25). Odd j follows from Z66 ("F- and E-events only for odd k"). We need r∤c: if r∣a+b the centre would be ≡1
  mod r, but −25/3≢1.
* **Pure (E/D)** (a′,c,b′,D)→(a,b,c,d) gives mab=4a′cD=r^k+e_ET. The centre −e_Z ≡ −a′/c holds even mod r^k, which is
  stronger than the R^L the box needs. r∤D because otherwise the centre ≡1.
* **(A)** (C,w,a′,d′)→(a,b,c,d) gives mab=r^(K′)+e with K′=2k₁+k₂ odd, from Z66 §2.2. fw≡C mod r^(K′) and
  L=k₁+(k₂+1)/2≤k. r∤C (centre ≢1) and r∤w (fw≡C).
* **Valuations.** All valuations are orders at 0 for large r, so depths and sub-cases are constant on an infinite
  subsequence. Correct.
* **Rows.** The type-II split (2abd≤P) and the type-I split (f=4acd−P=(4a²d+1)/e, with e of degree 0 or 2 when a grows)
  cover all cases. The selected data are constant in P. Correct.
* **Hilbert on R.** The R-class from a derangement prime ℓ (leading coefficient a unit, ℓ∤r₀) removes rational-function
  roots for all r≡r₀ mod ℓ. The P-level blocking then proceeds as in §4. Correct. This is exactly what kills numerical
  r-dependent "square-root" families such as r=300a′²−28-type coincidences, which in any case are excluded mod 300.

## 5. Critique (form and framing)

* **F1 (main, scope): D's oracle is informationally inert.** On D's menu every reply is an explicit rational function of
  (r,p) on the through-(2) refinements (§5), so a tree with the r register can compute all replies itself. D is therefore
  equivalent to: *no fixed finite algebraic tree in (p,r) outputs an ES triple on the r-adic endpoint profile (2), for
  large r in a progression.* That is a two-parameter polynomial non-coverage theorem at −25/3. The canonical-lex framing
  ("the first K ascending lex answers can actually expose the least nonresidue r, and still defeat…") suggests evidence
  about canonical oracles. In fact the condition w≡3/7, 3/28 mod r^K is exactly what keeps the replies frozen, so D says
  nothing about donors whose replies depend on unknown factorisations, about adaptive or growing menus, or about any
  information beyond r. Without the register, the replies supply r and nothing more. The §5 Gap paragraph is honest about
  numerical r, but this inertness is not stated anywhere.
* **F2 (label completeness for D).** §7 invokes WILD3 §5 (its elementary univariate freezing) and §8 invokes §4 (P-level
  blocking). Z66 Lemma 1's k≥1 step uses the ET/Schinzel unit-square obstruction (Prop 1.6/1.9). The ET extraction cites
  z128 WILD2 §4 and the row table of z78 WILD_ES §6. None of these appears in D's label except as "the ET row table as
  cited".
* **F3 (fresh primes).** D's Chebotarev P-classes and the ★ prime f must lie outside the r-dependent modulus. That modulus
  contains every prime ≤r^(2K−1) (the §5 pinning and the least nonresidue) and the primes of every T(r) (§7). This is
  implicit in "outside its final through-profile modulus", but it should be said once, because §5's replies depend on it.
* **F4 (priority/context).** §6 is the ℚ[R] (function-field-type) analogue at a *negative* endpoint. It is not a numerical
  endpoint result like z99 ENDPOINT (positive endpoints, abc, uniform ceiling) and not the z78 F₃[T] elimination. The Gap
  says "polynomial only"; one cross-reference sentence would prevent a reader from conflating §6 with a numerical box
  exclusion at −25/3.
* **F5 (readability).** In §7 the inversion sub-step ("With g=(X,T) … ignore unit moduli") is too compressed to audit
  quickly. It is plausible and not load-bearing for the headline, but it should be expanded or simplified.

## 6. Required fixes (by location)

1. **§0 Result (D) and §5 opening:** add that on D's menu all replies are explicit rational functions of (p,r), computable
   from the r register. D is thus equivalent to non-coverage of profile (2) by fixed algebraic trees in (p,r); it does not
   test oracles whose replies depend on factorisations unknown to the tree. Reword "can actually expose … and still
   defeat" accordingly (F1).
2. **§0 Label (D):** add WILD3 §5 (elementary freezing only, not Thm A), the unit-square obstruction inherited through
   Z66 Lemma 1, and the row table and parametrisation (z78 WILD_ES §6, z128 WILD2 §4), naming them explicitly (F2).
3. **§0 Review:** record this review (`REVIEW_HOLLOW_OPUSB.md`, on `f16e27374`, §§5–8 plus the §0 diff; §§1–4 only via
   review A).
4. **§0 proposed FRONTIER wording:** replace "D separately tests an active ascending-lex menu unconditionally" with, e.g.:
   "D: on a specific finite menu whose lex replies are explicit in (p, r), fixed trees fail; equivalently, polynomial
   non-coverage of the r-adic endpoint −25/3, r≡101 mod 300 (§6, rel. Mason–Stothers and Z66 §2)."
5. **§8 last paragraph (recommended):** state F3 explicitly.
6. **§6 opening (recommended):** add one sentence distinguishing the lemma from z99 ENDPOINT (F4). In §7, expand the
   inversion step (F5).

## 7. Falsifiers and labels

* **F1–F4 table.** Unchanged from review A and still adequate. For D: (2) is nonsquare at r and ★ uses a fresh
  nonresidue place, so nothing is claimed at squares. Nothing depends on numerator eight or on composite targets. D
  claims nothing at 409, 2521 or 3361.
* **Labels.** A, B and C are as review A accepted. D is PROVED relative to the inputs listed in §0 plus the additions in
  fix 2. That label is correct: there is no Dickson, and no WILD3 Thm A.
* **Triage.** BARRIER-SCOPED, folded into B1, with no separate §6 line (the box lemma is too special for its own entry).
  STATUS delta: none.
