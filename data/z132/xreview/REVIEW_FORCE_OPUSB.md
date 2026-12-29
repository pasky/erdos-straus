# Hostile cross-lab review: z132 FORCE at `56c7c4578` (reviewer Opus, lane B)

Object: `git show 56c7c4578:notes/z132/FORCE.md` (103 lines; the diff `471e59584..56c7c4578` touches only this note:
there are no scripts or data). Context read: `notes/z132/PUSH.md` at `da8854de0`, §1 (3) and §6 (8).

**Verdict: ACCEPT-WITH-FIXES.** The mathematics holds. I re-derived every deduction in §§1–3 by hand and found no
substantive error, no hidden extra hypothesis, and no overclaim of ES. The required fixes concern scope and exposition:
the size regime is not stated (F1), there are undefined symbols in §0 (F2), and three short justifications are missing
(F3). Label CONDITIONAL (qualitative Dickson, used twice) is correct. Triage BARRIER-SCOPED and STATUS delta none are
correct. No CLAIMED proof, and no major flaw.

## 1. Line-by-line check (by hand)

**§1, transfer identities.** For `m=4abG−y²` and `d=(ap+b)/m`, we have `k a=4Gdab−ap=b+dy²` ✓. `(b,y)=1` follows from
`(m,ab)=1`. Then `(k,b)=1`: a prime `r|k,b` would give `r|d`, so `r|ap` and `r|a`, which is false. Hence
`k | b(p+4Gd²y²)` gives `k | p+4Fu²` with `F=G, u=dy` and gcd `(dy,db)=d`. So the lift has credit Gd and debt y ✓.

Full credit: `x=Gd`, `u=dy`. Then `4x≡p (k)` turns II (`T=p`) into `k|1+dy²` and I (`T=1`) into `k|1+pdy²`. This
matches PUSH §1 (T=1 for I, p for II) and PUSH (8) ✓. The quotient h gives (1) with `b=1` and modulus `4h`, so PUSH (3)
and PUSH §6 (8) with `h≤Jℓ` are special cases of (1) ✓.

**Common factors.** `s²|m`, `N=m/s²≡−α(y/s)² mod 4(g/s)²AB` ✓. `(N,g/s)=1`: if `r|N` and `r|g/s`, then `r|y/s` (as
`r∤α`), so `rs|(g,y)=s`, which is a contradiction ✓. From `s²N | s g′(Ap+B)` (with `g=sg′`) we get `N|g′(Ap+B)`, hence
`N|Ap+B` ✓. So the reduction to coprime pairs is valid, and the price only decreases.

**Sign lemma (2).** The following were all verified:
* `(m,ab)=1` and `(m,p)=1` (using `b<p`).
* `χ(m)=(−ab/M)` via `ap≡−b (M)` and `p≡1 (8)`.
* Odd y: `m≡3 (4)`; `(r/m)=(−m/r)=(α/r)`; for `2|ab`, `m≡−1 (8)`.
* Even y: `4|m` forces a,b odd and `4|a+b`, so `ab≡3 (4)`. Then `(−ab/M)=(M/ab)=(2/ab)^e(−α/ab)`, and odd e forces
  `8|a+b`, so `(2/ab)=1`.
* `y=0` is vacuous.

The lemma holds.

**§2 (stage 1).**
* **List completeness.** Not proved in the note (F3a). `a+Cb=cℓ` with `c≥1` gives `max(a,b)≥ℓ/(C+1)`, so
  `min≤J(C+1)`, and `c≤(C+1)max/ℓ≤(C+1)J` ✓.
* **(6).** `r_i≡−1 mod 8∏q` makes 2 and every odd `q≤B₀` (C included) squares at `r_i`, and −1 a nonsquare ✓.
  `z_i=Ce/c` or `e/c` has primes `≤max(C,N)<B₀`, so `ℓ≡z_i` is a square unit ✓.
* **Own value.** `S_i(z_i)=e_i` for both kinds ✓, so `r_i∤S_i(ℓ)`.
* **Zeros (edges).**
  * The second-kind sum `(cZ+(C−1)e)/C` and the (5) sums vanish only at negative Z ✓.
  * A first-kind zero `(C−1)e_j/c_j<z_j` gives a strict DAG ✓.
  * `r_j≡−1 (r_i)` together with `r_i≡r_j≡3 (4)` gives `(r_i/r_j)=−(r_j/r_i)=−(−1/r_i)=1` ✓.
  * CRT and Dirichlet are compatible ✓.
* **(5) and C.** `e+jZ≡e+j/2 (C)` and `0<2e+j≤3J<C`, so `C∤`. This exclusion is essential, because `(C/ℓ)=(2/C)=−1` ✓.
* **Admissibility.**
  * The R's are primitive: their content can only involve fixed primes, which are units. So "coincident primitive forms
    once" is correct.
  * Slope numerators are `≤N<B₀`, and the number of forms is below every unfixed prime ✓.
  * Freezing digits at `q≤B₀` keeps `Z≡1 (q)` to first order, which is all that Fact 2 uses.
