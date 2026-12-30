# Hostile cross-lab review: z133 REFRESH §8 changes (`463c06889..67d0c31a3`)

Reviewer: Claude Opus 5.5 (side agent z133-rrefreshe). Author: Astra. Date of review: z133 wave.
Object: `git show 67d0c31a3:notes/z133/REFRESH.md`, the diff `463c06889..67d0c31a3`. The diff touches **only** the note (49 lines):
the §0 Extension paragraph, one sentence in §8.3, the new §8.5 (pooled test (E), onset α>4), the new §8.6 (L^{2+o(1)} endpoint, residue
obstruction). No scripts or data changed in the range.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§8.5–8.6. No CLAIMED proof or disproof of ES. Under (E),(F′) the
conclusion is still a conditional transfer down to polylog scale at a prescribed p. It is not ES, not debt one and not paid levels.
Required fixes are mostly about priority and form: the §8.6 obstruction is a special case of the existing z57 Type II witness barrier,
and the note does not cite it.

## 1. Coverage

Read line by line: the §0 block, §§5–7 (needed for (14), (W), (F), `a(b)`, the §7 path proof), and §8.1–8.6 in full at `67d0c31a3`.
I hand-checked every deduction listed in §2 below. Computational replay (`uv`, `ulimit -v 1e6`, `timeout 45`, scratch `mktemp -d`,
<2 s, one process):
* **Residue constraint, brute force.** Six hard primes `p∈{2521,2689,3049,3361,3529,3889}`, all `s<40`, odd squarefree `g|s`,
  `t|s/g`, `b<60` with `n=4bs−1<p`, all `c<n`, `(c,t)=1`, `n|c²+4pgt²`. That gives 35,772 edges and **0** violations of `(n/p)=−1`.
* **Linnik example, tiny case.** H=10, `M=840·2520`, prime `p=2116801≡1 mod M`. All `r≤10` are residues, as claimed.
* **Numerics.** `D=2.67436…>2.674`; `.8 log 2=.55452`; `D−.8log2=2.1198>2.119`; `D−.61=2.0644≥2.06`; `−.6+.8log2=−.0455<−.01`.

**Not checked:** §§1–4; the z131/z132 inputs; the details of z128 WILD2's smoothed explicit formula, beyond the standard shape;
whether (F′) or (E) is plausible beyond heuristics; the §7 cut bookkeeping beyond reading it; any Lean.

## 2. Substance, line by line

**§8.5 (E) and its consequences. Correct.**
* `μ_q = (Y/4)·2^J·(1+(−pg/q))·(φ(t)/t)/(Pq)`. This is right. The interval has length Y/4. Each split prime of P contributes 2 roots
  and q contributes `1+(−4pgt²/q)=1+(−pg/q)` roots. `(c,t)=1` is independent by CRT, because the primes of t are distinct from those of
  P and `q≫t`.
* The algebra from (E) to `M_i − T^{−.6}∑aCR ≥ T^{−.01}M₀′ − T^{−.6}∑aCμ ≥ ½T^{−.01}M₀′` holds, since `∑aCμ ≤ T^{.5545+o(1)}M₀′`.
  From it, `∑aCR ≤ T^{.6}M_i` and `M_i ≥ ½T^{−.01}M₀′` follow, because `M_i=∑aR_q` exactly: the edges are (tag, c), `c∈V_{i+1}`.
* **Companions bounded by C.**
  * Receiver side, fixed (c,q). `q∤4p` and `|gt²−g′t′²|<q`, so `gt²` is fixed, hence g and t. P is fixed as the unique residue
    `<4gt`. Each `h′` determines `b′=bh/h′` and at most one edge, so the companions number at most C_h.
  * Sender side, fixed (b,q). `q|4b(s−s′)` with `s,s′≤Z²<q` forces `s` fixed, hence n and P. For fixed g′,
    `q|(t′c−tc′)(t′c+tc′)` with `t′c+tc′≤YZ^{.75}<q`. Reducedness then gives at most one edge. A companion with `g′` is itself an
    edge, so `g′` passes the split test. Companions number at most C_g.
  * Every C is a function of the tag alone, so (E) really is linear in the root counts.
* **Missing-term bound.** `Y·2T^{.6}/M ≤ T^{−D+.61+o(1)} ≤ T^{−2.06}`. After the weight `T^{1.05}` the series is
  `∑T^{−1.01}` over T spaced by log 4. That is bounded (indeed `o(1)`, though only like `(log L)^{−.01}`), which is all that (F′)'s
  `≪1` needs. The `(log L)^{−.025}` loss comes from `∑T^{−1.05}`, unchanged.
* **The C_g saving.** `#{g′}≤3·C(2W,W)≤T^{2log2+o(1)}`, and each `g′≠g` saves `2^{−J}=T^{−1.2log2}`. With a different large prime
  this comes from an independent class condition on `l_t` or `l_h`. With the same large prime it comes from the nonprincipal
  `(g₀g′₀/·)`, whose conductor is `≤4Z²`, on P-primes `>T^{100}`. The P and small-prime ranges overlap, but the required distinctness
  removes `r|g₀g′₀`. This is fine.
* **M₀′ lower bound.** The p-twist restricted to the progression is nonprincipal. I add the observation that `(−g/q)` is constant on
  the class `q≡−P^{−1} mod 4s`, so the twist is, up to sign, `(q/p)·`(character mod 4s). This makes "ramified at p after projection"
  concrete. The unsmoothed error has relative size `L²φ(4s)/√Q = L^{2−α/2+o(1)}`, so α>4 is right. Brun–Titchmarsh for
  `k₁≤2h≤Z` is fine.
