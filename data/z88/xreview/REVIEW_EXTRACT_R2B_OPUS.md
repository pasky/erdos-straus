# Hostile cross-lab review R2b: `notes/z88/EXTRACT.md` §§11–13 (ef6b1410f..5318d56ac)

Reviewer: Claude Opus. Audited `git diff ef6b1410f 5318d56ac` (EXTRACT.md only changed among old files) and
`git show 5318d56ac:scripts/z88_extract_balanced.py`. Replay on a `git archive 5318d56ac` extract; independent checks in
`/tmp/z88r2b/{r2b,gen,cubgen,sweep}.py` (sympy divisors/Jacobi; no author code). Prior: R1 f7999a0af, R1b d2352dd90,
R2a aaad83ff1.

## Verdicts

| item | verdict |
|---|---|
| prior fixes: R1 full-line assert, R1b W1 (`m≥2|B|+2`), R2a optional context line + Hall–Tenenbaum credit | **present** and correct; old scripts unchanged |
| §11 square test ⇒ actual Type I split (4) | **correct** (all identities re-derived) |
| §11 squarefree-B remark (two-term/Type II hit) | **correct** |
| §11 gap: `p>8a²k³B⁵` ⇒ square test or (5) | **correct** (every case re-derived) |
| §12 cubic test ⇒ actual split, incl. `B|EM`, `k²|E`, `C≡3 (4)` | **correct** |
| §12 completeness (8) and `C=o(p^{3/4})` corollary | **correct** |
| §12 scales `√p`, `p^{2/3}` and pencils | correct as orders; pencils only spot-checked in form (integer, no primality — as stated) |
| §13 examples | **replayed independently**, all as stated |
| scope / signs / §0 | accurate; no ES claim; NULL triage acceptable |

**No mathematical error found; no required fixes.** Scoped acceptance warranted for §§11–12 as PROVED (elementary) and §13 as
EVIDENCE.

## 1. §11

* Square test: `X=aC−1=(aB+√Δ)/2` is the positive root of `X²−aBX−Bq=0`; with `Bq=pa+1` this is equivalent to
  `aC²−2C−aBC+B=p`, i.e. `p+C=(C−B)X` ✓. `B|X²` (`Bq≡X²`), `k=B/G` has `v_r(k)=max(0,m−n)≤m/2`, so `k²|B` ✓;
  `4|C−B` from `C≡B≡3` ✓. `4ekl=(C−B)X=p+C`; `4el²=(C−B)X²/B=(C−B)(q+aX)` ⇒ `4el²+1=Cs` ✓; `4elt=ps+1` ✓; Type I
  decoder `ekl, ekt, pX_s` ✓. Squarefree B: `B|X`, `Y=(C−B)(X−1)/4`, `1+(X−1)≡0 (B)` gives
  `4/p=1/Y+1/(pYx₀)+1/(px₀(C−B)/4)`, `x₀=X/B` ✓.
* Gap: `C=4ekl−p>0` (from `4/p>1/(ekl)`), `ekl≤2p/3`, `C≤5p/3` ✓. `4elh=(C−B)(aC−1)` (via `4el=(p+C)/k`,
  `4el²=sC−1`, `Bs=a(p+B)+1`) ✓; (6) by reducing `ak²·4elh` mod l with `h≡akC` ✓. Cases: `C<B ⇒ 0<|h|<kaB²/p<1` ✓;
  `C=B ⇒ l=ak ⇒ a|Y ⇒ u=1` ✓; `Bl>3kaC/8` ✓; `h=k` ⇔ (4), and then the test formula reproduces C with `C≡3 (4)`, `C>B` ✓;
  `h=akB ⇒ 4ek²=(aC−1)/a²` nonintegral for `a≥2` ✓; `h<k` and `k<h<akB` contradict `p>8a²k³B⁵` with the stated
  intermediate bounds (`64k³aB⁴/9`, `64a²k²B⁵/9`) ✓; `h>akB ⇒ l<h²` ⇒ (5) ✓.

## 2. §12

* `C−B=4EM/B` (using `V+2B=4aE`); `B|EM` by the r-adic case split (B odd, `(a,B)=1` ⇒ `v_r(V)=v_r(E)` when
  `0<v_r(E)<m`, M a unit) ✓. `p+C=4Ez`, `aC−Bz=1+aW`, `aC−1=W(1+aW)/B` ✓, hence `sC=4Ez²+1` (expanding and using
  `qB=pa+1`) ✓; `Ez²=(sC−1)/4∈ℤ` ⇒ `k²|E` ✓; `4elt=ps+1` ✓. Monotonicity ⇒ uniqueness of E ✓.