* **Facts 1 and 2** follow ✓.

**§3 (stage 2).**
* **Least nonresidue.** `p≡1` to high order at all `q≤B₁`, `q≠ℓ`, and `χ(ℓ)=(C/ℓ)=(ℓ/C)=(2/C)=−1`. Hence ℓ is the least
  nonresidue ✓.
* **Valuation at ℓ.** The mod ℓ² refinement excludes one digit per pair, with `O_{J,C}(1)<ℓ` such pairs ✓.
* **Integrality and admissibility of the Q's.** Writing M for the stage-2 modulus, `Sℓ^ε | M`. The slope `aM/(Sℓ^ε)`
  is divisible by every modulus prime, and `a<q` for `q>B₁`. The number of forms is below `B₁` (the note requires `B₁`
  to exceed the number of pairs plus one) ✓.
* **At f.** `aR>b` gives `Q₀≢0` ✓.
* **★.** `4RBC₀=B(f+1)`, so `Bf−R=p` ✓. The identity is `4/p=1/(uBC₀)+1/(BC₀p)+1/(uC₀p)` ✓.
* **Case A** (`ℓ∤ab`, `ℓ∤a+Cb`): every divisor has `χ=+1`, and `χ(ab)=1` ✓.
* **Case B** (`ℓ|a+Cb`): `ℓ∤ab`, and `ℓ∤a+b` since `ℓ∤C−1`. So `ap+b=(a+b)ℓQ`.
  * `r_i|L_i(ℓ)∈{a,b}` and `Q≡1/ℓ (r_i)`.
  * Every prime of `a+b` is a square at `r_i` (Fact 1, including the edge primes).
  * So every divisor is a square unit at `r_i`, while `−α≡−1` is a nonsquare. Both α are excluded ✓.
* **Case C** (`ℓ|a`): `Q≡1 (ℓ)`, `χ(Q)=1`, and `−p≡−1/C` is a nonsquare at ℓ ✓.
* **Case C** (`ℓ|b`): `Q≡p (ℓ)` and `χ(Q)=−1`. For α=1, Q must be in m, so m is a nonsquare at ℓ while −1 is a square.
  For α=p, Q must be omitted, so m is a square at ℓ while −p is not ✓.
* **Least labels.**
  * `h=ℓ−C` is the first h with `ℓ|h+C`; it is the pair `(Z−C,1)`, with `c=e=1` ✓.
  * The least active price is `(2ℓ−1)/C` at `(1,(2ℓ−1)/C)`. The constraint is `c≡2e (C)` with `ec≤2`, and `(e,c)=(2,1)`
    would need `1≡4 (C)` ✓.
  * Missing step (F3b): the active pairs with `ℓ|b` (`χ(Q)=−1`) have price `≥ℓ>(2ℓ−1)/C`. The note never says this.
* **Leakage.**
  * Q has negative χ exactly in Case B and in Case C with `ℓ|b`; in both it is controlled mod `r_i` or mod ℓ.
  * The primes of S are positive.
  * f and R touch no form.
  * `R_i` cannot be a fixed prime or ℓ.

  No leak found.

## 2. Independent replays

These were run in the scratch directory `/tmp/forceopusb.QVH5`, outside the repo, with `ulimit -v 2000000`,
`timeout 120`, `uv --offline` and sympy. Each script ran in under 30 s.

1. **Sign lemma and common-factor reduction on actual primes.**
   * Inputs: six primes `p≡1 (840)` near 10⁶, every pair with `ab≤40`, every divisor m of `ap+b`, both α, and every
     residue of y mod 4ab.
   * Result: 29286 tests; 2491 instances of (1) solvable. For coprime pairs, **0 violations of (2)**. For the 442
     solvable noncoprime instances, **0 reduction failures**: (1) was always solvable at (A,B).
2. **Combinatorics of the case split.**
   * Inputs: (J,C,ℓ) = (1,5,20113), (2,11,20521), (3,11,20521), with ℓ prime, `≡1 (8)` and `≡1/2 (C)`.
   * Every coprime pair with `ab≤Jℓ` and `ℓ|a+Cb` lies in list (4) (missing = 0).
   * Every pair with `ℓ|ab` has `a+b=e+jℓ` with `e,j≤J`.
   * No (5) value is divisible by C.
   * The minimum active price (over `ℓ|a+Cb` or `ℓ|b`) is exactly `(2ℓ−1)/C`, attained only at `(1,(2ℓ−1)/C)`.
   * The first active h is `ℓ−C`.
   * Over all list sums and zeros there were 31, 414 and 1187 vanishing incidences, every one first kind with `z_i<z_j`.
   * `S_i(z_i)=e_i` in every case.

