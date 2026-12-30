# Hostile cross-lab review: z133 PINCH (`68462dc2b:notes/z133/PINCH.md`)

Reviewer: Claude Opus 5.5 (side agent z133-rpinch), independent of the Astra author. Internal review only, not a referee report.
Object: `git show 68462dc2b:notes/z133/PINCH.md`. The commit touches only that note (+191 lines). There are **no PINCH scripts or data**
in `64dabdfcc..68462dc2b` (checked with `git diff --stat … -- scripts data`), so the note is a pure paper argument and nothing could be replayed against it.

## Verdict: **ACCEPT-WITH-FIXES** (form and clarity only; no substantive gap found). Triage **NULL** agreed. STATUS delta none agreed.

I found no CLAIMED proof and no major flaw. The note claims no ES, no payment and no third move in the diffuse case, and §6 says so honestly.
Label "PROVED rel. Dirichlet GRH + Dedekind ERH (+ CHARGE §3)" is appropriate, as both external inputs are used, and only for
the prime-ideal theorem in K₃, K₃(i) (no Chebotarev in a Galois closure, no Artin).

## 1. Line-by-line checks (hand unless marked ✓sym/✓toy)

**§2 general identity.** `kh=V₁+(p/T)dz²` follows from `k|T+4Cd²z²` after multiplying by V₁ (II) or V₁ (I, giving the factor p) and using
`4x≡p`. `4/p=1/x+1/(phCd)+(p/T)z²/(pCV₁h)`: the last two terms sum to `k/(px)`. ✓sym.

**Ordinary launch.** `m=Pq≡7 mod 8` (`3^J≡1` for even J, `q≡7`), so `8|m+1` and `g|H`. For k₀: `rk₀=p+4H²`, `k₀≡3 mod 4` from `r≡3 mod 4`, `p≡1 mod 4`,
and `rx₀=p(r+1)/4+H²` gives `d₀|(H,p(r+1)/4)≤(r+1)/4` (as H<p). For k₁: `4(p+4H²B²/g)≡(4pg+B²)/g≡0 mod m` from `16H²≡1`, so `k₁≡7 mod 8`.
`m(p+k₁)=4H(p+HB²/g)` and `(H,m)=1` give `x₁=HV′`. `(V′,B)|p` gives `d₁=H/g`, credit H and debt B. The CHARGE §3 lock hypotheses
(`p=kt−4R`, `R=gU²`, g squarefree, `g|x`, W>1, size condition (2) with all quantities `p^{o(1)}`) hold at both rows: k₀ with `(t,g,U)=(r,1,H)` and k₁ with `(m,g,HB/g)`.
For `H/d₀>BU^.9`: `U^.1=exp(10⁻⁴J)≥L^{1000}≫8L^{16}`. ✓

**(7), linear algebra.** The even-subset sums of the tag vectors are exactly the span of pair sums. Its annihilator consists of the f|B (odd, squarefree, since B is odd) with `(l/f)` constant on the tags,
which is equivalent to `(f/l)` constant by reciprocity (`l≡3 mod 4`). The functional applied to the target `(−1/·)−Σ_q(q/·)` equals `(−1/f)^{n+1}∏(f/q)=∏(f/q)` for odd n.
So **the needed condition is ∏_{q used}(f/q)=1 for every such f**, which the "stronger property" guarantees. Displayed (6) is weaker than this and does not suffice
(the note admits this; see Fix 2). At 2: `m_i≡7 mod 8` makes `−m_i` a square mod `2^{4 or 5}`. Tags and q's are coprime to B because `(B,F(B))|p`. ✓

**(8) sizes.** `(Y U/P)^n ≥ Y^{n−.003n}` gives the lower bounds 42.871/22.931/12.961. The upper bounds follow from U=Y^{o(1)}. The backward G-ranges are verified, including
`G_{i+1}²=o(m_i)` (y²≤4Y^{12.2}<Y^{12.96}; G₃²<Y^{22.04}<Y^{22.93}; G₂²<Y^{42.04}<Y^{42.87}). The 43/23/13 are forced by `y≳(rA³)≈Y^{6+}` and
need an odd count of q's. They are sufficient, not shown minimal, which is what the note says ("suffice").

**Donor rows.** `k_ih=v₁+D_iz_i²` and `m_ik_i=pz_i²+4G_iv₁²` (✓sym, both). `x_i=G_iD_iv₁`, so `C=G_i|x`, `d=D_i(z_i,v₁)=D_i`,
debt `z_i`, `V₁=B²`. `k_i≡−p≡3 mod 4`, and `k_i>0` from the first identity. Chain divisibility holds: `G₁/d₀ | G₁D₁`, `G₂|G₂D₂`, `G₃|G₃D₃`. The drops are strict, the last being `>Y^{10.95}/2Y^{6.1}`.

