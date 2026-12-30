# Hostile cross-lab review of z133 SWITCH at `b3f650a8f` (Opus, E)

Target: `notes/z133/SWITCH.md` at `b3f650a8f`. Diff `7ef1b43cb..b3f650a8f` touches only this file. Its two commits are
`7b086c170` (new §12 and its §0 lines) and `b3f650a8f` (§2 total-variation repair, M floor `L¹⁰⁰→L¹⁰⁰⁰`, §3 tail wording).
There are no scripts or data in the diff. Inputs read: MATCH §4 at `013465381` in full; CROSS §§1–2 at `9659e33aa`. The
earlier reviews `REVIEW_SWITCH_OPUS.md` and `REVIEW_SWITCH_OPUSB.md` were consulted only to avoid redoing §§1, 4–7.
Reviewer: Claude Opus (cross-lab for Astra-authored work).

**Verdict: ACCEPT-WITH-FIXES** (minor fixes: constant ordering, an explicit restatement of the MATCH input, notation and
§0 wording). I found no mathematical flaw in the §2/§3 repair or in §12. There is no CLAIMED proof of ES, and the note
does not claim one. **Triage NULL agreed**, STATUS delta none. §12 is at most a one-line FRONTIER §6 merge with the CROSS
line, if that.

## 1. Coverage

* **By hand, line by line:** all of the `7ef1b43cb..b3f650a8f` diff, namely §0 (new Application and Label lines), §1 M
  floor, §2 (4) and its TV paragraph, the moment step, the §3 tail sentence, and all of §12. I also checked every use
  of the M floor elsewhere in the file (§§2–5, 8.1 item 2, 10, 11) for consistency with `L¹⁰⁰⁰`.
* **Against inputs:** MATCH §4 (6), (7), §4.2 and §4.3, as used by §12; the CROSS (2) dictionary.
* **Numerical replay** (scratch `mktemp -d`, `uv --offline`, `ulimit -v 2e6`, one process, under 45 s; script
  `chk.py` below):
  * The margins `.16−d₀−e₀=.018704`, `d₀+.31ℓ−.019=.29610`, `min_{1.5≤ρ≤2.6}(ρℓ−σ)=.85678`, `max σ=.94540`.
  * The §12 exponents `Hλ: .0347>.03` and `L^{−γ′−.004}/λ: −.0308<−.029`; §9.3 `−.15396<−.15`.
  * 2000 random instances of `∏_{j≤J}(W,V₀+j)≤W(J−1)!`.
  * 308 exact §12 identity tests on random primes `p∈(10⁷,10⁸)` in the six classes. Each test took small `b`, a level
    `k=4bV−p`, squarefree `x`, all `B|b`, all `F|V`, and all roots `z` of (15) with `(z,x)=1`. It checked the gcd `B`,
    the credit `A`, `kh=v+pBz²`, `kt=1+4ABz²`, `4Ah=pt+1`, `(z,h)=(z,D)=(t,D)=1`, `tv−h=Bz²` and the exact rational
    identity `4/p−1/x−1/(pD)=Bz²/(Dv)`. All passed. These are identity checks only; they do not test the asymptotics.
* **Not checked:** the MESH adaptation in §3 beyond the changed sentence; §§4–11 beyond the margin and floor
  consistency above; the proofs of MATCH §§4.1–4.2, which are taken as input; the §2 van der Corput estimate; HUB; CROSS
  §§2–3. I did not independently audit GRH usage.

## 2. §2/§3 repair (`b3f650a8f`)

* **TV claim.** At `r∈M` the hit indicators of all i indices are functions of `(b,V) mod r`, so they are independent
  across r in the model.
  * Same-kind double hits are impossible because `r≥L¹⁰⁰⁰>J`. This is still true in §8.1, where `J≤L^{.946}`.
  * Mixed pairs cost `O(i²/r²)`. Single-hit and no-hit probabilities then agree with the product law to `O_i(1/r²)`.
  * TV of product measures is at most the sum of the TVs, which is `O_i(L^{−1000}/w)`. So **every** event, including the
    global count/inert events, has joint probability equal to the product-model probability `μ^i` up to that absolute
    error. The digit/Bonferroni transfer adds `O(L^{−500})`. Hence (4) in the new absolute form ✓.
* **Moment step.** Expanding `∏(1_{j_s}−μ)`, merging repeated indicators and comparing term by term gives at most
  `2^{400}J^{400}` terms with absolute error `O(L^{−500})`. That is `≪L^{−500}(2J)^{400}`, which is `L^{−436}` at
  `J=L^.16` and `L^{−121}` at `σ=.946`. Both are negligible against `E^{400}L^{−3}`. `Pr(N<E/2)≪E^{−200}≤L^{−3.7}` ✓.
