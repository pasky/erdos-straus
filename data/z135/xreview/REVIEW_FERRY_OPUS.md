# Hostile review: z135 FERRY (`notes/z135/FERRY.md` at ebb9948f2), by Opus 5.5

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED, as proposed (FRONTIER §6, merged with FALL/BYPASS). STATUS delta none: agreed.
I found no CLAIMED proof and no major flaw. The fixes are about scope and wording, and one minor proof detail.

## What was checked (coverage)
- The full note §§0–8 at ebb9948f2. The diff f5a0ead89..ebb9948f2 touches only this note: no scripts or data to replay.
- §§0–4: every inequality, line by line, as follows.
  - The face budgets X/Y/S against VEER §6. The rows match with b=1. I checked by hand that X is equivalent to completing the slot N: `(Ry−Z)(Rt−Z)=Z²`, `w=d/Z`, `B(w)|Z` from `d|Z²`.
  - The ★ identity `4BC′−1−B=p`.
  - The §2 population. z79 §8 (4) is a sum over all primitive characters of conductor ≤U, so it gives uniform per-class counts. W·∏t<U holds. Inclusion–exclusion over t gives ≫1/l.
  - (2): Brun–Titchmarsh plus profile compatibility gives an O(1) factor per small prime, and 1/φ→l/b.
  - (3): all three bounds. The half-of-small-primes trick d≤√n needs cutoff ≥R², and B₀>ℓ^{6C+2} provides it.
  - The proof of (6): the allocation of d, the largest bin u_s≥P^{1/(2D+1)−o(1)} and the modulus ≤P^{1−η}. Also the exponent-elimination cases (s+i≠0 versus (8)), the third bound of (3) for a large non-s variable, and the small case. In setting 1 the small case holds via R | num+den with the divisor bound. In setting 2 it holds via the δ₀ argument.
  - The §4 instantiations: square shifts with Z₀=ℓ^{k−2}l^A for k=3,4,5,7, and the digit assignment for (1), including the bin counts. The standard rows (R=4gz, k=2, tag saving (9)). The label rows (setting 2, k=1,2). S by the Jacobi argument: for every odd q|(R+1)/4, (−R/q)=(q/R)=1, and 2|N forces R≡7 (8), so w≢−1. The p-letter S cost is ℓ^{−1+o(1)}.
- §1 "which samplers", checked against the sources.
  - FALL §5–6: m=ℓPQ with J₀=⌈1000√l⌉ switches r∈(l³⁰,2l³⁰]. Standalone Q≥R, linked Q≥ℓ⁴R¹⁰.
  - DASH §4: Q≥ℓ³R¹⁰. DASH §5: switches in (e^{l^.2},2e^{l^.2}], below e^{l^.21} eventually, and m≥ℓM^{3/2}≥ℓ^{5/2}.
  - Signed b=2gz gives m|(p+gz²)/4. Standard b=4gz gives m|p+4gz². In both, z>m/(8gE²), giving the a=1,5,3,2 thresholds.
- (10) holds for the linked samplers.
  - FALL: n=ℓM, M≥ℓ²R, (m,M)=1 via (7), ℓ∥m.
  - DASH: at the §2 primes, q₀≤1.1ℓ<Y₀ is negative, so §3 is in its independent branch. Choosing q=q₀ (forced in adaptive §5 as "least negative above ℓ") gives G∈(l¹⁰,2l¹⁰] and (n,m)=1.
  - In both, n|H²+4pG via H≡H₀ (M), and (4G,n)=1.
- §5, line by line.
  - (11): the e-split of (F,n), and y/e₂>B₀/ℓ^{3C}≥r². The compatibility recovery at b=(R,n) is genuinely a second, independent constraint mod b on (x,y): the two determinations of u_s mod b must agree, with exponents j−s≠0.
  - (12): the tag sum is ≈ℓ^{−1}e^{−(1/2−o(1))√l log l}, so 0.3 is safe. The n-sum holds via τ(ℓt+1) with Landreau-type blocks.
  - The Markov exceptional-class step for (a,n)=ℓ, and that a=m/h stays tagged, since dropping ⌊√l⌋ switches forces h≥⌊√l⌋!>D₀.
- §6.
  - (H,n)=1 and (z,m)=1.
  - The b/h′ to z/(h′,z) reduction holds: (h″, z/h)=1 by maximality of h.
  - The z compatibility mod ℓ (≤2 classes), and the z≥ℓn requirement, met by FALL linked (z=ℓ^{5+o(1)}, n=ℓ^{3+o(1)}).
  - The E·D₀ absorption: exp(√l+.02√l log l−.3√l log l).