**Unrestricted donor lock (SEED §8 re-derived).** I re-derived both congruences, I: `k|z²V′−4J′c u′²` and II: `k|V′+cu′²`.
The nonvanishing of I needs `D_i z²` odd, i.e. **B odd** (from v odd; F(B) odd). Case split from `|dividend|≥k`. Range 1: the I dividend is too small, and II forces
`Ec²u′²z²=J′`. Range 2: after multiplying by `EV′z²` and using `xz²≡−J′`, I is positive and too small, and II forces `EV′²z²=J′u′²`.
The valuation step: s|z ⇒ s∤B, and `m=AG−z²` squarefree ⇒ `v_s(G)≤1`. So range 1 is impossible (v_s(LHS)≥2), and range 2 gives `v_s(u′)≥v_s(z)`, hence `z|u′`. The argument is correct;
ties `u′=z` are allowed, which is consistent with "displayed minimizer".

**§3 opening (degree 16, shared ramification).**
* `P_j` is monic and integral: `A²/4∈ℤ` handles `p/4`, and `U_j` and `V_j=A^{2^j−1}/2` are integral.
* `N_{K_{j−1}/ℚ}(Aw−m_j)=P_j(0)` holds for even degree.
* `P_j(0)=u²+pv′²` with `u=U_j(0)>0` (positive coefficients) and `u,v′=Y^{O(1)}`. Then `s+u<p`, so N is not a square. Hence neither α nor −α is a square in K_{j−1}. This gives the doubling and shows `i∉K_j`, because `K_{j−1}(√α)=K_{j−1}(i)` would make −α a square. K₀=ℚ(√−p)≠ℚ(i).
* Counting: for odd r, `K(i)/K` is unramified at r because the relative discriminant divides 4. A degree-1 prime of K over r≡1 (4) splits into two primes of K(i), and over r≡3 (4) it is inert. So `ψ¹_K−½ψ¹_{K(i)}` counts exactly the degree-1 primes over r≡3 mod 4, with main term R−R/2.
* ERH (Lagarias–Odlyzko-type prime ideal theorem for ζ_K alone): the error `√R·log R·log(d_K R^{n})≪L^{11+o(1)}≪L^{20}`, with `log d_K=O(L)` from P₃'s height.
* A degree-1 prime gives a root of P₃ mod r even if `r|[O_K:ℤ[w₃]]`, and back-substitution gives `4G₁²≡−p`. Removing r|A is negligible.
* Shared ramification at 2, and any prime of `disc P₃`, is harmless: only `[K(i):K]=2`, i.e. `i∉K`, matters. That is proved.

**Integral G's.** The Hensel chain mod A, A², A³ works. Each class determines the next quotient mod A^{k−1}. Odd primes need only a unit square mod ℓ, and the 2-part needs `≡1 mod 8` (true since `m_i≡7`).
`rA³≤2L²⁰·2²¹Y⁶<Y^{6.1}`. ✓toy

**§4 sign veto.**
* For `l≡3 mod 8`, `(−2/l)=+1`, so exactly one g has `(−pg/l)=1`.
* The Gram bound is correct: `2(.9c)²≤c(1−c)` forces c≤.382, which contradicts c≥½−o(1). It uses GRH only for (f/·) with f≤2Y, at error `λ^{10}λ²≪λ^{20}`. It correctly avoids the p-twist, where GRH would need `λ^{10}≫L²`, which is false. That is the real reason f_* exists, and the device is sound.
* (9): `2(.95)^J·(λ/2+O(1))`, Markov and repetition at `J²/|pool|`.
* |V| count, case f≤√(2Y): classes mod Pf. Case f>√(2Y): e=B/f, and the sign fixes B mod P uniquely, since the opposite roots at `l≡3 mod 4` have opposite symbols. This gives 2 classes per e and `O(λY/P)`.
* (4): `I≤log(9p)/(.997λ)`, `D≤e^{.001J}`, `L≤e^{10⁻⁷J}` with exponent margin ≈.039J. ✓ (J≥10⁷t holds eventually since J≈10⁻⁴λ/logλ≥~10⁸t.)

