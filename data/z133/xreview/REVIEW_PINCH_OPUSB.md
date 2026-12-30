# Hostile cross-lab review B of z133 PINCH (`68462dc2b`, `notes/z133/PINCH.md`)

Reviewer: Opus (Claude), independent of the Astra author. Internal review only.
Object: `git show 68462dc2b:notes/z133/PINCH.md` (191 lines). The lane diff `64dabdfcc..68462dc2b` for PINCH touches
**only** that note: there are no PINCH scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES** (fixes to form and scope only). I found no mathematical error in §§1–5. I agree with the
triage NULL and STATUS delta none. Nothing here is a CLAIMED proof of ES; the note does not suggest one.

## 1. What I checked line by line (hand verification)

**§1 parameters.**
* `J≥10⁷t`: J ≈ 10⁻⁴λ/log λ, and λ/log λ is increasing, so the minimum is at λ=10¹²t log t, giving J≈10⁸t. ✓
* `J=o(λ)`, `U=Y^{o(1)}`. ✓
* `log P ≤ J(20 log λ+log 2) ≈ .002λ`, so `P≤Y^.003` holds with room. ✓
* `|Ω|∼Y2^J/(2DP)`: (−4pg/l)=1 gives 2^J root classes mod P, which are coprime to 2D. ✓
* J even ⇒ `P≡1 (8)` ⇒ `Pq≡7 (8)` ⇒ H even ⇒ `g|H`. ✓

**§2, the receiver identity.**
* `kh=V₁+(p/T)dz²` follows from multiplying `k|T+4Cu²` by V₁ and using `x=CdV₁`, `4x≡p`. For T=p, (k,p)=1 is used. ✓
* The ES identity was re-derived. ✓
* `(V₁,z)=1`. ✓

**§2, the ordinary launch.**
* k₀ and k₁ are integral, `≡3 (4)` (k₁≡7 (8)) and direct.
* `rx₀=p(r+1)/4+H²` ⇒ `d₀|(H,(r+1)/4)`.
* `4mx₁=4Hp+4H²B²/g` ⇒ `x₁=HV′` with `mV′=p+(H/g)B²`, and (V′,B)|p ⇒ 1. This gives `d₁=H/g` and (credit,debt)=(H,B).
* `H/d₀ ≥ 4H/(r+1) > YU/(2L¹⁶) > 2YU^.9` because `U^.1≥L^1000`. ✓
* CHARGE §3 lock (read; its hypotheses `p=kt−4R`, `R=gU²`, g squarefree, `g|x`, W>1 and (2)) applies:
  * at k₀ with t=r, g=1, U=H, W=H/d₀;
  * at k₁ with t=m, g∈{1,2} squarefree, U=(H/g)B, D=H/g, W=B.

  All sizes in CHARGE (2) are `p^{o(1)}`. ✓

**§2, the linear algebra for (7).**
* Even subsets of tags realise exactly the span W of pair sums.
* W^⊥ ↔ squarefree f|B with (l/f) constant, which is equivalent to (f/l) constant because l≡3 (4).
* For the target `χ(−1)+Σ_{q∈Q_i}χ(q)` with |Q_i| odd and q≡3 (4), reciprocity gives the functional value `∏_{q∈Q_i}(f/q)`. So
  the target lies in W iff that product is 1 for every f∈W^⊥.
* Off V, W^⊥⊆{1,f_*}, a subspace, and (f_*/q)=1. ✓
* At 2: m_i ≡ 7^{odd}·1 ≡ 7 (8). gcd(F(B),A)=1 because B is odd and p∤B. ✓
* The weak hypothesis "no f with (6)" is **not** sufficient: it only gives some q with (f/q)=+1, whereas the odd products need
  ∏=1. The note says so and then uses the stronger property. Fix F3 below is about this.

**§2, the tower.**
* `k_ih=v₁+D_iz_i²` and `m_ik_i=pz_i²+4G_iv₁²` were re-derived from `AG_i=m_i+z_i²` and `D_im_i=ph+v₁`.
* Type II divisibility: multiply by `4G_iD_i`.
* `k_i=pε+B²(1+ε)/(4g)` with `ε=z_i²/m_i`, so `0<k_i<p` and `k_i≡−p≡3 (4)`.
* `x_i=G_iD_iv₁`, d_i=D_i because the z's are units at A ⊇ B².
* Sizes (8), `G₃∈(Y^10.95,Y^11.02)`, G₂ and G₁ recomputed:
  * 43·.003=.129 ⇒ 42.871;
  * G₃²<Y^22.04≪m₂;
  * G₂²<Y^42.04≪m₁.

  ✓
* Ratios: `G₁/d₀:G₂ ≥ Y^19`, `G₂/G₃ ≥ Y^9.9`, `G₃/y ≥ Y^4.85/2`. The claim ">Y⁴" holds. ✓
* Whole transfers `G₁/d₀|G₁D₁`, `G_{i+1}|G_{i+1}D_{i+1}`. ✓
* Level 0 of the tower is locked by CHARGE with g=1 and U=G₁. ✓