* **Remark.** The repair is correct, but the floor `L¹⁰⁰⁰` is overkill. Floor `L¹⁰⁰` with an *absolute* TV error
  `O(L^{−99})` would already give `L^{−99}(2J)^{400}≤L^{−35+o(1)}`, which is fine at `J=L^.16`. It fails only
  marginally at `σ=.946`, where the bound is `L^{+279}` against `E^{400}≈L^{8}`. So `L¹⁰⁰⁰` is genuinely needed for
  §8.1, and that is a good reason to state it. Nothing else in the file depends on the floor except through `O(1)`
  Mertens mass and the trivially satisfied "exceed `L^C`" conditions. No other note quotes the SWITCH floor (git grep).
* **§3 tail sentence.** The bound `1_{ω≤100w}4^{ω}≤∑_{d|rad_M x, ω(d)≤100w}3^{ω(d)}` holds. Each such d is
  `≤X^{100/w}=p^{o(1)}`, and `∏(1+3/r)=L^{3+o(1)}` ✓. The extreme tail is handled by Cauchy: `(YL^C)^{1/2}` times
  `(Y(2w)^j/j!)^{1/2}`, with moduli `≤X^{C₁/w}` ✓.

## 3. §12, line by line

* **Dictionary** (CROSS F,i,b,j,L ↔ SWITCH G,B,v,h,t). Multiplying (15) by v and using `4x≡p mod k` gives `k|v+pBz²` ✓.
  From `k(4Ah−pt)=4Av−p=k` we get `D=Ah=(pt+1)/4` exactly ✓ (also replayed). `(z,h)=1` follows from `kh=v+pBz²` and
  `(z,x)=1`; together with `(z,A)=1` this gives `(z,D)=1` ✓.
* **No retention crediting z.** Every credit of a lift whose second slot is pD divides D, so it cannot contain a prime
  of z ✓. The split criterion is correct for the reduced fraction `t/D`, since `4D−pt=1`. If `1/X+1/Z=t/D` with
  `X=gr, Z=gs, (r,s)=1`, then `rs|D` and `t|r+s`. The note should say `(r,s)=1` (fix 4).
* **Choosing j.** By Legendre, `∏_j(W,x_j)=∏_j(W,V_j)≤W(J−1)!` (replayed). With `J≤L^{.95}` and `|S|≥L^{.018}`, some
  j has `log(W,x_j)≤(L+L^{.95}w)/L^{.018}≪L^{.982}` ✓. The set S depends on b only and the column prescriptions come
  after j, so the order is consistent with §8 ✓.
* **Cube in u.** `z=z₀+(k/P)u` with `0≤u<P`, and z₀ lies below the interval since `k/P≤k L^{−Cρ′w}` ✓.
  * The u-values form a CRT cube **at modulus P**. Its normalized orientation changes are
    `[Δu_i(P/t_i)^{−1}]/t_i=[Δz_i(k/t_i)^{−1}]/t_i`, which are exactly the z-grids `U_i`.
  * Freezing the coordinate at `r|P` and writing `u=u₀+ru′`, the u′-cube at modulus `P/r` again has the grids
    `U_i, i≠r` (the factor `r^{−1}` cancels). I checked this by hand. It makes the one-coordinate-deleted assertion
    legitimate.
  * Its cost: m deletions times `8^{m−1}(L^{−J₀}+wL^{−C})` ✓.
