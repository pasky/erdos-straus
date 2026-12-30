# REVIEW_HECKE_OPUSC — hostile cross-lab review of `notes/z133/HECKE.md` §§5–7 at `d05dccd82`

Reviewer: Claude Opus (side agent z133-rheckec), independent of the Astra author. Object: `git show d05dccd82:notes/z133/HECKE.md`, the
only file in `git diff 83693d2c6..d05dccd82` (no scripts or data in the diff). Focus is the new second result (§0 second block, §§5–7).
§§1–4 were checked only for the §1 toy replay and the interfaces §§5–7 use (identities (2)–(5)).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES; no fatal flaw found. Every deduction in §§5–7 that I checked by hand holds,
with the exponent margins stated. The fixes are about scope, priority and framing. Two matter: the ES-solution corollaries follow at
once from Elsholtz–Tao, and the "one remaining split prime" test is dead outright, not just statistically.

## 1. What was checked, line by line (by hand)

* **(3) and the definitions.** `X=kC−AB=(p+k)/4` and `1/X+1/(pC)+AB/(pXC)=4/p` hold.
* **(8) supply.** `m∤4Hℓ` (by `m∤H`, and `4pℓ²≡−1` forces `m∤ℓ`), so `q≡−m⁻¹ mod 4Hℓ` makes sense.
  * Since `m≡3 (4)`, we get `q≡1 (4)` and `(−p/q)=(q/p)`, an independent character mod p.
  * The count is `≍p^.8/(mℓH log p)≥p^.72/(16H log p)`. Under GRH the error is `≪p^.39 log²p`. The modulus `≪p^1.111` exceeds x,
    so GRH (not BV or SW) is genuinely needed, consistent with the label.
* **Item 1, the genuine starts.**
  * `F|p+4T²`: mod m because `U²≡−p/4` (from `4ℓU≡1` and `4pℓ²≡−1`), mod q by the chosen root.
  * `k_T≡3 (4)` from `F≡−1 (4)`. `p/4<k_T<p/2+o(p)`.
  * `(T,k_T)=1`: a common prime would divide p, and `T<p`. Hence `(T,X_T)=(T,C)=H·(h,C/H)=H` after the sieve.
  * `(V,h)=1` with `V=X_T/H` follows from exact credit H.
  * The ISLAND §1 identification is G=1, y=H, V=X_T/H, debt h, z=C/H, second slot pC. I checked it against ISLAND §1
    (`kc=v+αaz²`, `α=p/T` there).
  * The sieve fraction `φ(n)/n≥2^−ω(n)` and the progression length `≍p^.1/H≥p^.049` are fine.
* **Item 2, the routing.**
  * A box state is determined by the unit `A mod q`, using CRT over `H,m,q`, which are pairwise coprime. Shears never change
    `A mod q`, so the conjugation is really needed.
  * A division step costs ≤3 edges: `(A+eHF)/r≤HF`, the product `≤r(HF)²`, and `k≤p/F+4rH²F≤16p^.962<p`.
  * The invariants `H|A`, `A≡U (m)` (from `r≡1 (m)`) and `r∤HF` all hold.
  * Under GRH, `|Eψ(r)|≤p^{−.01+o(1)}`: a twisted sum `≪p^.03log²p` over `|R|≫p^.04/log p`. With 80 draws,
    `q·p^{−.8+o(1)}→0`. So 80·3+4=244≤260 edges.
  * Note: the `o(1)` hides `(log p)^{240}`, so the onset is astronomically large. No onset is claimed, so this is acceptable.
* **Item 3 (Weil).**
  * `J=p^.66/(Hm)≥p^.589/2<q`, so there is no wraparound.
  * Main term `J²/q≥p^.398/4`. Error `√q log²q≤p^{.39+o(1)}`, with the axes giving Ramanujan sums. The margin is only `p^.008`, but it is valid.
  * Distinct left cosets: at fixed F the kernel line `(F,−2B)` determines `B<p`, and then `A<F`. The X count loses `τ(AB)=p^{o(1)}`.
  * The sizes `k≍p^.68` and `k−k′≍p^.60` check.
* **§7 static.**
  * `FV=pz+αyh²`. Type I is excluded because `p|FV` while `F,V<p`.
  * The Hℓ-strip uses `τ₃(Hℓ)=p^{o(1)}` choices. The smallest pair has product `≤(U/H)^{2/3}`.
  * Fixing the pair fixes the third factor mod m (`4Gyz≡1`), and then h lies in ≤2 classes mod m.
  * The three fixed integers check: `pz+yh²`, `p+4Gy²h²` (×4Gy) and `4Gpz²+h²` (×4Gz).
  * Ratio: m cancels, giving `Z(ℓH)^{1/3}p^{−.8/3}≤p^{−.0047}`. This is correct.
* **§7 direct.**
  * The three divisibilities check: `V+αyh²`, `p+4αGy²h²` and `4GV²+αph²`, the last using `4GyV=p+d`.
  * The multiplicity of d among the (q,T): `T<d`, at most `2^{ω(d)+1}` roots, and T fixes F.
  * Ratio `p^{.08+2/3−.9}·mℓ·H^{4/3}≤p^{−.0053}`, and the "more than half" deletion gives the same exponent. Correct.
* **The ES corollaries.**
  * Rav's two-divisor criterion with gcd reduction is valid because `(F,C)=1` and `(d,X)=1`.
  * Both p-free summands are `≤2C<F`. For the direct slot, the p-carrying cases give α=p or α=1 (both carry p, `d∤p`), so the
    `h=1` cases cover everything.

## 2. Independent replays (EVIDENCE; `mktemp -d`, uv + sympy, `ulimit -v 2e6`, each run <45 s)

