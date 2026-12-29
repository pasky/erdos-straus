# Hostile cross-model review C of z128 DEFECT at `0d875105d` (Opus, reviewing Astra)

Object: `git show 0d875105d:notes/z128/DEFECT.md`; diff `752b47eba..0d875105d` (the note only: no scripts or data).
Compared with `7fd677bff:notes/z128/RETUNE.md` (branch `side-agent/z128-retune`), `notes/z90/JOINT.md` §§18–19,
`notes/z121/REM.md` §§1,4,5 and `notes/z84/LIT_SCOUT.md` §2.

**Verdict: ACCEPT-WITH-FIXES. Triage NULL agreed; STATUS delta none agreed. No CLAIMED proof, no major flaw.**
I found no mathematical error. The fixes are about wording, pointers and calibration. The §0 "Result" sentence states the
gain against a donor that the construction itself chose and inflated, and it has to say so.

## 1. What the note really proves (my restatement)

Given a BANK-type start `(k,G,d,h₀)` with `k≤p^.01`, choose `m=4Gdh−1`, a product of `J≍log p/(200 log log p)` primes of
size `L^20` that split in `Q(√−Gp)`, in the class `h≡h₀ mod k`, with `(h,X)=1`. Take a root `b` of `b²≡−4Gp mod m`, with
`b≡1 mod Gd`, in a window of relative size `e^{−.001J}`. Then the old cost `h` becomes credit `Gdh` on a new level
`k′≈p/m`, and the new cost is `b`. Both numbers are `p^{.1+o(1)}`, and `b/h≤e^{−.0008J}=p^{−o(1)}`.

The algebra (§2) is elementary. The analytic engine (§3) is the root-packing of JOINT §18 at new constants, with the same
saving `exp(−c log p/log log p)` as JOINT §19 ("`h/A≤exp(−c log p/log log p)`").

## 2. §2 algebra: checked line by line, and replayed exactly

By hand I checked the following.
* Integrality of `q`, `q≡3 (4)`, `kC=X+Gd²h²`, `(k,Gd)=1` (because `gcd(X,k)|p`), `kt=I+dh²`.
* Identity (3) and its reducedness: `(h,GI)=1` from `GI|X`; `(h,t)|I`.
* Integrality of `I′`: `4G(p+dhb²)≡4Gp+b²` mod m, and `(4G,m)=1`.
* `k′=I′+dhb²=4GdhI′−p` and `4X′=p+k′`.
* Identity (4): `k′C′−X′=Gd²h²b²`. Its reducedness: `(b,I′)|p`. The credit `gcd(dhb,dhI′)=dh` is exact.
* The size claims `k′=p^{.9+o(1)}`, `C≥p^{.99}/4`, `C′=p^{.1+o(1)}`, `b/h≤8Gd e^{−.001J}≤e^{−.0008J}`.
* REM link:
  * `w=qI−pt=(kC−X)/(Gd)=dh²`, `r=4vw−q=qQ−4vtp`, `4mw<r≤8mw`, `m|Q`;
  * the new site `s′=Gdh, t′=1, v′=1` gives `w′=dhb²` and `r′=4w′−m≡1 (4)`;
  * `r′/r<b²/(mh)`;
  * the floor `r′<4w′=4J₀` (REM (3));
  * at `b=1, v′=G` one gets `r′=1`.
* Signs: `χ(q)=χ(G)χ(k)=−1`. For `χ(m)=−1`, use `(G/m)=∏(−m/l)=1` and `(−1/m)=−1`.
* The step is a legal REM §1 reset at defect `R=r′`: `U=Gdh`, `V=W=dhb²`, `S=Gdh`, `T=B=1`, `z=SW`, `4z≡−p mod m`, and
  `I=(pT+W)/m=I′`. It is also a REM §5 product divisor, since `m|Q`.
* The d=1 identity with RETUNE §4: `m|p+4Gh²b²` and `m=4Gh−1`.

Replay (exact rationals and sympy, scratch `mktemp -d`, `ulimit -v 2000000`, under 90 s, one process). The script was
not committed, because the brief allows this file only. Its algorithm is short: take the first `k` prime ≡3 (4) with
`χ(k)=−1`, take `G` odd squarefree with `χ(G)=1`, `Gd|X`, take lifts `h≡h₀ (k)` with `(h,X)=(m,X)=1` and split `m`, and
take `b` least with `b≡1 (Gd)`. It asserts every identity and gcd above.

