# Hostile cross-lab review: z131 SIEVE at `999a12538`

Reviewer: Claude Opus (side agent z131-rsieve). Author: Astra. Object: `git show 999a12538:notes/z131/SIEVE.md` (the only
lane file in `a0563abc2..999a12538`; no SIEVE scripts or data exist). Hughes source: `campaign-z131/h.txt`
(arXiv:2612.15815v1).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. **Triage: NULL** (WAVES line only; STATUS delta none),
as the note proposes. All fixes are about form, labels or precision. No deduction failed.

## 1. What the note claims (restated)

At one large prime p ≡ Mordell class, X=p^.05, outside O(X L^−A) of b∈(X,2X]: ≫Y/L^{1+o(1)} marks a (one band prime per
band, Y=L^δ) with H=Bba, n=4H−1=qr (q∈(Z₀^.23,Z₀^.27], both primes split for −p), such that
(i) the locked transition (1,H)→(H,c) between unrestricted minima holds, with Z₀/L^{1+A+ε}<c≤n/(J+1) for **every** root of
c²≡−4pl² mod n (all l≤J);
(ii) every Type II lift at label n with debt ≤bL^R has j·min(G,d)>Y/L^{A+R+3}.
The analytic engine is (3), a split-semiprime analogue of Hughes (2.2), proved by rerunning Hughes §8 with a
**non-admissible** α=P(m)−Λ_Z(m) and replacing his Lemma 30 by a GRH estimate (4).

## 2. Hughes inputs: what is used and whether the hypotheses hold

| Input | Hughes hypothesis | SIEVE use | Check |
|---|---|---|---|
| Thm 28 (h.txt 1783ff) | α admissible (Möbius type, \|α\|≤1); β Z-sifted, \|β\|≤L^C; M,N′≥x^{1/6} | Not cited as a theorem. Proof rerun with α=(P−Λ_Z)(m)m^{iv}, β=P(q)q^{iv} | Correctly refuses the theorem (§2.1, "α is **not** admissible") ✓ |
| §8 Cauchy → (8.12) | needs sup and ℓ² bounds of α,β; Z-roughness of k,s ("Only roughness of k and s has been used", h.txt 2047) | q is the rough β variable (prime >z^.23≫Z) | I read 1846–2270: α enters only through f_σ (8.3), (8.4), (8.11), (8.12) and the absolute bounds in (8.1), t=0, 1−w(a,b). With \|α\|≪l₀ every L^{2C} grows by l₀^{O(1)}, absorbed by E∗ ✓. Consistent with the seven CORREL audits ✓ |
| Major arcs (8.13)–(8.15) | Lemma 30 gives sup\|M_α\|≪L^{−A′} on the Lemma-34 large-value set | (4) replaces Lemma 30 | Lemma 30 is the **only** use of admissibility (h.txt 2357–2366) ✓. s₀=s′₀=1 because α,β are Z-rough and arc denominators q≪L^{A₀}<f<Z ✓. Range of t: Hughes needs \|t+v\|≤x³; (4) gives \|t\|≤2z⁴ ✓ |
| Lemma 34 | C♭≥6(2A_s+2)/c_z; N′≥x^{1/6}; \|β\|≤L^C | N_β on q∼N′≥z^.23 | ✓ (C₀ chosen last, as Remark 39) |
| Lemma 22 | W_y on y≤Q=x^{9/20}, (y,ν)=1, \|W_y\|≤τ_C L^C, R₀≤f^{1/10} | y=qe≤z^.28, ν=1, W=P(q)c_Zμ(e)≪l₀², R₀=l₀^{B₁}, f=l₀^{C₀}, C₀>10B₁ | ✓; q is the unique prime factor >Z of y ✓; r≤R₀<q so r\|qe⇔r\|e ✓ |
| Low start (§10, Thm 36) | C♭ log L≤w₁, any larger C♭ allowed | w₁=C₀ log l₀, c=2, w_{i+1}=16w_i, first K bands | ✓ matches Cor 37 setup (c=2, 8c=16) |
| κ, ϑ | 0<κ<min(ϑ,(1−2ϑ)/3) | κ=.05, ϑ=.2 (bound .2) | ✓ |

**Smaller factor handling.** The twist (1+χ) on the short prime q is never modelled: it rides in β through §8 (only
\|β\| and roughness matter) and in the Lemma 22 weights W_y, surfacing only in M₀=Σ P(q)/(q−1)∼.04 l₀ (the χ part is
O(z^{−.1}) by GRH). Only the long prime m is replaced by Λ_Z, and its twist is killed in (4) because χψ is ramified at p.
This is the right split; I found no place where a property of q beyond primality, size and roughness is used.

