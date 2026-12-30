# REVIEW_RELABEL_OPUSC — hostile cross-lab review of `notes/z133/RELABEL.md` §§0, 6, 7 and the new screens

Reviewer: Claude Opus (side agent z133-rrelabelc). Author: Astra. Targets: `0a10f7b67` (the §6 and §7 additions,
diff `865080ec6..0a10f7b67`, note only; no scripts or data changed) and the follow-up correction `481d3a3d9` (§6 prime
saving), which the parent asked me to check as well. §§1–5 were outside this pass except where §§6–7 use them.

**Verdict: ACCEPT-WITH-FIXES** (minor fixes; nothing CLAIMED, no major flaw left at `481d3a3d9`). Triage agreed:
§6 BARRIER-SCOPED (pointwise ★ forcing on average, FRONTIER §6 line, merge with the HINGE §6 ★-equivalence root
cause); §7 METHOD-CX (a planted separation). STATUS delta: none, agreed. Nothing here bears on ES itself.

## 1. Headline finding: the §6 consequence was false at `0a10f7b67` and is fixed at `481d3a3d9`

At `0a10f7b67`, (13) read `P T^{o(1)}(T^{−1/6}+(log P)/T)`. The dyad has `≍P/log P` primes, so the ratio is
`T^{o(1)}(T^{−1/6} log P + log²P/T)`. This tends to 0 only for `T ≥ (log P)^{6+ε}`, not for `T ≥ (log P)^{2+ε}` as the
text said. At `T=(log P)^{2+ε}` the first term is `(log P)^{1−(2+ε)/6}→∞`, so the bound was then weaker than trivial.

At `481d3a3d9` there is an extra Brun–Titchmarsh factor `T^{o(1)}/log P` for `H≤T³`, which I checked:
* Given `(r,b,V,w,H)`, `p=4rnW−K` with `D/(d₁d₂)|n`. So p lies in the single class `−K` mod
  `m=4WrD/(d₁d₂)`, and `m≤4·2T·2T·2T·T³ ≪ T⁶ ≤ P^{.6}`. Hence `log(P/m)≫log P`.
* The class is reduced: `(K,rW)=1` because p is prime and larger than K; `(K,D)=(K,V)=1` because `V|W`; K is odd
  because `K≡−p≡3 mod 4`.
* `m ≥ rT²H/(d₁d₂)` from `W≥T/2` and `D≥HK/2`, so BT gives `(P/T²)(d₁d₂/(rH))·(m/φ(m))/log P`, and
  `m/φ(m)≪log log T`.
* For `T^{1+δ}<H≤T³` the progression sum is `≪T^{1−δ}+log T`, giving `P T^{−δ+o(1)}/log P`. For `H>T³` it is
  `log P+O(1/T)`, with no saving, giving `P T^{o(1)}(log P)/T`. All ranges with `H≤T^{1+δ}` get the saving.

Corrected (13) is `P T^{o(1)}(T^{−1/6}/log P+(log P)/T)`. Its ratio to `P/log P` is `T^{−1/6+o(1)}+T^{−1+o(1)}log²P`, so
the `(log P)^{2+ε}` statement is now **correct**. The label change (BT, PNT, totient bound) is appropriate.
**Required:** any downstream quote must use the `481d3a3d9` version, never `0a10f7b67`.

## 2. §6 proof, checked line by line (holds)

* **Setup.** `(A,W)=1`, `(K,rw)=1`, `r|C` (from `2Gb|Cw` and `(r,w)=1`), `W≍T`, `r≤A<2T` and `rw≤AW≤T²` all hold.
  The last bound is needed for `d₁d₂/T^{1+δ}≤T^{1−δ}`, which the note leaves implicit.
