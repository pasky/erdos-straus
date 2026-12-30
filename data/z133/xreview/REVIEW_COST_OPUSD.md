# REVIEW_COST_OPUSD — hostile cross-lab review of `notes/z133/COST.md` §§0, 7–8 at `6d0b1c0ce`

Reviewer: Claude Opus (Pi side agent z133-rcostd); the author is Astra, so this is a cross-lab review. Object:
`git show 6d0b1c0ce:notes/z133/COST.md` and `git diff c5d2d20ce..6d0b1c0ce` (commits `0c2cb4edc`, `6d0b1c0ce`). The diff
touches only the note: §0 Result and a new §§7–8 label, plus new §§7–8 (+89/−1). There are no lane scripts or data.
Context read: [CHARGE](../../../notes/z129/CHARGE.md) §§1–4 and [SHOULDER](../../../notes/z132/SHOULDER.md) §§0–1. §§1–6 are
unchanged since `c5d2d20ce` and were reviewed in [A](REVIEW_COST_OPUS.md), [B](REVIEW_COST_OPUSB.md) and
[C](REVIEW_COST_OPUSC.md). I read only their headers, to stay independent.

**Verdict: ACCEPT-WITH-FIXES** for §§7–8. I found no mathematical error. Every identity, inequality and exponent
threshold I checked holds. The required fixes concern form and scope: §0 overstates (12) as a "lock" and is silent on §8 and
on how weak the saving is. **No CLAIMED proof of ES. No major flaw.** Triage NULL is correct; STATUS delta none is correct.

## 1. The exception lemma (9)–(10): checked line by line

* **Set-up.** `R=gU²=g D²W²=(gD)·D·W²=QDW²` ✓. `t≡−1 mod 4Q`: since `gD|x`, `4Q|p+k`, so `k≡−p`. Then
  `−pt≡p+4R≡p mod 4Q`, and `(p,4Q)=1` because `Q|x<p` ✓. Hence `t=4Qs−1`, `s≥1` ✓.
* **Congruences.** `p≡4x≡−4R mod k`, so `x≡−R` (k odd) ✓. `(k,x)=1` because `4x=p+k`, `k<p` ✓. II gives `k|4Fa(v+az²)`,
  hence `k|v+az²` ✓. I times v gives `v+4xaz²≡v−4Raz²` ✓.
* **`v≥k/2`.** Here `Fa≤2x/k` and `4Fa²z²≤16x²W²/k²`. The first inequality of (9) kills I. In II,
  `k|4(Fu²−R)` with `|4(Fu²−R)|<k` ✓. The sum form of (9a) is exactly what is needed.
* **II, `v<k/2`.** `az²≥k/2` gives `a≥k/(2W²)`, and `Fv²≤(x/a)²` ✓. Multiplying by Fv gives `Fv²+xz²≡Fv²−Rz²` ✓; then
  (9b) forces equality. g squarefree makes the squarefree part of F equal to g, so `F=gb²`, `bv=Uz`, `x/g=b·a·U·z`, and
  `U|x/g` contradicts `W>1` ✓.
* **I, `v<k/2`.** j is an integer and `j≥0`; `j=0` gives `gU²|x` and so `U|x/g` ✓. m is an integer: multiply by Fv and use
  `x≡−R` ✓. (9c) gives `4R²z²<k/2≤mk/2`, hence `Fv²≥k/2` and `mk≤2Fv²` ✓. `jFvk=4Rxz²−Fv²` and
  `4x=k(t+1)−4R` give `jFv=(t+1)Rz²−m` ✓. `nm≤2(jFv)²/k≤2(t+1)²R²W⁴/k≤E` ✓.
* **(10).** `nk=Fj(4Raz²−v)≡−Fjv≡m mod R` ✓. Multiplying by t with `kt≡p mod R` gives `R|np−tm` ✓. `k≡−p mod Q` gives
  `Q|np+m` ✓. The first relation drops SHOULDER's extra factor s (`W²|s(pFr²−ts)` there, with `s=m`, `Fr²=n`). This is a
  real, if small, simplification.
