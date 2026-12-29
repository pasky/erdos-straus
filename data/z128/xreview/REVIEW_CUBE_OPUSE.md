# REVIEW_CUBE_OPUSE — independent hostile cross-lab review of z128 CUBE

Reviewer: Claude Opus (Pi side agent z128-rcubee), reviewing Astra work. Target: `notes/z128/CUBE.md` at `a3ec0c91f`
(branch `side-agent/z128-cube`), plus the diff `82116a9dc..a3ec0c91f`. The diff touches the note only; it has no scripts or
data. Cross-reference: `notes/z128/SCARCITY.md` in main at `35f2d156f`.
Focus as requested: the change made after the first pin. That is the §1 parameter re-pin (`Z=exp(.01n/s₀)`, `Y=Z^.001`), the
director's application of SCARCITY §4.2 in §6, and the new fresh-cut test. I also read the rest of the note against the
same standard.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error, no CLAIMED proof and no major flaw. Triage NULL (§§1–5) plus
§6 BARRIER-SCOPED (merge with SCARCITY in FRONTIER §6) is correct. STATUS delta none is correct. The required fixes concern
form and scope.

## 1. What was checked, and how

| part | method | outcome |
|---|---|---|
| §1 identities: floor formula, `k(T+1)=4(x+Gu²)`, (3) `X/G=UT−u²=uv+Te`, (4) `4X₊−p=hT`, `h=4GJu−k`, `D∣e`, `e≤2u/Y`, `(h,J)=(k,J)=1` | hand | correct |
| §1 sizes: `Y^(−5)` sieve fraction vs `exp(.6n)`; the static interval `U/(JY²)`; `G=Y^{o(1)}`; `O(log log p)` prime factors | hand | correct |
| §2: `v_i(z)=0` (`z≡7 (8)`, reciprocity on both lists), `w_i≠0` at 2 and 3, the circuit rule, the S conditions agreeing (`s_j≡1 (4)`), pigeonholing only in the fixed AP 5 mod 24 | hand | correct. No Siegel–Walfisz is needed even though `F_sF_m` exceeds every power of `log L²`: pigeonholing suffices |
| §3: the alternative (flip ⇒ exactly one of the two completions has `(p/k)=−1`), circuit independence, `t_c∈𝒟`, (8), the (7) counts `p^{4δ}/(L^{1+o(1)}Y^{2+o(1)})≥H/Y⁴`, `m≤H^.4`, `k≤p^{θ+ε}` | hand | correct |
| §3 character case: defining χ by a common `b` | logic read; telescoping multiplicativity not re-derived | plausible |
| §4: `χ` factors through `8F_sF_m`; Burgess window `log V/log y<√e ⟺ ξ<(√e/2)ε`; error `2^{π(B)}π(y)=o(V)` since `θ+ε/2<1/4` | hand | correct |
| §4 "eight patterns" dyadic cost | read only | not re-derived |
| §5: Fourier product formula; `E cos²≤(s−2)/(2(s−1))<1/2`; Cauchy ⇒ `2^{−n/2}`; the `O(Y⁴)` class factor (`S≤H`); Markov and the union `exp(.04n)Y⁴e^{−.23n}=o(1)`; the modular-division reduction for `u≡a mod Db` | hand | correct |
| §5 sieve: level `Z^{s₀}=e^{.01n}`, remainder sum, local densities (ρ=0 at primes of k, 1 at 2 and at primes of GJ), main term `≫Y^{−4}n^{−2}` | hand | correct |
| §5 large squares (r and signed h): unit classes mod m (`w∣m ⇒ w∣p`), `O(1/δ)` primes l, losses vs `\|ℋ\|2^nY^{−5}` summed over J | hand | correct (see m5 on Linnik) |
| §6 first paragraph: `gcd(u,X/G)=gcd(u,U)`, the three-term identity, integrality of C | hand | correct |
| §6 "Why not force zero": factorial tail with `ω(k)≥n`, `c_ε≈ε/400` | hand | correct |
| **§6 director paragraph, line by line** | hand + toy replay | correct; exponents confirmed (§2 below) |
| §6 fresh-cut identity and the resulting solution | hand + exact replay | correct |