* **Large r.** MATCH §4.2 is stated for r coprime to the full n=k. §12 needs it for r coprime only to P, and r can divide
  `k/P`. The reading is valid on the u-cube at modulus P, because the §4.2 proof uses only differences `|u₂−u₁|<P` and
  inversion of r modulo the selected orders. However, the note says this only obliquely ("coprime to the product of the
  selected orders … uses their differences"). It should state explicitly that §4.2 and §4.3 are applied to the u-cube
  with n:=P (fix 2). For `r>P` the bound is trivial.
* **Classes.**
  * `r^e|z` is either impossible (`r|k`, z a unit) or one u-class mod `r^e`.
  * `r^e|h` gives `r^{e+ν_r(k)}|v+pBz²`. Here `r∤pB` (simplest reason: `(W,b)=1`) and `r∤v` (else `r|z`). This gives
    at most 2 z-classes, or 4 at r=2, and each fixes u mod `r^e`, or mod `r^{e+1}` when `r‖k, r|P` ✓.
* **Small r.** The bound `r^{−d}≤r^{−e}+L^{−J₀/2}` holds by the two cases `r≶L^{J₀/2}` ✓. The arc count for u-classes
  mod `r^d` coprime to P is MATCH §4.3 on the u-cube ✓. MATCH's J must be at least J₀. In (6) the requirement
  `λ≥L^{−γ′}` holds since `ρℓ−σ>.83` ✓.
* **Mean.** Large primes contribute `O(∑e_r log r)=O(L)` roots-weight, which gives `L log w/(Hλ)` relative.
  * Small primes contribute `∑log r/(r−1)≈J₀w`, plus `L·L^{−.029}`, plus `L^{1−J₀/2}`.
  * Dividing by `≫Hλ/log w` coprime roots gives `≪L^{.972}` ✓.
  * Then `(W,xzD)≤(W,x)²(W,z)(W,h)` gives (16) ✓.
* **`W=p`** ✓ (`x,z<p`, `p∤D`).
* **Full-credit contrast** ✓.
  * For a sorted triple, `a≤3p/4`, `b≤2pa` and `c≤pab≤(9/8)p⁴`.
  * In §1, `G≤X^{100/w}=p^{o(1)}`.
  * So the slot `≈p^{4.05}` cannot occur.

## 4. Critique and challenges

* **Strength.** The bound `exp(O(L^{.982}))=p^{O(L^{−.018})}` is subpower but astronomically above polylog. Its only
  saving over the trivial `(W,·)≤p` is the factor `|S|=L^{.018}` from the j-choice. The z-part is much better
  (`L^{.972}`). §0 should say "subpower, `p^{O(L^{−.018})}`" so that "only" is not read as polylog (fix 3).
* **Quantifier.** The §0 phrase "can simultaneously have only … overlap" reads as if it held for all choices. The
  §12 body correctly says it is existential ("We can make the choices"; no bound for all choices). §0 should match it
  (fix 3).
* **Hidden constant order.** "For `r≤L^{J₀}` (thus `r∤P`)" silently needs `C≥J₀`. MATCH also needs B (=C) large in
  terms of J (=J₀). §10 fixes C "for the finite choices" before §12 introduces J₀. If `C<J₀`, primes `r|P` with
  `L^C<r≤L^{J₀}` would fall in neither branch (fix 1). This is easy to repair, since any fixed C works in §8.1 item 2.
* **Uses for CROSS.** The statement concerns the exhibited z only, not the interval minimum, and not other credits
  or levels. That is correctly disclaimed. It does not show that CROSS's obstruction is avoided by any *payment*,
  because z>1 throughout. NULL is right.

## 5. Required fixes

1. **§12 "Choosing z" and §10 "Root".** State the constant order: choose J₀ (=MATCH J) first, then `C≥J₀` and C large in
   terms of J₀ (=MATCH B). This justifies "thus `r∤P`".
2. **§12, large-prime and small-prime paragraphs.** Say explicitly that MATCH §4.2/§4.3 are applied to the u-cube with
   n:=P (and to the u′-cube with n:=P/r), which has the same grids. Note that MATCH as stated requires `(r,k)=1`, which
   can fail here when `r|k/P`.
3. **§0 Application line.** Make it existential ("admits choices of j,(B,F),z with …") and add `=p^{O(L^{−.018})}`.
4. **§12 notation.**
   * The symbols D (§1 modulus vs. second denominator/p), r (prime vs. split factor), E (§9 vs. split), H (`2^m` vs.
     HUB H, §9 H), J₀ vs. J, and h all clash. Rename locally.
   * Add `(r,s)=1` in the split.
   * In the class paragraph, justify `r∤B` by `(W,b)=1`.
5. **§0 Label.** List CROSS §1 at `9659e33aa` as notation only (the identities are reproved). Cite "MATCH §4.2 as
   adapted in §12 (one-coordinate deletion, modulus P)".

Triage: NULL. STATUS delta: none. WAVES only.

## Appendix: replay script (`chk.py`, scratch only)
Margins; 2000 random instances of `∏_{j≤J}(W,V₀+j)≤W(J−1)!`; the §12 identities above over all `B|b, F|V` and roots z with
`(z,x)=1`, using random p in the six classes. Output: `.018704, .29610, min ρℓ−σ=.85678, max σ=.94540, Hλ exp .0347,
ratio exp −.0308, §9.3 −.15396; prod ineq ok; identity tests 308`.