**(4) by hand.** Prime side: GRH explicit formula for ψ and χψ (conductor ≤4p l₀^{H₁}, log ≍ l₀), error √M·l₀^{O(1)}
(the note's M^{3/4} is weaker and fine). Rough side: principal ψ mod d gives
c_Z(φ(d)/d)Σ_{(e,d)=1,P⁺(e)≤Z}μ(e)/e = c_Z∏_{v≤Z}(1−1/v)=1 since all primes of d are ≤Z; so the main terms
∫_I y^{it}dy cancel exactly ✓. Rankin tail exp(−.01l₀^κ)l₀^{O(1)} beats every log power ✓. Σ_{e≤z^.01}(M/e)^{3/4}z^{o(1)}
≪M^{3/4}z^{.003}=o(M l₀^{−H}) since M≥z^.72 ✓.

**§2.2 ratio formula.** Re-derived: (c_Z/c_u)∏_{u<v≤Z,v∤N}(1−1/(v−1)) = ∏_{v∤N}(1−1/(v−1)²)·∏_{v\|N}v/(v−1) ✓,
=1+O(l₀/u) ✓. Brute-force replay (squarefree e enumerated, Z=41, u=7): 22/22 exact ✓. Parameter order
B₁ → E₀>4B₁+2D+20 → C₀>10B₁+E₀ covers R₀²·l₀³/u ≤ l₀^{−D} and the Lemma 22 error xL^{C₂}R₀^{−1/3} ✓.

## 3. §§3–4 line by line

* **Multiplier range.** z/h=2XY/b∈[Y,2Y), last band prime interval has ratio 2 and lies in (e^{1.4w_K},e^{2w_K}] since
  Σ′<w_K/15 ✓; a∈(Y,4Y+]⊂(Y,5Y) ✓. l₀^δ/L^δ→1 since l₀=L+O(δ log L) ✓.
* **Auxiliary t.** Linear sieve at level L^{30} over v≤L³ (s=10), GRH errors L^{32}√V≪V/(w log V) for V≥L^{100} ✓.
  Reciprocal mass ≍1/w ✓. Removal (b,t(t+1)/4)=1 costs O(L^{1−T}+wL^{−2}) ✓. Orientation: two roots, at most one with
  4H≡1 ✓. Band primes >L^{3T}>(t+1)/4 and B's primes ≤J<L³ give (H,(t+1)/4)=1 ✓.
* **(5).** Lower: one reduced class mod t for the last prime, dimension-one sieve level u^{10}, c_u·π(I)/(t log u)≍P/(t w)
  ✓; Σ1/a′≍1, Σ1/t≫1/w ⇒ ≫Y/w² ✓. Upper: Λ_u≤c_u≍w, Σ_{t,t′}1/[t,t′]=O(1), Y>L^{4T} (δ≥4.5T) ✓. Cauchy ⇒
  ≫Y/w⁵, then ≫YL/w⁵ for W and ≫Y/(Lw⁵) marks since W≪l₀² ✓.
* **Transfer.** Tuple classes detected by characters mod [t,t′]: χ(a) is multiplicative on 𝒜 (goes to ξ), χ̄(j_t(b)),
  eligibility and phase go to γ(4Bb); total character mass 1 per tuple ✓. Bad b ≪ L^{4T}·8BX·l₀^{−D}; independent of Y,
  so no circularity with C₀ ✓; D>A+5T+20 suffices ✓.
* **First lock.** t x₀=p(t+1)/4+H² ✓ ⇒ (H,x₀)=1 ✓. k₀≡3p≡3 (mod 8) uses p≡1 (8), t≡3 (8), 4\|H (**not written**, fix 3).
  CHARGE §3 (2): left sides ≍t²H², t²H⁸ ≤p^{.4+o(1)} < k₀ ✓; W=H>1 ✓.
* **Second level.** Dirichlet with (l,i) reduced, c>0 as (z₁,n)=1, l<q ✓. (c,l)=1 ✓. Integrality from 4l²d=4H≡1 ✓.
  nx=H(p+dc²), x=HV, (c,V)\|p ⇒1 ✓, gcd d ✓, credit H, debt c ✓; square extraction keeps debt c ✓. k≡3 (4),
  k≥p^{.95−o(1)}, CHARGE (2) left sides p^{.2},p^{.7} ✓. c≤n/(J+1)<H ✓ (drop factor only ≍J/4=w/(4 log w)).
* **Lower bound in (1).** For fixed (c,l), n\|c²+4pl² with n a product of two primes ≥Z₀^.23 dividing a number
  ≤p^{1+o(1)}: at most C(87,2) choices ✓. Bad b ≪ 8B X L^{−A−ε}w^{K+6}=O(XL^{−A}) because B=exp((2+o(1))J)=L^{o(1)} ✓.
  Representations: n fixes ba; ≤(O(w)+1)^K choices of a after the ⌈w⌉-band-prime deletion (cost X L^{−log w+O(1)}) ✓.
* **(2).** SIGN §1 gives 4Gd\|n+1, so j=H/C∈ℤ ✓. Both divisibilities n\|h²+4pGj², n\|dh²+pj re-derived ✓ and replayed
  exhaustively on 2,443 Type II lifts at p=20161 ✓. Counting O(XL^R Z_*w^{K+1}) ⇒ bad b ≪XL^{−A−2}w^{K+6} ✓.
  If bv\|C then j≤Ba/v and min(G,d)>v/(5BL^{A+R+3})>L^R from v>L^{4(A+R+10)} ✓. Exhibited lifts have c≫bL^R, so (2)
  does not contradict them ✓. C=b and mixed allocations remain open, as stated ✓.
* **Distinct debts.** ≥(pairs)/(J·O(1)·w^K)=Z₀/L^{1+o(1)} ✓.

**Falsifiers.** F1: for p=s², χψ becomes principal at ψ=(−4/·), so (4) fails exactly where it must (a split prime 3 mod 4
cannot exist and n≡3 mod 4 forces one); the note's "must retain ramification at p" is the right locus ✓. F3: primality
enters at (c,V)=1, at the conductor of χ, and in CHARGE ✓. F2/F4: no predictions made ✓. Toy replay at p≈10^{13}
(3,607 second-level constructions, 810 first-level locks): every identity of §4 holds ✓ (CHARGE inequality (2) is
false at these sizes, so minimality is **not** replayed).

## 4. Required fixes

1. **§0 Label** (precision): say explicitly that (3) follows from **no stated or Lean-checked** Hughes result; it reuses
   printed proof internals with a non-admissible α. List them: §§4–7 (Thm 24), §8 from Cauchy through (8.12) incl.
   Lemmas 31, 32, 35, then (8.13)–(8.15) with Lemma 30 replaced by (4) under GRH; Lemmas 22, 33, 34.
2. **Notation clashes** (form; real reading hazard): `T` is both the type (T=1/p, §1) and the prime-range exponent (§3);
   `Z` is exp(l₀^{1−κ}) (§2) and Y/L^{A+R+3} (§4, "product at most Z"); `h` is the cofactor 4Bb (§3) and the competing
   debt (§4, (2)); `u` is the sieve level and the lift variable. Rename the §3/§4 copies (e.g. T_t, Z_*, h_c, u_s).
3. **§4 first paragraph:** add the one-line check that k₀≡3 mod 4 and 0<k₀<p (p≡1 mod 8, t≡3 mod 8, 4\|H).
4. **§1 Theorem:** write δ=δ(A,R,ε) (it is an output, through C₀ and K) and note that the implied constants are those of
   Hughes's fixed parameters; "arbitrarily high inverse-log exceptional fraction" (§0) → "an exceptional fraction
   O(L^{−A}) for any fixed A".
5. **§2.1:** state that \|α\|≪l₀ (not ≤1) and that the extra l₀² in (8.1), (8.4), (8.11), (8.12) is absorbed by E∗.

Advisory: the relative link `CORREL.md` does not resolve at `999a12538` (CORREL lives on main, not an ancestor); it
resolves after rebase. Give the "O(1) by size" bound explicitly (≤C(87,2)).

## 5. Debate points (no fix required)

* Value: the forced drop is H→c with c≍Z₀/L^{1+o(1)}≫b and gain only ≍w/log w. As a chain step this is far weaker than
  SIGN's H→b. The new content is pointwise forcing of the split-semiprime shape plus the exclusion (2). The note does not
  oversell this; Scope and the last paragraph say so. NULL is correct. A FRONTIER §6 merge would be optional: "forcing
  split labels does not reach roots ≤b; the count leaves O(Xw^{K+1}) vs XY/(Lw⁵)".
* The whole analytic weight rests on one more modification of an unrefereed determinant method. It is internally
  consistent and matches the CORREL audits' reading of where admissibility enters, but it is a new and different
  replacement (saving on the long variable α via (4), not on B_λ). It should not be quoted as "Hughes ⇒" anywhere.

## 6. Coverage

Checked by hand: every displayed deduction in §§1, 3, 4; §2.2 completely; §2.1 against h.txt 1776–2376 (Cauchy, Lemma 31,
endpoints, primitivity, good states, (8.10)–(8.15), Lemma 34), 1123–1210 (Lemmas 21–22), 355–380, 2518–2560 (§10,
Cor 37). Also CHARGE §3 conditions at both levels and the SIGN §1 label identity.
Replayed (mktemp -d scratch, uv+sympy, ulimit −v 2 GB, <90 s, one process): §4 algebra (3,607+810 toys), (2)'s identities
(2,443 lifts), the §2.2 ratio (22 brute-force cases).
**Not checked:** Hughes §§4–7 and Lemmas 32, 33, 35 internally (taken as printed); constants of the linear sieve and of
GRH explicit formulae beyond orders of magnitude; COUNT §1 interface; CHARGE §3 proof itself (previously reviewed);
minimality of the locks numerically (asymptotic only). No large-p computation is possible.
