# Hostile cross-lab review: z128 `notes/z128/SCARCITY.md` (at `9d04ddbe1`)

Reviewer: Claude Opus (side agent z128-rscarcity), independent of the Astra author. Scope: note §0, §§1–2 in full, and the master diff `752b47eba..9d04ddbe1` (`STATUS.md`, `FRONTIER.md`, `WAVES.md`). The commit contains no scripts or data. Cross-checked sources: `notes/z80/EXTREME.md` §1 (weight (1) and moment proof), `notes/z127/BANK.md` §8 (supply, primorial F, ℓ), `notes/z81/GEOM_COMB.md` §7 (cited as related).

**Verdict: ACCEPT-WITH-FIXES.** The mathematics is correct. I checked every deduction in §§1–2 by hand, and a small exact replay found no counterexample. All the required fixes concern form, triage or placement. None affects a theorem. No CLAIMED proof of ES, and no major flaw.

## 1. Line-by-line check of §1 (the reverse count)

* **Setup.** For `4/p=1/x+1/y+1/z` with `k=4x−p>0` we have `k/(px)=1/y+1/z`. This gives `(ky−px)(kz−px)=(px)²` with both factors positive. ✓ `(k,x)=(p,x)=1` and `(k,p)=(4x,p)=1` because p is odd and `p∤x`. ✓
* **Ratio reduction.** Any divisor d of N² can be written `d/N=e/f` with e, f dividing N and coprime: the exponents lie in `[−n_q,n_q]`. ✓ From `d≡−px (mod k)` and `(f,k)=1` we get `k|e+f`. ✓ Since `p∤x`, p divides at most one of e, f, and only to the first power. So up to order the pair is `(a,b)` or `(pa,b)` with a, b coprime divisors of x, hence `ab|x`. ✓ The order does not matter, because `−1` is its own inverse.
* **Case 2.** We have `pa+b≡4xa+b=b(4a²c+1) (mod k)`, and `(b,k)=1`, so `k|4a²c+1`. ✓
* **Weight.** Each admissible k divides `a+b` or `4a²c+1` for some ordered `abc=x`, and k determines `p=4x−k`. So the number of incoming p is at most w(x). ✓ This is z80 `EXTREME` (1) with d renamed to c, termwise identical. The divisor bound gives `w(x)≤X^{o(1)}` uniformly: `τ₃(x)²` factorisations times `τ(m)` with `m≤4x²+1`. ✓
* **Second moment.** The sketch matches EXTREME §1: Cauchy, then `τ₃³≤τ₂₇`, shifted fourth moments, and the block-grouping polynomial divisor bound. That proof is elementary, does not use ET, and has had three Opus reviews. Citing it for "exactly this function" is accurate. I did not re-derive the polynomial-block step beyond reading it.
* **Phrasing.** "Without sorting or discarding Type I" is confusing, because EXTREME (1) already contains both types. The real point is that the derivation here needs no ET parametrisation, so it applies to any p-free slot and not just the sorted smallest one. *(fix F5)*

## 2. Line-by-line check of §2

