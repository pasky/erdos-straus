# REVIEW_CRITICAL_R1C_OPUS: hostile audit of `notes/z93/CRITICAL.md` §§8–10 (R1c) and the R1b fixes

**Range:** exactly `25312ec5a..e0d6f1e88`, two commits:
* `5eeec9551`: W3 and O1–O4;
* `e0d6f1e88`: §§8–10.

I read the range only through `git diff`.

**Reviewer:** Claude Opus. The author is GPT (Astra), so this is a cross-lab review. I used no other review as input.

**Dependencies re-read at `e0d6f1e88`:**
* `Z68_SIGN.md` Thm 3 and the Thm 6 summary;
* `notes/z79/R17_ALLDEPTH.md` §0;
* `notes/z88/EXTRACT.md` §14 (the U=3 bullet);
* `DEDEKIND_ES.md` Cor. 4.6.

## Verdict

* **§§8–10 are correct as scoped, with one required fix:**
  * one displayed transition identity in §8 is wrong (R1 below);
  * the quadratic limit it supports remains true, and the corrected identity proves it.
* All other algebra, exhaustiveness and converse claims, boundary cases and both §9 transfers were checked by hand and
  replayed.
* The §10 example is exact. p, V and M are prime, and the resulting ES solution checks.
* The scope carries no progression overclaim.
* Triage METHOD-CX, STATUS delta none: agreed. There is no CLAIMED item and no ALERT.

## 1. R1b fixes (W3, O1–O4)

* **W3.** The heading now reads "Exit at charge 1 and in several charge-2 branches; one odd-d branch open". ✔
* **O1.** "for every K≤V<p". ✔
* **O2.** "At V=1 a negative divisor F of p+1 would already have k(F,1)=1." ✔
* **O3.** "with K+r<q" in the run statement. ✔
* **O4.**
  * The §0 Result now mentions §§6–10.
  * The Label reads "PROVED elementary (… §§6–10 algebra, standard five-slice input `DEDEKIND_ES.md`); EVIDENCE (§10
    example)".
  * The Review line cites R1b. ✔

## 2. §8: switching with the complementary factor

**V=1.** `M=d−k` divides p+1 and `χ(M)=χ(F)=−1`. Also `M≥2`, since `χ(1)=+`. This gives λ=2. ✔

**Quadratic limit** `k(M,d′)<k ⇒ V≤(k−1)²`. I checked each step:
* `M=dV−k>V` when `V≥k`. Equality would force `V|p`.
* `bk′≡V (mod M)`, and `bk′=V+jM` with `0≤j<k′`.
* `b|V−j`, so `t=(V−j)/b≥1`.
* `b|k−1−jd`, which defines `w=(k−1−jd)/b`.
* `d′=dt−w`.

**R1 (required).** The displayed `k′ = k−1+t−(b+j)w` is **false** in general.
* From `V+jM = tb+jd′b` the correct identity is **`k′ = t+jd′ = t(1+jd)−jw`**. Using `k−1=jd+bw`, this equals the
  displayed expression plus `jd(t−1)`. So the two agree only when j=0 or t=1.
* **Counterexample.** p=12721, F=979, d=2, k=12, M=26, V=19, d′=3. Then b=9, j=1, t=2, w=1. The true k′ is 5; the
  displayed formula gives 3.
* **Replay.** Over all 25458 witnesses with `1<k<q`, d≥2 and V>1, for primes ≡1 (8) in `[10⁴,4·10⁴]` and F<1500:
  * the corrected identities hold in all 327 strict-decrease cases with V≥k;
  * the displayed formula fails in 4 of them.
* **Conclusion unaffected.** If `w≤0`, then `k′=t(1+jd)−jw ≥ 1+jd ≥ k`, so there is no decrease. Hence `w≥1`,
  `b≤k−1−jd`, and `V ≤ bk′ ≤ (k−1)²`.
  * Replay: 0 violations of the quadratic limit.
* **Fix:** replace the display with `k′=t+jd′=t(1+jd)−jw`. The sentence "The strict decrease forces w≥1" then follows
  as above.

**The j=0 converse.** `b=gcd(V,k−1)` divides `M+1=dV−(k−1)`. With `d′=(M+1)/b` we get `−pd′≡V/b (mod M)`, so
`k′≤V/b`. ✔
* Replay: 249 instances with `V/gcd<k`, 0 failures.