The run was at `p=1000000000121`, using
* `(k,G,d)=(7,1,1),(7,1,2),(7,1,3)`, and
* `(19,5,1),(19,5,3),(19,17,1),(19,17,3),(19,17,5),(19,85,1),(19,85,3)`,
* with 4 lifts each, 40 instances in total.

Everything passed. `r′<r` held whenever `b²<mh`, as the bound predicts. `p>16max(w,r)²` failed at this scale, as
expected for an asymptotic claim. The lean `BANK §8` floor claim (`Gu²,Gku=o(p)`) I checked by hand against the RETUNE §1
formula.

## 3. §3 analytic part: exponent ledger checked; structure matches the reviewed JOINT §18

* `m∈[Y^J,(2Y)^J]=p^{.1}e^{O(J)}`.
* `(L^{−9})^J=p^{−.045}`. With `A≤p^{.021}`, the error is `≤p^{−.024}`.
* The single-prime character mean `O(L^{−9})`. The twist by `(−Gp/·)` is ramified at p, so neither twisted sum is
  principal for `p∤A`. The denominator is `~Y/2`.
* `M=4Gdk` is a unit class, by (1)'s gcd and `m≡−1 (4Gd)`. Moreover `m≡4Gdh₀−1 (4Gdk)` is equivalent to `h≡h₀ (k)`. All
  unit classes mod 4G are compatible with the split condition, and `χ(m)=−1` is consistent with it.
* Coprimality with X:
  * `δ_l` is correct, including `l=2`, where `δ=1/2` because `2|4Gd`, so no `δ=1` occurs.
  * The Mertens survival is `≫1/log L`.
  * The Bonferroni tail at `100 log L` with density sum `O(log log L)` is fine. Its moduli are `exp(O(log²L))`.
  * For the middle range the loss is `O(L^{−4})`.
  * For `l>p^.01`: the per-m mass is `J!(O(log L/Y))^J=p^{−.095+o(1)}`. Conditioning costs a factor `M=kp^{o(1)}`. There
    are at most 100 such l, so the total is `O(p^{−.005+o(1)})`.
* Short root:
  * The CRT Fourier coefficient is `∏|cos(2πj z_r(Nm/r)^{−1}/r)|`. I re-derived it, including the translation by `−1/N`
    dropping out.
  * `P≤p^{.0125+o(1)}`, `PM≤p^{.0225+o(1)}` against `(L^{−9})^{7J/8}=p^{−.039375}`, which leaves a net `p^{−.017}`.
  * The retained inverses are independent uniform units, since `(P,M)=1` and the M-digit is imposed on `m_rest`.
  * `(1/√2)^{J/8−o(J)}=e^{−.0433J}≤e^{−.04J}`. The margin is thin but correct.
  * Markov at `e^{−.02J}` with a union over `j≤e^{.005J}` gives `e^{−.015J}=o(1/log L)`.
  * Erdős–Turán gives discrepancy `O(e^{−.005J})`, below the window `e^{−.001J}/N≥e^{−.0011J}`.

These are the same moves as JOINT §18. That section has had three Opus passes (`data/z90/xreview/REVIEW_JOINT_R3*`), and
the constants here are consistent with it. I did not re-derive the GRH explicit-formula constant or the prime-power and
deleted-factor bookkeeping beyond the orders stated.

## 4. The critique: positive nature of the gain, inflated donor, prior work, scope