* **(2), counting.** Let `h=⌈c log X/log log X⌉`. The number of `n≤2CX` with `ω(n)≥h` is at most `2CX·(Σ_{r≤2CX}1/r)^h/h!`, by a union over h-subsets. ✓ With `L=log log X`, `log((L+O(1))^h/h!)≤h·log(e(L+O(1))/h)=h(1+2log L−log c−L+o(1))`, which is `−c log X+o(log X)`. So the bound is `X^{1−c+o(1)}`. ✓ Multiplying by `w=X^{o(1)}` gives the claim. ✓ It is vacuous for `c≥1`, and correctly restricted to `c<1`.
* **Polylog τ.** The count of `x≤2CX` with `τ>log^{B′}X` is `≪X log^{1−B′}X`. ✓ Cauchy gives `Σ_S w ≤ |S|^{1/2}(Σw²)^{1/2} ≪ X log^{(1−B′+B)/2}X`, which is at most `X/log^A X` iff `B′≥B+1+2A`. ✓ The constant depends on C. ✓
* **A strengthening worth one sentence (optional).** Every ES solution at a prime has a p-free denominator at most `3p/4`: the smallest one, since three p-multiples are impossible and in Type II the p-free slot is at most `p/2`. So with C=1 the theorem constrains **every** solution, not only the BANK-type ones. For fixed C, denominators `pm≤Cp` have `m≤C`, so the §0 phrase "all linear-size denominators" is literally true even including p-multiples. The phrase is still undefined in §0. *(fix F2)*
* **"What this refutes".** I checked against BANK §8. F is the product of the odd primes up to `(δ_B/(2H₀))log p` excluding ℓ, and `F|x`. The levels G are divisors of F, or ℓ times them, so `2^{ω(x)}≥#G≥exp(c_ε log p/log log p)`. Then `ω(x)≥(c_ε/log 2)log X/log log X·(1+o(1))` on the dyad, so (2) applies for any `c<min(1,c_ε/log2)`. ✓ The bound covers every G, every lift, both types and every rich k at once, because it constrains x itself. ✓ The step "u|x/G ⇒ k|u+v" holds: `4Gu²≡−p≡−4x (mod k)`, with k odd and `(Gu,k)=1`, gives `u≡−v`. The explicit Type II triple is `y=mpGv, z=mpGu`, `m=(u+v)/k`. ✓ PNT in each hard class gives `≫X/log X` primes, more than `X^{1−c+o(1)}`. ✓
* **Soluble-input example.** Take `p≡1 (840)` and `p≡−3 (44)`. These are compatible since both give 1 mod 4, so the class is mod 9240 with relative density 1/10 inside `1 mod 840`. Then `11|x₃` and `1/x₃+1/(4px₃)+11/(4px₃)=4/p`. ✓ This was replayed on five primes, starting with 26881. The example shows that the failures of the rich level occur at primes where ES holds unconditionally, so the refutation is of the method and not of ES. That is the correct framing.
* **Near-multiple extension.** The count is `(2CX/F+1)(2X^{δ−η}+1)·X^{o(1)}=X^{1−η+o(1)}`. ✓ For gcd, take a union over `D|F, D≥X^η` of `2CX/D`, with `τ(F)=2^{ω(F)}=X^{o(1)}`. ✓ The quantifier needs F **fixed on the dyad**. The note handles this correctly: `y(p)` varies by only `O(1)` across `(X,2X]`, so the common primorial `F₀` up to `y(X)`, minus ℓ, divides every `F_p`. Near a multiple of `F_p` implies near a multiple of `F₀`. The ℓ choices number at most `π(y)+1=O(log X)`, and dropping one prime costs `X^{o(1)}`. ✓ In the case ℓ>p^δ nothing is dropped. ✓
* **Notation clash.** The near-multiple paragraph's δ (`F=X^{δ+o(1)}`) is not BANK §8's δ. For BANK's own F the exponent is `δ_B/(2H₀)`. A reader applying "this applies to the actual primorial" with BANK's δ would overstate the range by a factor 2H₀. *(fix F3)*

## 3. Labels, scope, screens

* **PROVED rel. §0 inputs: correct.** The application to BANK uses only the *existence* of rich levels as a hypothesis, so it does not inherit BANK's own inputs. Fine.
* **The label cites "z81 GEOM_COMB §7 a related gap application".** That is credit, not a dependency, and belongs with "No novelty claimed". *(fix F4)* In substance, §2 is a direct corollary of z80 EXTREME §1's **sparse-set transfer**, which the repository has had since z80 and reused in z81 and z108. The note's no-novelty disclaimer is appropriate and should name the transfer explicitly. The real lesson is that the z127 BANK §8 question should have failed a FRONTIER §4 screen against the existing sparse-set transfer. See T2.
* **Scope.** The "thinner levels not ruled out" caveat is right, but slightly loose: τ-richness beyond `log^{B′}` is also excluded, off `X/log^A X` (not power-saving). Only levels with polylog τ remain open. The FRONTIER and WAVES "thinner level" wording is acceptable.
* **Screens F1–F4.** These are adequate for an upper-bound/refutation note. F4 ("all ES solutions are counted") is the key point and is correct.

## 4. Master diff and triage