* **Count.** At most `E(1+log E)` pairs, then `τ(np+m)` choices of Q, S choices of s, and `τ(|np−tm|)` choices of R. k
  then follows. Nonvanishing: `np=tm` would need `p|tm`, but `m≤E<p`, and `2(t+1)²<pk/(R²W⁴)≤p²` gives `t<p` ✓.
  All integers are `<p²`, so the divisor bound is uniform ✓.

## 2. (11), the example and the compatibility detail

* **Units.** `(Fv,W)=1` from `(x,W)=1`. `(k,W)=1` because a common prime would divide p. `jk≡−v` and `mk≡Fv² mod W` ✓.
  Dividing out `(n,m)` keeps `W²|n′p−tm′` ✓. `n′p−tm′≠0` by the same argument as in the lemma; **the note should say so**
  (fix 5).
* **Spacing.** For two reduced pairs at the same t, `r²|n_ip−tm_i` gives `r²|p(n₁m₂−n₂m₁)`; `r<p` ✓. Distinct fractions are
  then `≥r²/(4B²)` apart in an interval of length `<2A/B`, which gives `≤1+8AB/r²` ✓. Summing over `O(log²E)` dyads and
  `t≤T`, then applying the divisor bound for W, yields (11) ✓. At `r=1` this recovers SHOULDER §1 exactly.
* **Example.** At `r≍p^{4α−1/2}` we get `Y⁸/(pr²)≍1` ✓. `r≤Y` iff `α≤1/6`, and `r≥1` iff `α≥1/8`, so the example is valid
  on `[1/8,1/6)`. The stated `1/7<α` is merely conservative. The multiples of r in `(Y/2,Y]` number `≍p^{1/2−3α}`, which
  is a positive power ✓. The displayed `p^{1/2−3α+o(1)}` should be read as `p^{1/2−3α−o(1)}` (lower bound).
* **Compatibility detail.** `t≡3 mod 8` makes `(t+1)/4` odd ✓, and the sign and class 8 give density 1/8 ✓. At `l=3` the
  factor is `1−1/2` ✓. The sum `∑_{l≤L²}1/(l−1)=O(log w)` ✓, and the survival product is `≫1/log(L²)≍1/w` ✓. There are
  `≤(L²)^{O(w)}=exp(O(w²))` terms. Each GRH error is `√Z L²`, and `exp(O(w²))√Z L²≪Z/w` at `Z=exp(w³)` ✓. Truncating at
  odd order gives a lower bound, and the omitted term `(C log w)^j/j!` with `j≍200w` is `L^{−ω(1)}` ✓. Large primes of r
  cost `O(w³Z/L)`, which is small against `Z/w` ✓. From `x=k(t+1)/4−W²` we get `(x,W)=1` once W is a unit at the primes of
  `(t+1)/4`, given `(k,W)=1` ✓. `k≡3 mod 4` follows from `t≡3`, `p≡1 mod 4` ✓. The phrase "not necessarily in the smaller
  band" is undefined (fix 6).

## 3. (12): density one below 1/6. Exponent bookkeeping checked

* `E≤2(T+1)²·T·Y⁸/p≪T³Y⁸/p` because `k≥p/t` ✓. The dyad count is `≤L²`; together with the divisor bound for integers
  `<p²` this gives `≤exp(CL/w)`. Then `exp(CL/w)T^C(1+Y⁸/(pr²))` ✓.
* **η.** `p^η=exp(10(C+1)L/w)(MT)^{10(C+1)}`. The first term divided by `ηY/M` is at most
  `w·exp(−(9C+10)L/w)·T^{−9C−10}·M^{−10C−9}→0` ✓.
* **Sieve.** The primes in `(p^η,p^δ]` exceed `M^{10(C+1)}>M`, so the local densities are exactly `1/l` even in a
  non-coprime class ✓. The level is `D=Y^{1/2}`, and `s=α/(2δ)>5` because `δ<α/10` ✓. The upper-bound sieve gives
  `(Y/M)V(F(s)+o(1))` with `V≍η/δ` (Mertens), plus remainder `≤Y^{1/2}` ✓. The bound is `O_α(ηY/M)` since δ depends on α ✓.
