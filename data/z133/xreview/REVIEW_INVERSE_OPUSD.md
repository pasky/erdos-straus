# REVIEW_INVERSE_OPUSD — hostile cross-lab review of z133 INVERSE §§4–7

Reviewed: `notes/z133/INVERSE.md` at `3616e78e8`. The diff `9c724ee52..3616e78e8` touches only that note: §0 (extension, label, scope), the F4 row, and the new §§4–7. The lane commit has no scripts or data.
Reviewer: Claude Opus (side agent z133-rinversed). This is a hostile cross-lab review of Astra work.
Earlier coverage: §§1–3 at `9c724ee52` were reviewed by Opus A (`bb3ec0829`) and Opus B (`a1f272df0`), both ACCEPT-WITH-FIXES. I did not re-audit §§1–3. Here I audit the diff, plus §0's framing of the whole note.
Inputs taken as given: ISLAND §1 (the lift definition (1)), WILD §2–2.1 and TRYHARD §2 NF1. I re-read the statements I used and checked their hypotheses. I did not re-prove them.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§4–7. Every deduction I checked by hand holds, and every numerical claim I replayed holds. The fixes concern scope, a link, notation and wording. There is **no CLAIMED proof of ES** and no major flaw. Triage NULL and STATUS delta none: **agree**, with an optional FRONTIER §6 line (§5 below).

## 1. §4 (Type II bound (9)): hand check

