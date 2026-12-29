# REVIEW_EIGHTH_OPUSI — hostile cross-lab review of EIGHTH §5 at `aaa59e166`

Reviewer: Claude Opus (side agent z132-reighthi), independent of the Astra author. Object: `notes/z132/EIGHTH.md` at
`aaa59e166`, **§0 (the §5 Result/Label/Triage lines) and §5 only**. §§1–4 were not reviewed (as instructed); §1 was only
read as the template that §5 generalises. Context read: FORCE §0–§1 (`aaa59e166`, which contains FORCE `7d47cfee1`),
ISLAND §0–§2 (conventions (1), split criterion).

**Verdict: ACCEPT-WITH-FIXES.** The §5 theorem is correct as stated. I rederived every step and checked every identity
symbolically. An exhaustive replay found no counterexample to any intermediate claim. The fixes concern §0 wording, which
can read as an unconditional no-go at full credit, and three small justification gaps. No CLAIMED proof of ES and no
major flaw.

Triage: **BARRIER-SCOPED** (agree). STATUS delta: none (agree). The natural home is one FRONTIER §6 line, merged with the
ISLAND/EIGHTH §1 retention lines (same root cause: retaining one denominator).

## 1. Line-by-line check of §5

**Setup (8).** ISLAND (1) Type II (`α=1`, `F=G`, `a=d`, `z=y`, `c=h`) gives `kh=v+dY` and
`4/p=1/x+1/(pGdh)+Y/(pGvh)`. Checked: `k/(px)=(v+dY)/(pGdvh)`. The shift-price identity `hp+v=(4hGv−Y)d` follows from
`4hx=h(p+k)`. It matches FORCE §1 with `a=h`, `b=v` (`α=1` in II), so "price `hv`, not `Gu`" is consistent with FORCE
`7d47cfee1`. Implicit: `k≡3 mod 4` forces `p≡1 mod 4`, although §5 says "any large prime" (fix F4).

**Reduction.** All checked:
* `(y,h)|v` and `(y,v)=1` give `(y,h)=1`.
* `p∤n` holds because `nv=hp+dY` and `0<dY<hp`, with `y<p` since `h<p`.
* `gcd(n,C)=1`. If `p∤rt`, then `r+t≤C+1<4C−1`. This holds for all `C≥1`, so the remark "C grows" is unnecessary
  (fix F5).
* `R′=Cr/t` divides `C²`, and `n|p+4R′` because `t` is a unit mod `n`. `k′≡3 mod 4` because `n≡3 mod 4`.
* `C(pt+r)/(tn)=(Cp+R′)/n=Ck′−R′=(p+k′)/4`.
* `R′=R` would force the third denominator to be the old one, `pGvh/Y`, which is non-integral. The note's route via
  `Y|h²G` is also valid.

The split criterion is the standard one: with `g=(a,b)`, `ngr′t′=N(r′+t′)` and `(n,N)=1` give `n|r′+t′`. Correct.

**Larger R′.** `hr−dYt=in` holds because `hp≡−dY (mod n)`. `i>0` is equivalent to `R′>R`. Multiplying by `f=C/r` gives
`(h−4if)C=f(dYt−i)` (checked). `ifn<hC` gives `if<h`. Also, `h−4if≥0` because `h−4if>−if/C>−1`. `h=4if` would give
`h=4dYtf`, hence `y|h`, a contradiction. `d|if` holds. The count is `h^{1+o(1)}` choices of `(i,f,t,d)`, times
`√(hP)` choices of `y`, and these data fix `C`, `G` and `p`. Summed over the pairs this gives `√P Z^{5/2}`. Correct.

**Smaller R′.**
* `A=(R−R′)/n` is integral. `M=dY−4hA` and `R′=GdM+A` are correct.
* `B` is integral because `M≡−4hR′ (mod d)`, so `M·C²/R′≡−4hC²≡0 (mod d)`.
* `M|d(h²G−B)` holds because `d(h²G−B)=MC²/R′`.

All of `hGJ=B(dY−M)`, `J(hGL−YB)=(2MB)²`, `(h²G−B)J=4dMB²`, `J=4h²A²/R′` and `h(dY−M)=J+4dMB` were verified
**symbolically** (sympy, free `G,d,h,Y,A`, all differences equal 0). From these:
* `J|4d²B²` follows via `qJ=4d²B²` with `d(h²G−B)=Mq`.
* `J|[h(dY−M)]²` follows from `J|(2MB)²`.
* `J>0`, then `L>0`.

**Counts (10).**
1. Fixing `d,M,y`, `J` is a divisor of `[h(dY−M)]²`; then `B=(hdY−hM−J)/(4dM)`, `G` and `p` follow. Correct.
2. `J=hdY−(4b+h)M`, which gives the congruence. The claim `(q,hdJ)=1` is true but **not proved** in the note (fix F3).
   * `r|q` and `r|d` imply `r|h`.
   * `r|q` and `r|J` imply `r|4b²`, so `r|b`, so `r|h`.

   So there are at most `2^{ω(q)+1}` roots of `y²≡J/(hd) (mod q)`. The b count per `s` should read `O(DK/s+1)`; this is
   harmless because there are only `P^{o(1)}` values of `s` (fix F3). The Rankin step is needed and correct: the naive
   bound `(log X)^{ω(2h)}` would give `P^{≈.06}` at `h≈P^{.06}`, whereas the sum of `j^{−η}` over `j≤ω`, with
   `ω≪log P/loglog P`, is `o(log P)`. The `DK<h` fallback, `hR₀≤h^{3/2}√P`, is correct.
