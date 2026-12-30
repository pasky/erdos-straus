# REVIEW_SKEW_OPUSB — hostile Opus review of z133 SKEW §§5–8 at 15a3fabb2

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show 15a3fabb2:notes/z133/SKEW.md`, diff
`44baded82..15a3fabb2`. The diff is **note-only** (no scripts or data). Scope of this review: §0 (as it concerns §§5–8), §5
(composite bound (6), prime edge (7), equality example), §6 (balanced Type I count), §7 (conditional simultaneous trap), §8
(both unrestricted minima are three; no Type II slot contains Q or m). §§1–4 are out of scope. INVERSE at `3616e78e8` was
read for the referenced reductions.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no claim of ES failure (each trap prime has a ★ hit). All stated
theorems of §§5–8 survive. There are two local errors in the proof of (7): one false lemma and one omitted case. Both are
repairable with one line each, and the conclusion is unchanged. The rest are label and scope fixes.

## 1. Required fixes

**F1 (§5, prime edge, case `n=14, Fui<24`): false parity lemma.** "From (8) and odd Q we have `B≡u mod 2`" is false.
From `5u=14h−i` we get `u≡i`, and from `5B=iQ+h` we get `B≡i+h (mod 2)`. Hence **`B≡u+h mod 2`**. The two agree only for
even h. Counterexample: `Q=71, h=1, i=9, u=1` gives `B=(9Q+1)/5=128`, which is even. So "Fu is even" is unproved for odd
h. In the text the lemma carries real weight only in "Thus `h=1,u=1,i=9,F=2`", where it excludes F=1. That case is instead
killed modulo 3: F=1 gives `6m=36Q−10`, i.e. `3m=18Q−5`. The other odd-h cases, `(h,i)=(1,4)` and `(3,2)`, were already
settled without parity. Fix: state `B≡u+h`, use the lemma only for even h, and add the mod-3 exclusion for `(1,9,1,F=1)`.

**F2 (§5, same place): one case is omitted.** "For `i≥5` one has `ui≥14h−5` by concavity. Thus `h=1,…`" overlooks
`h=2`, where `14h−5=23<24`. The triple `(h,i,u)=(2,23,1)` with F=1 has `Fui=23<24` and `i≡−h mod 5`. It is excluded
(`T=B=(23Q+2)/5` is odd, or equivalently `3m=46Q−3` is impossible modulo 3), but the proof has to say so. A complete list
of triples with `ui<24`, `i>0`, `n=14` is `(1,4,2),(1,9,1),(2,3,5),(2,23,1),(3,2,8),(4,1,11)`. My hand list and a script
agree. Fix: list all six and dispose of each, using `T≡4 mod 6` (T even, `T≡1 mod 3`), `m≡11 mod 20` and `p≡1 mod 5`.

**F3 (§0).** The Scope line covers "§§1–5 … §6 … §7" but **omits §8**. Add: "§8 joint exception counts on the §7 locus,
the same conditional supply". The Triage line "§§4–7 BARRIER-SCOPED" should read §§4–8. The Result paragraph says "direct
x", but §7 item 2 actually covers `0<k≤2p` (which includes every least denominator). Say so; this strengthens the claim.

**F4 (label of the §5 example).** "EVIDENCE via trial division" undersells an exact check. Either make it CERTIFIED and
commit a replay script, or keep EVIDENCE. There is no committed script for any of §§5–8. The replay in §3 below confirms
the example.

## 2. Recommended, non-blocking

* §8.1: the factor 4 in `4(iC−30c)²` and `4C²−100n²wc` is harmless but unnecessary. From `16T²=w(ik+c)` and
  `(20inT)²=25i²n²·16T²` one gets `ik+c|(iC−30c)²` and `k|C²−25n²wc` directly. Note too that the §6.3 conic is **not**
  needed in §8.1, because n is fixed. Saying so avoids the impression that (10) is reused with changed coefficients.
* §8.1, Type II, case `Q|A, i=0`: the argument "B even" relies on `(y,v)=1`. A non-coprime-free alternative exists
  (`T=54Fj²`, contradicting `3∥T`). Mention it for robustness.
* §5, "Q≥47": among primes `≡11 mod 20` this means `Q≥71`. The threshold is used only in `8Q>348` (the case `Fui≥24`)
  and in `8·47=376>372` (the case `n=34`). It is correct, but say which step needs it.
* The F1–F4 screen table still describes §§1–4 only. One line saying that §§5–8 concern primes on a constructed locus and
  make no prediction at 131, 241, 105 or 4545 would close it.

## 3. Line-by-line checks (hand)

**§5 setup (5).** `5k=1+nQ` with `n=20T−6m`. From `m≡11 (20)` we get `n≡14 (20)`. `k<p` gives `n<6m`, and `k≤2p` gives
`n<12m`. The forbidden divisor `n≡4 mod 5` is correct: every divisor of `6Qm` is `≡1,2,3 mod 5`. ✓

**Composite bound (6).** `R|5B−h` follows from `5k≡1 (R)`. The case `5B=h` gives `5p+1=nQ(20FB²−1)`, which is forbidden.
If `h≥R`, then `T≥u≥k/2`. If `h<R`, then `5B−h≥R` (a negative value would make `5B<0`), so `w≥R/(5S)` and
`T≥kh/(10S)`. With `T≥k/(2R)` this gives `T≥k/(2min(R,5S))`. Then `min(R,5S)≤√(5Q)` and `min(R,5S)≤5min(R,S)≤5D_Q`.
Distributing Q as `RSP` with `R|A, S|B, P|F` is possible by successive gcds. ✓

**Prime edge (7).** I checked every branch.
* `Q|F`, `n≥34`: `6m≥4nQ−n−16` beats `88Q+338`.
* `Q|F`, `n=14`: `T≡4 mod 6` holds (`T=4+6j`). `T=k−1` gives `3m=28Q−15`, which is impossible. `T≥2(k−2)` then gives
  `3m≥56Q−43>44Q+169` for `Q≥18`.
* `i<0`, `n≥34`: `6m>n(4Q−1)`.
* `i<0`, `n=14`: for `B≥2`, `6m>112Q+1106`. For `B=1`, `u=14+|i|k` (exact), and `k=31+56j` is odd, so `|i|=1` gives
  `3m≥56Q+277`.
* `i>0`: the concavity bound `ui≥4(n−4)/5` holds at all four lower endpoints and at the upper endpoint `nh−5`. The case
  `n=34` is strict exactly because `Q≥47` (`376>372`). In the case `n=14, Fui≥24`, `96Q−10>88Q+338`.
* Equality: the branch `(4,1,11,F=2)` gives `3m=44Q+169` exactly. The others:
  * `(3,2,8,1)` gives `p=29+210t+320t²≡4 (5)`. ✓
  * `(1,4,2,2)` gives `p=13+130t+320t²≡3 (5)`. ✓
  * `(1,4,2,1)` is impossible mod 3. ✓
  * `(2,3,5,1)` has T odd. ✓
  * `(1,9,1,2)` gives `5p=(12Q+1)(6Q−1)`. ✓
  * The faults F1 and F2 are as described in §1.

**§6.** Every least denominator has `x≤2p/3`, hence `k≤5p/3`. The reduction to `k|A+B` or `k|pA+B` with `AB|x` holds via
`(k,px)=1`. ✓ I checked the three cases of (9): the values of `i mod 4` (`k≡3 mod 4`), the positivity of `i` when `c=n`,
and `4T²=w(ik+c)`. ✓ The bound `niw≪X` holds outside cancellation, and the "two smallest" count gives
`O(X^{2/3}log X)` pairs. ✓
* §6.2: `20nT=30k+C`. The right sides are nonzero: `(C,n)|6` together with `|C|≥6·3000−6`, and for `c=n`, `n³|C²` is
  impossible. ✓
* §6.3: I re-derived (10) exactly. All three discriminant non-vanishing arguments are correct:
  * `c=−1`: `i|30`, `i=15`, then `−60≢0 mod 25`.
  * `c=n`: a parity contradiction.
  * `c=−n²`: the bracket is `≡4 mod 8`, while `9iL²≡0 mod 16`.

  The Pell and ideal count, with units spaced by trace `≥3`, is standard. ✓
* §6.4: `ik−n²=(nr+i)/5`. `r≡2 mod 4` is nonzero, and `rw≪X`. I re-derived the residue
  `30r(r+iL)−5i(30+i)`; it is nonzero because `6(1+i|L|)>i(30+i)` for `i≤120` and `|L|≥1000`. ✓
* Type II at `k≤2p` really does follow from (7), since no step used `n<6m`. ✓

**§7.**
* Local prescriptions: at 2, `Q=3, m=1/3` give `p=1`, quarters `1` and `1/3`, and `v₂(L)=3`, consistent with `20|L`.
  At odd `r≤H`, `L≡0`. ✓
* The ★ plant `p≡−R mod f`: I re-derived `p=4uBt−u−B`, and all list entries are units at f by size. ✓
* Discriminants: `36a²L²−24a(5b−a)` and `(6L±5)²+24` are non-squares for large L. Admissibility uses degree `<H<r` and
  that no leading coefficient vanishes mod r. ✓
* NF1 at Q: the Type II branch forces `X₀=1, 5Y₀=Q+1`, which is impossible mod 5. The Type I ratios `1,−1/20,−20` are
  `≢5`. ✓
* Item 2 is correctly derived from §§5–6 in both orientations. The exceptional set is deleted before the supply is
  counted. ✓

**§8.1.**
* `n=54`, `3∥T`, `T≈0.3Q`.
* Type II debt 2 (`4A+B=hk`):
  * `Q|F` gives `hk≤4T+1<k`.
  * `Q|A`: if `i<0`, `u>2.7Q`. If `i=0`, a contradiction. If `i>0`, i is even and `T≥B≥2Q/5`.
  * `Q|B`: if `i<0`, it is too large. If `i=0`, `B=216QA`, giving `27|T`. If `i>0`, `iu≥40`, so `T≥2Q`.

  All correct. ✓
* Type I debt 2 via `k|16FA²+1`: I re-derived all three cases. With n fixed, `iw≪X`, and §6.2 alone gives
  `X^{1/2+o(1)}`. ✓

**§8.2.** In a Type II solution the non-p slot is the least denominator, `x<p`, and `Q∤x` (§7), so Q can enter only via h.
I re-derived (12) and checked the four "leave one out" counts:
* **Without t:** Q divides `20FA²+5k−1`.
* **Without k:** `4FAtQ−1` divides an expression that is `≡2 mod 4`.
* **Without F:** the rational root theorem forces `kt|6`, so `k=3`. Then the discriminant `9L²−84` is a non-square.
* **Without A:** the discriminant is `80F[54L²+6(5Fk²t²−6)(5k−1)]>0`.

Each count is correct; the exceptions number `X^{3/4+o(1)}`. ✓

## 4. Independent replays

Each run was one process with `ulimit -v 2000000`, under 45 s, in scratch `/tmp/tmp.EMRqVXPRgi`.
1. **§5 equality example.** `Q=30871, m=452831, p=16775214961` are all prime by full trial division. `p≡1 mod 840`, and
   `3m=44Q+169`. The payment `F=2, A=11Q, B=(Q+4)/5, h=4` satisfies `4x−p=k` and `A+B=4k`. `gcd(A,B)=1`, `3∤x`, and the
   exact Fraction identity holds. ✓
2. **The 2521 example.** `x=638`, `k=31`, `(F,A,B)=(11,2,29)`; the identity holds exactly. Here `T=2(k−2)` and
   `3m=56Q−43` hold with equality, consistent with the `Q|F` branch. ✓
3. **n=14 table** (scripted enumeration, sample Q): it gives exactly the six triples above. `B≡u mod 2` **fails** for
   `h=1,3` (F1). `(2,23,1)` is present (F2). The only branches that survive m and p congruences are `(1,9,1,2)`
   (composite p) and `(4,1,11,2)` (equality). ✓
4. **Bounded brute force of (7).** All residual primes `p<2·10⁷` (`p≡1,121,361 mod 840`, `5p+1=6Qm`, all primes of `Qm`
   `≡1 mod 5`) were tested, with prime `Q≥47`, `Q,m≡11 mod 20` and `3m<44Q+169`. There were 867 splits. Every x with
   `Q|x` and `0<k≤2p` was tested against all coprime pairs `AB|x` with `k|A+B`. **0 Type II payments.** The detector was
   validated on 2521 and on the equality example. ✓
5. **Balanced §8.1.** Six instances: `L=1020` with `Q=103291,124991,146291`, and `L=1040` with `Q=239531,250031,285731`.
   Q, m and p are prime by deterministic Miller–Rabin. Both orientations were tested at `x=6QG` over all splits:
   * debt 1, Type I and Type II: 0;
   * debt 2, Type I and Type II: 0;
   * debt 3, Type II: present.

   ✓ (`L=±1000` admits no such prime by local obstruction; it is not used.)
6. **§§5–6 full range.** Two balanced instances (`Q=103291,124991`), both orientations. All x with `Q|x` and `0<k≤2p` were
   tested: 62,586, 61,974, 75,606 and 74,994 values of x respectively. **0 Type I and 0 Type II payments.** The X^{2/3}
   exceptions are not even seen here. ✓

## 5. Not checked

* §§1–4.
* §8.2 numerically: a sweep over all least denominators is too heavy, so §8.2 was checked by hand only.
* The TRYHARD/WILD NF1 definitions themselves. I relied on INVERSE §2's identical use of them.
* The quantitative Schinzel input, which is labelled CONDITIONAL. I checked admissibility by hand only.
* The effective constants and the "X sufficiently large" thresholds in §§6–8.
* Priority.

## 6. Triage and labels

* §5 (7): PROVED elementary **after F1–F2**. The example: CERTIFIED (replayed here).
* §6: PROVED (counts).
* §§7–8: CONDITIONAL on quantitative Schinzel H, as stated.
* Triage: BARRIER-SCOPED / METHOD-CX (retention of the inverse-five factor), merged into one FRONTIER §6 line. Not
  HEADLINE. STATUS delta: none. This agrees with the note.
* Nothing here is a CLAIMED proof, and nothing bypasses B2.