**First unmatched charge** (k=2, d≥3 odd, H=2h, h≡3 (4)).
* `V≡1 (4)`, from `FV=p+4h` with `F≡1 (4)`, and `M=dV−2`. ✔
* **F cannot take charge one.** Here `b=(F+1)/d′≡−p≡4h (mod F)`, and `1<4h<F`, so `b=4h`. But `4h∤2dh` for odd d. ✔
* **The length-four word.** The HJ expansion of `p/M` is `[2h,d,(V+1)/2,2]`, with residues V, 2, 1, and `χ(M)=−1`. ✔
* **Contractions.** With Z68_SIGN Thm 3, contracting at the letter d has `X′Y′=1·2`, which needs d even. Contracting at
  `(V+1)/2` has `X′Y′=2h·1`, which needs `2h|(V+1)/2`, and that number is odd. ✔
* **Replay:**
  * 9266 unmatched witnesses (`p≤3·10⁵` with p≡1 (8), odd `3≤d<30`): the word and sign were confirmed every time;
  * no F admits a charge-one d′.

## 3. §9: the two transfers

**Transfer 1** (`t|V`, `t≡1+2h (mod 4h)`).
* `F≡2h−1 (mod 4h)` gives `Ft≡−1 (mod 4h)`, and `p = 4h·A·B − 4h − B` with `A=(Ft+1)/(4h)` and `B=V/t`.
* This is a charge-one witness with `4|H=4h`, so §6's Type II exit pays with **no sign hypothesis**.
* χ(t)=+1 is in fact automatic. Since `t≡3 (4)` and `h≡3 (4)`, `(p/t)=(−h/t)=(t/h)=1`. So the word is also negative.
* Boundary `B=1`: it would give `V≡3 (4)`, i.e. `p≡−1 (4)`, which is impossible. ✔
* **Replay:** 1040 instances, all with `χ(t)=+1`, and the ES triple
  `4/p = 1/X+1/(ApX)+1/(Aph)` with `X=h(AB−1)` checked exactly.

**Transfer 2** (a divisor `≡−1 (mod 8d)` of `pd+2`).
* `H′=(G+1)/d` is divisible by 8, and `M′≡−2 (mod d)`, so §6's Type II exit applies (k=2, `4k|H′`). ✔
* **Replay:** 3837 instances, the ES triple checked exactly.

**d=3.**
* `3p+2≡5 (mod 24)`, so the complement of 23 is 19. F and M are 17 and 13 (mod 24).
* The four products are `7·13≡19`, `11·13≡23`, `7·17≡23` and `11·17≡19`. ✔ So a failure forces every prime of `3p+2`
  to be ≡1 (4).
* Attribution: EXTRACT §14's U=3 bullet is stated for p≡1 (24). The note's reduction is at p≡1 (8). The "exactly the 23
  mod 24 test" wording is fine, but optional O1 below suggests mentioning the modulus.

**h=3** (p≡1 (24)).
* `F≡5`, `p+12≡1` and `V≡5 (mod 12)`, and `7·5≡11 (mod 12)`. Any divisor `≡−1 (mod 12)` of p+12 gives the transfer-1
  word with 4h=12. ✔
* The corner `h=d=3` forces `F=17`, `p≡−2/3≡5 (mod 17)`, `χ(17)=−1`, and requires V and `M=3V−2` to have only
  primes ≡1 (4). ✔
