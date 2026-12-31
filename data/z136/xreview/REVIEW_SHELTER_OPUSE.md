# REVIEW_SHELTER_OPUSE — hostile cross-lab review (Opus) of z136 SHELTER §4 full-scale sharpness at `b4e0aef79`

Scope of this review: only the delta `412529fb1..b4e0aef79` of `notes/z136/SHELTER.md` (the only lane file changed; no
SHELTER scripts or data exist in `fe0055107..b4e0aef79`): the rewritten §4 **Sharpness** paragraph, the new
**Full scale by using both squares** paragraph, the (3)→(S) renaming, and the §0 Result/Label/Triage wording.
Not reviewed: §§1–3 (BP input, Jacobi argument, counting), the *upper* bound (S) itself and its proof, §5, BP.

**Verdict: ACCEPT-WITH-FIXES** (fixes are wording/scope; no mathematical error found). No CLAIMED proof involved.
Triage agreed: context for the conditional THROAT upper-side RECORD candidate; no separate STATUS row.

## 1. Line-by-line check of the construction

Setting: `n=p≡1 (8)` prime, `m=4`, `H=2p`, prime `l≡3 (8)` with `(p/l)=−1`, `H^δ≤Y≤H`, `D=√(Y/l)/2`,
prime `s∈(D/2,D]`, `r∈(D/4,D/2]`, `r≡0 (4)`, `r²≡−p (l)` (one fixed root class), `gcd(r,oddpart(p+ls²))=1`, `s∤p+r²`.

* Solubility of `r²≡−p (l)`: `(−p/l)=(−1/l)(p/l)=(−1)(−1)=1` since `l≡3 (4)`. ✓
* `R=r²+ls² ≤ D²/4 + lD² = (Y/4)(1+1/(4l))`; with `Y≤2p`, `l≥3`: `R≤(13/24)p<p`. ✓ Hence `p<4X=p+R<2p=H`,
  so (m,X) is admissible and `p∤4X`, giving `b=p`, whose only representation `p=b₀^1` has `b₀≡1 (4)`. ✓
