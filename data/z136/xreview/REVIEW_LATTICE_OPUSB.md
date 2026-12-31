# REVIEW_LATTICE_OPUSB — hostile cross-lab review of z136 LATTICE (Opus, reviewer B)

Target: `notes/z136/LATTICE.md` at `3b6720631` (whole note, new since `fe0055107`; the diff `fe0055107..3b6720631`
touches only this note, no scripts or data). Author: Astra (GPT). Reviewer: Claude Opus, independent, no contact with
other reviewers.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–8 at hand-audit level and no claimed proof of ES.
The required fixes concern form, notation and §0 scope wording. Triage BARRIER-SCOPED agreed; STATUS delta none agreed.

## 1. Coverage (exactly what was and was not checked)

Checked by hand, line by line:
* §1: the face table (S/X/Y, with `(R,Z)=1` on each face); the "actual exit" lemma; equivalence (1), both directions,
  including the non-primitive case (`(H/g, AB)=1` is the key step and is correct); the reading `uv|e` at `g=1`; the
  STAND comparison "product ≤3ℓ" (u=[−p]_R, d=v=1); the STAND interface for §7 (Q≤q^{1+ε/2}, d≤4q^α, α<.36ε,
  so Q·d ≤ L^{1.43+o(1)} < L^{5/3}: ε=1/3 suffices, and (Q,d)=1, Q odd).
* §2: the derivation of (4) (`uv₀|Z`, `t|R`, `m|hv₀+ju`); the p-free S case (nBD≤(2/3)th, R polynomial in H,
  L^{β+o(1)} labels, removable from the marks since β<1); (5) and all its coprimalities; population (reciprocity gives
  least nonresidue = least mark since p≡1 (840)); the clean-scale lower bound in every reduced class mod d≤U₀ from the
  "sum of absolute errors over primitive characters <IP/5" (correct: distinct χ mod d induce from distinct primitive
  characters); ★ via p+1 having a prime f≡3 (4) in (L²,L⁴] (first moment by clean-scale classes mod Wf, second by
  Brun–Titchmarsh on pairs, Cauchy) — this is **unconditional** here, unlike STEEP §2, which used GRH at this step;
  (6).
* §3: T(X), T(P^c)≍L^{a−1} with a=κ+(1−κ)z; (7) Euler product; the randomised-deletion sieve proof of (8),(9)
  (majorisation of z^{ω_{>Y}} by the expectation over random sifting sets is correct, including primes above the
  sieve level, since omitting them only enlarges the indicator); (10) (smallest ⌊δω⌋ small primes have product ≤d^δ
  by geometric mean); (11); the two F-moment conventions and the Hölder removal of F.
* §4: (12) via the largest-factor D progression mod [q,e], lengths ≥X^{.17}, dyadic integral of T³log² giving L^{3a};
  the Y-smooth R ≤ P^{.9} claim (direct up to exp(L^{κ′}), Rankin above).
* §5: **all four cases**, with the bounds: every variable ≤P³ (so "no height cutoff" is legitimate: R is automatically
  ≤P^{O(1)}); (13), (14); Case 1 identity `EA=ptjB+n`, `(E,tjB)=1`; Case 2 length ≥P^{.09}, weight split
  w(AB)w_{AB}(D), (15)→L^{1+2a} and (16) (small-B / small-s split, lengths ≥X^{.3}); Case 3 (n≥P^{.45}/2,
  s≪P^{.1}H, length ≥P^{.25}); Case 4 (A≥P^{.44}, both sub-branches, lengths ≥P^{.19}, distinct zeros); the
  q-congruence count (one class in linear cases; Δ₀ and ≤2 roots in the quadratic case; q|AB or q|D gives no hit);
  (17) and the Rankin estimate (18) (convergence of the discriminant-prime factors, √L term requiring κ<1/2, implied).
  Exponent bookkeeping: every case lands at ≤L^{3a+o(1)}/q per (t,h,j).
* §6: (19) on X (i∈{−1,0,1}) and Y (i=0); the index/elimination producing (21) with c,d∈{±1,±2}; (20) exponent
  3a−1+2κ≤3a; the large-u case via (11); the mark-averaging for small u,v (≤O(L^κ/log L) marks per m, Markov,
  p-independence of the deletion); the comparison 5κ≤1+2a; the BYPASS (16) interface (binomial with unit coefficients
  at allowed primes, ρ≤2, size ≤X^6 — matches the statement of BYPASS (16) at that pin); the κ/2 "spent factor"
  variant (exponents β+2a+κ and β+5κ/2, both ≤β+3a).
