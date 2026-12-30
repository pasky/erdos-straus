# Hostile cross-lab review of z133 SKEW (Opus), at `44baded82`

Object: `notes/z133/SKEW.md` at `44baded82` (the only file in `64dabdfcc..44baded82`; no scripts or data in the lane).
Reviewer: Claude Opus (side agent z133-rskew). Author lab: Astra. Hostile, independent, unrefereed.

**Verdict: ACCEPT-WITH-FIXES.** All fixes concern form and scope; I found no mathematical error in §§1–4.
**Triage:** I agree with NULL (a partial lift, not a payment). §4 is BARRIER-SCOPED at most, as a one-line FRONTIER §6
item merged with INVERSE's line if anything. **STATUS delta: none.** No CLAIMED proof, nothing about ES itself.

## 1. What I checked, and how

### §1 — the transfer (hand-checked, all correct)
* (1): `4/p−1/x=k/(pGdv)` and `k=(v+dy²)/h` give (1). ✓ Shift identity: `hp+v=d(4Ghv−y²)`. ✓ `k|p+4Gu²`:
  `p+4Gd²y² ≡ 4Gd(v+dy²)=4Gdkh ≡ 0 (mod k)`. ✓
* (2) at `d=1`: `4hvD | m+y²` gives `G∈ℤ`, `D|G`, `h|v+y²` (since `m≡v mod h`), `k=4Gv−p`, `k≡3 (4)` from `p≡1 (4)`, and
  `0<k<p ⟺ v+y²<hp`. ✓ `(y,v)=1`: a common prime would divide `hp`, impossible since `(h,v)=1` and `v<p`. ✓ Also
  `(y,h)=1` (from `y²≡−v mod h`), so the payment test `y²|pGvh` reduces to `y²|G` for `y<p`. ✓
* Consistency with FORCE: the `d=1` lift is exactly FORCE (1) with `α=1`, `(a,b)=(h,v)` and the whole shift as m. Its sign
  `χ(m)=χ(v)=−1` agrees with FORCE's sign lemma. ✓

### §2 — the unconditional prices (hand-checked; the asymptotic lemmas cannot be replayed)
* §2.1 is LEAST §2's lemma restricted to test primes `s≡3 (4)`. Its proof goes through verbatim:
  * u is in `(1,√e)`, which is possible since `(1/4)/θ=√e` exactly.
  * The Burgess count, the Mertens loss `log u<1/2`, and every surviving negative n having a negative prime factor in
    `(P^κ,Y]`: this needs `χ_P(2)=1`. Both uses supply it (`ℓ≡1 (8)`, `p≡1 (8)`).
  * The `2^{−N}` class fraction via reciprocity (`(s/q)=(q/s)(−1)^{(q−1)/2}` for `s≡3 (4)`), and BT on dyads. ✓
* §2.2, all sign checks redone by hand:
  * `ℓ≡3 (4)`, `h=1`: `(−p/ℓ)=1` and `m≡0 (4)`. ✓
  * `ℓ≡5 (8)`, `h=2`: `−m≡1 (8)` and `(−2p/ℓ)=(−1)(−1)=1`. ✓
  * `ℓ≡1 (8)`, `h≡3 (4)`: `(−ℓ/h)=−(h/ℓ)=1` and `(−hp/ℓ)=1`. ✓
  * `ℓ≡1 (8)`, `h≡1 (4)`, `v=ℓs`: `m≡1+3≡0 (4)`, `(−ℓs/h)=(−1)(−1)=1`, and `(−hp/s)=(−1)(s/h)(s/p)=1` using `s<ℓ`. ✓
  * The size `hv≪ℓ^{1+κ(1+A)}≤ℓ^{1+θ/2}` in the small-h branch, and `≪ℓ^{1+θ+ε}` in the large-h branch. ✓
  * Bounded-ℓ fallback `h≡−ℓ (4)`, `(h/ℓ)=−(−1/ℓ)`: `(ℓ/h)=(h/ℓ)` because exactly one of h, ℓ is `3 mod 4`. That gives
    `(−ℓ/h)=(−hp/ℓ)=1`. ✓
  * `hv²≤(hv)²≪p^{(θ+ε)(2+2θ+2ε)}≈p^{0.35}=o(p)`. ✓
* §2.3: `q≡3 (4)`, `h=1`: `(−p/q)=1`. `q≡1 (4)`, `h=s`: `(−sp/q)=1` and `(−q/s)=−(s/q)=1`. ✓ The threshold `ℓ≤p^{.05}`
  falls back to §2.2 with `ℓ^{1.16}<p^θ`. ✓