**Replays.** Scratch `/tmp/cubeopuse.Q1ch` (`mktemp -d`), uv, `ulimit -v 1000000`, one process, each run under 90 s. Completions
are enumerated *exactly*. For a denominator x I took all divisors `d≤px` of `(px)²` with `d≡−px mod (4x−p)`, which is the
SCARCITY §1 bijection with solutions. Each one was reduced to a coprime ratio and classified as case 1, the case-2 equality,
or case 2 general.
* We used 400 random primes `p≡1 (24)` in `[4·10⁵,3·10⁶]`, odd `k<(p/8)^{1/3}`, `G∈{1,2,3,5,6,7}` with `(G,k)=1` and all
  roots u. We imposed the size conditions used in the proof (`Gu²<T`, `(2k)²<4T`), plus `(J,k)=1`, `1<h≤k` and `u>J`.
  * 3,163 `X₊` were tested. The identity `4GJ²p+1=k(4GJ²T−k−2h)−(h²−1)` and `4X₊−p=hT` held every time, and `(h,k)=1` held
    every time. There were **zero completions of any kind** at `X₊`: no case 1, no equality, no case 2.
  * 1,176 compact states `X=(p+T)/4` with `U=(k+1)/(4G)` integral were tested (481 with `e=0`). There were zero case-1
    completions with `e>0`, zero equality cases and one case-2 completion. This is consistent with fix R3.
  * As a stress test we dropped the size condition (3,464 `X₊` with `k²≥T/4`). There were still zero case-1 completions.
* For the fresh-cut test we used 150 primes in `[10⁵,4·10⁵]`, `k<60`, `G≤3` and `J≤3`. We found 386 divisors
  `K≡−1 mod 4GJ` of `4GJ²p+1` with `0<|K−k|≤k/4`. Every one gave an exact `Fraction`-verified solution
  `4/p=1/(Gu′v′)+1/(pGJu′)+1/(pGJv′)` with `4Gu′v′=p+T′`. We found 0 failures of `N≡−(h²−1) mod k`.

Toy sizes cannot test the asymptotic statements. The replays only test the deterministic algebra and the case analysis.

## 2. The director's paragraph (§6, "Even changing the ratio at (4)")

The claim is that outside a power-saving set of `p∈(P,2P]`, no `X₊` with `h>1` completes. I verified each step.
* `X₊=(p+hT)/4=(k+h)T/4−A`, where `A=Gu²` and `(k+h)/4=GJu`. SCARCITY §1 applies with modulus `hT`, because
  `0<4X₊−p=hT` and `X₊<p`.
* **Case `hT∣a+b`, a≤b.** We have `b≥hT/2` and `ag≤(k+h)/(2h)<k`. From `ga²≡A (T)` we get equality, because
  `ga²≤(ag)²<k²<T` and `A<T`. Then `4gaj·h=k+h` gives `h∣k`. But `(h,k)=(4GJu,k)=1`. The letters of `G` are primes at most B,
  and k is coprime to M. The Linnik and S primes avoid them, and `(J,k)=(u,k)=1`. This case is impossible for `h>1`.
* **Case `hT∣pa+b`.** We have `p≡−4A (T)`, so `T∣b−4Aa`. Since `4gab≡−4A` and `(A,T)=1` (a common prime would divide p), we
  get `T∣4ga²+1`. Next, `b≥T` would force `ag≤X₊/T<(k+h)/4`, which is incompatible with `0<4ga²+1<T`. If `b=4Aa`, then
  coprimality gives `a=1`, so `4A∣X₊` and `A∣GJu`, that is `u∣J`. This is impossible because `u≥U/J≥p^δ/(4GY)>Y≥J`. The
  note says only "as u>J"; see fix m2. Otherwise `4Aa≥T` (both lie in `(0,T)`), so `bg≤4AX₊/T<A(k+h)≤2kA`.
  Also `T∣b²g+4A²`, which is nonzero.
