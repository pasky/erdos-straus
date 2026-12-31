# Hostile review: z135 ORBITAL (`notes/z135/ORBITAL.md` at 169125c80)

Reviewer: Opus 5.5 (Claude). The work is Astra's, so this is a cross-lab review. Reviewed: `git show 169125c80:notes/z135/ORBITAL.md`, all 205 lines (the diff f5a0ead89..169125c80 touches only this note: no scripts and no data). Commits 189688fc7 (§§0–6, 8) and 169125c80 (§7 and the §0 extension).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor wording and scoping fixes. I found no mathematical error in §§1–7. No CLAIMED proof, and no ES consequence. Triage BARRIER-SCOPED / METHOD-CX is confirmed. STATUS delta: none.

## 1. Coverage

**Checked line by line by hand:**
* §1: the slot residuals, the reciprocity sign facts for X, C and Y, the two-cycle identity `p=txy−x−y` and `χ(ty−1)=χ(xy)`, the ball containing `1..j+1`, and `d≤[−p]_ℓ`.
* §§2–6: everything.
* §7: everything, including the split algebra, the B-monotonicity, the `D>2(z+1)` no-split claim, the last-split count, the admissibility at ℓ, `R_i` and U, the `c_i` digit variation and the `Y_x=GQ` exclusion.
* §8: the table.

**Not checked:**
* DEDEKIND_ES §4 and Cor. 4.6 (the mixed two-cycle decoder cited in §1).
* The z122 WILD §6 original, beyond what the note restates.
* Priority, and the comparisons with LOWER_TAIL_ASTRA, JUGULAR, SUMPROD_EXPAND and FORCE.
* A numerical instantiation of the conditional construction. This is infeasible: `R_1>100z⁷` and there are hundreds of simultaneous prime forms.
* Lean.

**Replays.** Each ran as one process under `ulimit -v ≤3 GB` and `timeout ≤45 s`, in a `mktemp -d` scratch directory. The scripts are not committed; each is described enough to rewrite.
* **R1 (§4 exponent box).** I took all 14 admissible pairs `W≡3 (4)`, `W` and `z=4W−1` both prime, with `W<700` (z = 11, 43, 283, 331, 523, 907, …). For each I computed g and λ with `λ^g=W`, and M, and checked:
  * g is even and `g≤2M+1`;
  * the divisor exponents of `WRP` are exactly N/2 residues;
  * the ratio set is exactly the units except −1;
  * `Wλ^i≠−1` for `1≤i≤M`;
  * `4λ^i≠−1` (that is, `D≢−1`) for `0≤i≤M`.

  All passed, for example z=11 (g=2, M=1) and z=43 (g=6, M=7).
* **R2 (§3).** ρ = 1.7286472…, so `1/(1+ρ)=0.36648`. `F(T)≤T^ρ` holds for integers `T<1500`, with maximal ratio 1 at T=1.
* **R3 (identities).** sympy confirms the §6 identity (6) and the Pell-form identity `As(nx−2a)²=Δx²+Bx−A`, both with difference 0. The §7 split algebra was run on about 20k random `(a,b,c,f)` with `(A,D)=1`. It confirmed `s,t∈ℤ` and `st=h+1`, and for every `d|h+1` and both factors, `B′≤B` and `primes(D′)⊂primes(D·(h+1))`.
* **R4 (§7.1 formal tree, BFS by minimum depth, z=11, 43, 59).** I enumerated reduced formulas `(A,B,D)` under the note's arrow rules, with and without inverse arrows, and with the direct out-arrows of constant z omitted.

  | z | direct-only formulas | with inverse arrows | splits |
  |---:|---:|---:|---:|
  | 11 | 111 | 126 | 2 |
  | 43 | 2766 | 3055 | 15 |
  | 59 | 6071 | 6620 | 19 |

  For comparison, `z^{1+ρ}` is 694, 28647 and 67912. In all three cases there were zero violations of the following:
  * `B≤z+1`;
  * `(A,D)=1` and integral h;
  * nonconstant height ≤ depth, and constant height ≤ depth+1;
  * constant z first reached at depth z−1;
  * split parents have `D≤2(z+1)` (maximum 45 at z=43, 63 at z=59);
  * no regular direct or inverse polynomial vanishes at `p=−z`.
* **R5 (§8 table).** All four rows were checked by hand and in a script: every arrow divisibility and every `u+v≡0`, `v|budget`.

## 2. Main deductions: confirmed points and the stress tests that failed to break them