* **T1, triage (required).** The refuted object was a **question** in FRONTIER §7 (Assessment), not a claim. STATUS never quoted it: I checked `git grep BANK` at `752b47eba`, and STATUS mentions only BANK §§1–6 (line 129). A strong reader of STATUS alone would not be misled without the new §4 line. Under AGENTS §3 the result is **BARRIER-SCOPED / METHOD-CX**. It belongs in a FRONTIER §7 rewrite, which is done well, plus at most one FRONTIER §6 line. STATUS §4 is for corrections of claims. STATUS is now at exactly the 250-line cap, and the commit made room by un-wrapping an unrelated (H⁻_𝔉) line. That is a sign the item is gate noise. Either drop the STATUS §4 line, or record in the note why a §4 entry is warranted. The note's own §0 already concedes "posed as a question, not a theorem".
* **T2 (recommended).** Add one FRONTIER §6 dead-end line, or a §4 screen line: "a universal route may not require a p-free slot ≤Cp with `ω≥c log/loglog`, `τ≥log^{B}`, or a fixed planted factor `≥X^η`; it fails off `X^{1−c}` resp. `X/log^A` primes (z80 sparse-set transfer, z128 SCARCITY §2)". This is what makes the result useful for screening.
* **T3, WAVES (required, form).** The commit rewrites the z127 `→` line, a dated snapshot, with z128 content. It is not a correction of an error in that line. A z128 WAVES entry should carry it at export, leaving z127's open question as it was, or at most tagging it "(answered for rich levels, z128)".
* **T4 FRONTIER §7.** The bullet is accurate: "no such x occurs in any ES triple" is exactly the theorem, and the BANK supply is restated correctly. The heading "Move off a rich level" is good. No fix.
* **STATUS line 221.** "Almost all primes" undersells a power-saving set, and "both §1 records" is ambiguous (presumably the LEAST `K_sub` and BANK generation). Fix if the line is kept.

## 5. Replay (independent, exact)

Scratch dir from `mktemp -d`. One Python process, `ulimit -v 2e6`, `timeout 90`, under 10 s. The code was written from scratch, not taken from the author.
* For every prime `5≤p≤1500` and every `p/4<x<p` (C=1): 123,659 (p, x) pairs. I tested completability exactly by searching for `d|(px)²`, `d≤px`, `d≡−px (mod k)`. There were 5,266 completable pairs, and in **every** one `k=4x−p` lies in the divisor set generated by (1). **0 violations.**
* For each `x<400`: the exact number of incoming primes (all k, all p prime, `p∤x`) is at most w(x). **0 violations.**
* The 9240-class example was verified as an exact identity at p = 26881, 45361, 54601, 63841 and 100801.

**Not checked:**
* The EXTREME §1 polynomial-block moment, beyond reading it (it rests on prior reviews).
* BANK §8's own proof (taken as given).
* The Stirling/Mertens asymptotics beyond the hand computation above.
* Any numerics for the near-multiple claims (they are pure counting).

## 6. Required fixes, by location

* **F1 (T1).** Reclassify the triage in SCARCITY §0 to BARRIER-SCOPED/METHOD-CX. Remove the STATUS §4 line (and restore the incidental reflow if you like), or justify it explicitly in §0.
* **F2 (§0 Result).** Define "window denominator" as "p-free denominator ≤Cp". Optionally add the C=1 remark that this covers every solution's smallest denominator.
* **F3 (§2, near-multiple paragraph).** Rename the exponent (e.g. `F=X^{φ+o(1)}`) and state that for BANK's F, `φ=δ_B/(2H₀)`.
* **F4 (§0 Label).** Move the GEOM_COMB pointer to the credit sentence. Name the z80 sparse-set transfer as the source of the method.
* **F5 (§1).** Replace "without sorting or discarding Type I" with "derived directly, without the ET parametrisation of the smallest slot".
* **F6 (WAVES, T3).** Move the z128 news to a z128 entry at export.
* **Recommended: T2,** the FRONTIER §6/§4 screen line.

**Final triage:** BARRIER-SCOPED (negative answer to a FRONTIER §7 Assessment question, all ES solutions counted, power-saving exceptional set). The label PROVED rel. divisor bound, Mertens, fixed-AP PNT and the EXTREME §1 moment is confirmed.