### §3 — GRH, moving D (hand-checked)
* Local conditions:
  * `hp+ℓ≡−4 (32)` gives `−m=4u`, `u≡1 (8)`, a 2-adic square. It is consistent with `h≡−ℓ (4)` since `p≡1 (8)`.
  * `hp+ℓ≡−9 (27)` gives `−m/9≡1 (3)`. h is a unit there because `3∤ℓ`.
  * The other `r|D`: `−hp−ℓ` runs over all residues except `−ℓ` as h runs over units, which gives the `(r−3)/2` and
    `(r−1)/2` counts.
  * Hensel at `ℓ|D` and at the h-part, which are nonzero QRs. h is coprime to D, since h is a unit at every r in M and
    `h≠ℓ`.
* Character expansion:
  * `Σ|c_χ|²=δ` (Parseval) gives `Σ|c_χ|≤√(φ(M)δ)`. ✓
  * Every nonprincipal product character modulo Mℓ gets `O(√T log(MℓT))` under GRH with a smooth weight. Imprimitivity
    and prime powers are negligible.
  * `T≫(φ(M)/δ)log²` follows. ✓
* Per-prime cost:
  * `2(r−1)` when `r∥D`, and `2(r−1)²/(r−3)` otherwise.
  * `≤2r^{ord_r D}` (for r=5: 16≤50). ✓
  * The identity `(r−1)²/(r(r−3))=1+1/r+4/(r(r−3))` is verified. Its product over `r|D` is in fact `≪log log 3D`, so the
    stated `O(log 2D)` is true but loose.
* Range: Ankeny gives `ℓ≪log²p`, so `17hℓ²D²≤D^{3+o(1)}(log p)^{O(1)}=o(p)` for `D≤p^{1/3−ε}`. ✓
* Consistency with FORCE (Dickson: no price `≤Jℓ` at fixed J, large ℓ, then p→∞): §3's `hℓ≪ℓlog²ℓ` and §2.2's
  `ℓ≡1 (8)` branch are the only places where the price exceeds `O(ℓ)`. FORCE's construction forces `ℓ≡1 (8)`. No
  contradiction, so the Screen paragraph's comparison is accurate.

### §4 — exact reversed gcd (hand-checked, plus a brute force)
* (4):
  * `20x=6Q(m+a)`, so `6Q|x ⟺ 20|m+a ⟺ a≡9 (20)`.
  * `a≡4 (5)` and a odd from `k≡3 (4)`, using `6Q≡2 (4)`.
  * `a<m ⟺ k<p`, and the converse. ✓
* `v≥k−6Q≥(24Q+1)/5`, with equality iff `h=1,a=9`, which is INVERSE §1's first test (`V₀=(24Q+1)/5`, `V₀|G`). ✓
* Necessity: `m+a≥20v≥4(6Qa+1)−120Q` is increasing in a, which gives `m+9≥96Q+4`. ✓
* B-lemma:
  * `B|d` gives `B|5v−h`.
  * At debt one, `h=5v` forces `d=v(5k−1)` and `5p+1=(5k−1)(20Gv²−1)`, whose second factor is `≡4 (5)` and `≥19`.
    That is a contradiction. ✓
  * `B|v` gives `B|h−5dy²` at **every** debt. The zero case forces `y=1` via `(h,y)=1`, which holds because
    `(y,v)=1`. Then `5p+1=(5k−1)(20Gd²−1)`, again a contradiction. ✓
  * Hence `5y²≥ℓ+h` for `v=ℓ|5p+1`, `h<ℓ`, `d=1`. ✓
* 2521: `5·2521+1=6·11·191`, both factors `11 (20)` and `1 (5)`. `m+9=200<1060`; the swapped split fails as well. ✓
* F1: `(p/Q)=(−5/Q)=−1` as a Jacobi symbol for `Q≡11 (20)`. ✓

## 2. Independent replay
I used scratch `/tmp/skewrev.vnPjWI` with uv, sympy, `ulimit -v 2000000` and one process each.

**`replay.py`** (sha256 `dcbe46fc…`): at all 4,519 primes `p<2·10⁶` in the six Mordell classes it runs two checks.
* It builds §2.2's lift. For `ℓ≡1 (8)` it uses the least negative prime h at ℓ and the least `s≡3 (4)` with
  `(s/h)=−1`, and asserts `s<ℓ`, which held throughout.
* It builds §3's lift for D in {1,2,3,4,6,8,9,12,25,27,35,49,60,105,121,210}, taking the least admissible prime h under
  the mod-32, mod-27, `(h/ℓ)` and per-r conditions. These are 470 instances; the rest fall outside `17hℓ²D²<p`, which is
  only asymptotic.