- §7.
  - v₀^{O(1)}=exp(O(√(l log l)))=exp(o(√l log l)), and V=P^{o(1)}. The cutoff V¹⁰≥R² keeps (3).
  - The pointwise divisor bound on #R is correctly replaced by a τ-moment of At+Bu / 1+Atu², with Cauchy over O(v₀²) dyad pairs.
- Toy replay (mktemp, uv, ulimit 1 GB, <45 s):
  - The S no-p Jacobi exclusion gives 0 hits for all R≡3 (4), R<3000.
  - The ★ identity holds on samples.

**Not checked:**
- The proofs of z79 §8 (4) and of the FALL/DASH samplers (taken as given, GRH where stated).
- The §6 "Direct interpretation" seven-chart period list (I1 `k|1+4Ga²`, I4 `n′|λ+a`, "square of the period" bounds), against the FALL §1 table.
- §8 (interpretive).
- No independent numeric test of any asymptotic claim; none is feasible at these sizes.

## Substance: what the result really is
- **Mechanism.** It is a first-moment / union bound. Expected divisor-class hits per row are ≈L^{k−1}/R. The opening congruence n|H²+4pG adds 1/n. The sampler labels come from a set of tiny harmonic mass: tags save e^{−c√l log l}, and this beats every polylog and E·D₀ loss.
  - §5 never uses m|p+λgz². The veto at R=m and under m/h-retention holds for every tagged m satisfying (10).
  - This is why it survives p-dependent dense choices. It is rigorous, and the deductions hold as far as I checked.
- **Conditionality.** As labelled. The combinatorial veto is PROVED rel. z79 §8 (4) + BT + Mertens + elementary estimates. That the named samplers actually produce outputs at the surviving primes is rel. GRH (FALL/DASH §0). No hidden Dickson/Hooley-type input found.
- **The sharpest claims hold at the stated levels:**
  - square shifts k=3/4/5/7 ↔ z≥ℓ^{1,2,3,5}l^A;
  - the standard bank at any z when tagged;
  - the label rows;
  - §5–7 retention of m/h, H/h, z/h with h≤exp(.02√l log l), R≤V.

## Required fixes (by location)
1. **§0 Result, last sentence** ("All three faces also miss at the label itself").
   - This holds only with the (10) opening, i.e. the linked samplers.
   - For FALL standalone (no n), §1 gives only: S misses fully, X/Y payments need each of u, v, N/(uv) >B₀, and no small (1). Say so in the sentence.
2. **§0 Scope.** State that the population has ℓ≍log p/log log p (L≍ℓl). There the linked debts ℓ^{5}, ℓ^{4}, ℓ^{13/4} are ≫log p, which is outside the FALL/DASH o(log p) regimes (ℓ≤(log p)^{1/5−ε}, (log p)^{4/13−ε}).
   - So the barrier refutes *universal* supply over all ℓ≥ℓ₀. It says nothing about the smaller-ℓ regimes where those debts are o(log p).
   - It does sit in the hardest sign profile, all small primes residues.
3. **§7, k=1, `1+Atu²` case.** "At most 2·2^{ω(d)} classes" applies when u varies.
   - If the larger variable is t, the count is (Au²,d)=(A,d), with no solutions if (u,d)>1. Add this one-liner; the bound is unaffected.
4. **§2 (3), third bound.** "f(n)≤2∑4^{ω(d)}" is garbled. State the correct form:
   - f(n)=2^{ω′}≤2·4^{ω(d₀)}, with d₀ the product of the ⌊ω′/2⌋ smallest counted primes, d₀≤√n;
   - and 4^{ω(d₀)}≤∑_{d|d₀}3^{ω(d)}.
5. **§5 / §6 / §7 "bounded-block" divisor inequality.** Cite Landreau (1989) or state it precisely, including prime powers q^e>T with q≤T.
6. **§6 "Direct interpretation".** Either give a derivation of the seven-chart period list from the FALL §1 table, or relabel that paragraph as Assessment. I did not verify it.
7. **§0 Review line.** Update to cite this review. A second cross-lab pass is optional for BARRIER-SCOPED, but the PROVED label stays "internal review only".

Falsifier screens F1–F4: the table's statements are accurate. There is no inference on odd squares or restricted lines, and the counted population is prime.
