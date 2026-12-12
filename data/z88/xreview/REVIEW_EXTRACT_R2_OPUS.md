# Hostile cross-lab review R2a: `notes/z88/EXTRACT.md` §§9–10 (379f07311..ef6b1410f)

Reviewer: Claude Opus. Audited `git diff 379f07311 ef6b1410f` (EXTRACT.md) and `git show ef6b1410f:scripts/z88_extract_digits.py`.
Replay on a `git archive ef6b1410f` extract (`/tmp/z88r2/arch`); own independent checks `/tmp/z88r2/r2.py` (sympy, divisor
enumeration, no author code). Earlier: R1 f7999a0af, R1b ce30260c9/d2352dd90.

## Verdicts

| item | verdict |
|---|---|
| R1b W1 (m even) | **closed**: §6 now `m≥2|B|+2`, "detecting three guarantees four", "one guarantees two" — correct |
| §9 identities (2) | **correct** |
| §9 exact supply count / bijection B ↔ row, relative-deficit equivalence | **correct**; brute bijection at 25 Mordell primes |
| §9 rigidity (3), incl. "prime q ⇒ no rescue" | **correct**; 3745 rows/1181 splits, every Q|q in every bin: 0 violations; 229 prime-q rows with `a∤Y`: 0 splits of any kind |
| §10 Θ(H) supply for every large Mordell p (Burgess+Mertens+spectrum) | **correct** (proof checked; see attribution note) |
| §10 `p^{(1−3α)/4}` for all rows, `p^{(1−2α)/4−o(1)}` for all but o(H) rows at fixed p | **correct** |
| §10 local version (requested `D|Y`) | **correct** |
| §10 different-row identity | **correct** (verified algebraically and on every instance in the rigidity run) |
| §10 tests (1801…28921, 1299601, 3153419441929) | **replayed exactly**, independently |
| scope / quantifiers / §0 | accurate; no ES claim; NULL triage acceptable. Optional credit line (§4) |

**No mathematical error found. Scoped acceptance warranted** for §§9–10 as PROVED (§9 elementary; §10 rel. Burgess, Mertens,
Hall–Tenenbaum/Granville–Soundararajan) and the tests as EVIDENCE. No required fixes; optional items in §4.

## 1. §9 identities, supply, bijection

* `q|X_s ⇒ q|pa+1`; `4qY=ps+1=pq+qB ⇒ 4Y=p+B`, so `B≡3 (4)`; `qB≡1 (p) ⇒ (B/p)=(q/p)=−1`; `4Y≡B (p) ⇒ Y` negative;
  `4aY=a(p+B)=qB−1+aB=Bs−1`; the a/s formula follows ✓. Direct payment `b=q,t=a` is the §6 decoder (valid for composite s) ✓.
* Construction: `a=(−p^{−1} mod B)∈[1,B−1]`, `gcd(a,B)=1`; `ps+1=q(p+B)` ⇒ `s≡3 (4)`; `s≤p ⇔ B(B−1)≤p−1` ✓.
  Converse `a<sB/(p+B)≤B` ✓. Injectivity: `|a/B−a′/B′|≥1/H²` gives `|s−s′|≥p/H²−(H+1)>0` since `(H+1)³<p` ✓ — hence
  also "one digit each". Cutoff equivalence both directions ✓ (`B<H+1` uses `s>1+H/p`).
* **Replay:** for the first 25 Mordell primes ≥1000 with maximal H, the set `{(s,q): s≤p, s≡3 (4), negative q|X_s,
  a/s≤H/(p+H)}` by brute force over all s and a equals the B-construction, with distinct s.

## 2. Rigidity (3)