1. **§1.**
   * The three budgets are pX, pC and Y.
   * The reciprocity signs are right: `(r/x)=χ(r)` for `r|p+x` and for `r|px+1`, and `(r/x)=+1` for `r|x+1`.
   * The predecessor `[−p]_m<m` gives `{1..j+1}⊂B_j`. Hence `d≤[−p]_ℓ`. In the construction (4) forces `[−p]_ℓ>z`, because `ℓ∤p+b` for b ≤ z+1, so (2) is consistent with `d=z`.
2. **§3 count.**
   * Steps from height ≥2 contract by at least 3/4, so `∏(1+1/h)` is bounded.
   * The reversal `h=ah′−1` makes `(H, a-string)` determine b.
   * The bound `F(T)≤T^ρ` is correct, including the `T²/(T+1)` step, which uses `ρ−1<1`.
   * Each condition in (4) costs at most one digit because `1≤B≤z+1<ℓ`.
3. **§4 arithmetic.**
   * g is even (4 is a square), `g=o(z)`, and M is integral because `z≡3 (4)`.
   * `X_z=WRP` with exponents `[−M,M+g]`, of length exactly N/2. The difference set is `[−(N/2−1),N/2−1]`, so only `λ^{N/2}=−1` is missed (R1).
   * `χ(R_i)=−1` and `P≡1 (4)`.
   * The planted ★ is `(u,B,C)=(v,j,t)` on the c=1 Type II line (FRONTIER §2.1). I checked that it does not correspond to any slot in `B_z`:
     * as a direct slot it would sit at `x=v+j`, whose denominator is U, so x is not regular and not in (5);
     * as a static slot it would sit at `x=U` or `x=4jt−1`, neither of which is in the ball;
     * as an inverse slot it is impossible by size.

     So there is no internal tension.
   * Admissibility at ℓ, `R_i`, U and the small primes was verified item by item. This includes the case `R_i|b` and the hierarchical residue `b₀<R_i/(2z)`. The proportionality and duplicate issues are harmless: all forms except P take the value 1 at `p=1`, and P cannot be proportional to any other form, since `B=z(A+D)` is impossible for a nonconstant entry because `h>z`.
4. **§5.**
   * Children of regular nodes are exactly the constant resets and steps (3). The height grows only by the maximal reset, so the constant z is reached only along `1→…→z` at depth z−1.
   * Regular nodes are positive. This kills the direct and static slots there, and item 3 kills the inverse slot at the constants.
   * **Constant children `Wr`:** `z∤C` (exponent `g+i∈[g+1,g+M]`, below N/2). The `4e` multiplication gives a nonzero odd or `1+even` quantity of size at most `1+4(1+z²)²z²<R_1≤x`. Correct.
   * **Moving children `WrP`, direct and static:** J lies on finitely many lines with nonintegral `c∈{z/4,−1/4,−z²/4,z/4,−1/4,1/(4z)}`. The resultant `δ=tβ−αc` is forced to 0 by `J|Z²` and `J→∞`. Then `κ=−(−z)^e`, and `κ∈(0,1]` forces `κ=1/z`, which forces `D≡−1 (z)`, and that is excluded (R1). Correct. The compressed sentence "determinant … square divisible by an unbounded integer" is the resultant argument.
5. **§6.**
   * (6) and the Pell form check out (R3).
   * In the vanishing-coefficient case, `f<B/A≤z+1`, and `f≡3 (4)` is a small constant in the ball whose direct slot was already excluded. This is a genuine use of the whole-ball testing, and it is correct, because the inverse solution at x literally contains the denominator `X_f=san`.
   * In the nonvanishing case, `x≪a²` and `sn≪√T`. The cases `Δ<0`, `Δ=0` and `Δ>0` are handled correctly. The divisor and unit count gives `T^{o(1)}`, with `K≪T`.
   * The deletion of `T^{1/2+o(1)}` primes against the `≫T/(log T)^K` supply is why the *quantitative* hypothesis is needed. The label says so correctly.
