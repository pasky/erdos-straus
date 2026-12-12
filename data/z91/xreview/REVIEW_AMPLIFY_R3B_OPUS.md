# Hostile cross-lab review (Opus, final for this lane): z91 AMPLIFY R3b, `65d990e62..1fae8d7ea`

**Scope.** This review covers the exact commits in that range:
* `2ed694ac9`: the R3a fixes (S6, O9, O10) and §0/Review.
* `1fae8d7ea`: new §§20–21 and the §0 rewrite.

I reviewed them through `git show`/`git diff` only. The range changes no scripts. The §21 snippet is replayed below.

**Bottom line.** I found no mathematical error:
* The rank gap is correct.
* The sterile-sector normalization theorem is correct as an asymptotic statement.
* The uniform weighted o(p) rank theorem is correct. I checked the uniformity of every step and its inputs.

Two scope points matter:
* (i) Both theorems are asymptotic with **very** large, ineffective thresholds. At replayable sizes the sterile sector does
  not yet pin c, and the optimal LP rank packing is still 56–104% of the dimension.
* (ii) §0 no longer summarizes §§11–13 and §§15–16.

Triage NULL with no STATUS delta stands. ES remains open, and there is no candidate proof or disproof.

## 1. Earlier wording fixes (`2ed694ac9`) and §0

* S6 is fixed: "1201 is Mordell-hard, 193 is not".
* O9 is added, credited to the review: 44/186 fakes, the hard list, and the G+1 unit test being automatic since
  g<min(x,y)≤p−2.
* O10 is added: the trace, Newton deficit and 2–3 intersection are stated as exact re-encodings.
* The Review line is accurate through R3a. Its label now reads "EVIDENCE (finite tests, replay coverage below)", and
  van der Corput is added to the inputs.

**§0 (should).** The new Result sentence drops the earlier summaries of:
* §§11–12 (price contraction; the repeated-costs theorem);
* §13 (the product is equivalent to no hits);
* §§15–16 (Fermat-quotient rigidity; high→low at 3361).

These carry their own PROVED/EVIDENCE labels. A one-clause mention should stay, so that the wave export does not lose
them.

## 2. §20: the rank gap (PROVED; verified)

* M=#{S: Z(S)=0}=#{D/m: m≤M} is §18's M, independent of B's constant.
* Pays ⟺ h=1, since g|x+1 forces g|D|g.
* If h≥2, then Mh<x gives M≤(x−1)/2.
* If h=1, then g=D divides y−x, so y≥x+g, (x+g+1)/(y+1)∈(0,1], and M=x−1.
* At a failure, coprime scales are orthogonal (h|t and h|t′ force h=1). So each row contributes at most 1 to Σ_l Tr E_l,
  giving at most d.

**Replay**, every negative pair at every prime p≡1 (8) below 4000. All of the following assert:
* D|g and Mh<x;
* ph=Dab−a−b with 2≤a<b and (a,b)=1;
* (a−1)(b−1)≤ph+1 and b|ph+a;
* pays ⟺ h=1;
* M=x−1 and y≥x+g on paying rows; 2M≤x−1 otherwise.

## 3. §20: normalization on the sterile sector (PROVED rel. Kloosterman/Salié + PNT; correct, asymptotic)

**Steps (checked by hand).**
* Paying rows have g=(p+a+b)/(ab)≤(p+5)/6. On (20), g>2p/9−1/p. Hence the sector is sterile for every p≥17, not just
  large p; replay confirms no paying row there.
* The putative support {[(g+c)m/D]_p} has M elements. Its sum identifies h′≡(g+c)/D, because M(M+1)/2≢0 when
  M≤(p−1)/3. Moreover M≥D.
* So Dh′−g∈{c, c−p}. Since D|g, this gives D | c(p−c).
* Each prime l≤p^{1/5} divides D on some sector row: count p/(144l²)+O(√p log²p), uniformly in l, via affine completion
  with the twisted character.
* ∏_{l≤p^{1/5}} l > p² > c(p−c), so c=0.

**Scope.**
* The hypothesis "g+c≠0 on every row" excludes, rather than refutes, the ≤#rows values c≡−g.
* The threshold is astronomically large. Positivity needs p^{1/10}≫144 log²p (times the implied constant), and the PNT
  step needs θ(p^{1/5})>2 log p, i.e. p≳10⁹.

**Replay** (every c∈[0,p) tested against all sector rows):

| p | sector rows | all l≤p^{.2} hit some D | c surviving (besides excluded c≡−g) |
|---|---|---|---|
| 2017 | 14 | yes | **0, 66, 132, …** (multiples of 66) |
| 4001 | 33 | yes | 0 only |
| 6073 | 41 | **no** | **0, 36, 72, …** |
| 8089 | 68 | yes | 0 only |
| 10009 | 66 | yes | 0 only |
| 12553 | 95 | yes | 0 only |

So the theorem genuinely needs "sufficiently large", while in practice the pinning holds from about 10⁴ on most primes.
*Should:* say that the threshold is ineffective. Small cases such as 2017 and 6073 leave a lattice of fake constants
unpinned by the sector.

## 4. §21: the uniform weighted o(p) rank theorem (PROVED rel. PNT, divisor bound, Kloosterman/Salié, van der Corput; correct)

