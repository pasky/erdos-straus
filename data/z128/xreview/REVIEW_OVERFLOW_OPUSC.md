# Hostile cross-model review C of z128 OVERFLOW (Opus, Claude lab)

Target: `notes/z128/OVERFLOW.md` at `b5f76135a` (Astra-authored). `git diff 752b47eba..b5f76135a` adds this note only:
there are no scripts or data to replay. Reviewer: Opus, independent, hostile, the whole note line by line, with emphasis on
§§4–6 as instructed.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap, no hidden factor in the cap and no CLAIMED ES proof. All the
fixes below are about exposition and bookkeeping. None changes the statement.
**Triage:** RECORD is acceptable only as a *simultaneous qualifier/trade curve* for the LEAST §§5–8 row. Merge it into the
existing §1B row; do not add a new row (see F8).

## 1. What was checked and how

| item | method | outcome |
|---|---|---|
| final identity, den z, linkage (§6) | hand algebra and 236 exact `Fraction` packets (toy) | correct |
| sign bookkeeping (§§3–4, §6), η-consistency | hand and 3,615 toy instances | correct; one implicit step (F3) |
| §2 pools: coprimality, count, constants | hand, line by line against z85 §§1,3 | correct |
| §3 thin-bad large sieve, q-discards, b choice, list admissibility, collision/diameter | hand | correct |
| §4 Fourier/without-replacement, factor-2 marginal | hand against z85 §4 | correct; garbled sentence (F2) |
| §5 joint generation, one-block reduction, counts | hand | correct; constant slack (F4) |
| §6 diameter, Schreier kernel, H-reduction, budget | hand; toy Schreier and diameter checks | correct, no hidden factor |
| small-ℓ fallback (z81 Cor. P) | read P's statement and proof | fits (1) |
| §7 example `p=2521,k=11,x=633` | hand | correct |
| constants chain (δ=10⁻⁶ instance) | hand arithmetic | consistent |

**Not checked:** the internals of z85 Prop. D (§§1–2) and of the Gallagher (G) qualification (taken as cited; z85 has two
prior Opus audits), z116 REMDESC §22.4, z120 P, z127 BANK comparisons, external priority, effectivity/onset, and the
claims in §1 about the content of other notes beyond reading their §0.

## 2. Line-by-line findings on the main deductions

**Identity and linkage (§6).** With `w=W∏v_i^{2d_i}`, `W=x/b`, `y=px(1+w)/k`, `z=y/w`:
`1/y+1/z=(1+w)/y=k/(px)`, so `1/x+1/y+1/z=(p+k)/(px)=4/p`. Then `z=pb(1+w)/(k∏v_i^{2d_i})`. Here `(1+w)/k` is an integer
(k is squarefree: distinct pool primes, and `q>Y>2X`), and each `v_i` divides `w`, so `v_i∤1+w`. Also `v_i≠p,b`. Hence
`den z=∏v_i^{2d_i}` exactly, `r=∏v_i^{d_i}` and `cap=max d_i`. `v_b(z)=1` and powers of 2 lie in the numerator, so x may be
even. `v_i|x` and `v_i∤k` give `v_i|y`, so `rad r|y`. `(r,2p)=1`. The toy run verified all of this exactly on 236 packets.
**The entire W enters w with exponent one; there is no common power.**

**Signs.** `(W/q)=(x/q)(b/q)=(p/q)(b/q)=(−1)(−(−1/q))=(−1/q)`, so `−1/W` is a square mod q. At `t|S`:
`(W/t)=(p/t)(t/b)=(+1)(−1)` (b≡1 (4), `t<ℓ`), and **`(−1/t)=−1` because pool primes are 3 mod 4**. Hence `−1/W` is a square
mod t. The note leaves the last factor implicit (F3). For (5): `η(−p/q)=(p/b)(q/b)=(b/q)`, and the single parity rule
`(−1)^{m_tot}=−(−1/q)` gives both `qS≡3 (4)` (t≡3 (4)) and `η(S)=(b/q)`. These are the same condition, but the note
does not say so (F3). In toy runs where the last t was forced into the class `−p/(qS′) mod F` with only `t≡3 (4)` and
`(t/p)=1` imposed, `(t/b)=−1` came out automatically in all 3,615 instances.