**§5 first incidences.**
* (2): `Pq≡−1±2√−p mod r`, with at least one orientation nonzero.
* Second moment: the pair moduli are `≤L³²≤Y^{.01}`, the reciprocal sum over r∈(L⁸,L¹⁶] is ≍(log2)/8, and the excluded r are negligible.
* GRH for the q pool (characters mod N times (−pg/·)): the error `√Q L²≪Q/N` holds for `N≤Y^{.01}` and `Q≥Y^{.997}`.
* Point probability ≤(2+o(1))/φ(P) after dropping the f_* sign: the joint (f_*/·)(−pg/·) twist is nonprincipal.
* Fourier: the CRT factorisation is correct, and each factor is `|cos(π·a c_l·2z_l(2D)^{-1}/l)|`. Over units, `E cos²<½`. The count of `l|a` is ≤.03J/(20 log λ). So `2^{−(J−o(J))/2}=e^{−.3466J(1−o(1))}`, and with the factor (2+o(1)) this is ≤e^{−.33J}.
* Markov and the union bound give a failure probability `e^{−.2J}`. Erdős–Turán gives discrepancy `O(e^{−.03J})≪` the window `≥1/(2U³)=e^{−.003J}`, and the window lies within one turn because Y/(2D)<Pq.
* Per dyad `(Q/λ)·2^JY/(DPQ)≍|Ω|/λ`, over `≍.0014J` dyads, which proves (3). (5) follows as stated: `Σ_V I₀≤|Ω|e^{−.02J}=o(|Ω|/log λ)` and `I₀≤I≤42` off V.

**Screens F1–F4.** F1 is correct and to the point: at n=s², `ℚ(√−n)=ℚ(i)` and −n is a nonresidue at every r≡3 mod 4. F2–F4 are adequate for a NULL.

## 2. Replay (toy, exact arithmetic)
Script `/tmp/pinch_rev.o631OU/t.py` (uv + sympy, `ulimit -v 2e6`, `timeout 45`, one process, <10 s). It ran:
* sympy checks of the §2 identities;
* a toy tower with g=1, B=3, A=144, m₁,m₂,m₃ squarefree products of q≡7 (8) primes and an even number of l≡3 (8) tags, with `−m_i` square mod A, and p≡1 mod 840 prime (35 digits) with `m_i|4p+9`.

Results:
* `P_j=U_j²+pV_j²` holds exactly, P_j is integral, and P_j(0) is a nonsquare (j=1,2,3).
* P₃ is irreducible over ℚ (degree 16).
* r=19≡3 mod 4 has a root of P₃. This also certifies `i∉K` for this toy.
* The mean root count over r<600 is ≈1.12 for r≡1 (4) and ≈1.46 for r≡3 (4), consistent with 1 each.
* The Hensel-lifted y≡w₃ (mod 19) gives integral unit G₂, G₃ and y, `19|p+4G₁²`, k₀ and all k_i integral and ≡3 mod 4, `k_i|p+4G_iD_i²z_i²`, and gcd exactly D_i.
* (`k_i<p` fails in the toy because (8) is not imposed at toy scale. This is expected and is not a defect.)

**Not checked:**
* the lock's size inequalities at real scale (hand only);
* SEED/SPLICE/SOLID/BACKBANK/CUT, which are cited as background but not needed by the proof as written;
* the exact form of the GRH/ERH error terms, which I take at textbook level;
* any effective onset, which the note does not claim;
* priority.

CHARGE §3 lock: statement and proof read at `68462dc2b`, no defect seen.

## 3. Required fixes (form; none changes a claimed result)
1. **§1 (4):** "There is a subset V⊆Ω such that (4)" is vacuous as written, since V=∅ satisfies it. Define V in §1: the B having an odd squarefree `1<f|B`, f≠f_*, with constant tag sign. State that off V the stronger property holds.
2. **§2 (6):** replace (6) with the property actually used: every odd squarefree `1<f|B` with constant tag sign is f_*, and `(f_*/q)=1` for every counted q. Alternatively, state the exact needed condition `∏_{q used}(f/q)=1`. The current text gives a weaker display and then overrides it.
3. **§0 Result:** "43 prime observations at a common eligible shift" should say "at any B∈Ω∖V, counting q with the f_* sign", and should name I(B).
4. **§2 donor lock:** say explicitly that "impossible by oddness" uses B odd (v odd), hence F(B), D_i and z odd. This dependence is currently implicit.
5. **Notation clashes:** D (modulus) vs D_i vs CHARGE's D; h (§2 integer) vs h=4g; U (=e^{.001J}) vs U_j; V (set) vs V₁, V′, V_j; c (pool fraction) vs c (gcd); J vs J′; two different primes both called r (launch r∈(L⁸,L¹⁶], opening r∈(L²⁰,2L²⁰]). Rename at least D_i→Δ_i and the opening prime.
6. **§4 (9):** say explicitly that the sum runs only over the f with constant nonzero tag sign. As displayed, it reads as the full harmonic sum.
7. **Review line:** record this review (`data/z133/xreview/REVIEW_PINCH_OPUS.md`).

Sharpest claims, rated: the constant cap 43 (correct, sufficient), the degree-16 opening without Artin (correct), and the f_* device (correct and necessary). The §6 honesty about sparsity (`log P≈.002λ`) and the absence of a third move are accurate.
