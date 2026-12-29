# REVIEW_CHARGE_OPUSE — hostile cross-lab review of z129 CHARGE §6 (at `ffbe2958f`)

Reviewer: Claude Opus (cross-lab; author Astra). Object: `git show ffbe2958f:notes/z129/CHARGE.md`, focus on §6 (new in
`eed908813..ffbe2958f`, +16 lines, note only; no scripts or data in that diff) and its relation to §§3–5.

**Verdict: ACCEPT-WITH-FIXES** (as NULL-triage text: one elementary necessary condition plus one open question).
No CLAIMED proof, no major flaw. ES not touched. Triage NULL confirmed; STATUS delta none.

## 1. Coverage

* Read the whole note. Checked §6 line by line by hand (all identities in (7), the inequality chain, every step of the test).
* Relation to §§3–5: checked §4's recipient allocation (`A=H`, `λ=(m+1)/(4H)=1`, `b=m^{1−o(1)}`) and its noncompactness
  sentence; §5's size bound `W≤t/5≤0.4·L^{20J}≤p^{.05}` used for `W⁴=o(p)`; the compact-state conventions against SWAP §1
  and REMDESC §1 (state `4G(uv+te)=P+ct`). Spot-checked §3's congruences (3) by hand. **Not** re-checked: the analytic parts
  of §§2,4,5 (GRH sampling, Fourier/discrepancy exponents, sieve), §3's full case analysis, SWAP's sign-rank count, and the
  Assessment sentences of §6's last paragraph about SWAP's count.
* Replays (`uv`, `ulimit -v 2000000`, `timeout ≤90`, scratch `mktemp -d`, one process, each run <3 s; scripts not committed,
  per task restriction):
  * **(7) on all compact II states**, all primes `p≡1 mod 24`, `p<2500`, all direct `k`, all squarefree `G|x`, all roots
    `u<k` with SWAP §1's `j,e` and `0≤e<u<v₀`: **604 states, 0 violations** of `t≡−1 mod 4A`, `t|4Gpλ²+b²`, `kλ=I+db²`,
    `(b,λ)=1`, `dλ=ju+e`, `λ≥b`, and `4b²<t` whenever `A>b`.
  * **The §6 test construction** at 30 primes `p≈10³⁶` in the Mordell classes, 1800 random `W=B z` (B a product of 3 small
    primes, `z` odd `<1600`): whenever `k′≤2W` and the sign holds, the produced lift has `k′|T+4Gu′²`, credit `≡0 mod W`,
    debt `<W`, `0<r<k′/2`, and a valid compact state (II: SWAP §1 reading; I: `t₁≡3 mod 4`, `4G(uv₀+t₁e)=1+pt₁`):
    **736/1800 W pass, 0 failures, 2019 II and 1506 I states verified** (`W⁴/p≤2·10⁻⁷`).
  * **§5-shaped W** (toy: `t` a product of 3 split primes in `[800,1400]`, `t≡3 mod 4`, `B=ℓ·3`, z odd root in
    `(t/6B,t/5B)`, `D=1`): 58 levels, `k′≤2W` at 26, test passes at 15. These toy sizes do **not** satisfy the lock (2) (all
    58 fail it; (2) needs `t≲p^{.1}`), so this is heuristic only: the test is not structurally empty on the §5 shape.

## 2. §6 ¶1 (“Why §4 does not simply compactify”) — correct

* `t≡−1 mod 4A`: `tk=p+4Gd²b²≡p mod 4Gd` and `k=4x−p≡−p mod 4A` (A|x), `(p,4A)=1`. ✓
* `t|4Gpλ²+b²`: from `p≡−4Gd²b²` and `4Gdλ≡1 mod t`. ✓  `kλ=(kt+k)/(4A)=(4Gd²b²+4x)/(4Gd)=db²+I`. ✓
* `(b,λ)=1`: any common factor divides `kλ−db²=I`, and `(b,I)=1` because `d=(db,dI)` forces it. **`(k,b)=1` is true but
  unnecessary** — drop it.
* `λ=jb+e/d`: `dkλ=x/G+u²=k(ju+e)`. ✓ Hence `λ≥b` for `j≥1`, and `A≥b+1` gives `t≥4b²+4b−1>4b²`. ✓
* §4 consistency: `λ=1` there, so compactness would need `b=1`; agrees with §4's own “neither minimum is compact”. ✓