* **★ exits.** `A|C` gives ★ with `(u,v,t)=(A,W,C/A)`. `Hw=1` forces `D=A|C`. Both are correct.
* **Lower bound on D.** `D≥HK/2`: for `H≥2` use `V≤W<K`; for `H=1`, `w≥2` gives `V≤W/2`. Correct.
* **The n-count.** `D|rnw` and `gcd(D,rw)=d₁d₂` give `D/(d₁d₂)|n`. The weight `P d₁d₂/(T²rH)` is correct.
* **Range `H>T^{1+δ}`.** H lies in a single class mod `d₁d₂` because K is invertible there. The `τ(r)τ(w)` divisor
  pairs, `Σ τ(r)/r` and `#(V,w)≪T log T` give the stated total.
* **(14).** `D=HA+(Hw−1)V` and `(r,V)=1` give the first divisibility; reducing mod w gives `d₂|HA−V`. Nonvanishing:
  `HA=V` would need `A|V`, impossible since `(A,W)=1` and `A>1`. Correct.
* **The `d₁` and `d₂` cutoffs.** `Σ_w gcd(HA−V,w)≤τ(HA−V)·2T/V` and `Σ_r gcd(Hw−1,r)τ(r)/r≪T^{o(1)}` both give
  `T^{2−δ+o(1)}`. Correct.
* **The `d₁,d₂>T^{1−δ}` range.** `b|u` and `V|v` hold (`A/d₁=(r/d₁)b`, `W/d₂=V·w/d₂`), `e<2T^{3δ}`, and identity
  (15) holds. Nonvanishing reduces to `(Hw−1)(HA−V)=0`, which I verified symbolically and numerically. For fixed
  `(H,u,v,e,b,V)` the divisor pairs determine everything. Weight `≤d₂≤2T`, so `T^{1+5δ}=T^{2−δ}` at `δ=1/6`. Correct.
* **Replay** (`mktemp -d` scratch, `ulimit -v 1000000`, `timeout 45`, one process): I enumerated all data (8) with
  `K≤79`, `K≡3 mod 4`, `C<4000`, `H<60`, p prime. That gives 158,020 tuples, of which 1,598 have no ★ at K. On every
  ★-free tuple I checked:
  * `A∤C`, `Hw≠1` and `D≥HK/2`;
  * both parts of (14), and `D/(d₁d₂) | C/r`;
  * (15) with a nonzero right side;
  * that `m` divides `p+K` and `(K,m)=1`;
  * the exact ES identity of the new triple.

  There were **0 violations**. This is EVIDENCE for the algebra only, not for the asymptotics, which are untestable at
  these sizes.

## 3. §7 checked (holds, relative to its cited inputs)

* **Compatibility of (16).** `K≡7 mod 8` (from `s≡3 mod 4`, `G≡1 mod 8`) and `K≡2 mod 3` both hold. `3−K mod 9 ∈
  {1,4,7}` is a unit square at 3, `p≡1 mod 8` is a 2-adic square, and p is 1 at 5 and 7. So p is a unit square at every
  prime of every period except s and G, and the ET square obstruction (z78 §6 Screen, BLIND §2) kills every atom that
  meets neither. F1 sentence: `(−9G/s)(−2s/G)=−(G/s)(s/G)=−1` by `s≡3 (4)`, `G≡1 (8)` and reciprocity. Correct.
* **One-prime atoms.**
  * At most two pool primes s divide m.
  * The digit `−9G mod s` pins `G<s` uniquely. In the symmetric case `s≡−c/2 mod G` leaves `≤13` values.
  * The digit cost is `S^{1+o(1)}/m`. This covers `s²|m`, which does occur, because `s²≤576S²<S^{2.01}` for large S.
  * The expected total is `S^{−1+o(1)}log T`. Correct.