**Not checked.**
* No end-to-end instance exists: it needs simultaneous primality of the R's and Q's, and `p>∏_{q≤B₁}q`. A single
  stage-2 prime exceeds `e^{2Jℓ}`.
* Dickson itself is not tested.
* Nothing was checked beyond PUSH §§1,6 regarding which downstream proposals depend on (1).

## 3. Challenges and debate

* **Size regime (main scope issue).** The construction forces `p≡1 mod ∏_{q≤B₁}q` with `B₁>2Jℓ`. Hence
  `log p>(2J+o(1))ℓ`, so the obstructed prices satisfy `ab≤Jℓ<(log p)/2`.
  * The trap therefore lives entirely at **sublogarithmic** prices. It says nothing about prices in `[log p, (log p)^A]`
    or about `ℓ^{1+ε}`.
  * It cannot be extended inside the method. At prices `≫ℓ²` the active rays no longer have a bounded coordinate. List
    (4) would then depend on ℓ, and stage 1 becomes circular.
  * The note says "not a barrier to larger prices", but it does not say how small Jℓ is relative to p. A reader of the
    §0 Result line could take "every price up to Jℓ" as a substantial menu.
* **Is the barrier informative?** The menu reaches a fixed multiple, about `JC/2>1.5J²`, of the least active price. So it
  defeats any proposal of the form "use the cheapest active shift, or boundedly many multiples of its price". That is
  exactly the small-price inverse-shift proposal (PUSH §6, director's question), so the scope fits the triage.
  * It is a construction of sparse trap primes. As the note says, no prevalence can be inferred.
  * Its value as a FRONTIER §6 line is the root cause: the χ-sign of a divisor is necessary but not sufficient, because
    local square classes at `r_i | ab`, or at ℓ, can be forced independently.
* **Is Dickson necessary?** Primality of Q is what makes "every divisor" controllable. A composite Q would let a partial
  divisor escape the sign. An unconditional version would need all prime factors of `ap+b` in prescribed classes for
  about `Jℓ log ℓ` pairs at once, which is beyond current methods. The label is the honest one.
* **Two uses of Dickson.** The stage-2 list has about `(6/π²)Jℓ log(Jℓ)` forms. It is finite because ℓ is fixed first,
  so no uniformity in the number of forms is needed. The label "qualitative ... finite admissible lists" is exact.
  * Growing resultants (`|ab′−a′b|` up to `≍Jℓ`) are harmless. Every prime `≤B₁` is fixed with all forms units, and
    above `B₁` each form kills at most one class.
* **Falsifier screens.** F1–F4 are appropriately "no prediction": the result is a conditional existence of traps with
  no numeric claim. The F2 line ("factor four, not necessarily eight") is correct for ★, since `4uBC₀`.

## 4. Required fixes

* **F1 (§0 Scope and Result).** State the regime: the constructed p satisfy `log p>(2J+o(1))ℓ`, so the menu is
  `ab<(log p)/2`. Say that nothing is claimed for prices `≥log p` or `≥ℓ^{1+ε}`. Also say that the trap primes form a
  sparse constructed set (zero density) and that nothing about typical p is implied.
* **F2 (§0).** Define "hard prime", "active", "price" and ★ before use, or point to §1. Give ★'s identity
  `4/p=1/(uBC₀)+1/(BC₀p)+1/(uC₀p)`.
* **F3 (§§2–3).** Add three one-line justifications:
  * (a) `min(a,b),c≤(C+1)J` via `max(a,b)≥ℓ/(C+1)`;
  * (b) the least-price paragraph must dispose of the active pairs with `ℓ|b` (price `≥ℓ`);
  * (c) the noncoprime case must say that `g<ℓ` and that `(A,B)` is cheaper and hence inactive.
* **F4 (§2, minor).**
  * Unify "selected primes" and "fixed primes".
  * Say that freezing digits keeps `Z≡1 (q)` and `Z≡z_i (r_i)` to first order, which is all Facts 1–2 use.
  * Say that the R's are primitive, so "coincident" means equal.
* **F5 (Label).** Name the unconditional parts: the sign lemma, the common-factor reduction and the §1 transfer
  identities. Name the conditional parts: the least-label claims and ★-planting.
* **F6 (optional).** Rewrite the "Screen." paragraph, which mixes motivation with scope. Keep its last two sentences as
  scope.

**Triage.** BARRIER-SCOPED: one FRONTIER §6 line, merged under the root cause "χ-sign necessary, not sufficient; local
square classes at the price primes can be forced". STATUS delta: none. Review status after the fixes: cross-model
reviewed (this file). No promotion beyond FRONTIER §6 is warranted.
