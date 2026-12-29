# REVIEW_FLAT_OPUSC — hostile cross-lab review of the z129 FLAT delta

Reviewer: Claude Opus 5.5 (side agent z129-rflatc). Author lab: Astra. Target: `notes/z129/FLAT.md` at `fe97d457a`;
delta `7e5ac0893..fe97d457a` (FLAT.md only: changed §0 Result/Triage, new "further choice" paragraph and (2) in §3, new
§4 theorem and Gap). Earlier audits cover the original §§1–3; I did **not** re-audit §1 (gate lemma), §2 (both
applications, five-step obstruction) or the original (1), except where the new text depends on them.

**Verdict: ACCEPT-WITH-FIXES.** The §4 theorem is correct as stated (hand-checked line by line; every case closes; the
surviving shape and the mod-27 kill replay exactly). The further-choice arm is admissible. The fixes are about scope in
§0/§4 and the Gap list. No CLAIMED proof. ES remains open. **Triage BARRIER-SCOPED agreed. STATUS delta none agreed.**

## 1. New §3 material (further choice, (2))

* **Further-choice arm** `1,(k+1)/2,k,2v,l,2`, `k≡3 mod 4`, `k|4v+1`. By hand: parity alternates ((k+1)/2 is even).
  S at `(k+1)/2` means `k+1 | 1+k`, so it is free. S at k means `2k | (k+1)/2+2v`, i.e. `k | 4v+1` (k odd, and the sum is
  even). This matches the note's `k|v+(k+1)/4`. Then M at 2v and S/M at l, as in (1). `kl≡3 mod 4` forces `l≡1 mod 4`,
  so at the donor join `(l,2,c≡3 mod 4)` S and M both hold, which is the claimed "either bit". The label conditions are
  `p∤kl(k+1)` ✓.
* **Reformulation (2).** `l|B` together with `p∤v` gives `gcd(l,4v)=gcd(B,4v)=gcd(p,4v)=1`. Hence `p+kl≡B+kl≡l(B/l+k)` ✓.
  No orientation condition on y in the first two alternatives is needed. Given `s+y≡0`, set `l=B/s`; then `yl≡−p≡3 mod 4`,
  and whichever of `y,l` is `3 mod 4` goes in the k slot. Both slots accept divisors of B, and v+1 is accepted in either
  slot. For the third alternative, `y≡3 mod 4` forces `l≡1` ✓. `p∤l` is automatic.
* **Replay.** A generic instruction checker (S: `2b|a+c`; M: `b|p+ac`, strengthened to `2b` at even b; positivity, parity,
  labels prime to p, penultimate `≡1 mod 4`, and both bits at the join with `c=3`) checked every (2) hit found at 4,000
  random `(p,v)`, with p a prime `≡1 mod 4` in `(10⁵,2·10⁵)` and `v≤3000`. It built and verified **396 arms**: 272 with
  `y|B`, 82 with `y|v+1` and 42 further-choice arms. There were no failures.
* Remark, not a fix: `s=B` gives an internal label `l=1`. That is allowed only if ORBIT's list rule permits internal 1's.
  This was already the case in the audited (1).

## 2. §4 theorem, line by line

All of the following were checked by hand.

| step | check |
|---|---|
| D,E > 270 | `min² > (5/8)(36·3361+1)` gives `min>274.99` ✓ |
| `36V=cD+1`, `36H=E+c` | from `D|B` and `36B=DE−1+36V` ✓. `c≡5 mod 12` from `7c≡−1 mod 12` ✓ |
| `H/V<1/3` | `3E<c(D−3)+1` at c=5 needs `0.2D>14` ✓; increasing in c |
| reduction to `Da+y=tV` | B,B case: gcd cancel (a unit, **needs** `p∤v`), then not both contain D, and `2H<V`. Mixed case: `s∤D` would give `s+y<V/3+(V+1)/3<V` ✓. `y≤(V+1)/3` because the cofactor is `≡3 mod 4` ✓ |
| (3) | `36Da+36y=t(cD+1)`, so j is integral ✓. `j<0` is impossible since `y>0` (omitted but trivial). `j=0` gives `c|a|H`, then `c|E` with `c≢E mod 12` ✓ |
| both in B | `36y≥D+1`, so `a<(E+c)/D` and `c<37(E+c)/D`, hence `c≤68`, `(E+c)/D<2`, `a=1`, `y=H` ✓. Then `0<E+c−t<2D` (the upper bound is unstated but true) forces `tc=37`, impossible with `c≡5 mod 12` ✓ |
| (4) | all three identities re-derived; `a=bj+zy` is equivalent to the first identity divided by j ✓ |
| z constraints | `z≥0` since `145<D` ✓. b=4: `3z≡3 mod 4` ✓. b=1: `mt=37` impossible with `m≡3 mod 4` ✓. `t≡j` and `z≡j+1 mod 4` ✓ |
| `zjf<3.3` | `36af>zjfD`, and `tf≥2` gives `E+c≤2E+jf`, so `zjf<3.2D/(D−1)` ✓ |
| b=1 | `(z,j,f)=(2,1,1)` is the only option; `t≡5 mod 12`, then `m=c−2`, `E=2D+36+2t−c` and `c≤(E+1)/4` give `E>1.6D` ✓ |
| b=4 | z=1; `j=3` is out by `c=1+4mj` ✓. `(2,1)`: `t≡10 mod 24`. `(1,3)`: `t≥5`. Then `c≤(E+3)/9` and `E+c<2D` contradict `E+c>jfD≥2D` ✓ |
| final shape and mod 27 | identity `DE≡−143+9(2S²−S)` checked for all `C,T mod 27` (script). `36p+1≡10 mod 27` for `p≡1 mod 3`, and `2S²−S mod 3∈{0,1}` ✓ |
| application bounds | `L≥(2√(36·3361+1)−2)/36=19.27` ✓. `√(2/5+1/19)=0.6728<.68` ✓. `3.68/2.32=1.586<1.6` ✓. `Q/q≤(3+α/L)/(3−α/L)`, since adding 1 to both sides of a ratio >1 lowers it ✓ |
| example | `36·63841+1=2298277=1231·1867`, `63841=19·3360+1`, all three prime, ratio 1.517 ✓ |