* **Progression scope.** The reference "5 at 17 survives through depth 14" matches `R17_ALLDEPTH` §0 ("not all
  depths"). The note claims nothing about the progression beyond saying that a congruence exit would need more than the
  tested levels. **No overclaim.**

## 4. §10: release rows and exhaustiveness

**Row identities.** In both rows D is integral (d, F and M are odd).
* F row: `DX−1=F(1+(2j+1)H+lD)`, using `dH=F+1`.
* M row: `DX−1=M((1+(2j+1)V)/2+lD)`, using `dV=M+2`.
* With `Y=(V+l)/t`, respectively `Y=(H+l)/t`: `RtY=p+X` (using `4h=2H` and `HM=p+V`), and so `p=DXY−X−Y`. Charge one
  then holds at the modulus Rt, and `χ(Rt)=−χ(t)`. ✔
* **Replay:** 967 F-row and 1744 M-row hits (j<3, l<40) satisfy all the identities, charge 1, and `χ(Rt)=−1`.

**Exhaustiveness and converse.**
* Modulo R: `X≡−p`, which is `≡2H (mod F)` (with `1<2H<F`) and `≡V (mod M)` (with `1<V<M`).
* `2D≡d (mod R)` with `d<R` odd gives exactly `D=(d+(2j+1)R)/2`.
* So t and the divisibility test are forced, and χ(t)=+1 is necessary. ✔
* **Replay:**
  * every charge-one pair `(Ft,D)` with `t<60` (615 cases) is in the F table;
  * every charge-one pair `(Mt,D)` with `t<40` (826 cases) is in the M table;
  * 0 exceptions.
* **Size conditions.** `t≥1+H+l` gives `V≥H+1` on the F row, and `t≥(1+V)/2+l` gives `H≥(1+V)/2` on the M row. One of
  the two always holds, since `V≤H` implies `H≥(1+V)/2`. ✔

**The L_j form.**
* `Dp+1=FL_j` with `L_j=(M+(2j+1)p)/2`. ✔
* A divisor `z≡−1 (mod D)` with `χ(z)=−1` gives charge one at z and at `FL_j/z`. The latter is also `≡−1 (mod D)` and
  negative.
* Necessity: `L_j=t(DY−1)`, from `Dp+1=Ft(DY−1)`. ✔
* **Replay:** 680 cases at j=0, all giving charge 1 for both factors.
* "No claim … independent trials" is appropriately cautious.

## 5. §10: the exact example

I verified the example independently, using trial division for primality and exact rationals.
* p = 6180049. It is prime, `≡169 (mod 840)`, `≡1 (mod 8)` and `≡5 (mod 17)`, with `χ(17)=−1` and least nonresidue
  q=11.
* `k(17,3)=2` and h=d=3.
* V=363533 and M=1090597 are both prime and ≡1 (4), and `3p+2=17M`.
* There is no divisor `≡11 (mod 12)` of p+12 and no divisor `≡23 (mod 24)` of 3p+2. So **both §9 tests fail**,
  as stated.
* `L=10V−7=3635323=5989·607`, and `10p+1=17L`.
  * `5989≡29 (mod 40)` and `χ(5989)=−1`.
  * 607 is prime, but **5989=53·113 is not**. The note does not call it prime: any divisor z works, and its "three
    asserted primes" are p, V and M. Optional O2: say "z=5989 (composite)" to avoid a reader's misreading.
* `Ft=17·607=10319`, `X=1032`, `Y=599`, `D=10` and `l=60`, with `t=607` and `V+60=607·599`.
* The HJ word `[1032,10,599]` has continuant p and denominator 5989, with χ=−1 and charge 1.
* **ES solution** (from §6 with `H=1032`, `e=258`, `M′=5989`, `V′=599`):

      4/6180049 = 1/1545162 + 1/95491768729380 + 1/15944526420

  This is verified exactly.

**Label.** The example is now replayed by a second, independent engine, so it can be upgraded from EVIDENCE to
**CERTIFIED** (exact integer check, two engines). This is optional.

## 6. Scope and screens

* §0 Result: "limit simple complementary descent and transfer some of the first unmatched charge directly to length
  three". This is accurate.
* "Outstanding" correctly says that the 5 mod 17 branch is not forced, and that §8 is not an obstruction to new
  factors.
* F1–F4 and the 4-versus-8 remark are consistent.
* There is no population, density or progression claim. The example is labelled single-instance.

## 7. Items

* **Required:**
  * **R1.** Correct the §8 display to `k′=t+jd′=t(1+jd)−jw`. The current form is wrong when j≥1 and t≥2; see the
    counterexample above.
* **Optional:**
  * **O1.** Note that EXTRACT §14 U=3 is stated at p≡1 (24).
  * **O2.** Mark z=5989 as composite (53·113) in §10.
  * **O3.** Upgrade the §10 example to CERTIFIED, citing this replay.
  * **O4.** In §9, record that χ(t)=+1 is automatic in transfer 1, and that the exit needs no sign hypothesis.

## 8. Not checked

* EXTRACT §14 beyond its U=3 bullet.
* Z68_SIGN Thm 6 beyond its summary.
* Primes outside the replay ranges.
* Whether the 5 mod 17 corner is ever forced.

Replays were bounded scratch scripts, each under 90 s.