1. **§6 example at `p=1008114241`.** All of the following confirm:
   * p is prime, `p≡1 mod 840`, `(p/11)=−1`;
   * `11|4pℓ²+1`, `F≡15 mod 16`, `(−p/29)=1`;
   * `k_T=255551855≡3 (4)`, `X_T=315916524`, `(T,X_T)=2`, and `T≡U mod 11`.

   All 9 path pairs are states: `319|p+4AB`, H and m conditions, `k≡3 (4)`, `0<k<p`. All 8 edges are legal:
   * the shears are multiples of 638;
   * the conjugations are by the primes 947 and 67, both `≡1 mod 11`.

   The pair (40,40) fails: `p+6400≡21 mod 29` and `≡0 mod 11`. The note's restricted enumerations are empty. **Stronger:** a full
   Rav check over all coprime divisor pairs of `pC` and of `pX_T` is also empty, so neither slot lies in any ES solution.
2. **§1 toy at p=409.** `k=87`, `X=124`, `k′=11`, and `4/409=1/105+1/12270+1/5726` exactly.
3. **§7 identities on actual lifts.** At `p=10000169` I took every direct `d<2400` and every factorization `X=GyV`, with `h≤5`,
   `(V,h)=1` and `α∈{1,p}`. This gives 1363 lifts, with 0 failures of the following:
   * `FV=pz+αyh²` with `F=4Gyz−1`, and the three static divisibilities by F (α=1);
   * for α=p, `F≥p` or `V≥p`, which confirms the exclusion mechanism;
   * both derived direct divisibilities by d.

**Not checked:**
* no numerical test at the asymptotic sizes, which is impossible since `m≥p^.02` prime `≡3 (4)` needs astronomically large p;
* no audit of GRH's Lean status (z84) or of GRH⇒prime-character bounds;
* §§2–4 and the (R)/GLN material;
* no priority search beyond the ET point below.

## 3. Required fixes (by location)

1. **§0 second result, §5 item 4 last sentence, §7 "An ES solution…" and "This also covers any ES solution" (priority/strength).**
   The ES-solution corollaries are immediate from Elsholtz–Tao, `f(p)≪p^{3/5+o(1)}` for prime p (as already recorded in
   `DEPTH_ASPECT.md` §3). The ES solutions have at most `3f(p)=p^{.6+o(1)}` distinct denominators, while:
   * there are `#q≫p^{.669}` choices of q;
   * there are `#X_T≫p^{.718}` distinct `X_T`;
   * the per-q majority version also follows, since `p^{.6}/p^{.049}≪#q`.

   Say so, and state that only the debt thresholds `p^.225` (static) and `p^.08` (direct) go beyond ET.
2. **§0 "One prescribed split prime is left to test", §5 item 2, §7 "Meaning" ("only one remaining split prime… the funded
   pair passes at m").** This is a near-miss framing that the arithmetic contradicts.
   * The joint target (U,U) needs `q|4pℓ²+1`.
   * Since `q≥p^.78/2`, we have `q²>16p^{1.12}≥4pℓ²+1`.
   * So for each `(m,ℓ)` **at most one** q of (8) passes, deterministically. No §7 statistics are needed.

   State this explicitly. "Accessibility" of A=U or B=U separately is reachability in a Cayley graph on `(ℤ/q)^×` and carries no
   payment content.
3. **§0 "In particular neither integral denominator there can be in any ES solution".** Scope it as in item 4: for all but
   `o(#q)` q of (8), and for at least half of the item-1 starts at each retained q.
4. **§5 end, "inside the usual square-root budget".** This is undefined: here `T≍p^.9≫√p`. Define the budget (e.g. `4T²<pF`, i.e.
   `k_T<p/2`) or delete the phrase.
5. **§0 second-result label.** Add that nonvacuity, i.e. the existence of inputs (1), uses §2's PNT+GRH m-count, which is
   independent of (R). As written, (1)'s supply is only argued inside the (R)-conditional §2 theorem. Optionally note that the
   margins are thin (`p^{−.0047}`, `p^{−.0053}`, `p^{.008}`) and that routing hides `(log p)^{240}`, so there is no effective onset.
6. **Triage.**
   * §§5–7 BARRIER-SCOPED is acceptable only as a **merge** into the existing FRONTIER §6 retention line ("Reusing an arrival…",
     ISLAND/EIGHTH/HINGE "payment retaining the second denominator"). The root cause is the same: a retained generic
     denominator is divisor-sparse.
   * It does not justify a new line, and certainly nothing in STATUS (the STATUS delta "none" is correct).
   * The ES-solution part on its own is NULL (it follows from ET).

## 4. Debate and challenge (assessment)

* **Is it a barrier?** Only weakly. It shows that a method that fixes a generic static slot `pC≈p^{1.8}` and then walks a
  bounded-diameter determinant-p graph cannot certify low-debt payment there. The walk adds nothing: the obstruction is pure
  divisor sparsity of the fixed integers, which holds whether or not the states are reachable. "In spite of accessibility" is
  rhetorically stronger than the content.
* **Falsifier screens.**
  * F1–F4 are inherited from §4.
  * §§5–7 use primality of p (unramified index, the determinant argument and `(T,k_T)=1`) and numerator 4 (`4C=F+1`, `4X=p+d`).
  * There is no assertion at 105, 4545, 8/131 or 8/241. No conflict was found.
* **Labels.**
  * "PROVED relative to Dirichlet GRH" follows the repo's z84 convention (Lean-checked Dirichlet GRH, unrefereed), with the
    transfer not formalized. This is acceptable as written.
  * Weil and elementary inputs are correct as listed.
  * "Independent of (R) or GLN" is correct for §§5–7 proper.