6. **§7 extension, the focus of this review. Correct.**
   * Reducibility gives `(up+D)(vp+D)=D(Ap²+Bp+D)`, and the normalised factors multiply to h+1.
   * Write `u=af`, `D=bf`, `v=bc`, `A=ac`. Then `b|f+c`, `f|a+b`, and `h+1=st`.
   * We have `d/L|t`, because `d/(d,s)|t` and `(d,s)|L`. This gives `B′≤bt=f+c≤B`. The other factor is symmetric, giving `B′≤sf=a+b≤B`.
   * The no-split claim for `D>2(z+1)` holds: then h=1, `A>D/2` and `B²<4AD`. So split tails have residues `D/(u+D)` with `u+D≤3z+3<ℓ`, and those tails are positive.
   * The bound nonconstant height ≤ depth survives inverse arrows (R4). The inverse step from a constant lands at height 1, and split children have height `d≤h+1`.
   * **Last-split count.** I verified each inequality:
     * `ac<bf`, then `a<b`, then `c/f∈[h/3,h]`;
     * `f<2b`, `b≤4c`, `b≪√z`, `H<3b/a`, `bfH≤3bc≤3(z+1)`;
     * the box count `(L/H)·F·(L/F)·(FH/L)=LF≪z/H`;
     * the suffix count `O(zH^ρ)`.

     The total is `z^{2+(ρ−1)/2+o(1)}≈z^{2.364}`, which is `o(z^{2.729})`. The "all split parents, not just reachable ones" device does avoid the history problem.
   * **§7.2.** At ℓ the zeros are excluded. At `R_i`, `Az²−Bz+D=0` would force `A=1`, `D=z`, `B=z+1`, which makes h nonintegral. For the moving-child quadratic, `G=(W+S)/4` is integral and its value at p=1 is `1/S`. The discriminant is negative, or for S=1 strictly between `(z−1)²` and `z²` once `z≥9`. The `c_i` variation costs at most `2^{M−1}+1` digits, so `R_i>2^M+2` suffices, and P keeps valuation one.
   * **§7.3.** From `4GQ≡1 (x)`, any pair reduces to a fixed nonzero quantity of size at most `G+4G²<x`.
   * The §7 label is right. It uses qualitative Schinzel H (degree ≤2). The quantitative hypothesis is needed only for the pair (W, z), to place z in every dyadic ℓ-range. §6 is not used.

## 3. Required fixes (all minor)

| # | location | fix |
|---|---|---|
| F1 | §2 last bullet, §4 "force ★" | ★ is used without a definition. Add: "★ = the c=1 Type II line `p=4uBC−u−B` (FRONTIER §2.1); here `(u,B,C)=(v,j,t)`." |
| F2 | §0 Result, §2 | Depth sharpness. `z≍ℓ^{1/(1+ρ)}` (exponent ≈0.366) is an *achievability* bound and comes from the ℓ-digit budget against `O(z^{1+ρ})` formal entries. The only general upper bound is (2), `d<ℓ`. Say explicitly: "not claimed optimal; whether d can reach `ℓ^{1−o(1)}` is open". Without this, "≍" can be read as the true order of the first sign-change depth. |
| F3 | §0 Result "divisor ratios miss only −1" | Scope it as "the divisor ratios of `X_z` (equivalently `pX_z`)". The inverse budget `Y_z=WQ′` at the same parent has only four divisors. |
| F4 | §7.1 "every D has prime factors ≤ z+1" | The overcounted formal list starts at constant z+1, so a direct step can use `a=z+2` when z+2 is prime. Either say "≤ z+2 (<ℓ)" or drop the constant z+1 as a start. The constant z+1 is reached only from z, at depth z, and has no out-arrows in the ball. Harmless either way. |
| F5 | §7.2 "No R_i divides W+S" | Add the trivial case `R_i|S`, where `W+S≡W`. |
| F6 | §5 "determinant … square divisible by an unbounded integer" | Spell out the resultant: `δ=tβ−αc`, and `J|Z²` gives `J|δ²` up to bounded denominators, so `δ=0`. One sentence. |
| F7 | §0 Review | Point to this file. |

These are optional; none is required for correctness:
* Under Schinzel H, the §7 inverse factorisation also makes §6 unnecessary for the original-arrow statement. One clause would record this.
* The §1 two-cycle decoder rests on DEDEKIND_ES §4, which this review did not recheck.

## 4. Triage and export

* **BARRIER-SCOPED / METHOD-CX.** This is the same root cause as the existing FRONTIER §6 lines. Rooted, ball-local slot tests are defeated by prime-tuple and Dickson planting (z122 WILD, z121 REM, z126 WILD3, z132 FORCE; "Rooted constructions and bounded windows die under Dickson"). **Merge** it into that line as one clause: "(z135 ORBITAL, CONDITIONAL on HL/Schinzel H) even the whole ball through the first sign change from 1, at depth `≍ℓ^{1/(1+ρ)}`, with inverse arrows too, can miss all three slots while the parent's ratios miss only −1."
* No STATUS row.
* The scope in the note is accurate: there is no claim about other roots, later layers, unrooted forcing or any prescribed p.
