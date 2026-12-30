# Hostile cross-lab review: z133 COST (Opus 5.5)

Target: `notes/z133/COST.md` at `e883bdcd8` (diff `64dabdfcc..e883bdcd8`: the note only; no lane scripts or data).
Context read: `notes/z131/SCALE.md` §§0–6 and `notes/z132/GLN.md` §§0–3 at `64dabdfcc`. Reviewer: Claude Opus 5.5 (the author is Astra, so this is cross-lab). Date 2026-12-30 UTC.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor wording, scope and clarity edits. I found no error in the deductions of §§1, 3–5 conditional on (CM), and no CLAIMED proof. Triage **NULL** (agree), STATUS delta none (agree).

## 1. What was checked and how

| item | method | result |
|---|---|---|
| (1) `p+4Ab²=(4A−1)k`, `x=qA`, `k≡3 mod 8`, `k<p` | hand + toy | ✓ (all toy cases) |
| displayed II lift `G=A/r²`, `u=rb`: gcd `r²`, credit A, debt `b/r` | hand + toy (asserted on every case) | ✓ |
| signature reduction (§5): I ⇒ `(G/f)=1`, II ⇒ `(G/f)=−1`; `(A/f)=−1`; `G=1`, `G=qg` impossible | hand | ✓ |
| (7) ⇒ squarefree coefficients only `g` (II), `q` (I) | hand; toy with F replaced by all `f|k`, `f≡1 (4)`, `(p/f)=−1`, on the b where (7) held | ✓ 8/8 |
| squarefree reduction does not raise debt: `a(u,x/G) | (au,x/g′)` | hand | ✓ |
| II minimum within squareclass g equals `b/r` unless the Pell parameter `j≠0` | toy | 59/62 equal; all 3 exceptions have `j≠0` (as §5 predicts; toy q is not polylog so j is not small) |
| r>1 cases (needs `l²|N`, `l|B`) | targeted toy (12 cases, `p≈10⁷`, `l∈{5,7,…}`) | II min in class g = `b/r` 12/12 |
| Type I min within squareclass q equals (2) (exactness of (2) incl. `(z,A/d)=1` ⇔ `gcd(dz,A)=d`) | hand + toy | ✓ 74/74 |
| (8) `k | p²z²+4qv²` from (2) with `v=A/d` | hand + toy | ✓ all cases |
| I lower bound `>p^{1/8−ε}`: Pell branch `u≤p^{.75−ε/2}` and (8) branch | hand (exponents) | ✓ `p^{.5−ε}`, `p^{.5−3ε/2}` |
| II Pell deletion: `|j|≤d²+λ²`, `λ²+j>0`, count `p^{5η+o(1)}` | hand | ✓ |
| `λ>p^η` deletion; `ρ(λ²)≤2^{ω(λ)}(λ,N)` (note's `4^ω` is also valid); `λ>p^.4` via `m=qg≤p^.2` | hand | ✓ |
| §3 q supply (`l₀∥N`, `N≡1 (4)`, `N≡2 (3)`, `−N` split at 3 and q), triple count `φ(M₀q)t(q−1)`, density `≍1/(M₀t)`, (5) exponent `L^{−70}√p/M₀=X L^{−10}/M₀`, mass Jacobian | hand | ✓ |
| (6), the absolute `C₀` and the `l₀` deletion `(X/M₀)L^{C₀/2−K/2}` | hand | ✓ (K>C₀+100 is ample) |
| F-bank independence: any character combination containing `χ_{−N}` has `l₀` in its conductor, and h is prime to `l₀`; otherwise h's squarefree part brings primes absent from p, q, 4 | hand | ✓ (this is exactly why `l₀` is needed, as the note says) |
| small divisors: Hölder with `∑ρ^{3/2}/h≤exp(O(√L+w))` against `L2^{−L^.6}` (`.6>.5`); the `+ρ(h)` CRT remainder absorbed since `h≤X/M₀` | hand | ✓ |
| balanced divisors: content y (odd, `y|B`, `y²|N`, `(y,M₀)=1`, `N′≡1 (4)`), heights in `[√q, L⁶⁰M₀]`, real range `≤M₀`, mass `O(X/√p)`, `2φ(M₀)2^{−n}` triples, main `(X/M₀)2^{−n}L^{O(1)}` | hand | ✓ |
| §5 k₂ part: P enlarged to `L^.75` primes so the `L^.70`-prime test beats the `exp(O(wL^.65))` loss from F | hand | ✓ consistent |
| §2 ledger (4) and `(2β+3)α<δ`, `α<1/12` at `δ=1/4`, `β=0` | hand | arithmetic ✓; wording fix F1 |
| GLN usage | compared with GLN §3 | faithful: Assessment, not adopted |

Toy replays (reviewer-side only, scratch `mktemp -d`, Python with sympy via `uv`, `ulimit -v 3e6`, <5 min in total): hard primes `p≡1,121,169,289,361,529 mod 840` near `10⁶` (8 primes) and `10⁷` (r>1 search). The q were prime with `q≡4−p mod 16`, `q≡1 mod 3`, `(q/p)=−1` (not polylog), B even with `q∥B²+N`, `b²+q<p`. For every divisor G of x and every `d|x/G` I computed the exact least `z` with `k|T+4Gd²z²`, `(z,x/(Gd))=1` using `sqrt_mod` over all roots (exact, since every relevant minimum is `<k`).

**Not checked:** (CM) itself (the period, conductor and spectral argument of SCALE §2) or its extension to translated strips and subpower norms beyond the interface argument in §2 below; the GRH prime-supply constants; the existence of the P and F banks at real scale (impossible at toy scale); asymptotic deletion constants numerically; the SCALE opening guard beyond rereading; priority and literature.

## 2. Analytic interface (CM)

* **Translated strips.** The note's argument is right but its phrasing is misleading. Reducing a translated strip to the base strip by `z↦z+n` replaces B by `B−nH`, which **does** change the residue triple mod M. The correct point, which the note also gives, is that the translated strip can be periodized directly. Its Γ-translates are pairwise disjoint (`c≠0` sends height ≥2 to height ≤1/2, and integer shifts of a width-≤1/2 strip are disjoint), so the packet sum counts exactly the forms and the Sobolev norms are one-copy norms. I accept the extension as a hypothesis at the same level as SCALE (1). (F3)
* **Subpower J and norms.** `J≈M₀²=exp(O(wL^.75))`. SCALE (2) has an absolute exponent C on J, so `J^C=p^{o(1)}`, and any fixed `δ>0` works. All applications have `α=0`, as stated.
* **Ledger.** The bound (4) and the relative cost `J^{β+3/2}` follow from the stated crude count `J^{2+o(1)}(2+R)³`. The word "only" in "gives a sufficient exponent margin only for `(2β+3)α<δ`" overstates. The Weyl law on `Γ₀(J)` gives `≍I_J R²` cusp forms, and with that count the same bookkeeping yields `(2β+2)α<δ`, i.e. `α<1/8` at `β=0`, `δ=1/4`. The ledger is labelled a budget and no application uses it, so this is cosmetic. (F1)
* **GLN.** The note represents GLN §3 (hypothetical `D₀^{−1/4+ε}` under uniform Lindelöf) correctly and does not adopt it. It also answers GLN §3's go/no-go test: the new residue constraint (the F bank) has subpower density, so an improved exponent buys nothing here. That is worth one explicit sentence. (F5)

## 3. Substance: points stressed

1. **The middle guard is correct where it matters.** (7) is exactly what is needed. With it, every II coefficient is in the squareclass g and every I coefficient in the squareclass q, and the reduction lemma makes the minima over squarefree coefficients the unrestricted minima. The toy runs confirm the logic wherever (7) happens to hold.
2. **The II minimum is b/r, not b.** This is consistent with SCALE §4, whose b is the minimum over coefficients **divisible by A**. When `r>1` the II optimum sits at `A/r²`, which is not divisible by A. The note handles k₂ honestly ("we do not infer a drop from b/r when r>1"). **Suggestion (non-blocking, likely easy):** force `r=1` on almost all b. Since `r²|N`, choose q in §3 so that `l²∤N` for all primes `l≤L^{2K}`. Brun–Titchmarsh bounds the excluded q by `≪Q/(L^{2K}logQ)`, and the GRH main term `L^{6K}` survives. Then b with `r>1` need `l|B` for some `l>L^{2K}` with `l²|N`, a proportion `≪L^{1−2K}`, deletable via (6). On the survivors the II minimum is exactly b and SCALE's k₂ debt `c<b` is a strict drop below the exact Type II middle minimum. Type I (2) stays the only open piece.
3. **The I lock.** The `p^{1/8−ε}` bound and the description of what remains (`u>p^{.75−ε/2}` with too many `(z,v)` pairs in (8)) are correct. Neither Pell branch extends to `z≈b/r`: with z up to `p^{1/2}` the pairs number about `p^{1.25}`. The §6 statement is accurately scoped.
4. **No hidden circularity in K.** `C₀` comes from divisor-weighted Euler products with `ρ(l^a)≤4l^{⌊a/2⌋}` and is independent of K and q. K enters only through `l₀≥L^K` and `q≈L^{8K}`, and every use of q is polylog.
5. **"If U>X" branch.** It is vacuous, because `√A≤√(p/q)<X` once `q>L^{120}` (K>100). This is harmless, but it can be noted. (F6)

## 4. Form, labels, scope

* Label CONDITIONAL on (CM) + GRH + SCALE §§3–5: appropriate. Scope is honest: no unrestricted lock, no arrival, no ES statement.
* **Scope wording (F2).** §0 and §1 say "SCALE's middle level". The construction is a **modified** SCALE: `q≍L^{8K}` (not `L^{14}`), an `l₀` prescription, P with `L^.75` primes (not `w³`), F replacing the single f, and B fixed mod `M₀` with q²-lifts. §5 re-derives the opening and k₂ moves for these parameters. Say "the middle level of the modified SCALE construction of §3".
* **Modulus (F3).** §3 writes `M=M₀qt`, which silently contains `q²` because `q|M₀`. Write `M=9PFq²t` explicitly.
* **Name collision (F4).** `notes/z123/COST.md` exists and is cited in FRONTIER/WAVES as "COST". Any export pointer must be path-qualified (`z133/COST`).
* **Review line.** Update it to cite this review. Triage NULL is right. At most a WAVES line, with an optional FRONTIER §7 refinement: "remaining middle lock = Type I (2) below b/r".

## 5. Required fixes (by location)

* **F1 §2 Ledger:** replace "only for `(2β+3)α<δ`" with "with this crude count, for `(2β+3)α<δ`". Optionally add that the Weyl law improves this to `(2β+2)α<δ`.
* **F2 §0 Result/Scope, §1 opening:** "SCALE's middle level" → "the middle level of the modified SCALE construction (§3)".
* **F3 §2 (CM) and §3:** rephrase "translations do not require a change of residues" as "periodize the translated strip directly (reducing to the base strip would change B mod M by multiples of H)". Write `M=9PFq²t`.
* **F4 export:** path-qualify `z133/COST` (collision with `z123/COST`).
* **F5 §2 or §6:** one sentence recording the GLN go/no-go outcome (the new constraint is subpower, so an exponent change buys nothing here).
* **F6 §4 (optional):** note that the `U>X` branch is vacuous. **Optional §3 add-on:** force `r=1` as in §3 item 2 above.
* **Review line:** cite this file.