* **Exponents.** We have `k≤(2P)^{θ+ε}`, where `θ+ε<.161634<.162`, and `u<k/2`. `G≤L^{o(1)}` is far below `P^.010`. This gives
  `bg≤P^{.496}`, so `≪P^{.496}log P` pairs, with `P^{o(1)}` choices of T each. T fixes `p=kT−4A`. There are
  `≤P^{.334}` triples. The total is **`P^{.830+o(1)}`**, without any richness of x or k and independently of h and J.
  Summing exactly, `Σ_{k,u,G}kGu²≍K⁵G_max²`, gives the same exponent.
* Scope. The argument is uniform over *all* `k≤P^.162`, `u<k/2`, `G≤P^.01`, `h>1` with `(h,k)=1`, `4∣k+h` and
  `Gu²∤(k+h)/4`. It is strictly more than a CUBE-specific statement and is a direct transposition of the SCARCITY §4.2
  first-face count from modulus m to modulus `hT`. The note's "No label count from the original denominator x is assumed" is
  true. It should also say that no richness of **k** is used (R1).

**Signs of h.** On the `e≤0` wing, `1≤h≤1+(k+1)/Y²`, and `h=1` exactly at `e=0`. Since `h=1−4Ge`, we have **`h≡1 mod 4G`**
throughout, so h is odd. On the `e≥0` wing, `h≤1−4G≤−3` whenever `e>0`. There `4·Guv−p=hT<0`, so `Guv` is not an ES
denominator, and the only denominator in play is `X=(p+T)/4`. The same argument with modulus T excludes every completion at
X for `e>0`, again outside `P^{.830+o(1)}`.
* Case 1 gives `ga²=Gu²`, hence `Gu∣ga`, by the squarefree valuation argument of SCARCITY §4.2. It also gives `ga∣GU`. So
  `u∣U`, and `e≡0 (u)` with `0≤e<u` forces `e=0`.
* The equality case gives `u²∣U<(J+1)u≤u²`, which is impossible.

The note leaves this wing implicit, and the replay agrees with it. Together with the `e=0` and `h=1` factorial count
(`P^{1−c_ε+o(1)}`, `c_ε≍ε/400`), this means that on almost all p **neither** static wing of the transposed construction
completes by any ratio. That is the honest barrier, and the note should state it once (R3).

## 3. Fresh-cut test (Assessment; open)

The identity is correct. More transparently, it says `k∣4GJ²p+h²`. The construction is correct:
* `K∣4GJ²p+1` and `K≡−1 (4GJ)` give `K∣p+4Gu′²`, because `(4GJu′)²≡1` and `(K,4GJ)=1`;
* `4Gu′v′=p+T′`;
* this yields the solution with denominators `(Gu′v′,pGJu′,pGJv′)`.

The proof that `T′≠T` is right.

**Challenge.** Passing the test is *exactly* the existence of an ordinary cost-zero REMDESC II mark (coefficient G, `j=J`)
whose secondary label at `u′` is `K`. That is the standard Type II divisor parametrisation, restricted to the window
`|K−k|≤k/Y` and to the class `−1 mod 4GJ`. So the test is ES (Type II) localised near k. It is not a relaxation, and it is
not a "new" test. SCARCITY §4 does not touch it, because K is none of `k,T,W`. With `K` free, no counting obstruction
appears: summing over `K` gives `≍P/Y` per window and no saving. The note's warning about non-independence across k at
fixed G,J is apt. Its "No positive lower bound" is the right label (R5).

## 4. Required fixes (by location)

* **R1 §0 Result / Label.** Add a §6 result line in the SCARCITY multi-result style.
  * (a) The `h>1` and `e>0` exclusion, outside `P^{.830+o(1)}` primes per dyad, is uniform in `k≤P^.162`, `u<k/2` and
    `G≤P^.01`, and assumes no richness of x or k. It is PROVED relative to the divisor bound and the SCARCITY §1 criterion
    (elementary).
  * (b) The `e=0`/`h=1` exclusion for these rich k holds outside `P^{1−c_ε+o(1)}` primes. It is relative to Mertens and
    Stirling.

  Replace "the director's SCARCITY argument" in Label: an argument is not an input. Say instead "an adaptation of SCARCITY
  §§1,4.2, written out in §6". Also scope the Result's "exponentially small relative floor error": `e/u≤2/Y` with
  `log Y=10^{−5}n/s₀≍_ε log p/log log p`. This is exponential in n but **subpolynomial in p**. Likewise `D=p^{o(1)}`, so the
  "partial payment" is a subpolynomial factor of u.
