# Cross-lab hostile review R5 (Claude Opus): z107 `notes/z107/LINES.md` §9 and fixes, 528ebab5f..30337c23a

**Reviewer:** Claude Opus 5.5.

**Assigned material:**
* `git diff 528ebab5f 30337c23a`: the new §9 and the Review line.
* The R4 fixes in `528ebab5f`, checked against `97fa35016`.

**Limits:** STOP was absent at the start and at the end. I ran only throwaway exact checks (§3) and originated nothing.

## 0. Verdict

**§9: ACCEPT. Both statements are exact, and the endpoints and strict inequalities are correct. I found no mathematical error.**

The two statements are:
* the inverse bill, which says arbitrary root lifts with a prime source recover every Type II output;
* the short-root criterion.

I verified both by a brute force over all 211 primes `p≡1 (4)` below 3000. There were 0 failures of the inverse bill and 0 mismatches between the predicted and actually realized short-root outputs (§3).

**R4 fixes in 528ebab5f: all applied.**
* **D1:** `data/z107/lines/neighbor.txt` is committed and the replay diffs against it. I re-ran it: byte-identical.
* **O1:** the 2521 payment is called a **parallel** exit (L=1, separation 3), consistent with §7.
* **O2:** "This checks only the chosen least-residue orientation, not all exits in O′".
* **O3:** B2 is cited to `FRONTIER.md` §3.
* The Scope says "(EVIDENCE, single prime)". The Review line records R4 and "§9 none".

## 1. The inverse bill (re-derived)

**Setup.** Take p≡1 (4) prime, k≡3 (4) prime, 1≤n<p, E≥1 and `k|p+4En²`, with `A=(p+4En²)/k`, `T=⌈A/(4En)⌉` and `D=4EnT−A`.

**Range of D.**
* `kA≡1 (4)` and `k≡3 (4)`, so `A≡3 (4)` and `D≡1 (4)`.
* By the ceiling, `0≤D<4En`.
* D=0 would need `4En|A`, which is impossible since A is odd. So `0<D<4En` exactly. (Endpoint D=1 is allowed and always divides T.)

**Forward direction (if D|T).**
* `p+kD = 4EnkT−4En² = 4Env` with `v=kT−n>0`.
* `n+v=kT=kDF`.
* Multiplying by F gives `pF+n+v=4EFnv`. The output `(Env, pEnF, pEvF)` pays exactly.

**Converse.** Take any Type II tuple `pF+u+v=4EFuv`, `u≤v`.
* `K=4Euv−p=(u+v)/F≡3 (4)`, so K has a prime factor `k≡3 (4)`.
* With `d=K/k` and `n=v`: `p+4Ev²=4Ev(u+v)−K=K(4EvF−1)`. So `k|p+4En²` and `A=d(4EvF−1)`.
* **Size condition** `n<p`: `p=4Euv−K≥4uv−(u+v)≥2v` (equality only at u=1 and E=F=1). So `v≤p/2<p`.
* **Strict inequality** `d≤K/3≤(u+v)/3≤2v/3<4Ev`. Hence `0<d/(4Ev)<1`, so `T=⌈dF−d/(4Ev)⌉=dF` and `D=4EvdF−d(4EvF−1)=d`.
* So the selector pays and returns `(E,F,v,u)` up to the order of arms.

**Conclusion.** With an uncontrolled root lift, "prime source plus exact least transfer" is literally Type II existence. The note's conclusion ("not a forcing argument") is correct.

## 2. The short-root criterion (re-derived)

* **Forcing n=u.** Require `2n<k`. If the root were the larger arm `n=v`, then `2v<k≤K=(u+v)/F≤2v`, a contradiction. So `n=u` and `u<v` (u=v is impossible for the same reason).
* **Payment.** With `n=u` and any prime `k≡3 (4)`, `k|K`: we get `A=d(4EuF−1)` and `T=⌈dF−d/(4Eu)⌉`.
  * If `d<4Eu`, then `T=dF` and `D=d`, and the selector pays this tuple.
  * If `d>4Eu`, then `D<4Eu<d`. A payment would have to give `kT=u+v=KF`, i.e. `T=dF`, i.e. `D=d`, which is a contradiction. So that source does not produce this tuple.
  * **Endpoint `d=4Eu` cannot occur:** d is odd, since K is odd, and 4Eu is even. So the strict `<` loses nothing.
* **Existence criterion.** Some prime k≡3 (4) dividing K has both `k>2u` and `K/k<4Eu` iff the largest such prime does, since it maximizes k and minimizes K/k. This is exactly the note's criterion. ✔
* **The E-interval.** Fix k, n and T with `2n<k`. Then `0<D≤T` (D|T) puts `4En(kT−n)` in `(p, p+kT]`. The E-width is `kT/(4n(kT−n))`, and this is `<1` iff `kT(4n−1)>4n²`. That holds since `k>2n`, `T≥1` and `2n(4n−1)>4n²` for n≥1.
  * **Endpoint subtlety:** E must exceed `L=p/(4n(kT−n))` **strictly** (D>0). If L is an integer, the only candidate `⌈L⌉=L` gives D=0, and no E works.
  * The note's "only E=⌈p/(4n(kT−n))⌉ can work" is therefore correct as a *necessary* candidate. It also excludes the integer-L case automatically. Optionally say so (O1).
* **Honest limit.** Uniqueness of E does not force `D|T`. A first-selector strict decrease does not pay (§8). The note claims no descent invariant and no forcing, and is scoped to ordinary Type II.

## 3. Checks (throwaway, exact integers, not committed)

* **Ranges.** All 211 primes `p≡1 (4)` below 3000. All Type II tuples were enumerated as in `z107_lines_level.py` (`K≤u+v` bounds).
* **(a) Inverse bill.** For every tuple and **every** prime `k≡3 (4)` dividing K, the selector with `n=v` returns the tuple. 0 failures.
* **(b) Short root.**
  * I ran the selector on every prime `k≡3 (4)` up to `2p`, every `n<k/2`, and every `E` in the forced residue class `E≡−p(4n²)⁻¹ (k)`.
  * Assertions along the way: `D≡1 (4)` and `0<D<4En` throughout, and `p+kD=4Env`, `n+v=kDF`, `pF+n+v=4EFnv` whenever it pays.
  * The set of realized outputs equals the set predicted by "largest prime `k≡3 (4)` dividing K has `k>2u` and `K/k<4Eu`, with `u<v`", at every p. 0 mismatches.
* **Replay.** The §8 replay (`z107_lines_neighbor.py | diff -u data/z107/lines/neighbor.txt -`) is byte-identical at 30337c23a.

## 4. Optional notes for integration

* **O1.** In the E-interval sentence, add "(strictly above the left endpoint since D>0; if that endpoint is an integer no E works)".
* **O2.** In the converse, note that equality `p=2v` is impossible (p is odd), so `n=v<p` is strict, and that `d≤K/3` uses `k≥3`.
* **O3.** State the short-root criterion's strictness explicitly: `k>2u` (strict, from `2n<k`) and `K/k<4Eu` (strict; equality impossible by parity).
* **O4.** §0 Result and Label do not mention §9. That is appropriate for an inverse/decision section. If desired, add a Scope clause: "§9: arbitrary root lifts recover all Type II; the short-root condition is an exact but unforced restriction".

No provider, auth or quota error occurred.
