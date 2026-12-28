# REVIEW_FAN_OPUS — hostile cross-lab review of z122 `notes/z122/FAN.md` at `d990c4078`

Reviewer: Claude Opus (Pi side agent z122-rfan), independent of the Astra author. Target: `git show d990c4078:notes/z122/FAN.md`
(the only file in `b417d43b5..d990c4078`; no scripts or data in the commit). Context read: z121 `PIVOT.md` §1 and §7
(identical at `d990c4078` and the base), z121 `ESCAPE.md` §1 (2), and the shape of `Z57_BFII.md` §1.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the Theorem. It is a correct counting statement about
almost all primes, with a union bound over every exit. The fixes concern scope. Its §0 undersells how short the "growing
number of extra steps" is, and does not say how fragile the sparsity input (5) is. **Triage: BARRIER-SCOPED. Merge it into
the existing FRONTIER §6 / WAVES line for PIVOT §7 rather than giving it a new line. STATUS delta: none.** No CLAIMED proof
or disproof, no major flaw, no service issue.

## 1. What the note proves, restated

Take any prime p in (X,2X]. Take any PIVOT §7 schedule of shape (4), with V_j prime in the dyadic band [H^{E_j},2H^{E_j}],
D_j a prime power ≤ H^{E_j/5}, d_j pairwise coprime and site sizes X^{.5+o(1)}. Take any site i and any ≤ ⌊(log y)²/20⌋
further envelope maps x ↦ 4x−a, a|x. Take any t. Then an exit (r=1 at a split, a §1 child, an ESCAPE (2) cut, or the reduced
II/I cuts (3) on N) is available only for ≪ X exp(−c y^{3/2}) primes p, where y = log log X. By PNT in APs this is relative
density 0 in each hard class. The proof has three steps:
(i) the set S₀ of reachable site products is ≪ X exp(−c₀y²);
(ii) the envelope growth costs at most y^{1.7} in log-density over the allowed depth;
(iii) every exit fixes p from (x, t, divisor data), with a second moment Y·L^{O(1)}, so Cauchy over S_k finishes.

## 2. Line-by-line audit of the main deductions

