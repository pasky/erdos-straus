# Hostile cross-lab review: z134 FIBRE at `5cb0554ea`

Reviewer: Claude Opus (side agent z134-rfibre), reviewing Astra-authored research. The object is `git show 5cb0554ea:notes/z134/FIBRE.md`.
The diff `2585d112f..5cb0554ea` touches only that note: two commits, `523e83d29` (the base) and `5cb0554ea` (the λ range, incidence weighting,
§5 endpoint sizes and a new §6). There are no scripts or data in the lane. No work files were changed and nothing was merged or posted.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof and no major flaw. The fixes concern scope, labels and presentation. The
mathematics of §§1–5 checks out by hand, except for the imported analytic inputs, which are listed in §7. **Triage:** NULL (conditional sparse
join); §6's planted family is METHOD-CX. **STATUS delta:** none. A FRONTIER update is recommended in §6 below.

The single most important finding is scope, not correctness (R1 below). Both hypotheses of FIBRE, the donor and the terminal bank, **provably fail**
at all hard primes `p≤x` except a set of relative density `≪_A (log x)^{−A}`. This follows from an elementary Rankin bound. The note says only
"no universal occurrence claim" and "can cost only O(t log t) primes", which understates this.

## 1. What was checked, line by line

### §1: exit, quantifiers and the incidence formulation (new in `5cb0554ea`)
* **λ range.** `log Z = .00001J′ ≈ 10⁻⁹λ/log λ`. At `λ=10¹³ t log t` this is `10⁴ t·log t/(log t+log log t+30)`, which is `>9000t` once `log t ≳ 9(log log t+30)`, i.e. eventually. So `Z>L^9000` holds ✓. PINCH §5.1's requirements `λ⁴≤Z≤exp(.00001J)` and `λ≥10¹²t log t` hold ✓.
* **PINCH interface.** I checked it against PINCH §§1, 2 (ordinary launch), 4 and 5.1:
  * Ω is PINCH's Ω′ with `D=1`, odd v and `P_*=1` ✓.
  * `P′` is a product of J′ primes in `(λ²⁰,2λ²⁰]`, so `log P′∼.002λ` ✓.
  * `|Ω′|≍ρ|Ω|` with `ρ≍1/log Z` ✓.
  * The bound `∑I₀≫|Ω|J/λ≍|Ω|/log λ` is PINCH (3) on Ω′ ✓.
* **Multiplicity.** `I₀(B)≤I(B)` counts primes `q>YU/P′≥Y^.997` dividing `F(B)≤9p`, so it is `O(L/λ)` ✓. A deletion of size `o(|Ω|/L)` therefore kills `o(|Ω|/λ)` pairs, which is `o(1)` of `≫|Ω|/log λ` ✓. This makes the "all but o(1) of the incidence mass, no multiplicity cutoff" assertion correct. It is genuinely stronger than the `523e83d29` statement, which kept only the diffuse arrivals.
* **No case split needed.** The main assertion does not need PINCH's (A)/(B) dichotomy at all: launch pairs exist rel. PINCH §5.1, and `1−o(1)` of them extend. The sentences on "§3.1's diffuse case I(B)≤114" and "the opposite case" are commentary that uses PINCH §3.1. That section is not in the Label (fix F3).
* **Donor bookkeeping.** The basis uses `2+ω(v)=O(t/log t)` primes. The padding plus two blocks need `30λ+O(t)≤100λ` ✓. The basis can be taken first because it spans all donor vectors; −1 lies in the span by the sign hypothesis ✓. `8|A=4v`, so "unit square mod A" means `≡1 mod 8` plus quadratic residue at the odd primes, by Hensel ✓.
* **Level-2 algebra (1).**
  * `4x−p=v+Δy²` and `mk=py²+4Gv²` both hold.
  * Mod k the Type II congruence `k|p+4G(Δy)²` holds, using `Δy²≡−v`.
  * `gcd(Δy,Δv)=Δ`. The credit `GΔ` is divisible by B because `(B,4v)=1`: B's primes exceed Z, while v's primes are at most `X³<Z` ✓.
  * `k≡3 mod 4` because `m≡−1 mod 8` and `mk≡p mod 4` ✓.