* (9): with `C=(Bl+h)/(ak)`, `4ak²elh=(Bl+P₁)(Bl+P₂)`, `P₁P₂=jl` ⇒ (9) ✓; `h|(j−akB²)(j−kB)` ✓.
  `j=kB`: `4ak³e=B(h−akB+k)` forces `v_r(h)=v_r(k)` at `r|a` and then `v_r(h²/(ak²))=−v_r(a)<0` ✓.
  `j=akB²`: `h=k(1+aW)`, `l/k=WM/B²`, C = cubic formula, `p+C=4El/k` ⇒ (7) ✓. *Nit (optional):* `V>0` is asserted;
  it follows since `h>akB ⇒ W≥B` and `V=0` would give `Y=0` in (7).
  Remaining: `h≤(j+akB²)²`, `C²>pB`, `C>2B`, `h≥kaC²/(12p)` (actually ≥`3kaC²/(32p)`), `j<8kaBC³/(3p²)`; the two
  alternatives give `C²≤48kaB⁴p` or `C⁴>3p³/(1024kaB²)` ✓. Corollary: (5) gives `C≫p^{2/3}`, incompatible with
  `C≪p^{1/2}`, so `C≫p^{3/4}` ✓.
* Quantifiers: fixed a, B, k and p large; the note correctly disclaims any uniform k bound on real solutions and any claim
  that §10's rows succeed ✓. Assumption `u>1` (used only at `C=B`) is stated ✓.

## 3. Replays

* Author script at 5318d56ac runs clean; output matches §13.
* **Exhaustive parametrised stress test** (`gen.py`): all `(a,B,k,h,l)` with `2≤a≤6`, `B≤39`, `k≤3`, `h<3000`, `l | (h−akB)(h−k)`
  that close to a consistent row (2) + split (integer p, no primality — the proofs are elementary): 7991 instances, 525
  with `u>1` and `p>8a²k³B⁵`. Of these, 0 with `h<akB, h≠k`; 493 with `h=k`, all reproduced by the square formula; 1 cubic
  (`j=akB²`); 0 with `j=kB`; 0 violations of (5) or (8).
* **Cubic chain on pencils** (`cubgen.py`): every `E` with `B²|EVM` and consistent row, `a≤6`, `B<80`, `E<4000`: 1573
  instances; asserted `B|EM`, `C≡3 (4)`, `C>B`, `k²|E`, `4elt=ps+1`, exact fractions, and `j=akB²` ✓.
* **Square test sweep** on real Mordell primes in `[10⁶,6·10⁶]`, negative `B<200`: 208 971 rows, 28 passes, each asserted
  to yield an exact Type I solution; no cubic passes in that range (expected scale).
* §13 independently: 1299601 (121), 4189609 (529), 44908983961 (121) prime ✓. B=99: `a=u=53` at both; independent
  two-term test (`d|N²`, `N=pY`, `d≡−N (B)`) fails at both ✓; square split `(C,k,l,t)=(335,3,538,6728387)` at 4189609 ✓,
  none at 1299601. All seven 1299601 rows: square and cubic fail ✓ (and 0 splits, R2a). B=11 (`a=9`, `u=3`): no two-term,
  no split ✓. Transfers `B=43,(b,t)=(31,1)`, `B=71,(54,1)`: `t≡ab (B)`, `s′=975, 339`, triples exact ✓ — note these are
  also two-term completions at Y (independent test: True at B=43, 71). Cubic: `p=44908983961,B=55,a=u=9`,
  `E=1430`, `(C,k,l,t)=(48082479,1,7859627,7340883212)`, `j=27225=akB²` ✓. 28921/B=23: both tests miss, outside hypothesis ✓.
* The script's two-term criterion (`d|Y²`, `B|d+Y` or `B|4d+1`) is equivalent to `∃d|p²Y², d≡−pY (B)` (p-powers 1 and
  0/2 respectively, using `p≡4Y (B)`) ✓.

## 4. Optional

* Notation reuse: `M` (§12, `1+aV`) vs `4f²p+1` (§§2–4); `D=(Bs−1)/4` (§11) vs seed set D (§6) and `D|Y` (§10); `C` in
  §§9–10 (complementary factor) vs §§11–12 (lift). A one-line glossary would prevent misreading.
* State why `V>0` in the `j=akB²` branch (see §2).
* §13 "escaping" examples: say explicitly they are two-term completions at Y (Type II-like), to avoid reading them as
  a new mechanism.

## 5. Not checked

`OVERLAP.md` §§4,8–9 at 9db8749e3 (only quoted); the 840a pencil-step claim beyond the mod-B invariance; the "Remaining
gap" assessment; external papers.
