# REVIEW_THIRD_OPUSE — hostile cross-lab review of z131 THIRD §9 (`54e7b12ae`)

Reviewer: Claude Opus (side agent z131-rthirde), independent of the author (Astra).
Object: `git show 54e7b12ae:notes/z131/THIRD.md`. The diff `d98bdb82f..54e7b12ae` touches only this note: a new §9, a §0 Result line and a Triage edit. It adds no scripts or data.
Focus as requested: the new §9 obstruction to a small correcting bank or palette across all entropy-qualified labels at actual arrivals, with its scope and exponents. The main z131 inputs were **not** rederived.

## Verdict: ACCEPT-WITH-FIXES

I found no mathematical gap in §9. All of its numeric claims replay. Both halves of the proof (the weighted exclusion, and the supply after exclusion) are consistent with the input statements as pinned. The fixes are about statement and form. One of them (F1) is needed to prevent an apparent self-contradiction. Triage METHOD-CX / BARRIER-SCOPED (FRONTIER §6, one line merged with HARMONIC §6) is correct. STATUS delta: none. No ES claim, nothing CLAIMED.

## 1. What §9 asserts (restated)

Fix A≥1 and any Γ with |Γ|≤exp(L^.299). Then there are at least X L^−.389 distinct b∈(X,2X) such that two things hold:

* **(i)** There is an actual chain (1,H)→(H,b)→(bs,c) of unrestricted Type II minima, with H>4b (from DENSE §4 with Z=B=1, so H∈(8X,16X]), s≤L^.39 and c∈(XL^−.3,2XL^−.3).
* **(ii)** For every u≤L^A with 2^{ω(n_u)}≥uL^.30, every Type II lift at n_u=4bu−1 has a coefficient whose squarefree part g lies outside Γ and has a prime >exp(L^.299).

The proof is a ν-measure argument:

* **Supply.** The DENSE §4 supply is ν≥L^{−η−τδ}=L^{−1.0001δ}.
* **Deletions.** The total deletion cost is O(L^{−1.002δ}).
* **Count.** A contrapositive of the small-set bound converts the surviving ν-mass into distinct b: if a set has μ≤L^−.389, then its ν is ≪L^{−1.0026δ}.

## 2. Line-by-line check of the weighted exclusion

| step | check | result |
|---|---|---|
| Reduction to g≤Z, Z=exp(w²L^.299) | A squarefree g|bu with all primes ≤exp(L^.299) and g>Z has ω(g)>w². Since ω(u)≤Aw/ℓ=O(w), b then has >w²/2 such primes. The unordered-product bound gives (.299w)^k/k! with k=⌊w²/2⌋, which is smaller than any power of L. Products are exp(O(w²L^.299))=p^{o(1)}. The cost transfers to ν by Cauchy–Schwarz with DUAL §2's second moment L^{6+o(1)}. | ✓ |
| Γ∩(Z,∞) | g|bu gives h=g/(g,u)|b. The number of such b is ≤2X/h+1≤4Xu/g when h≤2X (and 0 otherwise). Summed: ≤4X L^{2A} exp(L^.299)/Z, which is negligible. | ✓ (the "+1" is handled correctly by "zero if this exceeds 2X") |
| Sign necessity | n_u|p+4Gu′² and (2Gu′,n_u)=1 (a common prime would divide p, but n_u<p). Hence −pg is a unit square at every prime of n_u. Primes of g divide bu, so they do not divide n_u. | ✓, replayed on toy data (§4) |
| Collision primes | A prime l with l|n_u and l|F(b) must divide 1+64pu². Above U there are O(L/w²) such primes per u, each with cost <1/U=L^{−w}. | ✓ identity replayed |
| Joint CRT weight | Primes of h: no F-hit, since F≡4p. Their reciprocal mass in M is ≤ω(h)L^{−20}=o(1). At the other primes the hit classes are disjoint. No-hit factors L^{−τ}·L^{−1}. Split mass for −pg is w+o(w) with factor 2 (nonprincipal, since p∤g as g≤Z<p). F-list factorials give L^{−I}. Moduli and term counts: F lists exp(O(wL^τ)), n_u lists X^{O(1/w)}, h≤Z. All are p^{o(1)}. | ✓ (an upper-bound version of COUNT §2 plus THIRD §7; the b-profile factor L^{−D_τ(v)} is dropped, which is legitimate) |
| Markov on entropy | The §7 tail gives ω−ω_{M*}≤5t₁=o(w), so 2^{ω_{M*}}≥uL^{.30−o(1)}. Count per (u,g,profile): (hu)^{−1}L^{−.30−I+o(1)}. | ✓ |
| Sum over g | Given h, g=h·e with e|u, so ∑1/h≤τ₀(u)(1+log Z)=L^{.299+o(1)}. | ✓ |
| ν transfer | W≤L^{δ/1000+Δ} with Δ≤I (FLIP §3.1, off an O(L^{−1}) tail). Per profile L^{−.001+δ/1000+o(1)}. Sums over u (O(w)) and over profiles (L^{o(1)}) give total O(L^{−.0009}). | ✓ |