* **Strictness.** `B>Y>Y^.81>y` and `y>Y^.79≫2X>b` ✓.

### §2: the full spectrum on Ω
* **Sizes.**
  * `N≥2^h/φ(A)>Y^5`, since `A≤4X³=Y^{o(1)}` on the whole λ range ✓.
  * `m>Y³` ✓.
  * `log m≤30λ·3000t+O(t²)=O(t³)` ✓.
* **Nonsquarefree B.**
  * For `z²≤Y/P′` the count is `R(2Y/(P′z²)+1)`, using `(z,P′)=1` (`z>Z>2λ²⁰`) ✓.
  * Summed over `z>Z` this is `≪|Ω|log Z/Z=o(|Ω|/L)` ✓.
  * The tail is `O(√(YP′))=Y^{.501}`, far below `|Ω|/L=Y^{.998+o(1)}/L` ✓.
* **All orders.**
  * The orthogonality identity holds, and W consists of units mod B ✓.
  * Every difference has `log|a−a′|=O(λt)=O(t³)`. Its divisors `B≤2Y` with all primes above Z number `≤(O(t³))^{O(log λ)}=exp(O(log²t))=Y^{o(1)}`, since `λ≫log²t` ✓.
  * Markov gives `|Ω|Y^{−.0005+o(1)}`. On the range `λ≥10¹³t log t` this is `o(|Ω|/L)`, since `L=e^t` ✓.
* **Order two (4).**
  * χ = Jacobi `(·/f)` with `f|B` squarefree and `f>1` ✓.
  * Weights: `#{B∈Ω: f|B}≤R(2Y/(P′f)+1)` ✓.
  * The ordered-dyad relaxation is legitimate: drop restrictions **before** expanding the square, and the tuple sum factorises into `∏ᵢ∑_{p∈dyad}` ✓.
  * Diagonal ≤ `1/N` per box ✓.
  * Off-diagonal: `aa′` is a nonsquare because distinct subsets of distinct primes give a nonempty symmetric difference ✓. Reciprocity plus Dirichlet GRH gives `O(√U(log U+t³)²)=O(√U t⁶)` ✓.
  * Box count `λ^{O(log t)}=Z^{o(1)}` (`log Z≍t` at the bottom of the range) ✓.
  * Prefactors: `RY/P′≍|Ω|log Z`, and the large-f range gives `2Y·(Y/P′)^{−.4}=Y^{.6008}≪|Ω|Z^{−.39}` ✓.
  * Markov at `Z^{−.1}` gives `|Ω|Z^{−.29}=o(|Ω|/L)` ✓.
* (5) follows from (3) because `Eχ(m)=χ(c₀)w₁(χ)w₂(χ)`, then Cauchy–Schwarz ✓.

### §3: variable square
* **Sizes.**
  * `U^j∈(Y^{.8}/U, Y^{.8}]` and `2^j=Y^{o(1)}`, so `Y^.79<y<Y^.81` ✓.
  * `jd≤t^{102}` ✓.
  * The distinctness and avoidance failure probability is `O(t^{204}log U/U + t^{104}log U/U)→0` ✓.
* **Characters.**
  * The orthogonality expansion is `(φ(A)φ(B))⁻¹∑_{ψ,χ}ψ̄(r)χ̄(−1)Eχ(m)·E_y[ψχ̄²(y)]` ✓. The principal pairs are exactly `χ²=1, ψ=1`, by coprimality of A and B ✓.
  * One prime draw has mean `≪U^{−1/2}log U log²(ABU)=t^{−5000+O(1)}` ✓.
  * Each block's empirical mean has expected modulus `≤|μ|+d^{−1/2}≤2t^{−50}` ✓.
  * Since `j(50log t−log 2)≥.004λ−O(λ/log t)`, the bound `(2t^{−50})^j≤Y^{−.0039}` holds eventually ✓.
  * The error total is `φ(A)Y^{.0025}Y^{−.0039}=Y^{−.0014+o(1)}`, and Markov over pools finishes ✓.
  * Then `m≡−r²≡−y² mod A` and `≡−y² mod B` give (1) by CRT ✓.