**§2 pools.** I checked against z85 §3. `de` with `e` composed of primes `≤M` is bounded, odd, squarefree and
`X^δ`-smooth, and lies in z85's range, so it is in 𝒟. Inclusion–exclusion gives the main term `V`, and the relative error
`exp(−c/δ)·∏(1+1/(s−1))/V≍exp(−c/δ)log²M` is right. The exceptional-conductor omission logic is right: if a prime of the
conductor lies in the alphabet, omit it; if it is outside all `de`, nothing is needed; if all its odd primes are `≤M`, it
is one of finitely many fixed L-functions. For the count, `pairs/#a ≥ X^{.5+1.5δ−(.5+1.5δ)δ/100−o(1)} ≥ X^{.5+δ}` with
`C₁=100/δ`. Coprimality: d's from distinct alphabets, a's avoid all alphabets, and a's are pairwise coprime, so
`(t−1)/2` from different pools are coprime. The M-sieve and the `Σ_{s|a}1/(s−1)≤M^{−1/3}` cut are **used**. They make the
in-order selection of pairwise coprime a's cheap: `J M^{−1/3}≪V`. For δ=10⁻⁶, `J≈5·10³²` and `M^{−1/3}=10⁻⁸⁰`, so the
margin is huge. The note does not say where this cut is used (F5).

**§3.** I re-derived the thin-bad large-sieve bound: count `≤(P^i+4L²)i!X^{.02i}/Π^i ≪ (C₂ i X^{.02}log P)^i`. At i=1
this is `≪X^{.02}log P≪L^{.1}` since `L≥X/2`. At i≥2, `L≥P^{(i−1)/2}/2` with `P≥X^B` gives `≪L^{.1}`. This is fine, but
the note asserts the i≥2 case without the step. The q-discard is right. A thin-bad conductor `≤Q²` has at most **one**
prime in `(Q,2Q]` (the note says two, which is harmless). It covers the conductors `q`, `4q` (choice of b) and
`q·(block)≤2Q(2X)^{m+1}≤Q²`. The admissibility sum `Σ_h b^{1−γ}(C₂n log Y·Y^{−γ})^h=o(1)` holds since `b≤Y^{γ/100}`
(indeed `X^B≤X^{Eγ/100}` by `E≥1000B/γ`). Collision count: `log|diff|≤2Rn log Y=o(RU)`, which gives `O(R)` large prime
factors, `ΣC_q=O(RI²)`, Markov `O(Q/U³)`, and the per-q averaging to 1/10 is legitimate. The dyadic discard mass
`Σ_{Q≥ℓ/2}(Q^{−.8}+U^{−3})=o(1)`. The Burgess–Mertens step is right without a lower cutoff, since every negative prime is
`≥ℓ`. All auxiliary primes are `≤Y≤(log p)^{AE}<ℓ`, so they are squares at p.

**§4.** For ψ mod F with ψ∉{1,η}, both ψ and ψη are nonprincipal. Their primitive inducers have conductor b, which is
excluded by (4), or involve some `v_i` and divide F, which is excluded by admissibility. So the restricted means are
`≤(1/2)(2X^{−ρ})/(1/2−o(1))≤4X^{−ρ}`. The z85 §4 without-replacement bound applies (`m_j≤U³`, restricted size ≥.4P). Over
J−1 blocks, `ρ(n/1000)(J−1)/2 ≥ 5000nE > 3(B+nE)`, which gives `≤F^{−3}`. Then P(5 | block_j)=(1+o(1))·2/φ(F) for every
block_j value, because the η-cosets are consistent, so the conditional marginal is `(1+o(1))×` the original. The factor
2 is correct.