**Certificate.** For h>1, a prime l|h gives Σ_t w_t E_t(row) ≤ Σ_{l|t} w_t ≤ 1. So total weight above d forces a row with
h=1, i.e. a hit. Unit-weight coprime menus qualify.

**Snippet replay.** 409 gives 105 vs 102, and 2521 gives 365 vs 630, as stated.

**Part 1, nonpaying rows: uniformity checked.**
* Rows of fixed height number ≤p^{3/4+o(1)}, uniformly in h:
  * for h≥√p, g ranges over ≤√p multiples of h, with τ(pg+1) rows each;
  * for h≤√p, a≤1+√(ph+1) and b|ph+a.
* Hence rank(E_t)≤τ(t)p^{3/4+o(1)}, which includes the h=1 rows.
* Rows with a prime of h ≤L contribute ≤π(L)p^{3/4+o(1)}, by (21), for any weights.
* L-rough h: if l|xy−1 then l|g=Dh, and l∤h, so l|D and x≡y≡−1 (l). This removes l−2 of l² classes (none at l=2).
* Fixed-modulus equidistribution of inverse pairs follows from the twisted completion.
* ∏(1−(l−2)/l²)→0.
* All bounds are independent of the weights.

**Part 2, paying rows: uniformity checked.**
* W≤π(x−1), because each t≥2 has a prime factor <x.
* There is one row per b, with a≡−p (b) and x=(p+a)/b.
* b>p^{3/4} gives x≤p^{1/4}+1, and there are ≤p^{1/2+o(1)} paying rows in total, so the contribution is o(p).
* b≤p^ε gives O(εp+p/log p), with absolute constants.
* Middle dyads p^ε/2≤B≤p^{3/4}:
  * a=bK−p with K=⌊p/b⌋+1, and a | K+1, because a|p+b=b(K+1)−a and (a,b)=1. I checked these on all paying rows below
    4000.
  * The forbidden pairs (bK≡p, K≢−1 mod l) number l−2.
  * Equidistribution of (b,K) mod W reduces to {p/(W(Wj+r))}.
* The van der Corput scheme is sound:
  * f^{(k)} has constant sign with size ≍λ=p/B^{k+1}, where λ→0 (since (k+1)ε>1) and λB^k=p/B≥p^{1/4}→∞.
  * Choosing H with (B²λ)^{−1/(k−2)} ≪ H ≪ min(B, λ^{−1/(k−2)}) is possible exactly because B²→∞ and λB^k→∞. Then
    μ=λH^{k−2} satisfies μ→0 and B²μ→∞.
  * The second-derivative test gives o(1), and short steps cost O(η).
  * All of this is uniform over the dyads.
* Each dyad therefore costs o(B)·π(p/B)=o(p/log p), and there are O(log p) dyads. Letting ε→0 gives the theorem.

**Rate and p range (should).** The o(p) is glacial and ineffective. With W≤p^{1/2−δ} for the completion, Part 1 alone
gives roughly p/log log p. I computed the exact LP optimum of sup_{(21)} Σw_t rank(E_t) (HiGHS, all 2≤t<p, all primes
l<p):

| p | d | paying rows | LP sup | LP/d | prime menu |
|---|---|---|---|---|---|
| 409 | 102 | 4 | 106 | 1.04 | 105 |
| 1201 | 300 | 5 | 238 | 0.79 | 230 |
| 2521 | 630 | 2 | 382 | 0.61 | 365 |
| 3361 | 840 | 4 | 472 | 0.56 | 458 |
| 10009 | 2502 | 24 | 2059 | 0.82 | 2050 |
| 20089 | 5022 | 24 | 3371 | 0.67 | 3347 |

* The prime menu is nearly optimal.
* The ratio does not visibly decay through 2·10⁴. It is driven by the few paying rows (W up to π(x)) and by ~60% of rows
  having 7-rough h.

The Assessment phrase "whole-space dimension packing has slack of order p" holds only asymptotically. At every
replayable p the slack is a constant fraction, and at 409 the packing still fires. That is harmless, since 409 is
soluble, but the note should say so.

## 5. Changes and verdicts

**Changes:**
* S7 (should): restore one-clause §0 mentions of §§11–13 and §§15–16.
* S8 (should): state that the §20 and §21 thresholds are ineffective and very large. Cite the small-p behaviour: unpinned
  c at 2017 and 6073; LP/d between 0.56 and 1.04 up to 2·10⁴.
* O11 (optional): note that the excluded constants c≡−g are not refuted by §20.

**Verdicts:**

| item | verdict |
|---|---|
| R3a fixes, Review | adequate; §0 compression (S7) |
| rank gap, orthogonality | PROVED; replayed for p<4000 |
| sterile-sector normalization | PROVED rel. Kloosterman/Salié, PNT; asymptotic only (S8); replayed |
| §21 certificate and finite values | correct; replayed |
| uniform weighted o(p) theorem | PROVED rel. the stated inputs; uniformity verified step by step; glacial and ineffective rate, with LP evidence (S8) |

There is no promotion and no candidate proof or disproof. The lane's own conclusion ("no remaining route from these exact
identities without a different source of positivity") is consistent with everything I found across R1–R3.

**Not checked:**
* I did not re-derive the explicit van der Corput constants.
* I did not test the sterile sector at p≥10⁹, where the proof applies.
* The LP was solved by floating-point HiGHS. It is used as evidence only.
