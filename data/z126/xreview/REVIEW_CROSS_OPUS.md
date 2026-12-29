# Hostile cross-lab review: z126 CROSS (§§1–3 and script), Opus

Target: `notes/z126/CROSS.md` and `scripts/z126_cross.py` at `b754f4897` (the diff `c284767f2..b754f4897` touches only these two files).
Scope of the review, as instructed: the mathematics of §§1–3 and the script. The §0 family claims (the "infinite family", §4, SEED Theorem D, STEER) are **not** reviewed. §§1–3 do not back them, so they are treated as withheld.

**Verdict: ACCEPT-WITH-FIXES** for §§1–3. The algebra is correct and every finite example replays exactly. One paragraph of §1 is self-contradictory and contains a false side claim. It must be rewritten, but the fix makes the test *stronger*: the guard `p∤j` turns out to be automatic. §0 overreaches what §§1–3 contain. There is no claimed proof of ES and no major flaw.

**Triage: NULL** (a method note with a scoped finite control), as the author proposed. STATUS delta: none. A FRONTIER §6 line is not warranted: the 753001 control blocks a single orientation, which is too narrow to count as a method no-go.

## 1. §1, the crossing test: checked line by line

* **Identities (3).** I re-derived all five by hand from `p=qQ+4AB`, `t=uQ−4B`, `s=4kA−uq` and `B=kc`. For `x+y=jh`, the key cancellation is `−4uAB+4ukAc=0`. For `4kxy=ph+1`, both sides equal `4kqQ+4uqB+4kuAQ+4u²AB`. The norm identity `(q²+4kA²)(Q²+4kc²)=p²+4kj²` is Brahmagupta with `qQ+4kAc=p`, and I also checked the two split ratios. There was additionally a random exact-rational test: 3000 tuples, every u, all identities, plus `QH=p+At` and `j>0`. **Correct.**
* **Type I conclusion.** From the identities, `1/(kjx)+1/(kjy)+1/(pkxy)=h/(kxy)+1/(pkxy)=4/p`. `j>0` follows from `qt+Qs=4kj` with `s,t>0`.
* **Paragraph after (3) (FLAW of form; one false side claim).** It asserts "j is positive and `<p`", then in the same sentence says that j "may a priori be large". It says "`p|j` is impossible", then "one must still check this case", and then promises "the check via the sizes of x,y below", which never appears. Instead a guard is imposed.
  * `j<p` is **false in general**. With `p=29, q=1, Q=9, A=5, B=1, u=1, k=1` we get `s=19>0` and `j=44>p`. This is the first hit of a small search.
  * The missing size argument exists and is two lines long. If x and y are positive integers and `p|j`, then `x+y=(j/p)(ph)=(j/p)(4kxy−1) ≥ 4kxy−1 > x+y`, because `4xy−1−x−y=(2x−1)(2y−1)+x+y−2 ≥ 1`. That is a contradiction. **So `p∤j` is automatic**, h is integral with `h≡3 (4)`, and the guard is redundant (harmless). My brute force (next bullet) asserted `p∤j` on every integral pair and found no exception.
* **Test (5)/(6).**
  * Necessity holds: `ux+1=htA` with `h≡3 (4)` gives `x≡v (4tA)`, and `s≡−uq (4A)`. Discarding `(u,tA)>1` is right, since a common factor would divide 1.
  * Sufficiency holds: `h=(ux+1)/(tA)` is integral and `≡3 (4)`, and `hst=u²+4k`. Then `4k(Q+uc)=(4k+u²)Q−ut` (verified), together with `(t,4k)=1`, forces `t|Q+uc`. Here t is odd, and a common prime of t and k would divide u, against `(u,t)=1`. The author's route via `(Q,B)=1` also works.
  * Bound (6) is right: if neither factor is its first representative, then `H ≥ (4tA+1)(4A+1) > 16tA²`.
  * The least odd `u>4B/Q` gives `0<t<2Q`. Strictness holds because `(u−2)Q` is odd and 4B is even.
  * Restricting to odd u loses nothing, because an even u makes t even, while `ux+1=htA` is odd.
  * **Independent brute force:** over all primes `p≡1 (4)` below 4000, all `(q,Q,A,B)` in (1), the least u and all `k|B`, I compared the set of integral `(x,y)` pairs found by direct division with the set found by test (5). They agree on **3,466,367 instances**, of which 1057 pay, and whenever (6) holds every hit has `x=v` or `s=w`.

