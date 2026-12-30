# Hostile cross-lab review of z133 CROSS at `9659e33aa` (Opus, reviewer C)

Target: `notes/z133/CROSS.md` at `9659e33aa` (diff `232c9e589..9659e33aa`, two commits `f8a5aeb0b`, `9659e33aa`; **only the
note changed**, with no scripts or data committed). Author: Astra. Reviewer: Claude Opus (other lab). I did not edit the
work.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and concern form and the HUB interface. I found no mathematical error
in §§1–5. The new §4 (a coprime `λ,U,K` family and an explicit mod-101 irreducibility certificate in place of the old
Hilbert-irreducibility argument) is correct, and I replayed it independently. The §5 orientation bookkeeping is correct.
Nothing here claims ES, and nothing is mislabelled as a proof of ES.

**Triage:** I agree with BARRIER-SCOPED (one line in FRONTIER §6) and STATUS delta none. The §4 sharpness is CONDITIONAL on
Bunyakovsky (that is, Schinzel H for a single polynomial). §3 gives one unconditional instance.

## 1. What I checked, line by line (by hand)

* **§1 interface.** I checked (2) by substitution: `q|b+piz²` follows from `p≡4Fib (q)`, and then `iz²+j=bL` and
  `pL+1=4Fij` hold. I checked the three paid denominators at z=1, and the identity `4/p=1/X+1/(pFij)+z²/(Fjb)` for general
  z, which gives credit `Fi` and debt z in the SWAP convention (`G=F`, `u=iz`, `d=(iz,ib)=i`).
  The proof that every Type I payment has a direct orientation needs `L|i+j`, which the note leaves implicit. It holds
  because `4Fij=pL+1` forces `(F,L)=1`, and `g=F(i+j)/L` is an integer. I also confirmed `X≤⌊p/2+1/(2L)⌋<p/2`, that
  `X>p/4` from `1/X<4/p`, and that `L≡3 (4)`.
* **§2, bound (3).**
  * `R|Fi`: for each prime, one of `A/B` and `b/B` is a unit.
  * `A|hq−S`, since `hq−S=4hX−nv`.
  * The sharper hypothesis `hq≠S` follows from `y|Fi` and `(h,y)=1`.
  * In the case `hq<S` I checked `S³<h³p³`.
  * `Fb²qL≤2p²z²` holds, in fact with `<1.25p²z²`.
  * I re-derived (4) exactly from `hqL=h(1+4Fi²z²)` and `L=(RZ+h)/S`.
  * The final chain needs two facts that the note does not spell out: `rFB≤rFBZ≤U` (as `Z≥1`), hence `hrFB²≤hU²`; and
    `U≥S` follows from `A<p/2`. With these, `A⁵≤8h³S²p⁴z⁴` holds.
* **§2 application.** For HUB §1's `(H,b)` lift (`G=g∈Γ`, `u=(H/g)b`, `k₁=(p+4H²b²/g)/m`) I verified `h=1`, `d=H/g`, `y=b`,
  `v=V`, `n=m` and `S=(H/g)b²=p^(.15+o(1))`. The exponents then follow: `.86` and `2/3` at z=1, and `.90` and `.70` at
  `z≤y`. The `pGdh` remark also holds: carrying `pGdh` would force `n=pL`.
* **§3.** I re-derived `p+k=4dVA` from `4I−1=nV`, `qL=4Fi²+1`, `qj=pi+B`, the exact overlaps from `(I,V)=1`, and the
  claim `(v,y)=1` from `p=nv−S` with p prime and `p>y`. I mapped (6) onto CHARGE §3 (2) with `g=1`, `U=dy`, `D=(dy,dv)=d`,
  `W=y` and `R=d²y²`; it matches term by term.
* **§4.** I checked the following by hand:
  * `yW=n(W+1)+1` and `(λ,y)=(W,y)=(d,y)=1`;
  * `(W,d,y,I,S)≡(210,210,4,210,4) mod 839`;
  * `4SI²≡1 mod 839` and `44·177²+1≡0 mod 839`;
  * the coefficient of K in i, which is `21/11`, a unit;
  * `p≡−4 (839)` in (a), `p≡−1/839≡7 (11)` (a nonresidue) in (b), and `p≡1 (840)`;
  * the F1 screen: −4 is a nonresidue mod 839 because `839≡3 (4)`, and 7 is a nonresidue mod 11, so neither family
    contains odd squares;
  * the degree bookkeeping, the order `O(y¹⁴)` versus `k≍y¹⁹` in (6), and the fixed-divisor argument (all primes outside
    `2M` are ≥101, which exceeds the degree);
  * the constant terms `−1` and `−11` of the certificate at w=0.
