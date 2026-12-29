# REVIEW_THIRD_OPUSC — hostile cross-lab review of z131 THIRD §§6–8 (at `d98bdb82f`)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show d98bdb82f:notes/z131/THIRD.md`; delta
`git diff a6b426195..d98bdb82f` (only `notes/z131/THIRD.md`: the §0 additions and the new §§6–8; no scripts or data in the delta).
§§1–5 were already present and are re-read only where §§6–8 depend on them.

**Verdict: ACCEPT-WITH-FIXES** (substance sound at the repository's proof-sketch standard; wording and scope fixes required).
**Triage:** I agree with METHOD-CX / BARRIER-SCOPED (one FRONTIER §6 line, merge by root cause with the "product bit is only
necessary / span of letters" lines of SIGN §3, DUAL §1 and CORREL's scope). STATUS delta: none. No CLAIMED proof, no major flaw.

## 1. What is claimed (quantifier order as I read it)

For every fixed ε>0, 0<α<β<.40, A≥1, K (CORREL §1), with a,δ chosen (a→1, δ=D(a)→0, 2δ<ε, δ<10⁻⁵), η=δ/1000, τ=1−η,
γ=δ/100, σ=τaℓ−γ, S=L^σ, U=exp(w²), M*=(U,X^{1/w²}]: for all sufficiently large hard p there are two disjoint sets of
≥X L^{−ε} distinct b∈(1.6X,1.9X), each with the rise (1,H)→(H,b) of §5 and exactly one multiplier s′≤L^A passing test (7) at
θ=γ/2 — a prime s∈(S,2S] with n_s=PRq squarefree, P split profiled on M∩M* with the K band primes, R∈Q=(X^.18,X^.19],
q≥X^.81, (n_s/p)=−1. On the e=+1 set, (1) continues through both drops; on the e=−1 set no Type II lift whose coefficient has
squarefree part supported on primes ≤U exists at any 4bs′−1, s′≤L^A, with 2^{ω}≥s′L^{γ/2}. Separately (8): Σ_b (T_θ(b))_k ≤
X L^{−kθ+o(1)} for fixed θ≥0, k.

## 2. Checks performed

**Sign mechanics (hand + replay).** n_s≡3 mod 4, p≡1 mod 4: (−p/n)=(−1/n)(p/n)=−(n/p). With P split and (−p/R)=(−p/q)=e,
(−p/n)=e²=1, so (n_s/p)=−1 — the *favorable* bit in the campaign convention (SIGN §4: a lift forces 1=(−p/n)=−χ(n); CORREL's
"negative bits" are the wanted ones). So "favorable product bit" (§0) and "product bit negative" (§6) agree; no sign error.
For e=−1: any small correction has g|bs with primes ≤U; s prime ≤U with (s/R)=1; every l≤U dividing b has (l/R)=1 by the sieve;
2 handled by forcing b odd when (2/R)=−1; R∤G since R|n and (n,bs)=1. Hence (−pG/R)=−1 and R∤z²+4pG. For s′≠s, failure of (7)
gives an M* prime l of n_{s′} with (−pg/l)=−1 (l∤pg as l>U, l≠p), so no lift. Both negative assertions follow.
Replay (`uv`, one process, <1 s, scratch `mktemp -d`): 6 primes p∈[10⁵,1.4·10⁵] in the six hard classes, b<400, s∈{3,5,7,11},
1734 squarefree n=4bs−1 with exactly two inert primes: (−p/n)=1 and (n/p)=−1 always; (G/n)=1 for every G|bs (SIGN §4
reciprocity); brute force over all z mod n found **no** root of z²≡−4pG whenever (G/R)=1 (0 contradictions), and roots
whenever all prime signs of −pG were +1 (0 misses).

**Density lower bounds (§8).** Per (s,P,m,R): q-count X L^{−1+o(1)}/(PRm) (length ≍Xs/(PR), class mod 4sm or 8sm, sign e,
small-prime sieve of cost exp(−O(log w))=L^{o(1)}). Σ_R 1/R≫1 (two independent characters, conductors p and s), Σ_m 1/m≫1,
s prime: L^{σ+o(1)}; Σ_P 1/P = L^{τ(1−δ−aℓ)+o(1)} with the identity 1−δ−aℓ=a(1−ℓ−log a) (checked numerically at
a=.9,.99,.999). Total X L^{σ−1+τ(1−δ−aℓ)}=X L^{−τδ−γ−η+o(1)} ✓. (R,P,q) recovered from (b,s) and only O_α(1) m per b ✓.
**(9):** one exact-J split list on M∩M* (mass τw/2) with no-other-hit L^{−τ}: Stirling gives L^{−τ(δ+aℓ)} (checked with lgamma:
exponent/w −0.68565 vs −0.68558 at w=10⁵), ×S, ×O(w)L^{−γ/2} for s′: X L^{−τδ−3γ/2} ✓. Margins: population/(9) = L^{γ/2−η}
= L^{δ/250}>1 ✓; τδ+γ+η=1.011δ<1.02δ<1.10δ (the §4 deletion) ✓; 1.011δ<ε ✓; 2β<.80<.81 for the q-level GRH power saving ✓.
Uniqueness of s per b after removing (9) ✓ (any second population pair is marked and passes (7) with g=1, as population
labels have no M*∖M primes — see fix F5).
**(8):** Markov via weight 2^{ω_{M*}}·1[signs]; GRH gives split mass with factor 2 equal to w−O(log w) on M* because
U=exp(w²) makes Σ_{l>U}χ(l)/l ≪ L²/√U negligible for conductor ≤p^{1+o(1)} — this is exactly why U is chosen so; classes at
M*-primes disjoint as l>U>L^A>|s_i−s_j|; tails (≤t₁ small, <4t₁ large via n^{1/4}<X^{.3}, ≤Cw in M*) and moduli
X^{O(1/w)} ✓; Σ_h 1/[h₁..h_k]≤(log U)^{2^k−1}=L^{o(1)} ✓. Corollary T₀<L^ξ outside O(XL^{−B}) ✓.
**Bands/sets:** CORREL §1 bands (exp(w_i),exp(2w_i)], w₁≈(log X)^{.05}/2, lie in (U,exp(L^τ)] eventually; band definition
unchanged between the pin 48288297a and the audited 5b03c1cca. L²⁰<U and exp(L^τ)<X^{1/w²} ✓; removed initial part of M costs
O(log w)=o(rw) block mass ✓.

## 3. Critique and required fixes

* **F1 (§0 Result §§6–8, wording, required).** "there can be **no** Type II lift" reads as an impossibility theorem. Replace by
  "it can happen that no Type II lift … exists", and state the bit value: "favorable product bit `(n_s/p)=−1`".
* **F2 (§6 last paragraph and §0 Scope/Triage, scope, required — the main substantive caveat).** "Small correction" means
  squarefree part on primes ≤U=exp(w²)=L^{w}. The negative set leaves b's medium primes in (U,exp(L^τ)] **unconstrained**; these
  are exactly the DUAL §1 columns that this same note uses for the last drop (§4), and DUAL §1 proves that outside a weighted
  bad set the favorable bit is *sufficient* with them. A generic b has ≍w such primes, about half with (r/R)=−1, so the R-row is
  presumably togglable and a lift at n_s may well exist on most of the e=−1 set. Say explicitly: (i) "large-prime corrections"
  includes DUAL's M-column corrections; (ii) the negative set is no evidence that a whole-debt move from b fails; (iii) the
  inference refuted is the small-letter one (e.g. SIGN's A=L^{.35} bank without B|b), consistent with CORREL's own caveat that
  B≤L^A does not give BIT's lcm bank. Restrict the Triage phrase to "small (≤exp(w²)) corrections".
* **F3 (§6, citations).** "SIGN §4" is unlinked and unpinned and missing from §1's Inputs: link `../z129/SIGN.md` §4 with a hash.
* **F4 (§0 Review).** Update to cite this file once fixes land.
* **F5 (§7 Joint version / §8, clarity).** "Marked" constrains only M∩M*; (9) removes all second population pairs only
  because population labels have no prime in M*∖M (n=PRq). Say so where "each b now occurs at most once" is asserted.
* **F6 (§8 first paragraph).** "split P as in §6" — §6 only says "supported on M∩M*"; state "P profiled, split, supported on
  M∩M*=(U,exp(L^τ)], with the K band primes counted in their blocks".
* **F7 (Interpretation).** The sentence on CORREL's diagonal "not overcome" is an Assessment; label it.

Not required, for the reader: the e=−1 obstruction is by construction (sieving b's small letters against R); the content is
that this costs only L^{o(1)} and leaves the listed tests and profile counts matched with the e=+1 twin. That is a
legitimate METHOD-CX, but a modest one; it should be one merged FRONTIER §6 line, not a separate barrier.

## 4. Coverage

Checked: all of §§6–8 line by line; §0 additions; dependence on §2 (count (4), launch, translation), §3 (6) and §5 locks;
CORREL §1 band definition; SIGN §§3–4; DUAL §1 statement. Replayed: sign/reciprocity/no-root claims at small p (above),
exponent identities and margins. **Not checked:** DENSE §§2–4 and COVER/FLIP/COUNT internals, the §4 exit (pre-existing), the
Hughes adaptation in CORREL, full GRH uniformity bookkeeping in the Bonferroni transfers (accepted at sketch level), any Lean.
No large computation was run (none is meaningful at these asymptotic scales).