* **Factorization.** `W=lr` with `W∈(ηY,Y]` and `l∈(p^η,p^δ]` gives `r∈[ηY/p^δ,Y/p^η]` ✓. `r≥1` uses `δ<α` ✓.
  `∑_r(1+Y⁸/(pr²))≤Y/p^η+2Y⁷p^δ/(ηp)` ✓. The second term divided by `ηY/M` is `p^{6α+δ−1+o(1)}→0` because `δ<1−6α` ✓.
  Overcounting W across l is harmless (union bound) ✓.
* **Total.** `O_α((Y/M)(1/w+log(MT)/L))` ✓. The threshold 1/6 is natural here. It is forced by (9c) (`W⁶<p`) and again
  by the `6α+δ<1` term, so the method cannot be pushed past 1/6 without a new idea at the `8R²W²<k` step.
* **What (12) is.** (12) bounds failures of an *implication*: if the opening is integral, direct and coprime, then it is
  locked. The saving is `1/log log p` (or `log(MT)/log p`), with no power saving. It does not supply openings in the class
  except through the separate t construction. The body says this correctly; §0 does not (fix 1).

## 4. §8 (13): checked line by line, supplies at sketch level

* **Identities.** `t=4Q−1`, so `p+4Qb²≡p+b²≡0 mod t` ✓. `4x₁t=p(t+1)+4Qb²=4Q(p+b²)`, so `x₁=QV` with `tV=p+b²` ✓, and
  `(b,V)=1` ✓. Then `R=Qb²` with `g=Q` squarefree, `g|x₁`, `D=(b,V)=1`, `W=b`, `s=1` ✓. `t∈(16X,32X)` gives
  `Q∈(4X,8X+1/4)⊂(4X,9X)` and `Q>4X>2b` ✓.
* **(9) at k₁.** `k₁≍p/X`, `x₁/k₁≍X`, `R≍X³`. Then (9a) needs `X⁵≪p`, (9b) `X⁷≪p`, (9c) `X⁹≪p`, and (9d) gives
  `E≍X¹³/p<p` ✓. The breaks number `X¹³p^{−1+o(1)}`, a power saving against `X^{1−o(1)}` iff `12α<1` ✓.
* **Comparison with CHARGE.** CHARGE (2) needs `x²R²W⁴/k²≍X¹²<k≍p/X`, i.e. `α<1/13` ✓, so "1/13→1/12" is correct.
  A break datum `(k,t,R)` determines Q and then b ✓.
* **k₀.** `x₀=k₀(l+1)/4−Q²`. Together with `Q≢0` at the primes of `(l+1)/4` (odd because `l≡3 mod 8`), `(k₀,Q)=1` and
  `Q≢0 mod l`, this gives `D=1` ✓. CHARGE (2) needs `L^{24}Q⁸=o(p)` ✓. The class modulo M is a unit class: at 3, `Q=2` is
  available ✓.
* **Supply.** `P=exp(O(w³))=p^{o(1)}`. The relative error per class modulo P is `φ(P)(X/P)^{−1/2}L^{O(1)}=p^{−α/2+o(1)}` ✓.
  The sign `(q/p)` stays independent of the class modulo MP because `p∤MP` ✓.
  * **Squarefree sieve.** `r²|Q` iff q lies in one class modulo r², which costs `1/φ(r²)`. The sum is `≤1/2` ✓. Primes of
    MP and q itself never divide Q ✓. The tail is `O(Xp^{−α/10}+√X)` ✓.
  * **Fourier.** The CRT root coefficients have the form `(unit)·q^{−1}/t_i` ✓. Over the units, `E cos²=1/2−1/(2(t_i−1))`
    by the Ramanujan sum, so the mean absolute cosine is `≤1/√2` ✓. Markov, a constant Erdős–Turán cutoff and the
    normalized length `X/t∈(1/32,1/16)` complete the step ✓. Intersecting with the squarefree survivors (≥1/2) is
    legitimate ✓. Each b has `τ(p+b²)` values of t, so there are `X^{1−o(1)}` distinct b ✓.
* **Drop ratio (fix 2).** "Strict drop" here means a **bounded** ratio `2<Q/b<9`. CHARGE §4 has an `exp(cL/w)` drop at
  exponent .05. §8 is therefore not an improvement of CHARGE §4's drop; it trades drop size for scale. The method would
  allow `Q/b≍K` at cost `K⁵` in E, i.e. a subpower drop. The note's "methodological" caveat is right, but the bounded ratio
  should be stated explicitly.