**§5.** Failure of (6) means some prime-order-r character χ kills all `v_i²`. Its t-support lies in one block, since
`r|(t−1)/2` and the pools are coprime. The union is over q-alone plus J block events. For each block event, the factor
2 from §4 lets one pass to the independent law. After that, `P(all χ(v_i²)=1)=(1/r+(1/r)Σ_{j≠0}Eψ_j)^n`, where
`ψ_j=χ(·²)^j` is primitive with conductor equal to the active primes, none of which is a population prime. Since they are
not thin-bad, `≤(1/r+X^{−.01})^n`. The inequality `≤r^{−.9n}` for `r≤X^{.005}` holds (`r^{−.9}−r^{−1}≥.067r^{−.9}≥X^{−.01}`).
The count `≤r^{m+2}` (m_j≤m+1 t-coordinates plus q) is right. In the large-r case, r divides some (t−1)/2 and so `r≤2X`;
the X-exponent `m+3−.005n<0` for n>~800, and N₀ is absolute. At q alone, one character per r: right. The block-goodness
probability is right. One point of bookkeeping: the list law is iid *conditioned on admissible*. The block majorization
and the q-alone events therefore also pay `1/P(adm)=1+o(1)`. So "no conditioning cost" and "2J+1 times … <1/10" should
carry `(1+o(1))`. The slack absorbs this (F4).

**§6 budget and kernel (focus).**
* **Diameter.** The symmetric R-cube contains a translate of the `[0,R)^n` cube, so its image is `≥Q/(RU³)`.
  `|G_q|=(q−1)/2<Q`, so the Cayley diameter is `≤3|G_q|/|S|+3≤6RU³` and `B₀=⌈6R²U³⌉` is right.
* **Schreier kernel.** π: ℤⁿ→G_q is onto by (6). With `c(1)=0`, Schreier's lemma gives
  `K=⟨c(g)+e_i−c(gv_i²)⟩`. Since ℤⁿ→(6) is onto, the image of K is exactly `{1}×∏G_t` (the "S-part"). At most `log₂|S-part|<log₂S`
  generators suffice (each step at least doubles). H kills the S-part because `exp(∏G_t)|lcm(t−1)/2|H`, so the
  coefficients lie in [0,H). The sup norm `≤B₀+(H−1)(log₂S)(2B₀+1)≤B₁`, and translating by B₁ preserves coverage.
* **Hidden-factor check.** `log(1+2B₁)=2log R+log H+log log S+3log U+O(1)`. Here `log R≤U/n+log2`,
  `log H≪(log X)^{100/δ}=O(D^C)` (C≈100/δ, huge but fixed), and `log log S=O(D)`. **The only p-power term is 2U/n.** The
  factor 2 comes from `R²` (radius-R steps × R·U³ diameter) and is the 2 in `2θ`. With `U=log Q≤log q≤(θ+ε/2)log p` and
  `n=min(N,⌊U/D³⌋)`, we get `2U/n≤(2θ+ε)log p/N+O(D³)`. There is no further power on W, on the S-part or on the box.
  The shift satisfies `log S=O(JAU/D²)=o(U)`, so `k≤p^{θ+ε}`. The v's satisfy `≤Y≤(log p)^{AE}` and `ω(r)≤n≤N`.
* **Toy replay.** On the 236 generated toy instances (q∈[100,400], 1–2 t's, 2–3 v's), the Schreier generators all had a
  trivial q-component. The greedy chain reached the full S-part within `log₂S` steps. The BFS Cayley diameter in G_q with
  the symmetric-R-cube step set (n=NV) was always `≤3|G_q|/|S|+3`.

**Constant support / fixed N.** For fixed N≥N₀ the result gives `cap≤p^{(2θ+ε)/N+o(1)}` with ≤N polylog root primes. This
is not subpower, and §0 and §1 scope it correctly. The N₀ and C are absolute once δ is fixed. The onset depends on ε. The
estimates are uniform in n∈[N₀,U/D³]: every o(1) is monotone or uniform in n. I checked this, but the note should state
it (F6).

**Small ℓ.** z81 Cor. P at s=ℓ (odd, since p≡1 (8)) has a power-of-ℓ root, `e≤13(q′−1)/4=O(ℓ^L)` and shift
`q′F_a=O(ℓ^{L+12})`. With `ℓ≤(log p)^{AE+2}` all of (1) holds, with ω(r)≤1. AE is astronomically large, but it is absolute.

