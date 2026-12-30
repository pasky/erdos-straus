# Hostile cross-lab review: z134 COMPANION (Opus 5.5, of Astra work)

Object: `notes/z134/COMPANION.md` at cfe8ded5f (the only file in `2585d112f..cfe8ded5f`; no scripts or data were shipped).
Reviewer: Claude Opus, side agent z134-rcompanion. Scratch: `mktemp -d`, single process, `ulimit -v 2000000`, every run < 45 s.

## Verdict: **ACCEPT-WITH-FIXES**

Every headline claim survives: the §1 identity, the Type II classification, the Type I classification below `k ≤ p^{2/3−ε}`, the
`P^{1/2+o(1)}` count in §4, the §5 infinite family, and the finite illustration. However, the last step of §3 (the
"A-branch") contains a **genuine logical gap**: the intermediate claims `d|A`, `d²|FA`, `V|b` and `4V|k−A` are **false** when
`(k,V)>1`. A replayable counterexample with p prime is given below. The conclusion (`A|p+V`, `4V|p+A`, an original hit) is still
true, and a short repair is given. No CLAIMED proof of ES. Nothing here touches the ES exceptional set, which the note's scope
already says.

Triage: I agree with **METHOD-CX**. One could argue for BARRIER-SCOPED, because §§2–4 are a structural classification of
retained solutions. Either way it is one FRONTIER §6 line and `STATUS delta: none` is correct.

## Required fixes (by location)

1. **§3, the paragraph after (7), "Thus d|A, d is odd, and d²|FA …", together with "d divides both numerator factors,
   V|b and 4V|k−A".** These steps need `(V,u)=1`, which is neither stated nor true in general. Counterexample (a Type I
   solution with p prime, retained, in the Pell branch with `Ms=jb`, `s∉{0,mb}`):
   `p=94321289` (prime, ≡1 mod 4), `k=58311=3²·11·19·31`, `V=36`, `F=6377`, `a=925`, `b=4`, `h=1496239`, `m=7`, `D=13474475`.
   This gives `s=144≠mb=28`, `j=M²/A`, `A=7`, `A(k−A)=4Fb²`, `(V,u)=9`, `d=(VA,u)=63∤A`, `d²∤FA`, `V∤b`, `4V∤k−A`.
   Even so, `A|p+V` and `4V|p+A` hold. Four more prime instances were found: (p,V,A,d) = (35021489,36,175,315),
   (969416621,144,19,171), (22291718353,900,47,423) and (31369043281673,6084,7,63).
   **Repair (checked by hand):** write `d=d_V d_A` with `d_V=(V,u)` and `d_A=(A,u)`, using `(V,A)=1`. Let ℓ divide `d_V`, with
   `e=v_ℓ(V)`; ℓ is odd. Then `(k,a)=(k,b)=1` force `v_ℓ(u)=v_ℓ(d_V)=e`. Next, `4F/d²=(k−A)/(V²A)` gives the exact identity
   `V²A(4Fa²+1)=k(u²+A(V−u))`. So `k|4Fa²+1` forces `v_ℓ(u²+A(V−u))≥2e`, hence `v_ℓ(u−V)≥2e`. Integrality of `k−A` gives
   `d_A²|FA` and `A|d_A²`, the latter by the note's own `(k,A)=1` argument. Then
   `p+A=4FVA(u−V)/d² = 4V·(FA/d_A²)·(u−V)/d_V²`, so `4V|p+A`. Also `p+V=u(u−A)/V`, with `A|d_A²`, `d_A|u` and `(A,V)=1`, gives
   `A|p+V`. Replace the paragraph with this, or add "if `(V,u)>1` …" as a separate case.
2. **§1, "multiplying pa+b by the unit 4Fb".** Justify `(k,Fb)=1`: a common prime would divide `t` or `k−V`, hence V and
   p², but `k<p`. One line.
3. **§3, (5), "r>0".** State why: `k|4Fa²+1` gives `V(4Fa²+1) ≥ Vk > k`. This positivity is used later in "`k≤Ma` by (5)".
4. **§4, "4Fb²≤P^{2/3+2ε+o(1)}" and the parameter count.** Say that both come from `Fb ≤ Fbr = C/4 ≪ Mp/k ≤ P^{1/3+ε+o(1)}`. As
   written, the bound looks unsupported in the large-k range, where the §3 size bounds are not available.
5. **§3, "Fb² ≤ k p^{o(1)} by (5)".** Spell it out: combine `4Fs²+M² ≥ k` (with `M²=o(k)`) and `|s| ≪ p^{o(1)}k/(Fb)`.
6. **Form.**
   * The §0 Result is a run-on with a misleading "Conversely". Split it into (i) the §5 existence statement and (ii) the
     §§2–4 classification.
   * The F1 table cell ("not by itself a contradiction") and the paragraph after it ("cannot work at an odd square p") read as
     contradictory. Say that the cell refers to the bare `k|1+4Fa²` constraint, and the paragraph to the full unit version.
   * Optional: the A-branch also yields `A|m²`, from `j=M²/A` and `(V,A)=1`, which would be worth recording.

## Line-by-line coverage (what I checked)