1. **The gain is relative to a donor the construction selected and inflated.** The note's own Limit paragraph shows that
   at the same level one can take `h≤k·exp(O(log²L))≤p^{.01+o(1)}` with credit exactly `Gd`. The theorem's donor `h=p^{.1}`
   is therefore inflated by at least `p^{.09}`, and the new cost is `b=h^{1−o(1)}≫μ_Z(k)`. Intrinsically
   `b≥m·e^{−O(J)}=m^{1−o(1)}`, so this engine can never produce a cofactor below `h^{1−o(1)}` on any power scale. The note
   states all of this (Scope; "Both costs exceed…"; Limit). But the §0 Result sentence reads like a descent ("remaining
   cofactor at most `h exp(−c…)`") without saying that h is chosen and is `p^{.1+o(1)}`. A STATUS reader quoting it would be
   misled. Fix F1.
2. **Calibration against a trivial baseline (missing).** Take `G=d=1` and choose `m=4h−1` to be **one** split prime in the
   class (a GRH prime supply of the same kind as §1, plus the same X-coprimality sieve on h). Then a root `b<m/2<2h` exists. So "full credit transfer with cost
   comparable to h" is easy. The whole of §3 buys only the factor `b/h: O(1)→e^{−cJ}=p^{−o(1)}`, together with strictness.
   The note should say this, so that §3 is not read as the source of a substantial saving.
3. **Given (non-selected) h.** For a prescribed cofactor h, as in the RETUNE endpoint, the step with this split exists only
   if every prime of `4Gdh−1` splits in `Q(√−Gp)`. That is generically false, and §3 cannot help, because it needs to
   choose m. The §2 sentence "exposes precisely the residue test … in RETUNE §4 at Q″=m" is algebraically right (verified).
   But it must add that h is the selected one and not RETUNE's terminal h, and that `b=p^{.1+o(1)}`, not `≤B`. Fix F3.
4. **Prior work and novelty.** The §3 engine, with Y=L^20 primes, the a-fraction retained, the `1/√2` second moment,
   Markov and E–T, and the saving exponent are JOINT §§18–19 almost verbatim. The note says "§3 adapts JOINT §18". It
   should also say that the size of the saving is JOINT §19's, and that what is new is the §2 identification (credit
   `Gd→Gdh`, REM link), the X-coprimality and the M-digit. Fix F4. No external priority question arises: it is a repository
   construction.
5. **Onset.** `J≥1` already needs `L≳1500`. A non-trivial window `e^{−.001J}` needs `J≫10³`, so `p>exp(10^6)` or so. "No
   effective onset" is true but understates this. JOINT says "astronomical". Fix F5.
6. **Labels.** "PROVED relative to Dirichlet GRH (Lean-checked, unrefereed …)" matches the repository convention
   (`STATUS.md` uses "rel. Lean-checked Dirichlet GRH (unrefereed)"). The only GRH use is for Dirichlet characters of
   modulus `≤4GpA≤p^4`, which is in scope of the checked statement. PNT, Mertens, QR, E–T and REM §4 are listed. OK.
7. **Screens F1–F4.** They are adequate and make no small-prime inference. Note that p≡1 (8) is never used beyond
   p≡1 (4) (`(−p/k)=1`). This is harmless.
8. **Pointers.** At `0d875105d`, `notes/z128/RETUNE.md` **does not exist**. It lives only on the unmerged
   `side-agent/z128-retune` (`7fd677bff`). All six RETUNE links dangle unless RETUNE lands first. Fix F2.

## 5. Required fixes

* **F1 (§0 Result, title).** State that the lift is selected, with `h,b=p^{.1+o(1)}` and `b=h^{1−o(1)}`. State that `b`
  exceeds the level's least lift cost (`≤k·p^{o(1)}`, Limit) by `p^{.09−o(1)}`, so there is no descent on any power scale.
  Replace "paying" in the title by "crediting" or "transferring": nothing is paid in the ES sense.
* **F2 (all RETUNE links).** Merge RETUNE before DEFECT, or pin the links as `7fd677bff:notes/z128/RETUNE.md`.
* **F3 (§2, RETUNE §4 sentence).** Add "at a selected h, not at RETUNE's given endpoint h; with b=p^{.1+o(1)}, not w≤B".
  Add that for a given h the split itself needs `4Gdh−1` to be composed of split primes.
* **F4 (§0 Label / §3 head).** Say that the saving and the engine are JOINT §§18–19's. Say that what is new is §2 plus the
  X-coprimality and the M-digit. Add the one-prime baseline `b<2h` (item 4.2).
* **F5 (§0 Label).** "Onset astronomical (`J≫10³` needs `p>exp(10⁶)`)".
* **F6 (Review line).** Cite this review.

## 6. Coverage and what I did not check

* **Checked:** all of §2 by hand and by exact replay (40 instances, `G` up to 85, `d≤5`); the §3 exponent ledger and logic
  by hand; the §1 supply remarks (QR for `(G/k)=χ(G)`, which is automatic from `Gd|X`; the rich start with "at least
  half"); the REM §1/§4/§5 definitions that the step must meet.
* **Not checked:**
  * the REM §4 proof itself (taken as reviewed);
  * BANK §8's alphabet;
  * the GRH explicit-formula constants and the prime-power terms beyond their orders;
  * the Lean/GRH provenance;
  * any numerical test of the `e^{−.001J}` discrepancy, which is vacuous at any computable p (J<1).