**Screens.** F1: at an odd square, `w=W∏v²` has Jacobi `+1` at k (including the 2 case, `k≡7 (8)`), while `(−1/k)=−1`;
this is correct. F2–F4 are correctly non-predictive. §7's residues `2521≡2`, `3`, `211≡2 (mod 11)` give divisor classes
`{1,2,3,4,6}`, disjoint from the negatives `{10,9,8,7,5}`; this is correct.

## 3. Required fixes (all minor)

* **F1 (§0 Review).** Record this review (and any others). Until the second review the result is "cross-review owed" for
  promotion if the policy requires two.
* **F2 (§4, "each character mod F other than 1,η and its η twist have nonprincipal inducers…").** The sentence is garbled.
  Rewrite as: "for ψ mod F with ψ∉{1,η}, both ψ and ψη are nonprincipal; their primitive inducers have conductor b
  (excluded by (4)) or involve some v_i and divide F (excluded by admissibility)".
* **F3 (§4 and §6).** Say explicitly that the one parity rule `(−1)^{m_tot}=−(−1/q)=(b/q)` gives both `qS≡3 (4)` and
  `η(S)=η(−p/q)`. In §6, add "(−1/t)=−1 since t≡3 (4)" before "Thus −1/W belongs to (6)".
* **F4 (§5, last lines; §3).** Account for the list conditioning on admissibility (`1/P(adm)=1+o(1)`) in the block
  majorization and in the q-alone events. Replace "no conditioning cost" by "(1+o(1))" and "(2J+1)×…<1/10" by
  "(2J+1)(1+o(1))…". In §3, "at most two such large divisors" should read "one". Optionally add the i≥2 line of the
  thin-bad count.
* **F5 (§2).** State that the M-sieve and the `Σ_{s|a}1/(s−1)` cut exist to make the in-order pairwise-coprime selection
  of the a's cost `O(JM^{−1/3})≪V`. State that "C absolute" means `C≈100/δ` with δ fixed.
* **F6 (§1).** State "uniformly in N≥N₀; the onset depends on ε only". Fix the notation clashes: the constant B (§2) vs
  "any fixed B" (§1), list scale Y vs coordinate y, D=log U vs z85's D.
* **F7 (§1 comparisons).** These were not verified here. Keep them as repository comparisons only, which the note already
  says.
* **F8 (STATUS delta / triage).** Merge the result into the existing §1B LEAST row as a clause, not a separate sentence-row.
  Phrase it as a trade: "at the price of `log(1+cap)≤(2θ+ε)log p/N+O((log log p)^C)` (cap p^{o(1)} only for N→∞; no
  cap-only gain)". Keep "no GRH, no effectivity". Optionally note "large-ℓ branch; small ℓ via z81 P, one root prime".

## 4. Appendix: toy replay

The script lived in a scratch `mktemp -d` directory; this report is the only committed file. Summary of the script:
1. Draw random p≡1 (8) in [10⁷,10⁹], a negative q∈[100,400], and b≡1 (4) with (b/p)=1 and (b/q)=−(−1/q).
2. Draw 2–3 v's in [3,40] and t's in [41,90] with t≡3 (4), (t/p)=1 and (t/b)=−1, using the parity rule.
3. Force the last t prime into `−p/(qS′) mod F`, with t≡3 (4) and (t/p)=1.
4. Check the η-sign, then all Legendre identities, then that `−1/W` is a square at every prime of k.
5. Where k≤6·10⁶ and BFS shows the `v_i²` generate (6), take the digits from BFS for the target `−1/W`. Check
   `4/p=1/x+1/y+1/z` exactly, `den z=r²`, `(r,2p)=1` and `rad r|y`.
6. Run the Schreier-kernel checks and the diameter check described in §2.

Seeds 2, 3 and 4 (400, 2500 and 2500 trials) gave 3,615 sign instances and 236 full packets, with 0 failures. Each run
took under 40 s with `ulimit -v 3000000` and one process. These checks test the algebra only, not the asymptotics.