**§1.**
* The complementation equivalence holds because `V≡0 mod 4t`.
* `k<p` automatic: `4t∤2p`, and proper divisors are at most `(p+V)/2`. This only needs `V<p`.
* `Fb²|x² ⇒ Fb|x` for squarefree F holds by a parity-of-valuation argument.
* `k|p²+4Fb²` holds since `4Fb²=V(k−V)≡−V²`.
* Identity (2) checked symbolically and numerically.
* Retention identity `k(V(a+h)−b)=mD(Va+b)` (when `Vu=4Fb²`) re-derived by hand.
* `k|m(Va+b) ⟺ k|m(p−V)` via `4Fb(Va+b)=V(p−V+2k)`.
* lcm `=pxh` when `(a,b)=1`.
* F1 odd-square obstruction re-derived: Jacobi reciprocity with `k≡3 mod 4`, and `k≡7 mod 8` when `2|F`. F2–F4 not
  rechecked numerically.

**§2.**
* `p/4<x<p/2` in both types. The Type I bound `x≤(3p+1)/6` comes from `A≥(3p+1)/4`.
* Shape (3) and pairwise coprimality, hence lcm `=pxh`.
* (4) holds because `4x≡k−V mod D` with D odd.
* Type II: `mD=Chk−u−Ca` and `D|CVh−u−Ca` re-derived. The three asymptotic cases (both k and h large; k subpower; h subpower)
  are exhaustive under the subsequence device.
* The `a=Vh ⇒ h=1, p+V=(4FV−1)b, 4FV−1|m` step is exact.
* Brute force: all 334 Type II retained cases with `a=Vh` for `p<4500` (all `V=4t²<p`, all `m|p+V`) satisfy it.

**§3.**
* `k|4Fa²+1`, the integrality of r and s (equivalently (4)), and `kr=Ma+s`, `k|4Fs²+M²` all checked.
* (6), the `4Fs(Ms−jb)=jW−M³` identity and `b(4Fas+mu)=u(s+mVa)` all verified symbolically with sympy.
* `s=0 ⇒ a=1, b=V, k|m` and `s=mb ⇒ (1)`: hand-checked, and asserted on all retained Type I cases for `p<4500` (349,236 cases;
  682 with s=0 and 884 with s=mb, no assertion failure).
* The `b>Va` exclusion and the subpower-k exclusion are checked.
* **The 2/3 exponent is correct:** `|z| ≪ p^{o(1)}k²/p` and `|W| ≪ p^{o(1)}(1+k²/p)`. This is `o(√k)` exactly when
  `2α−1<α/2`, i.e. `α<2/3`, with margin `p^{−3ε/2}`. Then `F|s|≥√(Fs²)≫√k` forces `Ms=jb`.
* (7) holds: A is an integer by the monic quadratic. `A=V ⇔ s=mb`, so the "exceptional A=V" case is exactly the companion
  case (1). `(V,A)=1` is proved correctly.
* The step after that is the gap of Fix 1. With the repair, the conclusion holds. All 12 Pell-branch cases for `p<4500` have
  `(k,V)=1` and hit. A targeted constructive search found the `(k,V)>1` primes above, and all of them hit.

**§4.**
* Conic (8) verified symbolically from the r-formula.
* `C/M ≥ 4−O(P^{−1/3+2ε})`, hence `C≥4M`, is correct.
* `C=4M` gives `(p−k)²=Hk/M−4Fb²` with `p−k≤P^{1/2+o(1)}`, so `P^{1/2+o(1)}` primes. This is the dominant term.
* **Pell identity checked:** `LHS−RHS = −4CM(C−4M)·(conic 8)`. It holds on the conic, with `Δ=C(C−4M)>0`.
* Representation count: the divisor bound for square Δ, and for non-square Δ the ideals of norm |N| times `O(log P)` units
  (both embeddings in `[P^{−O(1)},P^{O(1)}]`). This is fine.
* Total: `P^{1/3+ε+o(1)}+P^{1/2+o(1)}`.

**§5.**
* All congruences hand-checked: `k≡2,2,1 mod 3,5,7`; `n≡15 mod 16`, so `p≡1 mod 32` and `p≡1 mod 840`.
* The class is reduced, since `(V,n)=1` and `τ∤n`.
* The exact valuations `v_2(x)=2`, `v_τ(x)=v_q(x)=v_l(x)=1` give `(a,b)=1` and `Fb|x`.
* `(T,Q)=1` checked.
* The miss argument is valid. Reducing mod τ only, `ed≢` both classes for small d because `l²∤ed`, so `d≫τ`. Brun–Titchmarsh
  with `Qd≤P^{1/2+o(1)}` and the sum `Σ1/φ(d)≪loglogP·logP/τ` give `o(1)` relative loss. Siegel–Walfisz applies, since
  `Q≈(logP)^{40}` is polylog. τ exists by PNT in APs (`τ≡3 mod 5`, `τ≡2 mod 7`).

**Finite illustration (replayed).**
* p is prime (sympy `isprime`, BPSW; no certificate).
* `x=Fab`, `kh=pa+b`, (2) holds exactly, `(a,b)=1`, lcm `=pxh`, and `p+V | lcm`.
* (1) holds with `m=1`.
* `p+V=17·79·3547·696107·897191`. Of its 32 divisors, none is `≡−1` or `≡−p mod 368`.
* **All six** auxiliary §5 congruences hold too (the note hedged on this needlessly), and `(T,Q)=1`.

## Not checked
* [ROUTE] §1 (that an original hit pays) and the [LEVEL] §1 parametrization beyond re-deriving (3).
* F2–F4 numerics (8/131, 8/241, 4545, 409/2521/3361).
* Comparisons with other lanes.
* Explicit constants in Brun–Titchmarsh and Siegel–Walfisz.
* A formal rendering of the "subsequence of log-exponents" device. It looks sound, but it is informal.
* No Lean.