* **Existence.** It is an existence statement via the probabilistic method, at a **fixed** B ✓. This is legitimate: B is fixed before the pools.

### §4: one terminal subset for the pool
* The q are units mod `A₁=b²/g`: a common prime would divide `4pg` ✓.
* **Parity.** Even subsets per block plus one odd padding give an odd count. Since all q share a unit class of square one mod `4g`, `M≡Pq₀≡−1 mod 4g` ✓.
* **Prime budget.** `t^{102}·t^{251}·t^{110}=t^{463}` primes. This needs `exp((log t)^{1.15})≥t^{464}`, which holds only for `log t≥464^{6.7}≈10^{18}`. That is fine asymptotically; see the onset caveat in F6.
* **Subfibres.** A subfibre modulo `R₁/s` depends only on the other pool primes, so s is conditionally uniform ✓. This is the key design point and it is correct. `M₁≥2^{h₁−1}/(A₁R₁/s)>U³` ✓.
* **Image test.** Collision `≤1/M₁+O(t^{111}log U/U)`, Cauchy, then Markov give `O(t^{−134}log U)` ✓.
* **Character test.**
  * The exact-order-e characters at split s are the power-residue symbols at the `φ(e)` degree-one primes above s ✓.
  * The ratio has valuation ±1 at a prime `q>e` that is unramified in `ℚ(ζ_e)`. So the Kummer extension has degree e ✓.
  * Exponent bookkeeping: `√U e⁶t^{225}·log U/U`, summed over `e≤t^{250}`, gives `t^{1975−5000+o(1)}=O(t^{−3000})` ✓.
  * **I did not re-derive** the BACKBANK §10 (13) and KIT §7.2 Hecke bound itself, nor the `e³t^{111}` conductor estimate (see §7).
* **Union bound.** Per position the expected number of failing blocks is `O(t^{121})`, so Markov gives more than half failing with probability `O(t^{−130})`. Over `t^{102}` positions this is `o(1)` ✓.
* **Kneser.** I checked both cases:
  * Index `>t^{250}`: `∑(|C_iH|−|H|) ≥ (t^{251}/2)(U/t^{245}−2U/t^{250}) > 2U` ✓.
  * Index `ι∈[2,t^{250}]`: a faithful character of the cyclic `G/H` has kernel H and order `≤t^{250}`. It is nonconstant on every good block, so `|C_iH|≥2|H|` and `(K+1)|H|≤ι|H|` contradicts `K≥t^{251}/2` ✓.
* **Simultaneous targets.** Other blocks are constant mod s, so CRT gives simultaneous targets ✓. `M≡−1 mod R₁` then gives (2) for every y in the pool ✓.

### §5: minima and terminal choices
* **Level-2 lock.** I checked every step.
  * `Δy²` is odd, which excludes the zero dividend ✓.
  * V large: I is excluded by size, and II gives `Ec²u′²y²=Gv²`, which contradicts `ord_s(Gv²)≤1` ✓.
  * c large: the multiplier `EVy²` is applied to the **derived** congruences. That gives `EV²y⁴+4(Gv²)²u′²` for I and `EV²y²−Gv²u′²` for II, so `y|u′` ✓.
  * I first suspected a slip here (`EV²y⁴`). It is correct as written, though "derived congruences" would read better.
* **Level 3 (DIRECT §1 Type II row).**
  * `16H²≡1` and `b²/(4g)≡−p mod M` give integrality ✓.
  * `x₁=HI`, `(I,b)=1` ✓.
  * `d=H/g`, so credit is H and debt is b ✓.
  * `k₁≡3 mod 4` ✓.
  * The level is identical in shape to PINCH's ordinary-launch row, with M a product of many q. The CHARGE §3 (2) inequalities hold because `log M=O(t^{465})=o(L)` ✓.
