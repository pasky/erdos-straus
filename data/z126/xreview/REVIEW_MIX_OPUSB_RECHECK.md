# Recheck B: z126 MIX repairs at pin `8402ebb45`

Reviewer: Claude Opus (z126-rmixb). Rules as for the original review (`65b33c8c4:data/z126/xreview/REVIEW_MIX_OPUSB.md`).

**Scope of this recheck:**
* the full diff `1f11db4f0..8402ebb45`: the G2 repair in §9.4, the §7 Bombieri–Vinogradov bookkeeping paragraph,
  and the §8 "fixed" wording, the §9.2 and §9.3 minor fixes and the §0 label/Review lines;
* a short consistency read of the G1 repair in §§8–9.1 at `8402ebb45`. Review A owns that item and has rechecked
  it as ACCEPT.

**Verdict: ACCEPT.** G2 is repaired correctly. With A's ACCEPT on G1, I see no remaining obstacle to lifting the HOLD
on assertions 3 and 5, within the §0 label as now worded. That label still marks the §7 sieve bookkeeping as
internal.

## 1. G2 (§9.4, large d off the root): ✓
I checked the new paragraph line by line:
* **`w=uve−na`; `4daw=R(v)≠0`.** This is (19) with `A=n, B=u, N=h`. Off the root `R≠0`, hence `w≠0`.
* **`w|Q`, `Q=n(na²−hea+ue²)`.** We have `ue²R(v)=(uev)²−he(uev)+nue²`. Substitute `uev≡na (mod w)`. ✓
* **`Q≠0`.** If `Q=0` then `e/a` is a root of `uy²−hy+n`. Hence `R(v)=(v−e/a)(uv−na/e)=(v−e/a)w/e`. Cancelling w
  gives `4dae=v−e/a`. Together with `4dae=p+v` this yields `p=−e/a<0`. ✓
* **`4dae≤2p+2/l`.** We have `v=(4da²+1)/l≤2dae+1/l` (by `a≤el/2`). Insert this into `4dae=p+v`. ✓ Then
  `d>P^(.5+δ/4)` gives `ae≪P^(.5−δ/4)`, and the range `m>P^(.5+δ/2)` gives `n≪P^(.5−δ/2)`. ✓
* **Count.** The triples (n,a,e) number `P^(1−3δ/4+o(1))`. Each fixes h and a nonzero, polynomially bounded Q. A
  signed divisor w of Q then fixes v, which must be an integer, then d and then p. ✓
* **The "remaining d" Pell/ideal case** is unchanged and was already ✓.
* **Replay** (the same scratch census as in the original review): `4daw=R(v)`, `vb=ap+e`, `w|Q` and
  `4dae≤2p+2/l` hold on all 42 replayed Y-slot hits.

## 2. Other changes in `1f11db4f0..8402ebb45`
* **§7 B–V paragraph: ✓ at the stated level.**
  * The Cauchy split is `(∑E)^(1/2)(∑C^{2ω}E)^(1/2)`. The first factor is B–V at moduli `MP^(1/3)≤P^(1/2−o(1))`.
  * The second uses the trivial bound `E(q)≪P/q+P/(φ(q)log P)≪P/d` and `∑C^{2ω(d)}/d≪log^{O(1)}P`. The total
    `P/log^{A/2−O(1)}P` is `o(ηPV/M)` for A large. ✓
  * The dimension condition with M containing the primes ≤2n+10, and the choice "η small so that the fundamental-lemma
    factor ≥1/2", are standard. ✓
  * Not re-derived: the upper-bound sieve constant in the band step. Its error term is said to use the same
    calculation, which is plausible.
* **§8: "fixed …, so l≍p", plus the no-uniformity caveat. ✓** This is exactly the source of G2, now flagged.
* **§9.2 row one: "m=abc′ is now known, fixing l". ✓**
* **§9.3: the subcases of I are made explicit, and `b<P^γ ⇒ da≫P^(1−γ)`. ✓**
* **§0.** The label is split: "PROVED (§§1–2)", while the Theorem is an "internal proof subject to cross-review of the
  repair and sieve bookkeeping". The Review line cites A and B. This is appropriate. Once this recheck and A's are in,
  the author may cite them; I would keep "sieve bookkeeping at sketch level" in the label.

## 3. G1 consistency read (A owns this item)
The new second clause of (22), `u∤n²(j+1)`, combined with the correct `B|N(A+N)`, gives the row-one bounded-n
contradiction (`u|(n+ju)(jn+n+ju)≡n²(j+1) mod u`). It also subsumes my exact necessary condition `u|nS_j`.
* My toy family (k=83, n=s, u=7) has `7|s²·84`, so the new exclusion removes it. ✓
* The exclusion lives on classes of p mod j only, with `j^o(1)` cost, so the pin-compatibility issues I raised mod
  N (2-adic, primes ≤B_*, r=7, the s's) no longer arise. ✓
* Growing-n count `N|u(4um+j+1)` on both rows. ✓

## 4. Triage
Unchanged: BARRIER-SCOPED / METHOD-CX, STATUS delta none.