* **§5.** I checked all three tests line by line:
  * (10) by cross-multiplying the two expressions for L;
  * `q′Wz²<5qF` via `(p+q′)²+4W<5p²`;
  * that the bracket in (10) is positive, using `4W<qp`, `F<p/2`, `q′≥3` and `z≥2`;
  * `L|4aHr−J`, using `(m,L)=1` because `m|D` and `4D≡1 (L)`;
  * the three cases of the j overlap, including the `Δ>0` estimate (`qaH/Δ<q²J²/4`, then `<q²J⁴` for `q≥2`);
  * test 3's `L|aH−Kr²` and `L|J−4Kar²`, with `E≥m` used in `Kr²<4H²` and in `4Kar²<p²a/m²`.

  **Orientation check:** test 1 and test 3 use `r≤s`, and only there do they need `Y<p/2`, which is direct by §1. Test 2
  correctly needs no ordering. In the `Δ<0` branch, `(4Y−p)L=4Er²+1` holds in either orientation and needs only `Y>p/4`,
  which is automatic. The consequence "no large prime of j or X" follows from (9) and test 3 as stated.

## 2. What I replayed (scratch `/tmp/tmp.GVeRVND5Bl`, `uv --offline`, `ulimit -v 2000000`, each run under 2 s)

1. **§4 polynomials, own code, Python integers.** I built λ, U and K over `ℤ[t]` with `w=Mt`, `M=(839·∏_{ℓ≤100}ℓ)³`, and
   my own CRT constants meeting every stated congruence (including `c≡0,2` and `0,0,0 mod 101`). In (b) I lifted
   `i₀≡177` Hensel-style to `839²`. Then:
   * Exact coefficientwise divisions succeed for `B`, `i` and `(4Fi²+1)/L`, and the B formula equals (5).
   * Degrees: d and y are 5 and 5, S 15, I 14, R and B 43, A 86, p 100 in (a); 3, 3, 9, 20, 40, 40, 60 in (b).
   * The content is 1, and the fixed divisor `gcd p(0..deg)` is 1.
   * All higher coefficients are divisible by 840, with constant term ≡1. Values give `p≡835≡−4 (839)` in (a) and
     `p≡7 (11)` in (b).
   * At `t=1` I checked all (1), (2) and (5) identities, `0<q,k<p`, (6), `(v,y)=(d,y)=1`, `dy|Fi`, and exact overlaps
     `A=(v,X)`, `B=(v,b)`.
   * Log exponents: (a) `A=.8599`, `B=.4298`; (b) `A=B=.6665`; both families have `v=.950`, `d=y=.050` and `S=.150`.
     Both bounds in (3) hold, with `A⁵/(8S²p⁴)=10^−5.03` in (a) and `B³/(2p²)=10^−4.87` in (b).
2. **Irreducibility mod 101.**
   * My own pure-Python Rabin test on the *actual* `p(t) mod 101` gives degrees 100 and 60. The leading coefficients mod
     101 are 33 and 55, and `839·33≡13`, `11·839·55≡70`. Both pass: `u=w` at the end and every gcd is 1.
   * As a cross-check, python-flint 0.9.0 `nmod_poly.factor` gives a single full-degree factor for `p(t)` and for the
     note's certificate polynomials in w (leading 13 and 70, constants `−1` and `−11`). This confirms the certificate as
     stated.
3. **§3 example.** I reproduced every displayed number: V=97, Z=1, B, A, p, k, q, i, j and the three denominators.
   * Deterministic Miller–Rabin (bases ≤37, valid below 3.3·10²⁴) confirms that p is prime.
   * Both ES identities hold in exact rationals, together with `k|p+4d²y²`, (6), the overlaps and `V>1`.
