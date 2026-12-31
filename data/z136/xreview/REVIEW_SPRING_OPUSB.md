# Hostile cross-lab review of z136 SPRING (Opus, reviewer B)

Object: `notes/z136/SPRING.md` at 7ebb6db1c. `git diff fe0055107..7ebb6db1c` touches only the note (two commits, 436f8f7ed and 7ebb6db1c). There are no lane scripts or data, as §0 says ("No computation"). Author: Astra. Reviewer: Opus.

**Verdict: ACCEPT-WITH-FIXES.** Triage **BARRIER-SCOPED** stands (a METHOD-CX-type obstruction for monitored short-label walks). STATUS delta: none. No CLAIMED proof or disproof of ES, and no major flaw. I found one wrong intermediate computation (§4.2) whose conclusion survives. The scope also needs to be tightened on effectivity in q: the level-one classification fails at many explicit small q (replayed below), which the note never says.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §1 exit (length 2: divisor of p+1; length 3: a slot divisible by 4) | numeric: every label at the first 12 primes ≡1 (840) (2521…20161), all negative labels of length ≤3 | 0 failures (DEDEKIND §4 proof itself not re-read) |
| ★ identity, denominators | hand + numeric (Fraction) | OK |
| §2 split formula (3) and the middle digit | numeric: 1882 random (p~10¹², U,V≤300) | 0 failures |
| §2 negative-representative bound `r ≥ p/(UV)−1` | numeric: 235 random (p~10⁵–10⁶) | 0 failures |
| §2 sign at profile, (4), finiteness, HU count | hand | OK |
| §3 I: every identity in (6), the case split, the 7-way small coordinate, the hd identity | hand, line by line | OK, with constant slips (fix F2) |
| §3 II: identities (7), `dab≪N`, the five-factor product, the four recoveries; the single-arm map; the "second use" map | hand | OK |
| §4.1 candidate list {5, q+5, S, S+q} and each exclusion; (a,c,d) at F=5 | hand + numeric | OK (q=11 exception (27,77) traced to F=S+q, where the bounded-vs-unbounded step needs q large, as stated) |
| §4.2 identities, unit claims, the exact-coincidence exclusions, the three counting regimes, the Pell/ideal step | hand | OK except one garbled sub-case (fix F1) |
| §4.2 exceptions: real and consistent with the parametrisation | numeric: each extra mark found mapped to (x,y,D,f,w,e,n); q divides `βx²D−α` in every case | consistent |
| level-one marks at the profile, explicit q | numeric enumeration (below) | the eight marks of (1) occur for every q tested; extras at many small q (fix F3) |
| §4.3 level ≥3 removal exponent | hand | OK |
| §5 weights, S and every load case for A and B, σ>3/5, c<5/3 | hand | OK |
| §5 interface with z79 WILD_ES §§8, 9.2–3 | read the interface (η=(3/4)log β, n₀<T², levels, clean-scale lemma, 1.03μ sup) and matched parameters | consistent; internals not re-audited |
| §5 escape `p/A=[[(p+5)/A,(A+1)/5,5]]`, signs via (−5/dᵢ)=+1, p>2A² | hand + numeric on an actual 73-digit prime (below) | OK |
| §6 equivalence (bounded one-step neighbours ⇔ R prime) | hand, against Z68_SIGN Lemma 2 (endpoint move needs gcd(k,Y′)=gcd(k,5)=1; reverse move needs k∣X, X/k>X′) | OK |
| §6 Thm C proof (affine forms with positive intercept, c_F finite, Dickson admissibility, finite rational closure, induction) | hand | OK |
| §6 arbitrary completions (polynomial h, periodic integrality, ET19 + Dirichlet) | logic only | plausible; z126 WILD §§2–5 digit lemma and ET19 not re-verified |

**Not checked:** the internals of z79 WILD_ES (minorant, clean scales), z126 WILD §§2–5, Elsholtz–Tao Prop. 1.9, HU and the z108 chain, the DEDEKIND §4 proof (numeric only), and the comparison claims against z110 FREE, z120 SHORTCORE and z135 LOGJAM. I did not check §3 II's "rest immediate" small cases beyond da∈{1,2}, nor the F1–F4 screen texts beyond the 241 example (verified: [[4,2,35]], label 69 negative, slots 4,35,2,7,69).

## 2. Replays (scratch `/tmp/spring_rev.GzEZcX`, uv, `ulimit -v ≤3e6`, each run < 20 s)

**Level-one marks at the profile.** π≡1 off q, π≡−5 mod q, v_q(UV)=1, length ≤4. The enumeration is complete up to reciprocals within the box:
* (V-arm ≤1, q∣U): U=qB ≤ Umax, V∣U+1 or V=1, unique y from CRT, y∣U+1 (or r(U/y)≤3 if V=1);
* (V-arm =1, q∣V): U≡5 (q), V=qA, A∣U+1, y∣U+1.

