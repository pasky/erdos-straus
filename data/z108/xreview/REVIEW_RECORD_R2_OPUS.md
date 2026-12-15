# z108 RECORD R2 — hostile cross-lab review (Opus), addendum to `REVIEW_RECORD_OPUS.md`

Date: Dec 15 (z108). Target: `ceb141d88` `notes/z108/RECORD.md` (§§0–5 amendments, new §§6–8) and
`scripts/z108_record.py`. First pass: `REVIEW_RECORD_OPUS.md` (`c0bb0a3a0`, at `a3be1fc8a`).
New reviewer replay: `rev_r2.py` (this directory). I also reran the author's updated script against the z102 engine:
it exits 0 and prints the triangle rows and the unchanged §5 table.

**Verdict: ACCEPT R2, with one SHOULD correction.** In §7, Type II common primes divide `jk−1`, not `jk+1`. None
of the stated bounds change. No MUST fixes, no ES claim, and triage BARRIER-SCOPED with no STATUS delta is correct.

## 1. Amendments to §§0–5 (my first-pass items)

| item | verdict |
|---|---|
| §0 label: §5 is now "CERTIFIED (ten inputs, two independent engines)" | correct; matches my §2 replay |
| §0 Review line cites `c0bb0a3a0` and marks §§6–8 as unreviewed | correct (this addendum now covers them) |
| §1 H=0 step: "an unpaid row has n≥2" | correct; that is all the step needs |
| §4 corollary: holds whenever `4q≤p^(1/8−ε)`, which follows eventually from GRH | correct; on the terminal portion `n≤dn<4q` (z102 §10) |
| §5 heading and replay attribution | correct |

## 2. New claims, verdict by claim