* **Two-prime atoms.** `s²G>T`, so `m=tsG` with `t≤S^{.01}/12`.
  * Count 1: `2(1+jsG)≡2−9jG² mod K`, nonzero for `j≥1`.
  * Count 2: `s(2+jG)≡−9G mod L`, and the dividend is `≡2^u mod G`. The `(1+tsG)²` variant also holds.

  I verified both identities on 20,000 random instances, with 0 failures. I then rechecked every row by hand:
  * I1: both f-ranges;
  * II2: `L=4a²d` divides `(m+1)²`;
  * I4 and II1: both distributions. In II1 with `e=K` one gets `a₀=2c`, `b₀=9c`, and `9|m` contradicts
    `p≡3−K (9)`. The `J=d₀K` divisor case and the `J≥sG` size case are both fine;
  * I2 and I3: same-side cases. The split case gives `f₀=μ` after cancelling l, which is a size argument on `f₀`, not
    on f. Oddness of f forces `f=9G`. The I2 `c₀=2a` case gives `9|a(p+2s)`, contradicting `p≡3−2s (9)`;
  * II3: all cases, including `4a²d₀=λ∈{2,9}` being impossible.

  The bad-pair total `S^{1.53+o(1)}` is `o(S²/log²S)`. Correct. I found no missing distribution of s and G in any
  row.
* **Planting.** `q≡3 mod K` (allowed because `3∤K`) and `p≡−K (q)` give `D=3Gq=9G+3GλK | C`, `6G|C` and `H=1+3Gλ`.
  The planted solution's own chart periods are `II1: 4DV`, `II2: 4CH−1` and `II3: 4DFK`, all `≫T`, so they do not
  contradict `H_ES>T`. Toy replay at 5 parameter sets (G=17…97, the least valid s each, actual prime p up to
  `5.6·10¹⁴`) confirmed:
  * the classes and the CRT;
  * `6G|C` and `D|C`;
  * the exact identity `4/p=1/(CW)+1/(pCH)+1/(pCHW/D)`;
  * the old lift identities (1) at `y=6G` (`nm=4Gp+y²`, `nK=p+dy²`, `k<p`);
  * the Legendre product −1.

  These are toy sizes, far below the theorem's S. They do **not** check H_ES or old-minimum uniqueness.
* **Consistency with §6.** The §7 primes lie in a progression to a modulus of size about `e^{T}`. So they form a thin
  subset of §6's exceptional set, and there is no contradiction.

## 4. Required fixes (by location)

1. **§0 Result(§6) and the §6 Theorem.** The phrase "every such primitive transfer ending at K≍T" relies on the
   necessity half of §4, which is proved only for `T≤p^{.06}`. The §6 theorem allows `T≤P^{.1}`. Either restrict the
   transfer reading to `T≤P^{.06}`, or add one line showing that §4's size steps extend. They need `T⁸=o(p)`, which
   holds for `T≤P^{.1}`, but this is unwritten. The count of data (8) is fine as stated.
2. **§7, last sentence.** The II2 trigger `p≡−4FD² mod r` uses `rV=Hp+D`, i.e. `z=1`. Say "payment" means `z=1`, an
   actual Type II solution. Alternatively cite z78 §6, where every Type II solution has `p≡−4a²d mod 4acd−1`. Lifts with
   debt `z>1` are not ES solutions and are not covered.
3. **Downstream quotes.** Quote only the `481d3a3d9` (13) (§1). Optionally record in the WAVES line that the
   `0a10f7b67` threshold was corrected.
4. **Clarity (optional).**
   * §6 reuses v (once for `W/d₂`, also as the ★ variable and as §4's old v) and δ (from §1). Rename them.
   * Make `rw≤T²` explicit.
   * In §7, say the onset in S is ineffective and astronomically large, since it needs `S^{.002}>4`, divisor-bound
     `S^{o(1)}` margins and so on.
5. **§0 Review line.** "none" should be updated by the orchestrator to point to the reviews.

## 5. Coverage and what was not checked

Checked: the `0a10f7b67` §0 additions, F1–F4 sentence, §6 and §7 in full, and the `481d3a3d9` correction in full.

Not checked: §§1–5 beyond their use here; HINGE §2 (uniqueness of the old minimum `6G`); the ET chart table and square
obstruction (taken from z78 §6 and BLIND §2, which are already reviewed); and the asymptotics numerically (H_ES was not
computed at any §7-scale prime).

No proof claim, no service issue. No changes to the work, merges, posts or other agents.