Re-derived both cases. *Unused Q:* `et≤2CY/s<CB/(2a)`, `s|4aet²−C`, nonzero because `gcd(a,q)=1` (from `qB−pa=1`) and
`a=1⇒a|Y`; `|·|<max(C,C²B²/a)≤C²+C⁴B²/4` for C≥2, and C=1 impossible since `B²<p/B≤s` ✓. *Used Q:* `ar≡Ct (s)`;
integer equality ⇒ `a|t|CY ⇒ a|Y` ✓; `ar>Ct ⇒ s|4et²+1` with `et<CB/4` (uses `(C,s)=(q,a)=1`) ✓; `ar<Ct ⇒
s|4a²er²+C²` with `er<C²B/(4a)` ✓; C=1 excluded ✓. The statement is about integer divisibility `Q|b,t` or `e`, so it holds
also when `gcd(q,Y)>1`, as claimed. Corollary: prime q with `a∤Y` ⇒ the row has **no** Type I split at all — strong, and
confirmed (229 rows, 0 splits). Numerically (3) was checked for *every* divisor Q of q dividing each bin (stronger than the
author's per-allocation check).

## 3. §10 supply theorem and estimates

* Vinogradov step: Burgess at `p^γ`, `γ>1/4`, gives `(1/2−o(1))x` negatives ≤ `x(L+log(γ/β)+o(1))`, so `L≥c>0` when
  `γ<β√e` ✓ (`β>1/(4√e)≈0.1516` makes `γ>1/4` possible).
* Positive proportion of positive `m≤Z/ℓ`: real-valued spectrum lower bound `δ₁≈−0.65700>−0.7`, uniform over all
  multiplicative `f:ℕ→[−1,1]`; no zeros as `m<p`; `Z/ℓ≥p^{α−β}/3→∞` ✓. Then `Σ_{χ(n)=−1}ω₋≥κZL`, `Σω₋²≤Z(L+L²)`, Cauchy
  gives `≥κ²Z·L/(1+L)≥κ²Zc/(1+c)` — correct even though L may grow like `log log p` ✓. 2-power removal, `χ(2)=χ(3)=1`
  (Mordell ⇒ p≡1 (24)), bounded multiplicity ✓. Upper bound `≤H/4` trivially; so Θ(H) for **every** large Mordell p ✓.
  *Attribution (optional):* the `δ₁` lower bound is due to Hall–Tenenbaum (1991); Granville–Soundararajan's spectrum
  paper re-derives it. Fine either way.
* Distinct digits `≥#B/max τ(pa+1)=Hp^{−o(1)}` ✓.
* (3) with `s≥p/B`, `B≤p^α` ⇒ `C≫p^{(1−3α)/4}` (or `C≥√(s/2)`) ✓. Rows with `a≤H/V²` number `≤Σ_{a≤H/V²}τ(pa+1)≤H/V=o(H)`;
  otherwise `s≥p/V²` ⇒ `C≥p^{(1−2α)/4−o(1)}` ✓. Quantifier is "all but o(H) of the supplied rows at each fixed p", not
  almost all p ✓.
* Local version: `D|Y ⇔ B≡−p (4D)`; progression length `H/(8D)≥p^{1/4+ε}/8`, Burgess uniform in the shift after factoring
  `χ(4D)` ✓; `a∤D` forced under direct miss, so some prime power of a exceeds w ✓.
* Different-row identity: `pt+b≡b(pa+1)≡0 (B)`; `4et²·b=t·4ebt≡tp≡abp≡−b (B)`, so `B|4et²+1` using `(b,B)=1` (as `(Y,B)=(p,B)=1`);
  `bs′=z+t`, `ps′+1=4etz`, `s′≡3 (4)`; `b=1,t=a` returns s ✓. Exact-fraction triples checked on all instances.

## 4. Tests, scope, context

* Author script at ef6b1410f runs clean (all asserts) and prints the note's numbers. Independent replay: 28921 rows
  (11,19,23) with the single split (236,19899) at B=23 (`q=20119=11·31·59`, 31 unused) ✓; `1299601=1140²+1` (121 mod 840,
  `(H+1)³<p`): seven rows, costs 11,43,55,59,67,71,99, **0 splits each** by full divisor enumeration ✓;
  `3153419441929` (169 mod 840): 1394 rows, 1097 distinct digits, 6 direct ✓ (negative B ≈ 0.40 of `B≡3 (4)`).
* Scope: §0 correctly says supply of near negative divisors, "not the final payment"; the 1299601 example shows the
  supplied rows can all fail, so nothing here approaches ES; the every-p statements are only the supply count and the
  rigidity bound.
* **Context from the main GPT assistant (landing pages only, not audited; attribution corrected by director in 834f2954b):** §§9–10 use no GRH and are Type I, so no dependence on the Type II
  search-depth result under GRH (2612.00768v1); nothing in §§9–10 relies on a prescribed-c-kernel theorem (2612.00589v2).
  The §6 non-reliance sentence does not cover §§9–10; **optional:** repeat a one-line non-reliance/credit statement there,
  since §10's "request `D|Y` in advance" is a prescribed-factor device of the kind the second abstract may address. I could
  not judge overlap or priority without the papers.
* Optional: the prime-q no-split corollary of (3) is a clean scoped no-go (METHOD-CX / FRONTIER §6 line candidate).

## 5. Not checked

The papers named above; constants/effectivity in "sufficiently large"; §10 "Screen" B1–B6 paragraph (assessment); no
attempt to find a row where (3) is near-tight.