* Parity: `r²≡0 (16)`, `s` odd prime so `s²≡1 (8)`; `p+r²+ls²≡1+0+3=4 (8)`, so X is an odd integer. ✓
* `l|X`: `p+r²+ls²≡p+r²≡0 (l)`, 4 invertible mod l. ✓
* Identity `4/p−1/X=(4X−p)/(pX)=R/(pX)=r²/(pX)+s²/(pX/l)`. ✓
* Reducedness: r even, pX odd; `l∤r` (else `l|p`); `r<p`; an odd prime of r dividing X divides
  `4X−r²=p+ls²`, excluded by the gcd veto. For s: `s≠l` (s>D/2>l for large p, since D≥p^{δ/2−o(1)}), `s<p`,
  `s|X ⇒ s|p+r²`, excluded. So the reduced numerators are exactly `r²,s²` and `(rs,pX)=1`. ✓ (Note: `s∤X/l` is what is
  needed; the note's `(rs,pX)=1` is stronger and also true.)
* `rs≤D²/2=Y/(8l)<Y`. ✓
* Count of r per s: progression mod `4l` (one class) on an interval of length D/4, sieved by divisors of
  `Q=oddpart(p+ls²)`, which is prime to `4l` (`Q≡p≢0 (l)`): `(D/(16l))·φ(Q)/Q + O(2^{ω(Q)})`. With
  `φ(Q)/Q≫1/log log p`, `2^{ω(Q)}=p^{o(1)}`, `D≥p^{δ/2−o(1)}` the main term dominates. ✓
* Veto `s∤p+r²`: interval length `D/4<D/2<s`, so r is injective mod s; `x²≡−p (s)` has ≤2 roots. ✓
* Primes s in `(D/2,D]`: `≫D/log D` (Chebyshev already suffices; PNT is overkill but harmless). Pairs `≫ Y/(l·(log p)^{O(1)})`,
  i.e. `Y p^{−o(1)}` when `l≤(log p)^8`. ✓
* **Distinct first denominators.** X determines R. Distinct positive (r,s) give distinct `r+s√−l∈ℤ[√−l]⊂O_K`, each
  generating a principal ideal of norm R; ideals of norm R number `≤τ(R)` (split `q^e`: e+1; inert/ramified ≤1), units
  ≤6 (l=3) else 2. So distinct X `≥ pairs/(6τ(R)) = Y p^{−o(1)}` with `R<p`. ✓
* First paragraph (s=1, `δ<1/2`), now at `p≡1 (8)` instead of `1 (840)`: `p+r²+l≡4 (8)` still, X odd, `l|X`,
  `R=r²+l<p`, distinct X since R injective in r. ✓
* GRH input: the indicator of `l≡3 (8)`, `(l/p)=−1` (=`(p/l)` by reciprocity, p≡1 (4)) is a combination of characters
  mod 8p whose twisted part is nonprincipal; the RECUR §2 GRH estimate (error `√X log²`) gives such l `≤(log p)^8`. ✓
  Unconditional alternative: `l=11≡3 (8)`; `p≡6 (11)` gives `(p/11)=(6/11)=−1` (QRs mod 11: 1,3,4,5,9). ✓ CRT with
  `1 (840)` is compatible.
* Consistency with (S) and §5: lower count `≈Y/polylog ≤ Y H^ε`; the examples have `P≤rs≍R/(2l)>T^{1−η}`, so they do
  not contradict the §5 lower price. No falsifier found.

## 2. Independent replay

`mktemp -d` scratch, `uv run --offline --no-project python`, `ulimit -v 1000000`, `timeout 45`, one process, a few
seconds. At the first prime `p≡1 (8)` ≥ `10^9+9`, minimal `l=11`, `Y=H=2p`: D=6741, 395 primes s,
**9090** pairs, **9045** distinct X, all with exact `Fraction` checks of the identity, both reduced numerators
(`r²`, `s²`), X odd, `l|X`, `p<4X≤H`, `rs<Y`; 0 failures. Pair count ≈ `D²·φ/Q/(32 l log D)` as predicted. At
`Y=H^{0.6}` and `H^{0.3}` the same p gives 0 pairs (D=93, 3): the `1/(16l)` progression loss is only asymptotically
negligible — expected, not an error, but the bound is genuinely asymptotic in p for fixed δ.

Not checked: anything in §§1–3, the upper bound (S) and its proof, §5, BP/Vojta; the GRH prime estimate itself (taken as
RECUR §2 states it); no sweep over p.

## 3. Required fixes

1. **§0 Result + §4 heading sentence — scope of the sharpness family.** "sharp … throughout `H^δ≤Y≤H`" is shown only
   at `n=p≡1 (8)`, `m=4`, `H=2p` (H≍n). For H a larger power of n (e.g. `H=4p³`, used in §5 with (S)) the examples reach
   only `Y≤2p≈H^{1/3}`. Add "(at n=p≡1 mod 8, H=2p)" or "for H≍n" to the §0 sentence.
2. **§4 Sharpness, "in the more restrictive class `1 mod 840`".** Not needed for the construction (only `p≡1 (8)` and
   `p≡6 (11)` are); reword as "e.g. even inside the class `1 mod 840`", so it is not read as a hypothesis.

## 4. Optional

* State the loss explicitly: pairs `≫ Y/(l (log p)^{2})`-type, i.e. polylog under GRH, rather than `p^{−o(1)}`.
* Label: Chebyshev suffices for PNT; mention the elementary divisor bound / `φ(Q)/Q` lower bound.
* Context remark: at `Y≍H` the distinct-X count `≥p^{1−o(1)}` is near the trivial count of m=4 slots (~p/4); the new
  content is mainly `p^{1/2}≤Y≤p^{1−δ}`. Still correct and worth keeping.
* `Review: none.` should cite this and the other SHELTER reviews at export.