3. `Y<4hGv` follows from `m>0`; this should be stated (fix F3). It gives `J<BdY<4vBd` and so
   `L≪vK+hH/D` (plus 1, negligible). Recovery from `hY−L=4MB`, `J|(2MB)²` and `d=(J+hM)/L` is correct.

**Combination.**
* For `D≤R₀`: `√(D²HKR₀)≤√h·DR₀^{3/2}` and `DR₀^{3/2}=(DR₀²)^{5/6}(D/R₀)^{1/6}`.
* For `D≥R₀`: `R₀√(vDHK)≤√(hv)√D R₀²` and `√D R₀²=(DR₀²)^{5/6}(R₀/D)^{1/3}`.
* `hHR₀/D≤hH≪h²R₀²` (using `K≥1`), and `R₀³≪hP`.

Summing over the `≪Z log Z` pairs gives `Z^{7/3}P^{5/6}`, `Z^{11/3}P^{2/3}` and `Z^{5/2}√P`. **(9) is correct.** At
`Z=P^{.06}` the exponents are `.9733=73/75`, `.8867` and `.65`. Remark: the method works for any `Z≤P^θ` with
`θ<1/14`; `.06` is a choice, not sharp.

## 2. Independent replays (scratch `mktemp -d`, uv, `ulimit -v 2000000`, each run under 90 s)

* `sym.py`: the six identities above, all 0.
* `bf.py`, exhaustive. All primes `p≡1 mod 4` in `[1000,20000]` (1045 primes), all unpaid Type II starts with `hv≤6`,
  `y>1`, `(y,v)=1`, `0<k<p` (224,095 starts), and all retention solutions via the split criterion (8,137). Each solution
  was verified as an exact ES identity with `x′=(p+k′)/4`. `R′≠R` held always. In every `R′<R`, `M>0` instance (566), the
  assertions on `B` integrality, `L,J>0`, both (2a)-type divisibilities and `J(hGL−YB)=(2MB)²` passed. A second run
  (`p<4000`, `hv≤20`, 258 primes, 619 exceptional solutions) also passed. **No `R′>R` solution occurred in either run**,
  so the larger-R′ algebra was hand-checked only.
* 7,571 of the 8,137 solutions have `hk′≤v`. So at `v≥3h` the allowed payments are plentiful: for partial credit §5
  confines payments to small `k′`; it does not forbid them.
* **The exceptional set is genuinely populated, including full credit.** Example: `p=18917`, `h=v=1`, `d=18`, `y=29`,
  `G=473` (`m=1051`, `md=p+1`, `k=15139≡3 (4)`, `841∤473`):

      4/18917 = 1/4730 + 1/161059338 + 1/36604395,   pC=161059338,  k′=3>v/h.

* `samp.py`, 300 random primes per dyad at `hv=1`: the exceptional fraction is 9, 7 and 5 out of 300 at `P=10⁴`, `10⁵`
  and `10⁶`. At `hv≤6`, 100 primes per dyad: 37%, 17% and 10%. Both decay, consistent with (9) (`P^{−1/6}` per fixed
  `Z`). Neither is a test of the asymptotics: `P^{73/75}` exceeds `π(2P)` throughout this range.

Not checked: §§1–4; the ISLAND/FORCE notes beyond the conventions used; any `R′>R` instance numerically; dyads above
`2·10⁶`; uniformity constants of the `P^{o(1)}` factors beyond the hand argument.

## 3. Scope versus FORCE and "payment"

* §5 is about **completions of a given start**: ES solutions containing the start's second denominator `pC`. It says
  nothing about whether starts at price `≤Z` exist, which is FORCE's subject.
* Its price range `P^{.06}` is far beyond FORCE's `Jℓ=o(log p)`. Its conclusion holds only outside an exceptional set of
  size at most `P^{73/75}`.
* FORCE's Dickson primes have density zero, so no inference either way is possible. §5 already says (9) "says nothing
  about … any specified thin family". No conflict.
* §0's "not Type I, other denominators, general credit transfers" is accurate. "Self-contained" is slightly overstated:
  §5 imports ISLAND (1) and the ISLAND §2 split criterion, and the FORCE §1 price.

## 4. Required fixes

* **F1 (§0, Result §5).** "In particular none exists at full credit, irrespective of the residue branch or debt size"
  must carry the exceptional-set qualifier explicitly, e.g. "outside the same exceptional set".
  * Add a falsifier/witness sentence that exceptions exist even at full credit (`p=18917` above).
  * State that at accessible `P` the bound has no numerical content.
* **F2 (§0 and Theorem).** Say that for `v≥3h` the theorem **confines** retention payments to `k′≤v/h`, and that such
  payments do occur. Without this, "must already involve" reads like a no-go.
* **F3 (§5, counts 2 and 3).**
  * Add the one-line proof of `(q,hdJ)=1`.
  * Write `O(DK/s+1)`.
  * State that `Y<4hGv` comes from `m>0`.
* **F4 (§5, setup).** Note that `k≡3 mod 4` forces `p≡1 mod 4`.
* **F5 (§5, reduction).** Drop "C grows since C=hx/v"; `C≥1` suffices.
* **F6 (Label/Scope).**
  * Pin the ISLAND and FORCE commits that §5 uses.
  * Replace "self-contained" with "using ISLAND (1)/§2 and FORCE §1 conventions".
  * Update the `Review:` line.
* Optional: note that the method gives power saving for every `θ<1/14`.