## 2. §2, the two sources of (1)

* **Normalization `K=K₀l²`.** Packet, trace and coordinates `Knra` are all preserved (checked).
* **(8)–(9).**
  * r is odd, because an even r forces `4|h₀`, against `(h₀,r)=1`.
  * `(r,a)=1`, because a common prime would divide `ph₀`.
  * τ is integral because `Qh₀+r ≡ (ph₀+r²)/r ≡ 0 (4a)`.
  * `Kb+τr=Bh₀` and `det M=Qr+4aB=p` are both verified.
  * Shifting Q by 4a shifts τ by `−h₀`. Q is odd.
  * The claim `p>4ar` relies on OFFAXIS (4) as cited, `p ≥ 2Knar(1−1/N)` after dividing by h. It needs `Kn(1−1/N)>2`, which holds when `K ≥ 11`. Both examples have a nonresidue kernel: `(65/32089)=(23/7681)=−1`.
* **Positive-path matrix.** I recomputed `chart(p,(U),(w,v))` by hand. It gives `[p−4Uw, −2w; 2U+2v(p−4Uw), 1−4vw]`, which is the stated matrix, and its determinant is p. The transpose with negated off-diagonals is (9) with `a=w, r=q`.
* **Not checked:** the SEAM chart's semantics, namely that this encoding is the "original relative chart" and that the diagonal geodesics geometrically cross. These are rel. SEAM/TILT as labelled.

## 3. §3, finite examples (all replayed; author script exit 0 in 0.1 s; my engine about 11 s)

**32089** (`≡169 mod 840`, prime):

* **The packet.** `4·65·7·335=609700=32089·19+9`, `7+335=342=6·19·3` and `N=844740` were checked by hand.
* **Sole orbit at N.** I enumerated **every** `(n,h₀)` with `nh₀=114` and h₀ odd, namely `(2,57),(6,19),(38,3),(114,1)`, together with all reduced pairs with `Knar ≤ p`. The only hit is `(6,19)` with `(a,r)=(7,3)`. So the "sole orbit" claim does not even need the OFFAXIS §3 pin of `(n,h₀)`. It still needs OFFAXIS (4) for the search range.
* **The pivots.** `(ph₀+1)/4=152423` is prime and `≡5 (19)`, so the pivot misses. The three pivots `pX_j, pC_j, Y_j` in the script match ESCAPE §2 (3).
* **Nonreuse.**
  * The SEED §5 bound argument is correct. L is a p-unit with `L ≤ 3p/4`. `EW−pL` is a positive p-unit dividing `(pL)²`, hence it divides `L²`, so `W ≤ pL+L² < 2p²`.
  * The coordinates `8190=Knra`, `391950=Knrb` and `566412210` are correct, and so is the factorization `2·3³·5·7·13·23053`.
  * I independently re-tested `4/p−1/W` for being a sum of two unit fractions, using a different criterion: there must be a `d|n²` with `d≡−n (m)`. All three W fail.
  * The orbit structure is right. As a quadratic in r, the packet's Vieta involution is exactly `R=4Knh₀d−r`, and the a↔b swap is trivial. So the orbit is two outward chains from the reduced base. I followed four steps of each chain: R increases, the retained end increases, and only `566412210` falls below `2p²`.
  * **Gap (minor):** the bound applies only to *p-unit* coordinates, and the note never says why every orbit coordinate is a p-unit. Proof: `R≡−r (h₀)` keeps `(h₀,R)=1`. Then `p|R` would force `p|d,b′`, hence `p²|ph₀`, hence `p|h₀`, which is impossible since `h₀=19`. So `p∤R`, and `4Kdb′≡R²` gives `p∤d,b′`. My replay asserted this on all chain steps. The fix is one sentence; also say that `gcd(4W−p,pW)=1`.