| step | check | result |
|---|---|---|
| §1 reset | x=qu, a=q/v, N=aQ=4x−a=gp+W, W=4w−a=r/v; child product δQ·(a/δ)=N independent of δ | ✓ algebra; replayed on the PIVOT certified rows (App. A) |
| §1 child pays | r'=1 ⇔ 4W∣m+1. (W,g)=1 follows from mb=gp+W, (m,g)=1 and (b,g)=1 (b∣q, q=4st−1), so the condition is m≡−1 mod 4gW. b-form needs p∤q | ✓, replayed exhaustively (App. A: 6845 children, 138 payers) |
| (3) II | C=(E+1)/(4gW), p=4CWD−(W+D)/g; g∣W+D since ED≡W, E≡−1 mod g; 4/p identity | ✓ exact Fractions, 254 hits |
| (3) I | Z=(p+E)/4, gW∣Z; pD+W+gp=4DZ ⇔ ED=gp+W | ✓ exact Fractions, 197 hits |
| ESCAPE inclusion | qQ=4vtp+r=vN; ESCAPE modulus 16vtr = v²·4gW; the congruence forces (E,v)=1 (v<p), so E∣N and (3) holds | ✓, 230 ESCAPE hits all mapped |
| (5) CRT | the (q,u) recursion (4) is **p-free**, so the progression class depends only on (V_j,D_j,i). Forward, d_j∣q_j for j≥i, alternating q_i/u_i. Backward, q_{j+1}≡−D_j mod d_j via q_l=d_l u_{l+1}, u_l=(q_{l+1}+D_l)/(4d_l). Slopes are units mod d_j **if d_j is odd and coprime to the other d_l** | ✓ given the hypothesis; see F3 |
| (5) box count | moduli X^{o(1)} < coordinates X^{.5+o(1)}; Σ over dyadic boxes ≪ XL³/∏d_j (the note's L⁴ is generous) | ✓ |
| (5) weights | bands: [H^{E_j},2H^{E_j}] ⊂ [L^{E_j},3L^{E_j}] uniformly for p∈(X,2X], since (1+O(1/L))^{E_j}=1+o(1) when E_j≤100H^{1/4}. Σ1/V ≪ 1/(E_j y) (Chebyshev). Σ1/D ≪ 1+log y (Mertens). J takes ≤2 values on the dyad | ✓; numerically −log∏ ≈ 0.0104·y² (App. B) |
| §2.2 | \|S_{k+1}\| ≤ Σ_{S_k} τ. τ^n ≤ τ_{2^n} (nested-chain injection, correct). Σ_{≤Y} τ_m ≤ Y(1+log Y)^{m−1}. Hölder recursion for B_k exact. Loss ≤ 2^n·y ≈ y^{1.69}; (1−1/n)^k ≈ y^{−1/20} | ✓ asymptotically (τ^n ≤ τ_{2^n} also checked to 2·10⁴, n≤4) |
| (6) | K³ via Hölder and τ(ac)≤τ(a)τ(c). The fourth-moment split z=df, d=(z,a), f∣4c−1 always exists; counts C/f and Y/(Cd) valid since f≤8C, d≤Y/C. Shift h≤4L³ handled (z<h trivial) | ✓ |
| §2.3 counting | II: W∣E+1. I: W∣D+g. Then p=(4x−a−W)/g is fixed. r=1: w∣q+1, p=(x−w)/t. t≤L³ | ✓ (wording, F4) |
| conclusion | Σ_k Σ_t (\|S_k\|·Y·L^{O(1)})^{1/2} ≪ X exp(−c y^{1.9}) | ✓ |

**Adaptive quantifiers on prime bands (as asked).** The band, J and the bound E_j ≤ 100H^{1/4} all depend on H=log p. The
note takes the union over the whole dyad and absorbs the band drift. Every adaptive choice (V_j, D_j, i, the pre-sign
schedule versus the λ-adjusted one, re-splits, t at every step, a, E, W) is summed in a **union bound over the set of p**.
It is never treated as an independent event. Retaining x_i=q_iu_i=pt_i+w_i is legitimate: PIVOT keeps w_i and t_i under the
sign change. The h_i conditions, the mod-L residues and the rounding (8) are dropped, which only enlarges the set. Nothing
uses the existence half of PIVOT §7. The density statement therefore needs only PNT in the fixed class. **Simultaneous
exits**: they are all inside one union bound, so the statement holds for "at least one exit passes" at no extra cost.

## 3. Problems and required fixes

**F1 (scope, §0 Result and Scope, Theorem and Gap; required).** "A growing number of extra steps" means
k ≤ ⌊(log log log X)²/20⌋. That is o(J): J ≍ log log X ≈ y/12. The bound is ≤ 6 extra maps even at y = 10⁵, and it
cannot be pushed further by this method, because Hölder loses a factor (1−1/n) of B per step. Consequences:
* The barrier does **not** cover a departure from an early site followed by a long path. In PIVOT's own
  "least v" regime, X_{i+1}≈X_i·v_i with v_i≈q_i/(4w_i), so log X typically about doubles per step. This is heuristic:
  a lucky r_i=v_i can collapse w at once. So a departure at a site i<J, where X_i=H^{O(E_i)}=p^{o(1)}, typically needs
  Θ(y) further (7)-steps to reach a unit error. That is exactly the Θ(log log p) regime of PIVOT §7. Payment after more
  than k steps is outside FAN.
* Positively, and worth one sentence: continuations from site J that satisfy the hypotheses of PIVOT's order bound have
  O(1) length (log X_J ≍ σ log p, Fibonacci-type growth). They are therefore covered for large p. Compute the exact
  constant before adding this; I did not.

State k's size in §0, and add "or from paying after more than ⌊(log y)²/20⌋ maps (1)" to the Gap.

**F2 (scope, §0 Scope; required).** Inequality (5) is a property of the **dyadic** band width and of nothing structural.
Σ_{V∈[Z,2Z]}1/V ≍ 1/log Z supplies the whole saving, through ∏1/(E_j y). For bands [H^{E_j},H^{(1+ε)E_j}], each factor
becomes O_ε((1+log y)) instead. The same proof then gives |S₀| ≪ X·exp(O(y log y)), which says nothing. The Gap paragraph
does state this ("only the specific prime bands …"), but §0 says "any full simultaneous CRT schedule of z121 PIVOT §7".
That should read "of PIVOT §7's dyadic-band shape (4)", and should note that widening the bands, which PIVOT's size
separation appears to tolerate (not checked), defeats the count. This is why I triage it BARRIER-SCOPED to a
parametrisation, not as a statement about opposite-diagonal chains.

**F3 (§2.1 (4); required, form).** (4) says "D_j a power of a prime ≤H" and then asserts "the d_j are pairwise coprime" as
if that followed. It does not: two D_j could be powers of one prime, or of 2, and then the unit and CRT step fails.
Restate it as a **hypothesis** inherited from PIVOT: D_j are powers of **distinct odd** primes (b_i ≡ 5 mod 8 there),
D_j ≤ H^{E_j/5}. The hypothesis matters. Dropping the D's from the modulus costs ∏(#D choices) ≈ exp(Θ(y²)), which
swamps the saving.

**F4 (§2.3; minor).** "For I use … (E,W)=1 because 0<W<p and p is prime." The fact actually needed is (p,W)=1: then
ED=gp+W and E≡−p give p(D+g)≡0 mod W. (E,W)=1 is a by-product. Fix the wording.

**F5 (notation; minor).** In FAN, L=log X. In PIVOT §7, L=4t_J, and X_i=√p/(4w_i) in its order bound. FAN's x is not the
ES x. Add a one-line notation key or rename.

**F6 (label; minor).** The Theorem is purely asymptotic. B_k ≫ y^{1.9} beats the y^{1.7} loss only for astronomically
large y. At y=10⁵ the bound is still vacuous (App. B), and PIVOT's J≥2 already needs log p ≳ 2.6·10¹⁰. Add "no effective
range" to the label. This does not affect correctness.

**Non-issues checked:**
* "x unchanged by the sign adjustment" is correct.
* W<p is genuinely needed only for cut I, and the test hypothesis includes it.
* The ★/López/F-screens are consistent for a counting barrier, which is valid also for composite n and so implies nothing
  at 4545.
* F1-screen phrase "negative modulus by Z57_BFII §2" is obscure but harmless. It refers to the QNR witness.

**Priority / novelty.** The mechanism is the standard "thin supply × bounded divisor incidence ⇒ density 0" argument. It is
the same root cause as FRONTIER's z75 power-sparse-catalogue line (density 0 of primes). Say so when merging; this is not a
new barrier class.

## 4. Coverage

Checked independently:
* every algebraic identity in §§1–2;
* the CRT/progression argument and the uniformity of the bands over the dyad;
* the Chebyshev and Mertens weights and the y² constant;
* the Hölder recursion and τ^n ≤ τ_{2^n};
* the (6) moment derivation, step by step on paper;
* the exit-to-p determination and the final union bound.

Replayed numerically (App. A/B):
* PIVOT's certified rows obey (1);
* an exhaustive small census of sites (p ≡ 1 mod 24, p<4000, t≤4; 30 935 sites) confirms the §1 child criterion, the
  (2) equivalence, both (3) cuts as exact 4/p identities, and ESCAPE (2) ⊂ (3);
* τ^n ≤ τ_{2^n} for x ≤ 2·10⁴, n ≤ 4;
* the constants of (5) and §2.2.

**Not checked:**
* PIVOT §7's own existence and size claims, which are taken as cited and are needed only for nonvacuity;
* the "Signs, sizes and strictness" bounds that give q_i,u_i=X^{.5+o(1)}, which were read, not re-derived;
* whether PIVOT survives wider bands (F2);
* any numerical test of (6), which is asymptotic;
* the F-screen data claims at 131/241/3361, which were not replayed (the note makes no positive claims there);
* priority beyond the z75 comparison.

## Appendix A/B — replay (`uv run --offline --no-project --with sympy`, ulimit -v 2 GB, one process, ~1 min)

Output:
```
A ok: PIVOT rows obey x'=4x-a, w'=W=r/v, N=gp+W
B ok {'sites': 30935, 'II': 254, 'I': 197, 'child': 6845, 'childpay': 138, 'esc': 230}
C ok tau^n<=tau_{2^n} to 2e4, n<=4
y=500:  J=40,   -log prod=2690,      coeff 0.0108, n=6,  kmax=1
y=5000: J=416,  -log prod=263113,    coeff 0.0105, n=8,  kmax=3
y=1e5:  J=8344, -log prod=1.04e8,    coeff 0.0104, n=11, kmax=6, 2^n*y=2.0e8 > B0(1-1/n)^k=5.9e7
```

Script core (B):
* enumerate q≡−1 mod 4t, u with 0<w=qu−pt≤2√p+5, v∣q, r>0;
* assert W·v=r, N=gp+W=4x−a;
* for all E∣N passing (3), assert the exact identity Σ1/den=4/p and the divisibilities;
* for δ∣a with δQ≡−1 mod 4g, assert pays(4W) ⇔ pays(4gW) ⇔ (b≡−N mod 4gW) when p∤q;
* for E∣qQ passing ESCAPE (2) with modulus 16vtr, assert (E,v)=1, E∣N and (3).

The script was kept at /tmp/fanrev/replay.py. It is not committed, by the scope of this task.

---

## Supplement S1 — updated author pin `467da94f4` (diff `d990c4078..467da94f4`, `notes/z122/FAN.md` only)

**Final verdict on `467da94f4`: ACCEPT-WITH-FIXES (minor).** This pin supersedes `d990c4078`, which was reviewed above
(ACCEPT-WITH-FIXES). Required fixes F1–F6 are applied correctly:
* depth in §0/Gap;
* band fragility in Scope/Gap, with the Mertens justification;
* distinct odd b_j as a hypothesis in (4);
* (p,W)=1;
* notation key;
* "no effective range";
* z75 priority note.

New §§3–4 contain no mathematical error that I could find; the fixes below are form-level. **Triage:**
* §3 is a scoped positive construction, WAVES only, the same treatment as PIVOT §7.
* §4 and §4.4 are BARRIER-SCOPED. They give one FRONTIER §6 line, merged with the §2 line: "wide or rich fans don't pay
  at density one".
* STATUS delta: none.
* No CLAIMED proof, no major flaw.

### S1.1 §3 (signed wide fan at every large hard prime): checked line by line

| claim | check | result |
|---|---|---|
| Burgess input | n_p ≪ p^{1/(4√e)+ε}, 1/(4√e)=.15163 < .152. P is prime and >7, since χ(2)=χ(3)=χ(5)=χ(7)=1 on hard classes | ✓ |
| h ≡ 1 mod 16 | 3 and 5 generate (ℤ/16)^×, so r₀ is bounded | ✓ (replayed) |
| T coverage | the subset products of z_j² give all z^{2m}, m<2^J; 2^J ≥ φ(M)/2 covers the squares. 945≡1 mod 16, 945≡−1 (11) and ≡10 (17) are nonsquares, χ(945)=1, so it supplies the other coset. log T ≤ 2J log(16M)+O(1) ≈ 2.9·10⁻⁶L | ✓ (replayed: all φ(17)=16 classes hit by d≡1 mod 16 with χ(d)=1) |
| A | ≈.0005L/y primes ≡1 mod 16 in (.004L,.008L], half of one sign, minus ≤(10⁻⁵+o(1))L/y removed by T; this beats k+2 ≤ 10⁻⁵L/y+2. An even count of same-sign primes gives χ(A)=1 and ≥2^k divisors e with χ(e)=1 | ✓ |
| sizes | B ≤ p^{.152+.00001+o(1)}; Z=p^{.25}/√B ≥ p^{.1725}; q=Bnn' ∈ [√p,2√p], q≡3 mod 4 (B≡11 mod 16), χ(q)=χ(B)=−1 independent of the pair (the χ-sign class of n is in fact not needed) | ✓ |
| (7) ⇔ M∣W and window | u−p/q−1/20=(w−q/20)/q, so W=4(w−q/20)∈(4qp^{−.001},8qp^{−.001}). The congruence class U mod 4M is independent of the pair since n≡n'≡z₀ (4M) and (5Bz₀,M)=1 | ✓ |
| v=5 least | needs w ≤ q/16; true since w−q/20 = O(q p^{−.001}) | ✓ |
| §3.2 bilinear rounding | {f}∈window ⇔ ∃u (window < 1 so at most one u). Cauchy in n extended to all integers. G=jΔ√p/(4Mn), so \|G'''\|≍j√pΔ/(MZ⁴), using p/(BZ²)=√p. λ range [p^{−.26−o(1)}, p^{−.011}] (upper end uses Z ≥ p^{.1725}, lower end Z ≤ p^{.25}). Second-derivative test √λ+1/(Z√λ) ≪ p^{−.0055}. A-process with H=p^{.005} gives p^{−.0025}. Square ≪ (Z/\|S\|)·(…): the note's (Z/\|S\|)² is a harmless overestimate. Normalized sum ≪ p^{−.00125+o(1)}; ET with K=p^{.0015} gives discrepancy ≪ p^{−.00125+o(1)} ≪ window p^{−.001}/(4M), with M=p^{o(1)} | ✓ |
| §3.3 children | Q=20u−1≡3 mod 16, 0<Q<p; (Q,W)=1 from aQ=4p+W. δ=5h^εed divides a=15hATnn' factorwise. m≡15≡−1 mod 16, χ(m)=χ(h^εQ)=−1. For each e and each target class, one d solves −m≡R mod M (5h^εeQ is a unit mod M). δ<W and Q a unit mod 4W make distinct δ give distinct R. 1≤R<4W<5W=r<4w; v'=⌈m/(4W)⌉ is least. Child error W≍p^{.499}, so p>16max(W,R)². These match REM §4 (11) (p>16r², positive letters, p>16w² for compulsion), not the §1 short-site conditions | ✓ (replayed on a toy) |
| width-only τ(a) ≪ 2^k; maximality exp(O(L/y)) | submultiplicativity; divisor bound | ✓ |

**Simultaneous active, sign and modulus claims.** These hold together, uniformly over the pairs and children:
* χ(q)=−1;
* M∣W;
* χ(m)=−1;
* m≡−1 mod 16;
* least v and least v';
* REM §4 activation sizes.

Two limits apply:
* **Coverage is modulo 4M only**: R≡1 mod 4M is not R=1. The note says so.
* **The REM (3) floor is not claimed for these sites**, unlike PIVOT §7. That is fine, but do not quote §3 sites as having
  "no further decrease at fixed (q,z)".

**Toy replay (algebra only).**
* Setup: p≈10⁹⁵, p≡1 (840), P=11, l=M=17, T≈10¹⁸, A with 4 primes.
* Relaxed window: w−q/20<q/80 instead of p^{−.001}, so W is not ≍p^{.499}.
* Result: one pair found; all 16 classes mod 68 receive 8 = |{e}| children each, 128 distinct defects.
* Every assertion above held: δ∣a, m≡−1 (16), χ(m)=−1, R≡target (4M), R<4W<r<4w, child product 4p+W, the site
  inequalities.

### S1.2 §4 (richness obstruction): checked line by line

| claim | check | result |
|---|---|---|
| (8) | Landreau stripping and blocking as in z78 `WILD_ES` (read; same argument). The quadratic case with ρ(l^j) ≤ 2l^{⌊j/2⌋} (complete the square if l∤lead; otherwise simple root; no roots at 2) still gives Euler factors 1+O_K(1/l): the j=2 term is 3^K·2l/l² | ✓ |
| §4.2 II | CWD ≤ p/2; box products CWgj ≤ p (D≥W), CDgj ≤ p (W>D). Content of gj−W divides W. In the W>D case the forms are primitive in C, D, j, and on g the quadratic has lead 4Cj and constant −1. Values are polynomial in the largest side | ✓ (replayed the parametrization and box inequalities) |
| §4.3 I | E(D+g)=W(4g²C+1). p∤W in **every** I test: the argument never uses eligibility. Eligibility gives H≡−1 (4g), C=4eh−(e+h)/g, D=(4gh−1)W−g, C≥2eh, p≥4gWeh, and forces p≡1 mod 4g. Content on h divides g+W | ✓ (replayed: 191 I cuts, 6 eligible) |
| Markov and density | Σ weight ≪ X log^{O(1)}X, so #bad p ≤ X(log X)^{O(1)−A} | ✓ |
| fan reading | τ(N) ≥ τ(a) since a∣N; a child payment is II; I with E=m is eligible | ✓ |
| §4.4 Corollary | B₀ ≥ (1−o(1))L^θ by the first moment. n=⌊θy⌋, (1−1/n)^k ≈ L^{−θ/20}, loss 2^n y = L^{.693θ}y = o(L^{.8θ}). (6) with h ≤ 4Y/X costs e^{O(L^{θ/3})} (z<h trivially); t-sum e^{2L^{θ/3}}. Net X exp(−L^{.8θ}) holds. I without eligibility is covered because §2's test keeps 0<W<p and x is fixed in a thin set. §3's top-k fans have τ(x) ≥ 2^k ≥ exp(L^θ) for every θ<1 and x ≤ 2X(1+o(1)) | ✓ |
| Bridge | g(m+p)=m(b+g)−W. Construction W=(b+g)/H, C=(pH+1)/(4bg), m=4gWC−p gives mb=gp+W and m≡−p mod 4gW | ✓ (replayed 109 instances); unlabeled |

### S1.3 Remaining fixes on `467da94f4` (all minor, form)

* **G1 (§3.2):** "(Z/|S|)²" should be "(Z/|S|)". It is harmless.
* **G2 (§3 Theorem bullets):** add "no REM (3) floor claimed". The listed conditions are REM §4's (11)-regime activation,
  not §1's `2w<q, p>200v²q²` sites. This prevents conflation with PIVOT §7's site list.
* **G3 (§4.3):** note that p∤W, and hence W∣D+g, holds for every I test. Eligibility is used only for the factorization
  E=4ge−1, H=4gh−1. Currently the text reads as if eligibility were needed for p∤W.
* **G4 (Bridge paragraph):** add a label, "Assessment; algebra elementary". Make clear it is a lane suggestion and not a
  result.
* **G5 (§0 Result):** the sentence chains three results. Write "(§3) … ; (§4) … ; (§2) …" so a reader can map each to its
  label. In particular §3 is "every large hard prime", and §§2 and 4 are "relative density one".

### S1.4 Coverage of S1

Checked:
* every deduction of §§3–4 on paper;
* constants (945, 75, generators mod 16, the T coset trick);
* exhaustive small brute force of the §4.2/§4.3 parametrizations (p<700 with p≡1 (4), t≤5, W<3p);
* the bridge identity;
* the toy §3 instance above.

**Not checked:**
* the asymptotic exponent bookkeeping of §3.2, beyond the paper check (no numerical exponential-sum test; asymptotic only);
* REM §4 activation itself (taken as cited);
* Burgess, PNT and ET as standard inputs;
* (8) numerically;
* whether §4 is new in the literature: priority unchecked. It is a natural consequence of polylog Type II moments
  (cf. Elsholtz–Tao-type averages); I would label it as such.

Replay script: /tmp/fanrev/replay2.py, run with uv, sympy, ulimit -v 2 GB, one process, about 1 min. It is not committed.