4. **§5 examples.**
   * 577: no `(E,r,s)` with `r+s≡0 (L)` exists (full divisor enumeration of `D=6,832,690`), and 23561 is prime.
   * 409: `(21,5,186,1)` is the unique payment found, and it satisfies the ES identity.
5. **Bounded falsifier for §5.** I covered all primes `p<700`, direct q, all `F|X`, `2≤z<40` with `z²∤F` and
   `q|1+4Fi²z²`, and every payment keeping pD. There were 181 payments and **0 violations** of tests 1–3.
6. **Bounded falsifier for §2.** I covered all primes `p<500`, every Type II lift `(k,G,u<k)` with `y>1`, `S>h`, and every
   Type I lift at `z<12` with `y|Fi`, about 1.08·10⁵ pairs.
   * Assertion: `k h=v+S` and `nv=hp+S` always hold.
   * Result: **0 violations** of (3). The worst ratios were `2.0·10⁻⁴` (A) and `0.026` (B), so the small range is far
     from tight, as one would expect.

**Not checked:**
* the HUB and CHARGE analytic inputs (I only checked the interface parameters);
* asymptotic scales;
* any priority or literature audit;
* the trial-division claim as stated (I used Miller–Rabin instead);
* the author's FLINT and SymPy runs themselves (I replaced them by my own code);
* the claim that §4 families are not merely engineered artefacts of the bound. The note disclaims this already.

## 3. Critique and required fixes

1. **§2 Application, HUB interface (required, wording).** The phrase "Either the second or the third displayed lift … has
   `G=p^o(1)`, `d,y=p^(.05+o(1))`" is literally true only for the §1 `(H,b)` lift. In HUB §5's further lift `G=e`, where e
   is a squarefree divisor of b and `e≥exp(w^{3/2})`, with no upper bound beyond `e|b`. Then `d=bs/e` can be `p^{o(1)}` and
   `S=(bs/e)c²` can be `p^{.10+o(1)}`.

   The conclusions survive, because (3) is increasing in S and depends on G only through `v=x/(Gd)=p^(.95+o(1))`. Restate
   the inputs as `h=1`, `Gd=p^(.05+o(1))`, `y=p^(.05+o(1))`, `S≤p^(.15+o(1))`, `v=p^(.95+o(1))`, and name the lifts
   explicitly: "HUB §1 lift `(H,b)` at `k₁`" and "HUB §5 lift with `G=e`". The "Either … or" is ambiguous.
2. **Replayability (required, form).** §0 cites "same lane, Python FLINT factorization and SymPy irreducibility, replay
   recipe included", but the commit contains no script. AGENTS §2/§6 expects a script in `scripts/` (and data where
   relevant).
   * Commit a small script that builds `p(t)` with explicit CRT constants, checks integrality, content and fixed divisor,
     and runs the mod-101 test.
   * Alternatively, label the certificate "pseudocode, independently replayed in REVIEW_CROSS_OPUSC".
   * The same applies to the §3 trial division.
3. **§4 label precision (recommended).** Say "Bunyakovsky (Schinzel H for one polynomial)". Hensel and CRT are elementary
   steps rather than hypotheses, so they can be dropped from the "relative to" list.
4. **§1 (recommended).** Add the one-line reason for `L|i+j`: `(F,L)=1`, because `4Fij≡1 (L)`.
5. **§2 proof (recommended).** Spell out `rFB≤U` (as `Z≥1`), hence `rFB²≤U²`, and `B³≤AB²≤rAFb²L`.
6. **Notation (optional).** §5 reuses W (as `Ec²`) and §4 also uses W, and CHARGE uses W for the debt. Rename one of them.
7. **Review line.** Update it to cite this review and the other cross-lab reviews when they are integrated.

## 4. Assessment

* **Substance.** This is a correct, sharp, scoped no-go on recycling old uncredited cofactors through a Type II→I switch,
  together with necessary tests for paying a fresh full-credit Type I lift while keeping its p-slot.
* **Main risk.** The bounds are pointwise necessary conditions. Neither section shows that a switch with small overlap, or
  one abandoning pD, fails; the note says so in Scope and in §5's last lines.
* **Labels and scope.** These are accurate. I found no overclaim in §0, apart from fix 1's parameter wording.
* **Falsifier screens.** F1 is substantively verified (both families avoid odd squares). F2–F4 are vacuous, as is
  appropriate here.