**§2, the donor lock** (it is identical to `81b574fcf` SEED §8 with v→v₁=B², and I re-derived it independently).
* The valuation `v_s(J′)≤1` for s|z, from squarefree m and `s∤A`.
* Both congruence forms.
* The zero-dividend exclusion, by oddness of D and z.
* The two ranges are exhaustive: Type II gives `c u′²≥k/2 ⇒ c≥k/(8J′z²)`.
* In range 1 the I dividend is too small, and II reduces to `Ec²u′²z²=J′`, which is impossible because z²∤J′.
* In range 2 the dividends `EV′²z⁴+4J′²u′²` and `EV′²z²−J′u′²` are both `p^{o(1)}<k`. From `z²|J′u′²` with `v_s(J′)≤1` we get
  `z|u′`.
* All "p^{o(1)}" quantities are `Y^{O(1)}`, and `Y^{C}=exp(CL^{.01})=p^{o(1)}`. ✓

**§3, the degree-16 opening.**
* `N(Aw_{j−1}−m_j)=P_j(0)`: the sign works because the degree is even.
* `P_j=U_j²+pV_j²` with integral U_j and V_j (V₁=A/2).
* Non-square norm: `(s−u)(s+u)=pv′²` with `0<s±u<p`, since s≈√p·v′ and u,v′=p^{o(1)}. The case u=0 is trivial. So neither
  ±radicand is a square ⇒ the degree doubles and i∉K_j. ✓
* The prime-ideal bookkeeping in K and K(i) is correct: N₃ = cnt_K − cnt_{K(i)}/2 ∼ R/2. It needs [K(i):K]=2, which was
  proved, and K(i)/K is unramified at odd primes. The ERH error `√R·L·log R ≪ R=L^20`.
* The mod-A³ lifting and backward integrality are checked, including at 2 (`AG₂−m₂≡−m₂≡1 (8)`).
* `rA³=Y^{6+o(1)} ≪ Y^6.1`. ✓

**§4, the veto payment.**
* Exactly one g works per l≡3 (8). ✓
* Gram contradiction: `2(.9c)²>c(1−c)` iff c>.3817, and c≥1/2−o(1). ✓
* Avoiding the twist at p is necessary, not cosmetic. At the tag scale λ²⁰, the GRH error for conductor ≈p is `λ¹⁰L²`, which is
  not `o(λ²⁰)` because λ≤L^.01. The Gram trick handles this legitimately.
* `P(all signs equal, nonzero) ≤ 2(.95)^J`, with log .95=−.0513. Markov then gives (9) since log λ=o(J). ✓
* V count:
  * case f≤√(2Y): Pf=o(Y);
  * case f>√(2Y): the sign fixes the root orientation at each l because l≡3 (4) ⇒ ≤2 classes per e, and Σ1/e=O(λ).
* (4) uses `I(B)≤log(9p)/(.99λ)` and `D·L ≤ e^{(.001+10⁻⁷)J}`. ✓

**§5, the count (3).**
* The pool characters (−pg/·), (f_*/·) and their product are nonprincipal after mod-8 twists. At the q scale (Y^{.997}) the
  conductor-p error `√Q L²` is negligible. ✓
* (2) holds on a positive fraction of each dyad, by second moments over r∈(L⁸,L¹⁶] with `rr′≤L³²≤Y^.01`, and r∤P is automatic
  since λ²⁰<L⁸. ✓
* Fourier factorisation by CRT is ✓:
  * cos² mean over units is `(l−2)/(2(l−1))<1/2`;
  * the bound is `≤(2+o(1))·2^{−J(1−o(1))/2} ≤ e^{−.33J}`, where the factor (2+o(1)) is the point-probability bound when f_*
    shares primes with P;
  * at most `.03J/(20 log λ)` primes divide a.
* Markov at e^{−.1J}, a union over a≤e^{.03J}, and Erdős–Turán give discrepancy e^{−.03J}, which is ≪ the normalised length
  ≥1/(2U³)=e^{−.003J}/2. ✓
* There are ≈.0014J full dyads ⇒ (3). ✓
* (5) from (3)+(4)+the cap 42: `Σ_{Ω∖(V∪E)}I₀ ≥ c|Ω|J/λ − |Ω|e^{−.02J} − 42|E|`, then divide by 42. ✓

## 2. Replays (toy, identities only; scratch `mktemp -d`, `ulimit -v 2000000`, `timeout 45`, one process)

These are toy sizes, **not** the asymptotic regime. For example, the toy row has k=9579>p=2521, so it is not direct.
* **Tower polynomials, 6 random toy instances** (p in the hard classes mod 840, B∈{3,…,15}, g∈{1,2}, m_i≡7 (8)):
  * `P_j=U_j²+pV_j²` holds exactly for j=1,2,3;
  * P₃ is monic integral of degree 16;
  * P₃ is irreducible over ℚ and over ℚ(i) (6/6), so i∉K₃.