* §7 static: the construction (R₀r | du+pv by CRT; uv|e from R₀r≡−1 mod 4duv; g=1 since (du,v)=1; p∤du);
  distinctness of classes; μ lower bound (BV with moduli ≤T^{.45}, τ-multiplicity via Cauchy); the 2k-moment / CRT
  argument (tuple moduli ≤P^{1/50}); union over O(L³) pairs; loss o(ΔP/L) measured on integers.
* §7 moving: the word model (−1,0,1 exponent words), independence for different supports (unit minor), equal-support
  joint bound ≤|G[2]|/|G|²≤4/|G|² via Smith form diag(1,2), Chebyshev bound ≪1/M+(5/9)^j, SW applicability
  (R≪L ≤ (log r)^{100}), (24), Poisson tails; that each word gives an actual completion by §1's exit lemma.
* §8 assembly and (2): total cost L^{β+γ+3a+b log(1/z)−1}=o(1).
* Consistency checks between obstruction and nonvacuity on the same primes: (a) S at R=ℓ: the trivial packet has
  yv=[−p]_ℓ, uniform-ish in [1,ℓ], so P(≤L^β)≈L^{β−1}, consistent with o(1) after L^γ marks; (b) X words at R=ℓ have
  ab with ≈(2/3)(1−κ)log L primes >Y while (2) forces b≲0.30, so the κ/2 spent-ratio claim is not contradicted;
  (c) static multipliers: C≈P^{2δ} has ≈(1−κ)log L primes >Y, room for b log L.

Not checked: the clean-scale existence and log-free density inputs (z79 WILD_ES §8, z111 STEER §4) beyond the
interface; the proof of BYPASS (16); Selberg-sieve uniformity beyond the stated level/remainder bookkeeping; BV/SW
themselves; STAND's own theorems (still cross-review owed there; LATTICE says it does not use them, which is
correct: §7 only needs STAND's size constraints); priority; any asymptotic-scale numerics (impossible: the §7 moving
margins need roughly log L ≫ 10⁴).

## 2. Independent replays (`mktemp -d`, uv, `ulimit -v`, `timeout 45`, one process each, all <10 s)

1. Equivalence (1): p∈{17,41,73,89,97,113}, d≤5, e<30, u,v<40, all R|du+pv with p∤A: **22,116 cases, 0 mismatches**
   between "both remaining denominators integral" and (1), including g>1.
2. Packet reduction: all decompositions R/Z=y/U+v/V, reduced, yv≤6, p∈{41,73,89,97,113,137}, R≡3 (4), R<400
   (X: R<p; Y: R≤60): **1,214 packets** (S p-free 36, S Case 1 26, S other 336, X 518, Y 298), **0 violations** of
   (4), the p-free bound nBD≤(2/3)th and its identity, (5) with all coprimalities, (13), `(s,th)=1`,
   `(s,tj)=(4,tj)`, Case 1 `E>0, EA=ptjB+n, (E,tjB)=1`, (14), (19) with the unit conditions, and i=0 on Y.
3. §7 static construction at p=840004201≡1 (840), ℓ=17, R₀=17, d=1: (u,v,r)=(7,76,2879), R₀r≡−1 mod 4uv, exact
   identity 4/p = 1/10278291403436 + 1/1915258288443607588 + 1/210005341 verified in rationals.
4. X/Y words at R=51 for that p: 0 paying words (N has 2–3 primes; this is far outside the asymptotic regime and is
   not a falsifier).
5. Constants: .95 ln 3 − 1 = 0.0437 (> .04 claimed); Poisson lower-tail rate I(.95/.99)=8.27·10⁻⁴ (positive, as
   claimed "absolute c>0"); upper tail exponent 4 ln(.99e/4) = −1.585; (5/9)^{.95 log L} = L^{−0.558}.

Script for 1–2 (abridged, as run): enumerate U∈(yZ/R, 2yZ/R], solve V, reduce, and assert the displayed identities
(`chk.py` in the scratch dir, not committed per instructions).

## 3. Critique and challenges