**Logic.** After the deletions every g≤Z fails at every entropy-qualified u. Every g with no prime >exp(L^.299) is ≤Z, and every g∈Γ is either ≤Z or was deleted. So any surviving g is >Z, lies outside Γ and has a large prime. ✓ The quantifier order (Γ first, then b) is the right one for a method obstruction. Uniformity in Γ uses only |Γ|. ✓

## 3. Supply after exclusion: exponents

Replayed in Python (uv, one process, <1 s):

* **Constants.** D(2.001)=.38699 and 2.58·D(2.001)=.99843<.999 ✓. 2.58·.389−.001=1.00262>1.002 ✓. D(.997)=4.5045e−6<5e−6 ✓. D(.999)=5.0017e−7>5e−7 ✓, but only barely: D(1−ε)=ε²/2+ε³/6+…. .002ℓ−.0011=.000286>.00028 ✓. .997ℓ=.69107>.691>.6905 ✓.
* **Entropy comparison.** H_a(z)−1=D(z)−δ−D(z−a)≤(1−2.58δ)D(z) on z≥a. This is the identity (checked by hand) together with two facts:
  * D≤.387 on [a,2.001];
  * inf_{z≥2.001} D(z−1)/D(z)=1.29e−6 (numerical, attained at 2.001). This must be ≥2.58δ, which needs δ<5e−7.

  A grid check found no violations for a=1−1e−5 and a=1−4e−6 on [a,40].
* **Supply versus deletions.** η+τδ=1.0001δ<1.002δ. Each additive deletion (L^−.0009, L^−4e−7, L^−.0002, and log-power tails) is ≪L^{−1.002δ} once δ<4e−7. The note's δ<10^−10 is sufficient, with room to spare.
* **Interfaces.**
  * **CORREL.** The profile theorem's exceptional set is O(|U|/(Mμ)) with M=⌊L^.39⌋ and μ=L^{−τD(.997/τ)+o(1)}. This gives L^{−.39+4.5e−6}≤L^−.389 ✓, and also ≫Mμ multipliers. P₀∩M=M at A=1 ✓, and the K bands lie in M ✓.
  * **DUAL (2).** At u=.997, v≥.999 the exponent is ≤−D(.997)−.002ℓ+η+.0011<−D(.997)−.00025 ✓. Hypotheses: η≤.001, h_i≤.0005, α∈[.5,1], s≤L ✓.
  * **COVER.** §2 needs γ=.6905<ρℓ=.6911 ✓ and C=19 ✓. §3 needs α=.39<γ ✓. The target interval has length XL^−.3≥8XL^{.39−.6905}, but only once L^.0005>8, i.e. log log p>4159 (see F5).
  * **DENSE §4.** With a_i=a∈[.5,1] and BZ=1 it gives E=η+τδ and H>4b ✓. Its W is the same max-dyad profiled weight as THIRD §3 ✓.
* **Contrapositive count.** Surviving ν≥L^{−1.0001δ+o(1)}. A set with μ≤L^−.389 would have ν≪L^{−1.0026δ}. Hence ≥XL^−.389 distinct b ✓.

**Consistency with neighbours.** WIDE §4 exhibits corrections from one D|b whose primes are small, with ~2^{10w} kernels. This does not contradict §9: WIDE's b lie in classes of density exp(−210w log w), far below the L^−.0009 exclusion budget, and its threshold differs. The note correctly says §9 does not rule WIDE out. HARMONIC §6 has a larger bank, exp(L^.515), but a fixed dyad and profile and only M′-prime kernels. §9 trades bank size for all profiles, all u≤L^A and all g|bu. The comparison in the note is fair.