* **Root-weighted prime count for one instance** (p=5209, r<6000): average number of roots of P₃ mod r is 1.064 for r≡1 (4)
  and 0.984 for r≡3 (4). This is consistent with N₃∼R/2.
* **One actual instance of (7)** (p=2521, B=5, g=1, m=919):
  * `k h=v₁+Dz²`, `mk=pz²+4Gv₁²`, Type II divisibility, `x=GDv₁`, gcd=D, k≡3 (4).
* **Ordinary launch algebra** (P=57, q=23, B=307, g=2): integrality, `x₁=HV′`, (V′,B)=1, and (credit,debt)=(H,B).
* **Constants:** log .95, ½log 2=.3466, 42.871/22.931/12.961, the Gram threshold .3817, and `U^.1` vs L¹⁶.

## 3. Challenges and stress points (none fatal)

1. **Scale is super-polylogarithmic.**
   * λ≥10¹²t log t forces `Y ≥ L^{10¹² log t}`; the example λ=t² gives `Y=L^t`. So PINCH cannot be run at CUT's polylog
     scale X=(log p)^1000.
   * The improvement from CUT §1's ≈(log X)^7 collisions to a constant 43 is bought by this scale and by the sparse
     preparation (`log P≈.002λ`).
   * §6 mentions the preparation cost but not this; the Result should (fix F4).
2. **Alternative A is heuristically rare and does not end at B.** I(B)≥43 needs 43 prime factors of size ≈Y in `F(B)≤9p`; in
   a random model this is very rare. The note correctly asserts nothing about it, and the chain's final debt is
   y∈(Y^6.1,2Y^6.1], not one. ✓ No ES content.
3. **The "absence of a chain" wording in (5).** This is logically fine as a contrapositive, but the operative hypothesis is
   "I≤42 on Ω∖V", which the note also states. Prefer that formulation.
4. **Dependence on unmerged notes.**
   * The links `SPLICE.md`, `SEED.md` and `SOLID.md` resolve to `notes/z133/…`, which do **not exist** in the tree at
     `68462dc2b`. The pinned commits `c796700b4`, `81b574fcf` and `c876dbe31` are not ancestors (SEED is on
     `side-agent/z133-seed`).
   * The proof is in fact self-contained except for CHARGE §3. The lock is re-proved in full, and the veto and §5 are
     re-proved.
   * So "Uses the constructions of …" overstates the logical dependence and creates dangling links.
5. **(6) is a red herring.** As stated in §2, the "assume no f with (6)" hypothesis is too weak for the odd-product correction.
   Only the stronger off-V property is used. A reader skimming could take the weaker hypothesis as sufficient.
6. **Uniformity.** All "eventually" thresholds are absolute and uniform in D≤U and v. No effective onset is given, and the note
   says so. ✓

## 4. Required fixes (by location)

* **F1 (§0 Result).** Define "eligible shift" explicitly: B∈Ω∖V after the §4 preparation, counting only q with the f_* sign.
  Restate the dichotomy as "for each p,D,v at least one of: (A) some B∈Ω∖V has I(B)≥43 ⇒ the chain; (B) I≤42 on Ω∖V ⇒ (5).
  Which holds is unknown." This replaces "not asserted separately at every p".
* **F2 (§0 Label/uses, links).** Mark SPLICE, SEED and SOLID as unmerged at `68462dc2b` (branch-pinned), or land them first.
  State that the deduction depends logically only on CHARGE §3 plus standard GRH/ERH estimates, with the SEED §8 lock
  reproduced in §2, and that the other notes are cited for provenance and comparison.
* **F3 (§2, (6)).** Delete (6) or relabel it as motivation. State the operative property once: every squarefree 1<f|B with
  constant tag sign equals f_*, and (f_*/q)=1 for all counted q.
* **F4 (§0 Scope or §6).** Add one line saying that λ≥10¹²t log t makes Y super-polylogarithmic (`Y≥L^{10¹² log log L}`), so
  the constant cap does not transfer to CUT's polylog scale.
* **F5 (§3, minor).** Write `P_j(0)=U_j(0)²+pV_j²` with |u|, including u=0, rather than "positive integers u".

## 5. Coverage and what was not checked

* **Checked:** all of §§1–5 by hand at the level above, the CHARGE §3 statement and proof (read; hypotheses matched at all
  five locked levels), and the SEED §8 lock text (it matches PINCH's).
* **Not checked:**
  * the exact constants in the GRH/ERH explicit formulas (standard forms are assumed);
  * the Erdős–Turán constant;
  * the internal content of SPLICE, SOLID, BACKBANK and CUT beyond their §0 and the comparison claims in §1 and §6;
  * the CUT "polylog-in-λ budget" claim in §6;
  * the campaign semantics of "first arrival" versus B2;
  * novelty and priority;
  * any asymptotic-scale numerics (impossible at these scales).
* There were no scripts or data to replay.

**Triage:** I concur with NULL (partial descent with a constant collision cap, at super-polylog scale). The WAVES line only;
no FRONTIER or STATUS change is warranted.