* **(W′) ⟹ (E).** Correct, using `M_i≥T^{−o(1)}M₀′`.

**§8.6 endpoint. Correct asymptotically.**
* The relative error is `(L+T²)φ(4s)/√Q ≤ (L+T²)√(sP/Y)`. We have `s≤Z²`, `P=Z^{o(1)}`, so `√(sP)≤e^{2A}`.
* At `T=log Y_*`, `T/2−w = 5w·e^{−2(log w)^.98}` and `2A ≈ 4w·e^{−3(log 2w)^.98}`. Their difference tends to ∞.
* However, `w·e^{−2(log w)^.98}` only starts to grow once `(log w)^{.02}>2`, that is `log w>2^{50}`. The endpoint is therefore purely
  asymptotic, with an astronomically late onset. This is covered by "No effective onset", but it is worth saying (fix F4).
* The remaining steps all check out: a coefficient sum ≤2 for the progression×sign projector, conductor `≤pZ^{O(1)}`, prime powers and
  imprimitive terms of size `O(√Q(L+T²))`, and division by `O(T)`.

**§8.6 obstruction. Correct.**
* `n≡−1 mod g` and `n≡3 mod 4` give `(g/n)=1`.
* `c` is a unit mod n: a prime `r|(c,n)` would divide `4pgt²`, which is impossible since `n≡−1 mod gt` and `n<p`.
* So `(−pg/n)=1`, `(−g/n)=−1`, and `(n/p)=(p/n)=−1`, using `p≡1 mod 8`.
* Linnik plus Chebyshev give `p≡1 mod 840·lcm(1..H)` with `log p≪H`. Every `r≤H` is then a residue, so for α<1 there are no labels
  `n≤Y^{1+o(1)}<H`.
* **Consistency remark (no error).** At such p the continuous mass M₀′ vanishes as well. On the class we have `(−pg/q)=−(n/p)`, and
  `(n/p)=+1` whenever every prime of n is `≤H`. So (E) degenerates to `0≥0` rather than becoming false. The endpoint `L^{2+o(1)}` is
  exactly the GRH-detectability scale of `(q/p)` (the Ankeny–Bach scale). This matches the note's statement that going below exponent
  2 needs a better least-nonresidue bound.

**§8.3 sentence change ("edge weights and comparison of unweighted counts cost powers of W").** Correct. `a(b)∈[≫1/W,2]` with cutoff
`T^{10}`.

## 3. Required fixes

* **F1 (priority and consistency; §8.6 and §0).** `(n/p)=−1` for the label `n=4bs−1` is the **z57 Type II witness barrier**
  (`Z57_BFII.md` Prop 2.2, quoted in FRONTIER around line 1353: "both witness moduli are ≥ n_p … an argument that always produces a
  witness ≤ g(p) proves n_p ≤ g(p)").
  * Cite it, and state that the §8.6 obstruction is a corollary: a terminal label is a Type II witness modulus.
  * Present the Linnik/PNT step as the only addition.
  * In §0, write "PROVED rel. z57 BFII Prop 2.2 (reciprocity), Linnik and PNT/Chebyshev" instead of presenting it as a separate result.
* **F2 (triage).** The obstruction is not a new barrier. If it is exported at all, **merge** it into the existing z57 witness-barrier
  entry as a scoped remark ("this family's terminal scale must exceed n_p; no continuation below L^{1−} at all hard p"). Do not add a
  new FRONTIER §6 line. The overall note triage stays **NULL**. STATUS delta: none (agreed).
* **F3 (§8.6, last paragraph).** "The new tests … are not proved" names only (W′) and (F′). Name (E) explicitly as open as well. Say
  that (E),(F′) must hold at every scale down to `Y_*`.
* **F4 (§8.6).** Add one clause: the margin in `Y_*` grows only once `log log log p > 2^{50}`, so `L^{2+o(1)}` is an asymptotic
  statement with no usable onset.

## 4. Optional improvements

* **O1.** In §8.5, write `R(τ), μ(τ)` for a tag τ=(g,t,h,P,q) instead of `R_q, μ_q`. Both quantities depend on the whole tag, and the
  sums run over tags.
* **O2.** In §8.6, add the remark from §2 above: the p-twist on the class equals `±(q/p)`. This shows directly why the endpoint
  coincides with the least-nonresidue scale, and why below exponent 1 even M₀′ vanishes at the Linnik primes, so (E) becomes vacuous
  rather than false.
* **O3.** The literature lower bounds (Graham–Ringrose, unconditional; Montgomery, under GRH) would also exclude exponent exactly 1. As
  in z57, keep them outside the PROVED inventory unless they are verified.

## 5. Scope and labels

* The §0 Extension label "CONDITIONAL on (W′),(F′), or just (E),(F′)" is accurate. "Any fixed exponent >4" for (W′)/(E) with the
  unsmoothed estimate and `(log p)^{2+o(1)}` with the smoothed one are consistent with the error terms.
* (E) is genuinely weaker than (W′): it is pooled, one-sided, and tolerates the loss of all but `T^{−.01}` of the mass.
* (F′) is unchanged and remains the real open quadratic input.
* The falsifier screens table still applies, since nothing in §§8.5–8.6 predicts anything at the screen primes.
