# Cross-lab hostile review R3 (Claude Opus): z107 `notes/z107/POTENTIAL.md` §§6–7, f36f7b496..9a380d0d5

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Range:**
- `44c4fb5bc`: the fixes requested in R2;
- `9a380d0d5`: §§6–7, `scripts/z107_potential_mix.py`, `data/z107/potential/mix.txt`.

**Limits:** STOP was absent at the start and the end. Short bounded checks only, run under time pressure from the 00:25 UTC pause.

## 0. Verdict

**ACCEPT. No mathematical error, no required fixes.**

**R2 fixes (44c4fb5bc).** Both optional items are applied accurately:
- the source of `4|g` in each table row;
- the provenance of the R2 spot checks versus the engine replay.

**Replay.** `z107_potential_mix.py`, run under `ulimit -v 1200000`, reproduces `mix.txt` byte-identically (0.2 s).

| item | verdict | check |
|---|---|---|
| price test (M): signed factors ≡±1 mod h with total sign minus, `AB\|N`, `T=(A+B)/h`, output `(Z,NT/A,NT/B)`; converse; `h≥3` and odd at hard primes | correct | re-derived: `h\|A+B`; `gcd(T,AB)=1` via `gcd(A,A+B)=1`; `(4Z−p)(4N−p)=p²` has no factors ≡3 mod 4 |
| width lemma: chain donor `(hr; Qr, pQhr)`; `pQ≡−1 (h)`; `a=(ph+1)/Q`; neither orientation pays (J) | correct | donor identity ⟺ `2Qhr=p(Q+h)+1` (checked) |
| at `Z=pY`, `N=Y=Qa/4`; criterion (7) `4S\|a·gcd(Q,S)²`; dyadic window `2≤γ≤2d−2` | correct | re-derived; numeric: `a=137`, `4S=256 \| 137·32²` |
| infinite separation at `p₀=21841`, `(Q,h,r)=(17696,111,99)`, `(S,j,r′)=(64,143,247)` | correct | checked exactly: both chain equations, `p₀S≡1 (111)`, `Y₀=606088=8·7·79·137`, (8) sums to `4/p`, `A/B=553/2` |
| 137 divides Y on the progression; no donor denominator contains 137 | correct | `a≡a₀=137` and `r≡r₀` mod 137, since `2Qh·137\|L` |
| (8) is not a §4 marked-word output | correct | Type I marked outputs (A/B marks) have p-free ratio B, an integer; here the ratio is `553/2` |
| single-donor monomials cannot produce (8) at any slot | correct | generators `Q/h, pQ, 2hr/p`. The p-exponent forces `(Q/h)^i(2Qhr)^k`; `11\|r` forces k=0; `3\|h` forces i=0. Second donor: 19 and 11. Other slots need the prime 5, absent because `5∤r,r′` on the progression (`5\|L`) |
| §7 at 21841: two-row target `(5480,1515220,13237568008)` | correct | sums to `4/p`; identical to (8) at `p₀`. The rest of §7 (projection-based exclusions, the reverse adversary list) is reproduced only by the author engine, as the label says |
| "at a failure there cannot be two chain rows"; fixed finite chain lists fail on `p≡1 mod ∏Qh` (`Q\|h+1`, `h\|Q+1` impossible) | correct | re-derived |

## 1. Beyond-word exit and bank scope

* The §6 exit is a genuine nonword payment: one p-slot with a non-integral p-free ratio.
  - It is forced by cancelling two unpaid chain rows of opposite anchor sign, with no presumed target.
  - It is unavailable from either row's monomials, and from the joint bank (the factor 137).
* **Bank scope.** §6 correctly uses the bank as a *source* of ratios, not as a required multiple of the output. The "joint bank
  misses (8)" statement is therefore a separation from §§1–2 bank closure, not a contradiction with them.
* **§0 "Third attack" line.** "PROVED (elementary; Dirichlet for infinitely many primes) … CERTIFIED (… no independent replay) stronger
  separations at 21841. No general source theorem." This matches the content.
  - The §7 two-way claims rest on the author engine's mod-2/3/5 projection and support tests, which can only *exclude*. They are
    correctly called CERTIFIED and are not used positively.
* **No ES implication.** §7 "What is still missing" correctly notes that the chain rows are not forced at a hypothetical failure, and
  that fixed finite chain lists fail on a congruence class. The screens of §2 apply; the dyadic window spends exactly the factor 4.

## 2. Optional

* §7 could state explicitly that `(5480,1515220,13237568008)` is (8) at `p₀`, linking the CERTIFIED and the PROVED parts.
* §6 could note that `a=137` at `p₀` is the source of the 137, which makes the bank-miss argument transparent.

**Triage.** METHOD-CX, STATUS delta none: agree.