## 5. Toy replays (pure Python, one process, `ulimit -v 2000000`, scratch `/tmp/rcostd.7I0gc9`)

* **T1 (identities, without size conditions).** 1,973 random Type II locks:
  * parameters: `p∈[10⁴,10⁶]` prime ≡1 mod 4, `t<400`, `t≡3 mod 4`, g in a fixed list of small squarefree numbers
    (`g|x` checked), `U<700`, `1<W≤60`;
  * `t≡−1 mod 4Q` held at all 1,973 locks;
  * no II lift with `Fu²=R` had debt `<W`;
  * the competitors were 1,536 Type I lifts with `v<k/2` and `z≤W`. All of them satisfy `j>0`, `jFv=(t+1)Rz²−m`,
    `nk≡m mod R`, `R|np−tm` and `Q|np+m`;
  * the (11) unit claim (`(n,W)=(m,W)=1` when `g=D=1`) held in 228 cases;
  * 0 failures in total. The inequality branch ran only where `8R²W²<k`, which was rare in this regime.
* **T2 (explicit §8 instances).** 6 instances at `p∈[10¹⁵,4·10¹⁵]`, `X=8`, `l∈{11,19,59}`, among them
  `(Q,b,t)=(51,11,203=7·29)`. The first three inequalities of (9) hold, and `E` is between `2.2·10³` and `4.8·10⁴`. For
  each instance I brute-forced every lift of both types with debt `≤W` (all `F|x`, `a|x/F`, `z≤W`, `(z,v)=1`). In every
  case the unique minimizer was `(debt,credit)=(Q,1)` at k₀ and `(b,Q)` at k₁, both Type II. These toys are outside the
  asymptotic regime: `E>1`, so the lemma itself does not guarantee the outcome.
* **Hand checks** cover everything else: all exponents, and the η and sieve bookkeeping.

**Not checked:** the GRH prime-character inputs and the linear-sieve constants (used as black boxes), §§1–6 (unchanged; see
reviews A–C), priority or literature, any asymptotic-regime numerics. I also did not check whether §7 has a use at the
levels of §1: the note itself says it does not.

## 6. Required fixes (by location)

1. **§0 Result.** Replace "a density-one lock through every fixed exponent below 1/6" with "the lock implication fails for
   only `O((Y/M)(1/log log p+log(MT)/log p))` W in any subpower class (a density-one implication with no power saving;
   no supply of openings in the class)". Add §8: "and a bounded-ratio (`2<Q/b<9`) drop between two unrestricted locks for
   every `α<1/12` (CHARGE's direct size test: 1/13)".
2. **§0 Scope.** It still describes only §§1–6. Add a §§7–8 clause: fixed p; partial lifts; unpaid; no terminal divisor;
   the §8 drop ratio is bounded and does not improve CHARGE §4's drop; asymptotic only.
3. **§8 first paragraph.** State the ratio bound explicitly next to "single drop, with `Q>2b`".
4. **§7 example.** "`1/7<α<1/6`": the argument is valid for `1/8≤α<1/6`; keep 1/7 if that is intended, but say why.
   Write `p^{1/2−3α−o(1)}` for the lower bound.
5. **§7 proof of (11).** Add one clause: for the reduced pair, `n′p−tm′≠0` by the lemma's argument (`m′<p`, `t<p`), so the
   divisor bound applies.
6. **§7 compatibility detail.** Define or drop "not necessarily in the smaller band" (presumably the polylogarithmic t of
   SCALE §3).
7. **§0 Review.** Record this review and the others on §§7–8 once they land.

Optional: §7 could remark that 1/6 is forced twice, by (9c) and by the `6α+δ<1` term, as a FRONTIER-style one-liner for
the lock-range barrier.

## 7. Triage

NULL (partial descent) is correct: the result extends lock ranges for unpaid minima at fixed p and makes no ES statement.
The extension is from SHOULDER's power-saving 1/7 to density one below 1/6, and from 1/13 to 1/12 for the CHARGE-type
drop. STATUS delta none is correct. A WAVES line should give both ranges with their exact strength: `1/log log p` saving
for (12), bounded drop ratio for (13). No FRONTIER change is needed beyond an optional §6 one-liner on the 1/6 wall at
`8R²W²<k`.