* **Optional GRAFT endpoint.**
  * `4gB₀|e` follows from `16gB₀²|4H` ✓.
  * `d=e²/4g` is integral, `G₁=H/d` ✓.
  * The identities `Mk₁=p+4G₁u₁²=p+4HV₀`, `x₁=HF₁/M`, `dc²=V₀` and `c|z₁` all hold ✓.
  * The gcd is d because `(b,F₁)=1`, which uses p prime (implicit) ✓.
  * The maximality argument gives `(s₀,c)=1` ✓.
  * `t³≤log M≤t^{466}` ✓. The `523e83d29` text said `log M<t^{100}`, which was **wrong** given §4's `t^{464}` primes. `5cb0554ea` correctly fixed it.

### §6: constructed examples and remarks
* **Planted family.**
  * `b=5·2^i` gives `4|b`. `q≡7 mod 8` gives `Pq≡−1 mod 4`. `p≡−v mod q` gives `q|b²+4p`.
  * `4v=b²=25·4^i`. `−q≡1 mod 8` and `−q≡4` (a quadratic residue) mod 5, so −q is a unit square mod `4v` ✓.
  * The number of q is `exp((log t₀)^{1.2})≥100t²` eventually ✓.
  * GRH is used for a prime in a progression to modulus `exp(L^{o(1)})` inside `(N,2N]`. That modulus is beyond Siegel–Walfisz, so citing GRH is appropriate (an unconditional Linnik-in-dyad variant would also do) ✓.
  * Every product of the q is `≡1 mod 5`, while `−1≡−p≡4 mod 5`. So neither FUSE class mod b, nor GRAFT's `c=1` class mod `A₁`, is reachable from these primes ✓.
* **g′-averaging remark.** The counting checks: `≤2^{J′+1}` B per q′, since the modulus exceeds the interval length; the total is `Y^{.998+o(1)}` ✓. It is an Assessment, appropriately hedged.

## 2. Independent replays (all toy-scale, exact integers)

Scratch: `mktemp -d` → `/tmp/fibre_rev.7WASal`. One process, `ulimit -v 1000000`, `timeout 45`, `uv run --offline --no-project python`, each run under 45 s.

1. **Level-2 unrestricted minimum (FIBRE (1) shape)**, 12 cases.
   * Setup: hard `p≡1 (840)` just above `10¹⁵`; even `v<60`; squarefree `m|p+v` with `50≤m≤10⁶`; odd `y≤15` with `(y,4v)=1`, `20y²≤m` and `4v|m+y²`.
   * Asserted identities: `x=GΔv`, `mk=py²+4Gv²`, `k<p`, `k≡3 (4)`, the lift congruence and the gcd Δ.
   * Brute force: minimum over **all** `T∈{1,p}`, `C|x`, `d|x/C`, debt `z≤y` with `(dz,x/C)=d`.
   * Result: the minimum equals y in **12/12**, each time with a Type II minimizer of credit exactly `GΔ`.
2. **Level-2 with y sharing a prime with m** (the OPPOSITE §2 normalisation case), 4 cases: `(m,y)=(1463,7),(5567,19),(83759,39),(1455,15)`. Minimum = y and a minimizer credits `GΔ`, **4/4**.
3. **Level-3 row** `k₁=(p+4H²b²/g)/M`, 12 cases. Setup: `g∈{1,2}`, `4g|b`, odd squarefree `M|b²+4pg`, `M≡−1 (4g)`. Integrality, `x₁=HI`, `(I,b)=1` and `k₁≡3 (4)` asserted. Brute-force minimum = b with a Type II minimizer crediting a multiple of H, **12/12**.
4. **GRAFT-endpoint identities**: 251/251 random instances. Each has `b=4gB₀z₁`, `M≡−1 mod 16gB₀²`, p prime with `M|b²+4pg`. Checked: `4gB₀|e`, `Mk₁=p+4G₁u₁²`, `4x₁=p+k₁`, `c|z₁`, `dc²=V₀`, gcd = d and credit = H. A first version with composite p failed the gcd assertion. That is expected: `(c,F₁)=1` needs `p∤b`.
5. **§6 residue facts** for 50 primes `q≡7 (8)`, `1 (5)`: −q is a unit square mod 8 and mod 5 ✓.

These toys test identities and exact minima at small sizes. They do **not** test the asymptotic size conditions, the probabilistic §§2–4 arguments, or the analytic inputs.

## 3. Comparison with the `523e83d29` interface used by OPPOSITE

