# z108 RECORD — hostile cross-lab review (Opus)

Target: `a3be1fc8a` `notes/z108/RECORD.md`, `scripts/z108_record.py` (input engine `scripts/z102_record_all.cpp`).
Reviewer files (this dir): `rev_fresh.cpp` (independent fresh-path engine), `rev_dual.py` (independent dual/support
audit + stress of (1)), `rev_window.py` (numeric check of the §3 construction).

**Verdict: ACCEPT.** No MUST fixes. Labels and scope are correct as written; ES not claimed, no CLAIMED alert.
Triage BARRIER-SCOPED is right (a no-go for the reciprocal-dual matching method).

## 1. Verdict by claim

| claim | verdict | how checked |
|---|---|---|
| §1 setup: `t>0`, `r,s≡3 (4)`, digits a,b integral in `[0,n)`, `ns=x+my`, `nr=y+lx`, digit 0 ⇔ payment, payment ⇒ `a=b=0,h=n,t=d,w′=w,Y′=(d/n)y`, `χ(d/n)=−1` | correct | by hand; asserted on every row below |
| (1) reciprocal law: `nK=a+b+4ab`, `4KH=r²+Trs+s²`, `T≡2 (4)`, `K,H≥1`, `h≤⌈n/3⌉`, D integral with the displayed expansion, `4xyD≥npH`, `w′<n·min(1,Y′/p)` | **PROVED, elementary** | Re-derived every step: `4xyK=nrs−ys−xr`, ×n gives `(ml−1)xy`; `4Kx=mr−s`, `4Ky=ls−r`; `x/(y+5x)+y/(x+5y)≤1/3 ⇔ 2(x−y)²≥0`; H=0 ⇒ `r=s` (gcd(r,x)=gcd(s,y)=1 from `4xA−pr=1`), `(pr+1)/4=xA=yB`, lift `h(pr+1)/(4xy)` has charge h<n, contradicting least lift (only n≥2 is needed); D expansion via `16xyAB=(pr+1)(ps+1)`; `nh·max(r,s)≥n(x+y)`, `nh·min(r,s)≥h(x+y)`. Also `χ(AB)=−1` forces `A≠B`, so the dual really is a row when h<p. |
| §2 parabolic cases, `T=−2`: `hK=a+b, K(n−h)=4ab`; `T=2`: `hK=a+b+1, K(n+h)=(2a+1)(2b+1)`; `T≤−6` ⇒ ratio `>3+√8` | correct | by hand |
| §3 two-window lemma (2), rel. Burgess | **PROVED rel. Burgess** | `p≡1 (8)` on all six classes ⇒ `−p/7≡1 (8)`, dyadic root R exists; `S_{R+2d}−S_R=28(R+d)` even; charge `(u²/d)(7p+49u²−d²m²)` verified symbolically and numerically; `2dx≡u(7u−dm)`, `2dy≡u(7u+dm)` mod p; the chain R@m → (R+2d)@(m+14) → R@(m+28) needs only m, m+14 in the (u-independent) window; constant χ on an AP of step 28d and length ≍p^(1/4+δ) contradicts Burgess on a translated interval; `δ<1/12` keeps the window positive; x,y∼p/(2d) needs `d≤p^(1/6)`. Implicit constants uniform in d. |
| §4 theorem (all unpaid fresh rows with `n²≤Kp^(1/4−ε)`) | **PROVED rel. Burgess** | `K<4n` (a,b≤n−1), so `n<4p^(1/4−ε)`, h<p; `Y′/p≥M/n` from `nB≥ap, nA≥bp`; `nK≤6M²`; `d≤4/θ≤4√(6n/K)≤4√6·p^(1/8−ε/2)<p^(1/6)`; `p/d≤Y′/2`; ratio `≫p^(1/4−δ)θ²/n≥p^(1/4−δ)K/(6n²)≥p^(ε−δ)/6`. |
| §4 GRH corollary on the z102 §10 terminal portion | correct, CONDITIONAL on GRH for χ | z102 §10: after the crossing of `w₀` all fresh rows have `T=dn<4q`; GRH `q≪(log p)²≤p^(1/8−ε)`. |
| §5 table and traces (10 primes) | **reproduced by an independent engine** | see §2 |

## 2. Independent finite reimplementation