* **The crossing.**
  * By hand: `Q=19, B=1144, τ=−13, u=241, t=3, H=1690<2352, v=2` (via `241≡73≡−11 (84)`, `11⁻¹=23`), and `w=5`.
  * `x=2` gives `k=56∤1144`, so it fails. `s=5` gives `x=338` (`≡2 (84)`), `k=26, c=44, j=1, y=3541, h=3879`.
  * Also checked: `4kxy=124473232=ph+1`, the denominators `8788, 92066, 998555385412`, the exact identity `4/p=Σ`, and `N′=26·3879²=391212666`.
  * The new packet `(K,n,h₀,a,b,r)=(26,1,3879,338,3541,1)` is valid. The root drops from 3 to 1, and both K and the coordinates change, as stated.

**7681** (`≡121 mod 840`):

* The paired-equation chart is checked by the script only.
* Cut matrix: `det=167·7+4·1628=7681`. `u=39, t=1, H=46>16` (so (6) fails), `v=2, s=23, k=74, c=22, j=13, y=1025, h=79` were all checked by hand. `4/p=1/1924+1/986050+1/1165207700` holds exactly.
* Inverse mark: `4·23·251=23092=3·7681+49`, `252=12·3·7`, `τ=−127`, `(3p+49)/4=5773=23·251`.
* `h₀=3` is the only odd `h₀≡3 (4)` dividing 36, so "alone at its trace" holds. `167·46=p+1` confirms ★.
* **Not checked:**
  * "price three least among symmetric odd returns by the II₁ miss" and "global odd minimum is one". These are upstream (GEOM_LATTICE/THREE/MIN).
  * Whether the SWITCH §2 private-gap loop encodes SWITCH faithfully. Only its arithmetic ran.

**753001 control** (`≡361 mod 840`):

* Both packets are verified: `4·11·xy=1191p+r²` and `x+y=1191r`. They match CORNERS §4.
* The script covers every Q in (8), every `k|B` and every integer u, even u included (a harmless superset), and checks integrality of both x and y. So it proves the stated "miss in orientation (9)".
* As scoped, it does not cover the other orientations or permutations.
* `564751=11·51341` and `11≡−1 (3)` are correct.

**The script** is a faithful encoding of §1. On these inputs, the computation of `H//w` as a second candidate is still validated by the divisibility checks and by `k`'s remainder (which encodes `s≡w`). `p∤j` is asserted through `X·Y % p`. e is not separately checked to be exact, but it is pinned by the two asserted identities.

## 4. Required fixes (by location)

1. **§1, paragraph after (3).** Delete "and `<p` … may a priori be large", the "(A,s)=(c,t)=1" sentence, and "is impossible … one must still check … below". Replace them with the two-line size argument of §1 above (`p|j ⇒ x+y ≥ 4kxy−1`), and state that the guard is automatic. Optionally keep the guard in the test as redundant.
2. **§1.** Define or delete "Neither x nor y is a letter on an assumed directed inverse path".
3. **§3, nonreuse.** Add the p-unit argument for all orbit coordinates. Also add `4W>p` and `gcd(4W−p,pW)=1`, and cite the split criterion (ESCAPE §2 / Rav).
4. **§3, 32089.** "Both first representatives give the same split" should read "the two first representatives give the candidates".
5. **§0.**
   * Cut Result, Label and Screen to what §§1–3 contain. The "infinite family", "≫log p/log log p traces", the §4 references, SEED Theorem D, STEER, the PNT inputs and "In §4 the multiplier k is odd" (F2) are unbacked here.
   * Label §1 PROVED (elementary, self-contained).
   * Label the §3 arithmetic CERTIFIED (exact, now two independent engines: author plus this review), relative to OFFAXIS (4) for search ranges. Upstream items stay as cited.
   * The F3/F4 screen data (4545, 3361) were not reviewed.