* **R2 §6, notation.** `A` means `X` or `x` in the three-term identity and `Gu²` in the director's paragraph. Rename one of
  them (for example `Q=Gu²`). Similarly, `h` in §3 already carries a disclaimer. Here `g` (SCARCITY's cofactor) sits next
  to `G` and should get a word.
* **R3 §6, sign of h / e>0 wing.** State that `h≡1 mod 4G` and that `h=1⟺e=0`. On the `e≥0` wing `h≤1−4G<0`, and `Guv` is
  not a denominator there. Add the two-line extension of §2 above, which excludes completions at `X=(p+T)/4` for `e>0`. As
  written, "changing the ratio at (4)" covers only the `e<0` wing, and the fresh-cut paragraph speaks of "either static
  wing".
* **R4 §6, pins and links.** SCARCITY has moved from `10ae2ecab` to `35f2d156f` (the §4.2 first-face wording changed, but
  not its substance). Update the pin, or drop it, since §6 is self-contained. `SCARCITY.md` does not exist in the tree at
  `a3ec0c91f`, so the relative links resolve only after a rebase onto main. Rebase before export.
* **R5 §6, fresh-cut paragraph.** Replace "new tied-divisor test" with a statement that passing it is the existence of a
  Type II mark with secondary label K in the window, that is, ES localised. Give the identity in the form `k∣4GJ²p+h²`.
  Keep the Assessment label.

## 5. Minor and recommended

* m1 §5: "The sieve includes `h=1`, not `h=0`." Since `h` is odd (`≡1 mod 4G`), `h=0` never occurs. Say "h=±1 pass
  vacuously; h=−1 cannot occur".
* m2 §6: in the director's equality case, give the one clause `u≥U/J≥p^δ/(4GY)>J`.
* m3 §0 Review: set it to this review (and any siblings) at export.
* m4 Debate, not required. §6 has no barrier for the **moving** side, completion at `x=(p+k)/4`. The `k∣a+b` branch is
  immediately rare for rich k. For fixed k there are `≪(P/k)log²P` triples `a≤b, abg≤P/2, k∣a+b`, so the factorial tail
  gives `P^{1−c_ε+o(1)}`. The p-branch, `k∣4a²g+1`, needs the distribution of the least g and was not checked. If the lane
  wants §6 to say "the rich label is a liability on every face", this is the remaining piece. Otherwise it should say the
  moving side is not addressed.
* m5 §5: the large-square switch tacitly needs the Linnik primes `t_a<Z`, so that they are sieving primes, or at least
  harmless. This holds because `t_a≤M^{O(1)}=Y^{O(1)}` with an absolute Linnik exponent, and `Z=Y^{1000}`. Say so, or note
  that it is immaterial, since `w∣m` is excluded anyway by the unit-class argument.

## 6. Not checked

* The content of BANK §8, REMDESC, JOINT, LEAST and CAP_TO_ES.
* The constants of the lower fundamental lemma and the choice of `s₀`.
* Burgess on progressions beyond the change of variables, and §4's eight-pattern dyadic bound in detail.
* §3's character-case multiplicativity telescoping. The logic was read, not re-derived.
* Any numerical onset and any asymptotic numerics. External priority. Earlier versions of the note before `82116a9dc`,
  beyond the diff.

## 7. Triage recommendation

NULL for §§1–5. §6 is BARRIER-SCOPED: one FRONTIER §6 line, merged with SCARCITY's §4 line, root cause "transposing or
re-cutting a rich-label start pays only on a power-saving set". STATUS delta none. Cross-review owed: none further for
BARRIER-SCOPED, beyond applying R1–R5.