Umax = 40q³ (complete for the I-case bounds U≤2q+1 and U≤~20q³ that follow from §4.1–4.2) for q=11, 31, 71. Umax = 1.4·10⁷ (partial box) for 131 ≤ q ≤ 1171.
* Found for every q: (2q,1), (3q,1), (5,2q), (5,3q), i.e. (1) with the reciprocals.
* **Extra level-one marks (negative, length 4):**
  * q=11: many;
  * q=31: 279/7, 279/14, 2759/69, 2759/138, 3875/68;
  * q=71: 3479/{29,58,87,174};
  * q=131: 1310/23;
  * q=191: 9359/{9,18,117,234};
  * q=211: 3587/276;
  * q=311: 24569/{14,42,126,378};
  * q=431: 13361/{17,51};
  * q=491: 1369399/8200.
* None appear in the box for q ∈ {151, 251, 271, 331, 571, …, 1171}.

All extras lie in the §4.2 orientation (N₁=1, N₂=q), and q ∣ βx²D−α in each. So they are genuine members of the exceptional set, not a flaw in the case analysis. The §4.2 count saves only X^{0.02} over the prime count, which explains why exceptions are common at accessible q. The sporadic decline above q≈500 is consistent with that count.

**Actual prime.** q=151, d₂=167, d₃=163, f=191. p ≡ 1 mod 8·∏_{3≤ℓ<151}ℓ, p ≡ −5 at 151, 167 and 163, p ≡ −2 at 191; p is a 73-digit prime.
* least nonresidue 151;
* labels 2q, 3q, 2q/5, 3q/5, 1/(2q), 5/(3q): length 4, sign −1;
* 2q·d₂ → [[·,10087,5]] and 3q·d₃ → [[·,14768,5]]: length 3, sign −1, p>2A², slots contain a multiple of 4;
* ★ holds and gives 4/p exactly;
* d₂, d₃ ∣ R=(p+5)/(6q), as the §6 equivalence predicts.

## 3. Findings and required fixes

**F1 (§4.2, "For the last nonzero assertion…", required, minor).** The stated parameter values are internally inconsistent. At β=1 the note says "D=w=n=1, e=5", but βe=nDw then gives e=1. The correct derivation for both β is: βe=nDw and αw=ne give n²D=5, so n=1 and D=5.
* β=1: e=5w, and xDw=q+e gives q=5w(x−1). This is impossible.
* β=5: w=e, so q=e(5x−1). Then e=1 and q≡4 (5), which is impossible.

The conclusion (≠0) stands. Replace the two sentences.

**F2 (§3 I, cosmetic).** "BE≤2(Ng/t+1)" is really ≤4(Ng/t+1), and "BF≤4Nh/t" is really ≤8Nh/t (via BF≤2h²d and hd≤4N/t). Only ≪ is used, so this is harmless. Either fix the constants or write ≪.

**F3 (Thm A / §0 / §4 scope, required).** The theorem is existential and ineffective in q, and the note should say so.
* State that the list (1) is **not** the level-one negative set at many explicit q. Give a falsifier line, e.g. q=31: 279/7 (negative, length 4, height 279), and the replay list above.
* State that no explicit q is certified: §4.3 also needs ineffective divisor-bound constants.
* State that the exceptional saving is only X^{0.02}.
* Optionally upgrade "arbitrarily large q" to the density-one statement the proof gives: all sufficiently large q≡11 (20) outside O(X^{.98+o(1)}) per dyad.

**F4 (§0 form, required).**
* Update `Review:` to cite the review files.
* Supply the proposed FRONTIER §6 one-liner that BARRIER-SCOPED requires (AGENTS §3). Suggest merging it with the existing z110 FREE / z135 LOGJAM monitored-walk island line, since the root cause is the same: a finite profile set closed under the monitored moves, with the exit outside it.
* Define "hard primes" in §0, or drop the term.

**F5 (§0 label, advisory).** "PROVED rel." rests on internal results (z79 WILD_ES; for the completions paragraph, z126 WILD) as well as published ones. They are listed, which is good. Keep the word "internal" explicit, as the z80 FRONTIER entry does.

**F6 (§6 equivalence, advisory).** Note explicitly that Z68 Lemma 2's left-endpoint move needs gcd(k,Y′)=gcd(k,5)=1, which holds because R eventually has no factor 5. The proof uses this tacitly.

## 4. Debate points (no change required)

* **The obstruction is real but narrow.** On A's primes the exit 2q·d₂ sits one actual-divisor rescaling away. So A only says that bounded-height monitored search fails, not that short paths fail. The note says this itself in §5, and it is the honest framing.
* **C is not a trap for all paths.** On C's sequence, ★ gives the length-3 negative label f outside the trapped set, so C is purely a method counterexample relative to exposed data.
* **The §6 equivalence is the strongest point.** It explains why the unrestricted-rescaling version needs a prime-pair hypothesis, rather than leaving that to taste.
* **Sharpness of 5/3.** The exponent comes from σ>3/5 in the A one-prime count via §3's N^{3/5}. This is a method limit, not a claimed sharpness, and the note does not overclaim.

## 5. Bottom line

The main deductions in §§2–6 replay by hand. The key identities and the actual-prime picture replay numerically. The scope claims ("no proof or disproof of ES", "selected primes", the monitored-walk rules) are accurate. Accept after F1, F3 and F4. F2, F5 and F6 are optional.