**Exact replays** (Python, `uv --offline --no-project`, `ulimit -v 900000`, each run <150 s, in mktemp scratch):

* **Main.** All 10 primes `p≡1 mod 3360` below `4·10⁷` satisfying the hypotheses (63841, 2402401, …, 36036001). Both
  corners as D, every level `c<6000`: **834 levels, 0 hits of (2)**.
* **Falsifier 1: drop `p≡1 mod 3`.** I used 40 primes `p≡5 mod 12` with prime corners `7 mod 12` and ratio <8/5, at
  1,668 levels. There was exactly **one** hit: `p=580673, D=4483, E=4663, c=53, V=6600, y=127|v+1`. It has precisely the
  surviving shape `D=(c−1)t−145, E=(t−1)c−1` with t=89. The case analysis is therefore sharp, and the mod-27 step is the
  only thing killing that shape.
* **Falsifier 2: drop the ratio.** 40 primes `≡1 mod 3360` with ratio ≥8/5, at 977 levels, gave 29 hits, including
  `p=2651041, D=859, E=111103, c=29, y=11|V+1` with D>270. So the ratio hypothesis is genuinely used.
* **Falsifier 3: composite p.** At `p=43641` (divisible by 3 and 13) there are hits through a non-unit gcd. This shows
  that `gcd(p,V)=1` is used in the B,B cancellation.
* 50 levels with `p|v` at p=63841 gave no hits. These levels are not covered by the proof, and they are irrelevant, since
  the arms need `p∤v`.
* **Calibration.** At 900 random generic levels at the same primes, (2) hit only twice. So the 0/834 is weak evidence;
  the hand proof carries the theorem.
* **Gap probes at the D-levels** (251 levels, six primes): no hits for (v+1)², for `k|V+1` with `l|v+1`, or for the Gap's
  u-test with `k<60V`. This is not evidence that these tests are dead, given the calibration above.

## 3. Comparing the §4 no-go with §3

§3 forbids (1) and the further choice at **all** v. §4 shows that the sub-family (2) **cannot fire** on the corner levels
`v=(cD+1)/144` (`c≡−D⁻¹ mod 144`), at any such prime and with no price hypothesis. This is correctly a method no-go: the
old Gap's suggested route of making a collision with the actual prime D is closed for (2). Not covered by §4:

* (1) with both factors dividing `v+1`;
* the further choice with `l|v+1` (k divides 4v+1 and l divides v+1; neither factor lies in B, so the (2) rewriting is
  unavailable);
* all levels with `D∤B`;
* the u-test;
* nonflat competitors.

## 4. Required fixes

1. **§0 Result, "even without the price hypothesis".** This overstates. The theorem assumes
   * `p≡1 mod 3360`,
   * corners prime and `7 mod 12`,
   * a ratio in `(5/8,8/5)`.

   In the application the ratio comes *from* the price hypothesis (MIDDLE §4), and Falsifier 2 shows it is needed. Say
   instead: "given only `p≡1 mod 3360` and `36p+1=DE` with primes `7 mod 12` of ratio `<8/5` (all supplied by the
   high-price case)". Also say that this concerns the high-price case only: the preceding `r>3` sentence supplies no
   prime corners.
2. **§4 statement, "even without the conditions at p".** Specify that `p∤y` and `p∤y+1` are dropped, but `p∤v`
   (equivalently `gcd(B,V)=1`) **is used** in the B,B gcd cancellation (Falsifier 3). Alternatively, quantify over
   `p∤v` as in (2).
3. **§4 Gap.** Add the further choice with `l|v+1` to the list of uncovered tests next to "(v+1)²".
4. **Label.** Note that §4 is an elementary hand proof that is independent of the relative inputs. The Python gate check
   concerns §1 only. Update the Review line after this review.

Optional: in the B,B case, state `E+c−t<2D`. In (3), state `j<0` is impossible.

## 5. Coverage

* **Checked:** the whole delta by hand, and the replays above.
* **Not checked:**
  * §§1–3 before the delta;
  * the ORBIT/TWO/MINWIND/CORNERS/MIDDLE inputs beyond the quoted bounds;
  * whether a high-price prime exists;
  * priority.