In every case it asserts the following, with exact rationals: least y exists, `v+y²<hp`, `(y,v)=(h,v)=1`, `k=4Gv−p≡3 (4)`,
`D|G`, identity (1), `y≤4hvD` and `k≤17hv²D²`. **No failures.** The largest `h/D` seen was 577. That is consistent with the
constant `(16·18)²`-type loss at small scale and is not a check of the asymptotic exponent.

**`s4.py`** (sha256 `0cd451fc…`) covers p in the Mordell classes below `3·10⁶`, with all 697 residual splits at 308 primes.
* **Exact-gcd test.** It enumerates **directly** every debt-one Type II at `d=6Q` from first principles: every `k≡3 (4)`
  with `6Q|(p+k)/4`, every divisor v, and `k|v+6Q`, without using (4).
  * There are 12 payments, all at `Q=11`.
  * Each satisfies (4) and the identity. There were 0 violations of `hv≥(24Q+1)/5` and 0 payments where
    `m+9<96Q+4`.
  * The bound is **attained** (`hv=53`) at p = 265729, 559561, 1245169 and 1748881. Elsewhere the minimum is larger
    (up to 298424).
  * There is none at 2521.
* **B-lemma test.** At the first 40 residual primes it checked 54,031 general Type II lifts with `k<6000`, `y<25` and all
  `(G,d,v)`, against every `B|5p+1`. There were **0** violations.

**Not checked:**
* the Burgess, BT, Linnik and GRH asymptotics and effective thresholds (by hand only);
* whether the GRH explicit-formula constant is uniform as stated (standard; accepted);
* the INVERSE note itself beyond §1–§2's statement of the residual and the first test;
* priority.

## 3. Required fixes (all minor; form and scope)
1. **§0 and §4, the dangling link.** `[INVERSE](INVERSE.md)` does not exist at `44baded82`. It lives on the sibling
   branch `side-agent/z133-inverse` (`9c724ee52`), which is not an ancestor. Either land INVERSE first, or pin the commit.
   Also restate the residual hypotheses in §4 so that SKEW stands alone: `5p+1=6Qm`, `Q,m≡11 (20)`, all primes of Qm
   `≡1 (5)`. Note too that INVERSE §1 restricts to `p≡1,121,361 mod 840`. §4's algebra is valid in all six classes, as
   the brute force confirms.
2. **§4, scope of "Thus `max(h,5v)≥B`".** Add "at debt one" and "`B>1`". For general debt, `h=5v` only gives
   `5p+1=d'(20Gv²−y²)` with `d=vd'`, and that need not be forbidden. By contrast, the `B|v` conclusion
   `max(h,5dy²)≥B` holds at every debt; say so.
3. **§0 Result, "hard prime".** This is undefined in the note; say "p in the six Mordell classes". §2 uses only
   `p≡1 (8)`, while §3 also needs `3∤ℓ`.
4. **§0 Label, §2.**
   * Add quadratic reciprocity.
   * Name Burgess–Vinogradov for `ℓ≤p^{θ+ε}`.
   * Drop "effective" before Linnik: no effectivity is claimed, and ordinary Linnik suffices.
   * Note that §2.1 is a variant of z127 LEAST §2 (test primes restricted to `3 mod 4`).
5. **§0 Result, "a cost depending on its radical".** The bound is `min(D, rad(D)log 2D)·2^{ω(D)}·log²(2ℓD)`, so it depends
   on D, not only on its radical. Say "up to `log 2D`, on `rad(D)·2^{ω(D)}`". Optionally record `log log 3D` in place of
   `log 2D`.
6. **§4, last sentence of the B-paragraph.** "This explains why short-price square roots need not be short enough to pay
   the old three" is an Assessment. Label it, or state it precisely: `y≥√((ℓ+h)/5)` while payment needs `y²|G`.
7. **Review line.** Point to this file. Optionally add §4's sharpness data, since equality is attained at 265729 and
   three other primes below `3·10⁶`.

## 4. Debate and challenges
* **Is §3 worth anything?** It is a lift with debt `y≍hℓD` and credit divisible by D, not a payment. Because the period
  `4hvD` gives `y` up to `4hvD>D`, the note correctly says that no strict decrease follows. The value is a pointwise
  **upper** price matching FORCE's conditional **lower** obstruction up to `log²ℓ`. That is a clean bracket, and the note
  could state it explicitly as "the `O(ℓ)` vs `ℓlog²ℓ` gap is open" (Assessment).
* **Is §4 a barrier?** Only for the exact gcd `6Q` at debt one. The note itself disclaims gcd changes and INVERSE's
  `3a,b` test. It is accurate as BARRIER-SCOPED, and the necessity `m≥96Q−5` is a convenient falsifier.
* **Falsifiers present and sound:** F1 (Jacobi signs), F3 (primality), F4 (2521) and the §2.2 `s<ℓ` requirement. I found
  no overclaim relative to the labels.