* **(8).** `5K=20x−5p=1+Q(20D−6m)`. From `3|x` and `3∤Q` we get `3|D`. Since `6m≡6 mod 60`, `n≡−6≡54 mod 60`. `K≥1` gives `n>0`, so `n≥54`. `K<p` gives `nQ<6Qm−2`. ✔
* **Generality.** Every Type II solution has `x<p/2`, so it is direct. Writing `K/x=1/Y+1/Z` with `g=(Y,Z)`, `Y=gV`, `Z=gA` gives `AV|x` and `Kg=F(A+V)`. Since `(K,F)|(K,x)=1`, `K|A+V`. The parametrization is therefore complete. ✔ (The note's justification "a positive multiple since K|p+4FA²…" runs backwards. `K|A+V` *is* the defining condition. This is cosmetic.)
* **Q|F.** `D=fAV≥AV≥A+V−1≥K−1`. This gives `6m≥216Q−70>160Q−14`. ✔
* **Q|A.** `h(1+nQ)=5Qa+5V`, so `i=hn−5a`. ✔
  * `i<0`: `h≥Q+5V`, so `a>nQ/5`, so `6m>n(4Q−1)≥216Q−54`. ✔
  * `i=0`: `A=nQV` and `n(20FV²−1)=6m`. Then `n≡4 mod 5` divides `6m`, which is impossible because the prime factors of m are 1 mod 5. ✔
  * `i>0`: `i≡−h mod 5` and `1≤i≤nh−5`. The endpoint minima are `4(n−4)/5` (h=1), `3(2n−3)/5`, `2(3n−2)/5`, and `≥(4n−1)/5`, and the upper endpoint gives `nh−5`. ✔ The identity `6m=4Fa(iQ+h)−n` holds. ✔
  * At `n=54`, `ai=40` forces `(h,i)=(1,4)`. I checked by hand: `i=50` has the wrong residue, `h=2` has a non-square discriminant, and `h≥3` gives `i(54h−i)≠200`. With `F=1` this is the stated equality. Otherwise `Fa(iQ+h)≥41Q+1>40Q+10`. ✔
* **Equality.** `A=10Q`, `V=(4Q+1)/5`, `h=1`, `K=(54Q+1)/5`. `3|V` holds because `Q≡2 mod 3`. Swapping A and V puts 3 into the credit. ✔
* **(9)⇔p-form.** `(6Q(80Q−7)/3−1)/5=(160Q²−14Q−1)/5`. ✔ **F4:** at 2521 (`Q,m=11,191`), `291>191` and the other orientation fails too. ✔

## 2. §5 (Type I bound (10)): hand check

* **Lift form.** ISLAND (1) with `T=1` gives `K|1+4FA²` and `tK=4FA²+1`, `t≡3 mod 4` (`K≡3 mod 4`). ✔
* **F≥11.** The congruence `(−F/K)=1` gives `(F/K)=−1`. For odd `r|F`, `(r/p)=(p/r)=(−K/r)=(r/K)` because `K≡3 mod 4`. For `r=2`, `8|4F` gives `p≡−K mod 8`, and `(2/·)` is even in sign mod 8. So `(F/p)=−1`, while `2,3,5,7` are squares mod p for `p≡1 mod 840`-type classes. ✔
* **Q|V.** `FA≤D` and `t≥3`. ✔
* **Q|A.** `t≡5 mod Q`. `j≤0` is impossible because `t≡3 mod 4` and `t>0`. ✔ I verified `l=(j+5n)/Q=20Fa²−jn` and `4Fa²+n²=lK` by expansion. `4|l` holds. ✔
* **Q|F.** `4fA²=n+jK`. ✔ `j≡2 mod 4` (`Q≡3 mod 4`) and `3|j`. ✔
  * At `n=54`: either `f≥3`, or `9|A²` forces `9|j`, so `j≥18`. ✔
  * At `n≥114`, the displayed bound equals `[(36m²−120)/n+12m+n−100]/120` (expanded). At `n=114` it equals `(m²+38m+41)/380`, which is exactly (10). At `n→6m` it is ≈`m/5`. Convexity is clear. ✔
* **Comparison at m≥5000.** The `Q|A` bound is `≤(6m+54)²/47520+7.5m`, which is 56508 at m=5000 against 66290 for (10). The gap grows with m. ✔ The `Q|V` and `n=54` bounds are ≈`m²/990` and `m²/540`. ✔
* **Equality forces `10|m+19`.** `D=3(m+19)/10` must be an integer. ✔
* The case split is exhaustive because Q is prime. It does not need `Q²∤x`, since each sub-bound stays valid when Q divides two of F, A, V. ✔

## 3. §6 (the sharp edge) and §7 (Schinzel H supply)

**§6, by hand.**
* `D=3B` and `K=6B²−19`. `(5+6Q)K=36QB²+1` and `h=5+6Q−3B` both check by expansion. (13) holds. The old level is `(54B²−169)/19`.
* **Old minimum, Type II.** Q divides exactly one of F, A, V because `Q∤B−1`. The bounds `20D<Q` and `h<5B<Q` need only `B≳230`. Both branches force `9|D`. Since `m≡B−1 mod 3` and `3∤m`, this is impossible. ✔
* **Old minimum, Type I.** I re-derived the three `(U,L,C)` rows with `z²` inserted, and positivity of `j` and `l`. `k−54²>2.79B²` holds for `B>237`, so `UL≤51`. The bound `|54UL−684z²|≥18` holds: the nearest values are `UL=13` and `51`. The final inequality fails at `B=1000` by a factor of about 2. ✔
* The debt convention (`z²` on the non-p term) is ISLAND's. The minimum is relative to that graph convention, as the note says.

**§7, by hand.**
* `p=P(B)/19`, `(p+Q)/4=2RT` and `(p+m)/4=BU` verified. `Q,m≡11 mod 20` from `B≡3 mod 8`, `B≡3 mod 5`. ✔
* **NF1 at price ≤5.** `(p/f)=(−ac/f)` holds in both NF1 types. For `ac=4`, `f≡7 mod 8` gives `(−4/f)=−1`. The caveat is genuinely needed, because the prescription gives `p≡9 mod 16`. ✔
* **WILD §2.1.** It leaves only the Type I labels Q and m. Type II exclusion: `5∤q+1`, `5∤q+p`. Neither WILD size bound `Q≤400W²` nor `m≤400Q²` excludes anything here, so the ratio argument is needed at both labels, and it is supplied.
  * Mod m: the nine ratios are `1, 19/10, 10/19, −1/38, −38, −1/20, −20, −361/5, −5/361`. None equals 5, and `|u−5v|≤386<m`. ✔
  * Mod Q: for `f=g`, the values `2^e(−1/40)^g` avoid 5. For `f≠g`, `R` and `R²` reduce mod `5B²−16` to expressions with linear terms `3/76·B` and `−30/76²·B`. These are non-zero, giving a non-zero `|cB+d|<Q` for large B. ✔

## 4. Independent replays (sympy, one process, <1 GB, each <45 s; scratch in `mktemp -d`)

* **§4 example** (`Q=97511`, `m=2600291`, `p=304268370841`): Q, m and p are prime (sympy `isprime`, deterministic below 2⁶⁴). `p≡1 mod 840`. `K=(54Q+1)/5=A+V`. `3|V`. The swapped payment identity holds exactly (Fractions).
* **§6 example** (`B=19619`): `Q=101290831`, `m=196171`, `p=23844388329721`, all prime, `p≡1 mod 840`. `K=6B²−19`, `(5+6Q)K=4QA²+1`, `h=5+6Q−3B`, and (13) holds exactly. The old level matches both formulas. `p+1=2·8803·1354333087`, which confirms the "pays elsewhere" remark.
* **Old minimum, brute force.** I enumerated every `(F,a,v)` with `Fav=x_old` (no coprimality imposed) and debts `z=1,2,3`, for Type I and Type II. At the §6 example there are 0 lifts of debt 1, 0 of debt 2 and exactly 1 of debt 3 (the displayed `F=(B−1)/2`, `a=6Q`, `v=1`). I repeated this for the first 40 odd `B≥1001` with `19|5B²−16`, Q prime and `3∤m` (up to B=4815; m and p not required prime). All 40 have minimum exactly 3.
* **§7 algebra.** The polynomial identities hold. Total degree 36. sympy `factor_list` finds all 16 forms irreducible over ℚ. The nine cubics have no roots mod `7,7,11,23,17,11,17,23,31` respectively, with leading coefficient a unit there.
* **§7 local prescription.** I built `B₀` by CRT, with the table values at precision `ℓ¹⁰`. All 16 forms have integral coefficients in s for `B=B₀+Ms`, and all values at `B₀` are prime to `2·3·…·31`. Also `p≡1 mod 840`, `p≡9 mod 16`, `B≡3 mod 8`, and Q, m are 11 mod 20. Admissibility therefore holds as stated.
* **Bounds (9)/(10), random brute force.** I sampled 60 residual primes (m about 5000–5400, Q up to 1.4·10⁵): no qualifying lifts at all. I then sampled 152 more (m 1000–30000, Q ≤ 3000): 83 Type I and 32 Type II lifts with `Q|x` and `3|FA` (Type II: `3|x`). There were no violations. The minimum of `3m/(80Q−7)` was 2.92 and the maximum of `Q/(10)` was 0.022. This is a weak test because these lifts sit far from the edges. The edges themselves are covered by the exact examples above.

## 5. Required fixes, by location

1. **Scope / §§4–5: direct level.** State that (9)–(10) concern Q dividing the *direct* non-p denominator x of a lift at level `0<K<p`. Type II is always direct, but a Type I solution can have both non-p denominators in `[p/2,2p/3]`. Q placed only in such a denominator, or only in a p-slot, is not bounded here. The phrase "paid direct denominator" in §0 is technically correct, but it should be explicit in Scope.
2. **§4: broken link.** `[SKEW §4](SKEW.md)` does not exist at `3616e78e8`. It lives on another lane (`44baded82`). Pin that commit, or wait for SKEW's integration.
3. **§0 Extension: wording.** Replace "Type I can do more than Type II" with a factual statement: "Type I admits retained Q up to ≈m²/380, against ≈3m/80 for Type II". Add that (10) is only a necessary condition, and that attainment is shown only on the polynomial locus (12).
4. **§7: notation.** The `U` in (14) clashes with §6's `(U,L,C)`, and the `B` there differs from WILD's `(A,B)`. Rename the (14) form, e.g. to `Uₘ`. In §6's old-minimum paragraph, h and t are reused with new meanings; say so or rename them.
5. **§7: wording.** "the negative factor must be omitted" is unclear. Say instead that the nine ratios `B^eU^f` are the listed rationals, none equals 5, and `|u−5v|<m`.
6. **§4: cosmetic.** Say that `K|A+V` is the Type II lift condition itself. As written, the justification is reversed.
7. **§0 Review line.** Update it after reviews. Note that §§4–7 have no reviewed pin other than this one.

**Triage.** NULL is acceptable. Optionally, merge the §4 Type II no-go with SKEW §4 into one FRONTIER §6 line (BARRIER-SCOPED): retaining a prime Q of the residual split in a Type II direct x with `3|x` needs `m≥(80Q−7)/3`, and this is sharp. The §6 positive edge should go into the same line as its exception. STATUS delta none: agree. Nothing here is a general B2 shortcut or an ES claim.

## 6. Not checked

* §§1–3: I relied on the earlier A and B reviews.
* I did not re-prove the cited ISLAND, WILD, TRYHARD or FIVE results.
* I did not search for a simultaneous prime instance of the full 16-form §7 tuple. It would be very rare at these heights. Only the §6 example (which has no B, R, T, U primality and has `p+1` paying) is exhibited.
* I did not check priority or literature.
* Search for Type I lifts at the edges of (10) was limited to the algebraic proof and the exact examples. The random sweep did not get close to the bounds.