OPPOSITE exists only as an **uncommitted draft**: `notes/z134/OPPOSITE.md` in worktree 0003, 113 lines, mtime 2026-12-30 20:12, sha1 prefix `6589d347b637`. It contains **no textual reference** to FIBRE. Structurally, its §2 is FIBRE's level 2, with `V=v`, `D=Δ`, original `n=y²` and `c=V`.
* Its (8)–(9) and the last paragraph of §2 independently prove FIBRE §5's level-2 minimum. They also cover y sharing primes with m, which my replay 2 confirms.
* Its hypotheses hold in FIBRE's regime: `m≤p^{1/5−ε}` (`log m=O(t³)`), and V, y subpower.
* OPPOSITE §3's final paragraph says the negative-square donor is usable after choosing B only if both its sign **and** its congruence mod B are achieved. That is exactly what FIBRE §3 supplies.
* The cofactor theorem, with payment iff some `m′|m` is `≡−1 mod 4V`, confirms that FIBRE's level 2 cannot pay without such a divisor. FIBRE claims no such payment.

**Interface diff `523e83d29→5cb0554ea`.**
* Unchanged: (1), the level-2 algebra, §§3–4, and the first two paragraphs of §5.
* Changed: the §0 wording, the λ range, the incidence formulation and the `o(|Ω|/L)` deletions; the endpoint `log M` bound (corrected from `<t^{100}` to `≤t^{466}`) and the identity `Mk₁=p+4G₁u₁²`; and the new §6.

None of these changes touches OPPOSITE's hypotheses. If OPPOSITE or its reviewers quote FIBRE, they should quote the new range and the incidence-mass form, not "λ=t², diffuse arrivals".

## 4. Main critique (substance)

**R1. The hypotheses hold only on a density-zero set of p (required scope fix).** Let `y=(log x)^{3000}` (≥X³ for p≤x) and `K=⌈100λ⌉≥10¹⁵t log t`. Using `z^{ω_y(n)}=∑_{d|n, d|P(y)}(z−1)^{ω(d)}`, for any `z≥1`,

    #{(p,v): p≤x, v≤y, ω_y(p+v)≥K} ≤ y(x+y) z^{−K} exp((z−1)(log log y+1)).

Here `log log y=t+8.01`. Take `z=K/(t+9)`. The exponent is `≤3000t+K−K log(10¹⁵ log t)≤−3·10¹⁶ t log t`.

So outside `≪ x (log x)^{−3·10¹⁶ log log log x}` primes `p≤x`, **no donor exists at any allowed λ**. The hard primes number `≍x/log x`, so this is relative density `≪_A(log x)^{−A}`. The same Rankin bound over the prime window `(X^.9,64X)`, where `∑1/ℓ≈log(1/.9)`, applies to the terminal bank's `≥exp((log t)^{1.15})` primes: it fails outside `x·exp(1000t−c n log n)`.

This is intrinsic to the method, not to the parameter choice. The method needs about `30λ` donor primes with `λ≳t log t` (from `Z>L^{Ω(1)}` for the `o(|Ω|/L)` deletion), whereas the typical count is about `t`. The `5cb0554ea` move to the lower endpoint does not change this.

FIBRE never claims occurrence, so this is not an error. But §6's sentence "The donor requirement can cost only O(t log t) primes" reads as if the hypothesis were mild. It must instead say that the hypotheses are provably absent at almost all p, and that FIBRE is a statement about a thin set, like the §6 family.

The same Rankin bound shows that FUSE's rich-bank branch (`I_b≥n` on most of μ) is absent at almost all p. So the diffuse branch of the FUSE dichotomy is what holds at almost all p. This is a reviewer observation for the orchestrator (elementary, not separately reviewed). Check whether FUSE or GRAFT already record it.

**R2. Payment status.** The chain `D₁→B→y→b` ends at debt b (about `L^{1000}`), or at `c|z₁` on the optional switch. Neither payment class is supplied, and §6 shows that the displayed bank can refuse both. This is correctly scoped as NULL. Any WAVES or FRONTIER line must say "three whole moves, no payment, on a thin set of p".