`rev_fresh.cpp` (written from scratch, shares no code with `z102_record_all.cpp`): exact brute force over all
`x<y≤300` with least lift, then for **every** `(x,d)` with `j=4dx−p>0` the least admissible y (w decreases in y at
fixed x,d), pruned only by the valid bound `n≥max(1,(x+1)j−px)` against `W(300)`; no "best-row" pruning as in the
author engine. Running maximum of `x/n` with exact 128-bit comparisons.

* Fresh paths (x,y,d,n) are **byte-identical** to the author engine (filtered by running max of x/n) at all ten primes
  1129…28743961 (26 rows at 28743961; 1.0·10⁸ (x,d) steps, 3.5 s).
* `rev_dual.py` recomputes A,B,r,s,h,t,a,b,K,H,T,D by its own code and checks **every** item of (1), the payment
  degeneration, `θ≥M/n`, `nK≤6M²`, `K<4n`. Paid indices, supported indices (1129: [7]; 1801: [8]; others none) and
  every trace token agree with the table and with the stated 28743961 charges/traces.
* Completeness sanity: for every fresh row the dual is itself a row at budget Y′, and `W(Y′)≥w′` held with W taken
  from the computed path — a nontrivial check that no row beyond the computed path is missing.
* Stress of (1) beyond fresh rows: **all** primitive least-lift admissible rows with `y≤1500` at p=1129, 2521, 9601
  (≈3.4·10⁵ rows each), all assertions pass (unpaid: K,H,D≥1, `h≤⌈n/3⌉`, `4xyD≥npH`, `w′<nθ`).
* Split column: independent trial division confirms (e.g. 2521: 631 | 31·61; 3361: 29² | 2521 → no). All ten
  primes are in hard classes mod 840.
* §3 numeric spot check (`rev_window.py`, δ=0.05): at 28743961 (d=1…16) and 695689 (d=1…8) an opposite-sign m is
  found within ≤5 steps, the charge identity holds exactly, `x<y≤⌊p/d⌋`, and `W(⌊p/d⌋)` from the path dominates.

Replay:
```
(ulimit -v 3000000; g++ -O2 -std=c++17 -o /tmp/revf data/z108/xreview/rev_fresh.cpp
 for p in 1129 1801 2521 3361 9601 29761 51769 67369 695689 28743961; do timeout 900 /tmp/revf $p 300 > /tmp/z108rev.PUqG/mine.$p; done
 uv run --offline --no-project python -B data/z108/xreview/rev_dual.py 1129 1801 2521 3361 9601 29761 51769 67369 695689 28743961
 uv run --offline --no-project python -B data/z108/xreview/rev_dual.py stress 1500
 uv run --offline --no-project python -B data/z108/xreview/rev_window.py 28743961 /tmp/z108rev.PUqG/mine.28743961)
```
(`rev_dual.py` reads paths from `/tmp/z108rev.PUqG/mine.<p>`; adjust if replaying elsewhere.)

## 3. Non-covered dependencies

* Burgess (unconditional, prime modulus, translated intervals, uniform in shift) — standard; used correctly.
* z102 §1 (n≤3 pays; only n≥2 actually needed) and §10 (fresh ⇒ primitive; terminal-portion `T<4q`) — previously
  cross-reviewed, not re-audited beyond the quoted lines.
* z102 §§11,14 U-run (`m=l=9`, so `K=5`, `h=1`, `T=2`): arithmetic rechecked (`x/r+y/s≈0.80`), construction itself
  taken from z102.
* cktang88 `PairedNorm.md` link not fetched; it only names the split filter and is not load-bearing.
* Completeness of both engines rests on the same elementary reduction (least y per (x,d)); the implementations and
  pruning are independent.

## 4. Optional (not MUST)

1. Label: the §5 data can be upgraded from "EVIDENCE, single engine" to **CERTIFIED (two independent engines, these
   ten inputs)** at export; the support verdicts are exact rational comparisons.
2. §1 H=0 step: "n≥4 from z102 §1" — only n≥2 is used (`h≤⌈n/3⌉<n`); harmless.
3. §4 corollary: GRH is used only through `q≤p^(1/8−ε)/4`; the corollary holds unconditionally at every p with that
   bound (unconditional Burgess `q≪p^(0.152)` does not suffice). One clause would make this explicit; optional.
4. Theorem: it is in substance a size comparison (`w′<nθ` against the envelope `≫p^(1/4−δ)θ³`); the note's
   BARRIER-SCOPED triage and "no converse" wording already reflect this. No STATUS change warranted.