| claim | verdict | check |
|---|---|---|
| §6 inventories I `(pk+1)/4` and II `(p+k)/4`: the explicit completions | correct | I: `4·eC/(UV)·UV−pek=e`. II: `1/C+(U+V)/(pCe)=(p+k)/(pC)=4/p`. |
| §6 `Q≡−1 mod k` under (4) | correct | `K≡0, d≡0 mod k` ⇒ `As≡−Br` |
| §6 T=−2: `k₀\|r−s`, `K\|4a²,4b²`, `k₀\|a,b`, `k₀\|n` | correct | `(r−s)²=4KH`. `K\|4a(a+b)−4ab`. `nB=dx+ap` with `k₀\|d`, and B is a unit mod k. |
| §6 T=2: `k₀\|r+s`, `2a,2b≡−1 mod k₀`, `gcd(n,k)=1` | correct | `(2a+1)+(2b+1)≡0 mod K` ⇒ `K\|(2a+1)²`. A prime of k dividing n would divide `ap`, hence a and also `2a+1`; p is excluded since `k≤d<p`. |
| §7 `Q_i=(y_i s_i)/(x_i r_i)·R_{r_i}/R_{s_i}` and `Σb_j=0` | correct | `4xA=R_r`, `4yB=R_s` |
| §7 (5), relative to the explicit integer abc of z99 ENDPOINT §1 | **correct after the Δ fix** | The identity `rR_s+(s−r)=sR_r` holds, and `sR_r` is the largest term. Prime accounting: B₀; the target, via `Δ_r,Δ_s`; overlap with the other active label, via `s−r`; later labels, via `(j−r)(j−s)`. The radical bound is `≤4B₀k²Z³`. The left side satisfies `prs/g≥pr≥p`. **Error:** in II, `p≡−k mod ℓ` gives `pj+1≡1−jk`, so `Δ_j=jk−1`. Counterexample to the printed `jk+1`: p=1790209, k=7, j=187 gives `gcd((p+7)/4,187p+1)=218`, which divides `jk−1=1308` but not `1310`. Because `jk−1≤jk`, the estimates `Δ_rΔ_s≤4rsk²` and the dense `L⁶` bound are unchanged. Also `jk−1≠0` since `jk≥9`. |
| §7 dense pools: `L≤0.999 log p` forces every `b_j=0` | correct | The primes are all `≤L`, and `Δ_rΔ_s≤L⁶` (II) or `≤L⁴` (I). We get `p≤C₀[4L⁶e^((1+o(1))L)]^(1+δ)`, and `0.999(1+10⁻⁵)<1`. |
| §7 fresh prefix `y≤0.199 log p` | correct | From `nr=y+lx` and `ns=x+my` with `l,m≤4n−3`: `r<y/n+4x≤5y` and `s<4y+(x−3y)/n<4y`. Also `k≤K<4n≤16y²≤L²` with `L=5y`. |
| §7 "what survives": balance ⇒ integral circulation on `r_i→s_i`; an odd exponent sum needs an odd cycle; the T=2 parity; no T=−2 edge if every `gcd(n,d)` is a power of 2 | correct | When `b=0`, `∏(s/r)^e=1`. The cycle space handles negative edges as reversed edges. Exponent-sum parity equals cycle-length parity. At T=2, `r≡−s mod k₀`, and k₀ is odd and >1. At T=−2, `k₀\|gcd(n,d)`. |
| §7 factor splitting: only primes of `Δ_j` survive | correct with the same `jk−1` fix | |
| §7 Hu comparison | conditional, scoped correctly | The fresh packet `(dx,dy,n/(pdxy))` has reduced numerator `n/gcd(n,d)`, because `gcd(n,pxy)=1`. The overflow is `N/gcd(N,4d)`. The packet map is injective, since `d=gcd(dx,dy)` for a primitive row. **Not covered:** `REFINE.md` is not in the `ceb141d88` tree (it is on `campaign/z108`), it has "Review: none", and Hu Thm 1.1 is itself conditional. The note uses no Hu input in (5). |
| §8 pointwise implication (three listed rows ⇒ a paid fresh maximum by budget 26) | **PROVED (elementary, rel. z102 §1 and z99 §1)** | `s=31` on rows 1 and 3 gives `13,20\|R₃₁/4`, hence `130\|R₃₁/4`, and `5+26=31`. At the first crossing of 5, `n′≤5`. n′=5 forces `(25,26)`, which is not coprime to n′. n′=4 needs odd coordinates with `4\|x+y` and `x≥20`, so `(21,23)` or `(23,25)`. These give `p≡5 (7)` and `p≡2 (5)`, neither possible at a hard prime (hard p mod 7 ∈{1,2,4}, mod 5 ∈{1,4}). |
| §8 triangle cycle `Q₂Q₃/Q₁=20/13`; the price is even while both inventories at 3 are odd (`p≡1 (8)`); the cycle space has dimension 1 | correct | Exact arithmetic in `rev_r2.py` |
| §8 occurrence at 1790209 | **reproduced independently** | `rev_fresh.cpp` gives a full fresh path byte-identical to the author's z102 engine. `rev_r2.py` brute force: the fresh rows to y=26 are exactly `(11,13,192)`, `(13,15,68)`, `(11,19,42)`, `(19,20,9)`, `(5,26,1)`. The r,s,K,T values match the table. (4) holds at k=3: `3\|d`, `3\|K`, `3∤ABrs`. Each Q is `≡−1 mod 3`, `d(5,26)=(31p+1)/520=106724`, and `χ(130)=−1`. |
| §8 persistence along `1790209 mod 4·lcm(1..26)²` (rel. Dirichlet), then §7 with F=1 at 3 (rel. abc) | correct | Characters depend on p mod 4x, least charges on p mod 4xy, `s` on p mod 4y, and r on p mod 4x given n. Also `d,A,B mod 3` depend on p mod 12xy, and `m,l,K,h,T` are fixed by `(x,y,n,r,s)`. **Spot check:** six random primes of that progression (≈10²⁶–10²⁷) in hard classes reproduce the identical fresh rows, table data, (4) at 3, the 20/13 cycle and the (5,26) payment. Labels ≤55 give a dense pool once `log p≥55.1`. |
| §8 "51769 has no repeated labels among unpaid rows" | reproduced | 24 distinct labels, computed from my engine's path |

## 3. SHOULD / optional

1. **SHOULD:** §7 proof, change "`Δ_j=jk+1` in II" to "`Δ_j=jk−1` in II". The "factor splitting" paragraph inherits the
   same Δ_j. No bound or conclusion changes.
2. Optional: give the §0 R2 label the exact input, i.e. "rel. the explicit integer abc inequality of
   `notes/z99/ENDPOINT.md` §1 (external Lean claim, unrefereed)". At present it says just "integer abc".
3. Optional: the §8 occurrence can move from "EVIDENCE, author only" to **CERTIFIED** at p=1790209 for y≤26.
   Evidence: two independent brute forces plus two full-path engines. The progression persistence is now also
   numerically spot-checked.
4. Optional: label 31 occurs a third time, as `r` of the intervening unpaid row `(13,15)`. This is harmless, and it
   strengthens "repeated vertex".

## 4. Replay
```
(ulimit -v 3000000; g++ -O2 -std=c++17 -o /tmp/z108rev.PUqG/revf data/z108/xreview/rev_fresh.cpp
 /tmp/z108rev.PUqG/revf 1790209 300 > /tmp/z108rev.PUqG/mine.1790209
 /tmp/z108rev.PUqG/revf 51769 300 > /tmp/z108rev.PUqG/mine.51769
 timeout 600 uv run --offline --no-project python -B data/z108/xreview/rev_r2.py)
```
Not covered: the external effective-abc Lean proof (as in z99 ENDPOINT), z99 §1 (that n=1 payments have opposite
signs; checked numerically here), `DONOR.md` §1 (motivation only), and `REFINE.md` / Hu (conditional, only in the
comparison paragraph).
