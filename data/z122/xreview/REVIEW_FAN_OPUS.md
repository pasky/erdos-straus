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