**C1 (substance, no fix needed).** The sharpest claim is §5 "no height cutoff" on S. It is sound because the two
orientations bound every variable by P^{1+o(1)}·H² (Case 1: nBD≤H, A≤PH²; else nAD≪PH, B≤n+thA). The switch of free
variable keeps both the q-congruence (≤2 classes) and the p-primality sieve, which is exactly what a class-mod-R count
cannot do for R>p. I tried to break it at the quadratic Case 4 and at q|s, q|D, q|AB; all handled.

**C2 (substance).** The nonvacuity "≫(log p)^{.04}" has a thin margin (0.0437) and the deletion for j<.95 log L
saves only L^{−0.0008} against a log L loss. Asymptotically correct; numerically meaningless at any reachable p.
The label's "no effective onset claim" covers this, but §7 should say so locally (fix F6).

**C3 (scope).** The obstruction is for packets retaining **a mark**, i.e. R divisible by one of ≥L^γ chosen
negative primes in [ηL,2ηL], not only ℓ. §0 says "retaining the least nonresidue", which is weaker than proved — fine —
but §7's static multipliers apply to arbitrary R₀ (not necessarily marked), so only when ℓ|R₀ does §7 show that the
barrier's "many primes in the budget" coexists with a paying one-prime label extension. §0's "any small starting label"
should carry the bound R₀d≤(log p)^{2−ε} (fix F4).

**C4 (relation to EVERY).** EVERY (κ<1/4) already forces a large prime in every denominator of every solution. LATTICE
is not a corollary: it (i) allows non-unit numerators with product ≤L^β, (ii) forces ≫log log p *distinct* large
primes in the budget (and in each two-bin product on X/Y for R≤exp(L^{κ/2})), and (iii) reaches 3κ<1. It is a method
barrier for the STAND launch, correctly triaged BARRIER-SCOPED. It does not bear on ES itself (§8 says so).

**C5 (form).** Heavy symbol overloading makes line-by-line audit error-prone: H is STAND's RH=du+pv in §1 and the
numerator cutoff ⌊(log 2P)^β⌋ from §2 on; d is STAND's coefficient, a modulus in (6), and the number of forms in (8)–(9);
j is a numerator factor, the τ_j index, the class in (11) and the j-set size in §7; v is a numerator in (3), STAND's v
and a §6 bin; X,Y are faces and cutoffs; a,b are exponents and the §1 coprime pair; s is an index (§6) and the cofactor
(13); e, M, K, I also double. ★ is used without definition.

## 4. Required fixes (by location)

* **F1 §1 Theorem / §2 "Population":** define ★ (FRONTIER §2.1 (★), the c=1 form) or point to it, and state that the
  witness `p=4·1·B·J′−1−B` makes the selected primes soluble.
* **F2 §1 (1) vs §2:** rename one of the two H's (e.g. STAND's H→h as in STAND, or the cutoff H→H_β); rename the
  form count d in (8)–(9) (e.g. ν). Recommended also for j in (11) and §7.
* **F3 §2 ★ paragraph:** "at most two such primes" → "the second moment sums over pairs f₁,f₂ (moduli with at most two
  such primes)"; note that this step is unconditional here (STEEP §2 used GRH).
* **F4 §0 Result:** replace "any small starting label" by "any odd R₀ and d, (R₀,d)=1, R₀d≤(log p)^{2−ε}, with one
  prime multiplier r∈(p^δ,p^{3δ})"; replace "≫log log p" by "≥b log log p with b as in (2)" (b≲0.3 there).
* **F5 §1 Theorem, S bullet:** after "no upper bound imposed on R" add "(R≤p^{O(1)} is automatic, §5)".
* **F6 §7 moving payments:** state the actual margins (0.0437 vs .04; Poisson rate ≈8·10⁻⁴) and that the
  statement is asymptotic only.
* **F7 §7 static, first paragraph:** "Take any unit class a₀=−p mod R₀" → "Let a₀≡−p mod R₀ (fixed by p's class
  mod R₀, over which the moment argument later sums)".
* **F8 Review line:** record this review.

None of F1–F8 changes a statement or a label.

## 5. Triage and STATUS

Triage BARRIER-SCOPED, one FRONTIER §6 line, merged with the STAND/FERRY/EVERY root cause ("retaining a negative
mark in the label forces many large budget primes; one large label prime can pay"). STATUS delta: none. No CLAIMED
proof or disproof of ES; no major flaw found.