## 4. Independent replays (scratch via `mktemp -d`, `ulimit -v 2000000`, `timeout 90`)

* **Numerics.** All constants in §3 above.
* **Toy (sympy).**
  * Setup: the 6 smallest primes p>1000 in the six Mordell classes, 1,800 random (b,u) with n=4bu−1<p, all G|bu and c<n.
  * 1,316 label solutions n|c²+4pG were found. Every one had −p·sqf(G) a QR at every odd prime of n, and sqf(G)/(sqf(G),u) dividing b.
  * All 57 n–F collisions divided 1+64pu².
  * This checks only the elementary identities. The asymptotic regime is unreachable.

## 5. Required fixes (by location)

* **F1 — §9 Theorem statement.** State explicitly the coefficients and ranges:
  * the first two lifts have G=1 and H∈(8X,16X];
  * the **last** lift (bs,c) has coefficient G=g, where g is the squarefree product of M-primes of b from DUAL §1, with n_s having ⌊.997w⌋ M-primes to exponent one;
  * by (ii) applied at u=s, this g is >Z, lies outside Γ and has a prime >exp(L^.299).

  §1 says "the first three lifts have G=1", so a reader carrying that over to (bs,c) would see a contradiction with (ii) at u=s, since g=1≤Z would be excluded.
* **F2 — §0 Result (§9).**
  * Define *entropy-qualified* as 2^{ω(n_u)}≥uL^.30, i.e. labels whose root count could support a drop factor of about L^.30.
  * Replace "one can force" with "there are ≥XL^−.389 distinct b among DENSE §4 arrivals at which …" (optionally: at all but an o(1) share of their ν-weight, which the proof gives).
  * Say in §0, not only in §9, that the result concerns neither every strict arrival nor labels of lower entropy (which could still give smaller drops) nor Type I.
* **F3 — §0 Label.** The sentence "The negative population in §§6–8 needs no Hughes estimate" should also give §9's status. The exclusion half uses only GRH prime-character estimates, CRT, COUNT §2 and FLIP §3.1. The realized drop (i) needs CORREL (Hughes, as adapted), DUAL (2), COVER and DENSE §4.
* **F4 — notation (§9).**
  * u is both the multiplier and the lift variable of §1 (use s′ as in §6).
  * Z collides with DENSE's Z, which the same paragraph invokes ("Z=B=1").
  * h collides with the final debt in (1) and with DENSE's block width.
  * I collides with the interval I of §6.
  * "kernel" is not defined (it means the squarefree part g).
* **F5 — §9 Supply.**
  * Write out the two compressed instantiations: CORREL's exceptional set |U|/(Mμ)=L^{−.39+D_τ(.997)+o(1)}, and DUAL (2) with its v,u values.
  * Note that the COVER room inequality needs L^.0005>8 (log log p>4159), so the statement is numerically vacuous, like DENSE.
  * Note that δ<4e−7 already suffices.

**Optional.** Remark that the same proof gives a (θ′<θ) trade-off: with threshold uL^θ and banks of size exp(L^{θ′}), the realized label still qualifies while s·L^θ≤L^{.997ℓ}. Change Triage to name §9 separately ("§9 METHOD-CX: small global banks/small-prime palettes at entropy-qualified labels"), and merge its FRONTIER §6 line with HARMONIC §6's (same root cause: the harmonic divisor mass log Z against the 2^{−ω} sign cost).

## 6. Coverage

**Checked:**
* all of §9 line by line;
* the §0 additions and the Triage edit;
* the interfaces to THIRD §§4,6,7 and to DENSE §4, DUAL §§1–2 (statement (2) and the second moment), CORREL §§1,4,5 (statements), COVER §§1–3 (statements and hypotheses), HARMONIC §6 and WIDE §4 (statements, for consistency).

**Not checked:**
* the proofs of CORREL (including the Hughes adaptation), DUAL (2), FLIP §3.1, COUNT §2, COVER, DENSE §4 or SIGN §4;
* GRH itself;
* THIRD §§1–8 beyond these interfaces;
* priority;
* any numerical realization of the asymptotic ranges.