## 3. §6 test — algebra correct, framing needs fixes

Checked: `k′≡3 mod 4` (p≡1 mod 4); `(k′,W)=(p,W)=1` (needed for the inversion; **not stated**); `W|x′`; `G|B|W` makes
`W/G` integral; odd `k′` gives a root `0<r<k′/2≤W`; `d′=(W/G)(r,V)`, credit `W(r,V)`, debt `r/(r,V)<W`; old price at the
§5 minimizer is `Gu=U=W` (D=1), so it is paid in full; compact reading from `Gu′²+Gu′k′<W⁴+2W³=o(p)`. ✓

Points of challenge:

1. **The drop is level-size only.** `r<k′/2≤W` is automatic once `k′≤2W`; it is the generic “least representative” bound,
   exactly SWAP §0's caveat. Say so; “strict drop from the old unrestricted minimum” otherwise reads as a gain.
2. **A yes cannot be iterated through §3/§5.** Lock (2) needs `16x²W²/k²<k` with `x≈p/4`, i.e. `k≳p^{2/3}`; the test's
   recipient has `k′≤2W≤p^{.05+o(1)}`. So no §3 lock (hence no §5 uniqueness) is possible at the recipient, and its
   unrestricted minimum is unknown. “No lock at the recipient is needed” should become “no §3 lock is possible there
   (`k′≪p^{2/3}`)”; one compact→compact step is the whole content.
3. **Sufficient, not exact.** The commit message says “exact compact-payment test”, the note “precise”. It is a sufficient
   test: `k′∈(2W,4W)` with the reduced root `<W`, larger `k′+4Wn` with a short root, or credit outside `G|B` also pay. ¶1
   is a necessary condition for compact II only; the test also admits Type I, which ¶1 does not analyse. Say
   “sufficient test” and keep ¶1's scope sentence.
4. **The gap could be stated sharper.** `k′≤2W ⟺ {p/(4W)}≥1/2`; the open problem is the joint law of this fractional
   part and the sign vector of the single integer `k′=4W⌈p/4W⌉−p` over the sparse set `W≡√(−p/4) mod t`,
   `W∈(t/6,t/5)` (≤`2^J` values per t). For ¶1, note that §4's discrepancy `exp(−cJ)=t^{−o(1)}` cannot see windows of
   normalized length `t^{−1/2}`; that is the “short root” gap in one line.
5. **Why ℓ in B?** Unexplained (presumably SWAP's sign supply). Justify or drop.
6. **Labels.** The last paragraph's claims about SWAP's count (“forgets the root classes”, “small-modulus discrepancy does
   not cover `s≤√k′`”) are Assessment, unchecked here; mark them so.

## 4. Required fixes by location

* **§0**: Result/Label/Scope do not mention §6. Add: “§6 ¶1 elementary PROVED (a necessary condition for a compact II
  recipient paying the whole debt); §6 test an open question, no claim.” Review line → this file.
* **§6 ¶1**: drop `(k,b)=1`; optionally add the discrepancy-vs-`t^{−1/2}` sentence (§3.4 above).
* **§6 test**: “precise alternative test” → “a sufficient test”; state `(k′,W)=1`; add the level-size caveat (§3.1) and
  the `k≳p^{2/3}` non-iterability (§3.2); justify or drop ℓ∈B.
* **§6 last ¶**: mark the SWAP-count sentences Assessment; optionally add the `{p/(4W)}` reformulation.
* **Notation**: `t` means the §5 old primary and the §6 recipient's II primary; `B` is SWAP's auxiliary product in §2 but
  §5's marker in §6; `b` has three meanings (§§3,4,6). Rename in §6 (e.g. `t̃`, `β`) or add a one-line warning.

## 5. Triage

NULL (WAVES line only). At most one FRONTIER §6/§7 line (“compact→compact whole-price payment from a §5 lock is open: a sufficient test is
`k′≤2W` plus one sign event; the §3 lock lives only at `k≳p^{2/3}`, so the two regimes do not chain”), if the orchestrator wants it. STATUS delta: none.