**R3. What is genuinely new and correct.**
* The variable-square target pays the full character spectrum mod B: all orders by collision, order two by a GRH-Legendre second moment, and the high orders by the pool average. This is exactly the loss that FRONTIER line 1616 flags ("the bank exception losses above need not fit this progression modulus").
* The single terminal M serves the entire y-pool.
* The incidence-mass, cutoff-free formulation.

I found no gap in these arguments beyond the imported analytic estimates.

## 5. Required fixes, by location

* **F1 (§0 Scope and §6, first paragraph).** Replace "can cost only O(t log t) primes … no proof it holds at an arbitrary prescribed p" with an explicit statement. The donor (≥30λ, `λ≥10¹³t log t`, primes ≤X³ dividing `p+v`) and the bank (≥`exp((log t)^{1.15})` primes in `(X^.9,64X)`) are each **absent** outside a set of hard primes of relative density `≪_A(log x)^{−A}`, by Rankin (R1). Label that statement PROVED (elementary).
* **F2 (§0 Result).** Add "at primes p admitting the donor and bank (a density-zero set, §6)" so that the Result cannot be read as a statement about generic p.
* **F3 (§0 Label).** Add PINCH §3.1, or §3, for the §1 dichotomy remarks, or mark them as commentary outside the result. Add DIRECT §1 for the Type II row of §5. Note that the §5 gcd steps use that p is prime (`(b,F₁)=1`).
* **F4 (§5 optional endpoint).** "(4) of §3" is ambiguous with FIBRE's own (4). Write "GRAFT §3 (4)". State explicitly that `I_b≥t^{465}` must hold **after** GRAFT's absolute μ-exception, as was done for the sign.
* **F5 (notation).** U is overloaded: PINCH's `U=exp(.001J)` in (1); FIBRE's `t^{10000}` in §§3–4; the dyad variable in the proof of (4). A appears as 4v, and PINCH and OPPOSITE use A differently. G is both the coefficient and the prime G in §6. R is `2^{J′}` and also R₁. Rename at least FIBRE's U. In §5 say "multiplying the derived congruences by EVy²".
* **F6 (§4, optional).** Note that the `t^{464}≤n` requirement needs `log t≳10^{18}`. This is within "no effective onset", but it is worth stating, since PINCH already requires `λ≥10¹²t log t`.
* **F7 (Review line).** Update the Review line to cite this review. No re-audit of later edits.

## 6. Proposed export handling

Use a WAVES line only, at most 2 lines, NULL: "FIBRE (CONDITIONAL; Dirichlet GRH, BACKBANK/KIT Hecke, Kneser): on PINCH's rough union, `1−o(1)` of the actual launch incidence takes two more whole moves given a sign-capable donor and a terminal bank. Both inputs are absent at almost all p (Rankin). No payment; §6 plants both with no FUSE payment."

FRONTIER line 1616 ("Find two further moves from one of them…") should be rewritten in place. FIBRE supplies them conditionally on the donor plus the bank, so the open input becomes "a donor and bank at a prescribed p", which is impossible at almost all p. Put the §6 METHOD-CX case in FRONTIER §6, merged with the existing FUSE/GRAFT "bank need not pay" line.

## 7. Coverage and what was NOT checked

* **Checked by hand:** all of §§0–6 at the level detailed in §1, including every exponent and deletion, and the Kneser and Markov steps.
* **Replayed:** the toy integer checks in §2.
* **Compared:** OPPOSITE (uncommitted draft) and the `523e83d29` diff.
* **Not checked:**
  * The BACKBANK §10 (13) and KIT §7.2 uniform Hecke explicit-formula bound, and the precise Kummer conductor `e³t^{111}`. I checked only that the exponents close.
  * GRAFT §3 (4), and FUSE's tag selection and μ exception.
  * CHARGE §3's proof (used as stated, plus toy minima).
  * PINCH §5.1's sieve and Erdős–Turán counts (relied on PINCH's three reviews).
  * GRH and ERH estimates as black boxes, and the Lean reports.
  * Any numerical test of §§2–4 (none is feasible at meaningful sizes).
  * A priority check.
* The Rankin observation R1 is mine and has not been reviewed independently. A second reader should confirm it before it reaches a master file.
