# Hostile cross-lab review — `notes/z136/WRAP.md` at `95626ddb2`

Reviewer: Claude Opus (cross-lab, on Astra-authored work). Scope: form and substance of the note, §§0–6.
The commit `fe0055107..95626ddb2` adds only `notes/z136/WRAP.md`. There are no scripts or data to replay, so all checks
below are hand derivations plus small independent scripts of my own (sympy, one process, <45 s, <2 GB, scratch
`mktemp -d`).

**Verdict: ACCEPT-WITH-FIXES** (form and scope fixes only; I found no mathematical error in the proof of (2)).
**Triage:** BARRIER-SCOPED, as the note proposes (a no-go for RECUR's projected wrap; it says nothing about ES).
**STATUS delta:** none (agree). One FRONTIER §6 line at most, merged with the RECUR/LAST wrap line.
No CLAIMED proof. No major flaw.

## Coverage (exact)

* **Hand-checked line by line:** every identity in the "Actual exit" paragraph and in (1), (3)–(7), and (9). Every
  nonvanishing claim used for a "divisor-many" step (14 of them). Both exclusions of §2. Every case split in §§3–5, and
  that the splits are exhaustive. Every cost exponent against the target "save > 2β per B". The Application parameter
  match against RECUR §§1,4 as stated. The E=1 Rankin remark. The orientation bound (≪η log³X). The §6 family.
* **Replayed by script** (my own, not the author's):
  * sympy: the Type II and Type I identities (3) and (4), including `rk=p+4Ga²`, `rb=pc+a`, `kr=4Ga²+1`,
    `k′r=4Gb²+1` and `kk′=p²+4Gc²`; `d·e=(k−V)a+c` for (7); `d w₀=aV²+c(k−V)` for (6); and the key elimination
    `c w₀(4Ga²+1)=j a² k+(Va−c)(n(Va+c)−aj)`. All exact.
  * The spacing integer `[4G(av−bu)²+(u−v)²]/(uv)`: 20 000 random `(G,a,b,u|4Ga²+1,v|4Gb²+1)`, always a positive
    integer.
  * Completeness of the parametrisation (3)+(4) against brute-force solutions of 4/p for p ∈ {17, 41, 73, 89, 97, 113}:
    the solution sets are equal.
  * §6 for i=0,1,2: actual primes `p≡−16u² (s)`, `p≡1 (840)`, chosen ≥10³s. Verified `256|s+1`, `E≡1 (256)`,
    `a₀<s`, `a₀∤C²`, `T=4u²|C²`, `T=a₀+4s`, `(E,uv)=(s,840u)=1`, integrality of `D` and `m`, `R<p`,
    `x=m(s+E)/4`, the Type II solution with `4Gab−p=D` and static label `4Gac−1=s`.
* **Not checked:** RECUR's own theorem (GRH-conditional, cross-review still owed) and its parameter ranges beyond reading
  them; [LAST], [SQUARE] and VEER; the literature and priority; the Rankin and Mertens constants beyond the exponent
  level. No numerical test of the asymptotic counts, since at feasible X it would be meaningless.

## §0 / header

* The §0 claims match §1. Label "PROVED rel. elementary divisor estimates (+Mertens for the E=1 remark, Dirichlet for §6)"
  is right. §6 needs only Dirichlet; "PNT in fixed progressions" is unnecessary but harmless.
* **Fix H1 (scope).** "Power-sized" should state the size: the loss is `X^β` with `β=min(ρ,1/4−δ)/100 ≤ 1/400`. A
  reader of the Result line should see that this is a tiny power.
* **Fix H2 (clarity).** The sentence "Other wraps with a different direct label and the original small static label s
  are not all covered by that obstruction; see §1" reads as if it contradicts §1, which covers *every* label. Say this
  instead: (2) excludes only labels that keep at least `D/X^β` of D; wraps whose labels lose more than `X^β` of D are
  not addressed.
* F1 checked: every prime ℓ|C has `(ℓ/s)=+1` (odd ℓ by reciprocity with `s≡3 (4)`, `s≡−1 (ℓ)`; ℓ=2 forces
  `s≡7 (8)`). So `T|C²` forces `(−p/s)=+1`, i.e. `(p/s)=−1`. Correct. The F2–F4 screens are appropriate and make no
  overclaim.

## §1 Statement and Application

* The quantifiers are right. The exceptional set is the set of primes having *some* bad tuple (data, solution,
  denominator, B ≤ X^β), bounded by a union count over tuples. This is genuinely simultaneous over all data and all
  solutions, with no dependence on how many solutions p has.
* The label list is correct. After the p-factors are removed, the labels are `k, 4Gac−1, 4Gbc−1` (II) and `k, k′, r`
  (I). `4pGab−p=p²r` in Type I. `(p,D)=1` from `0<V<p`. Projected x has label `R=ED`, so it is excluded.
* E≥2 is essential and is correctly flagged. With E=1 and `4q²|C`, `T=4q²C|C²` gives `k=D` on roughly
  `X log X/q²` primes, so the theorem would be false. In §3 E≥2 enters only through `i≠0` (`s=jE`, `(s,E)=1`).
* **Application (checked against RECUR §§1,4 as written).** `s≤24p^{δ₀}≤X^δ`. `q≤T₀^{α/4000}≤X^{ρ/100}` with
  `ρ=δ₀α/2`. `q⁴|s+1` via `s≡−1 mod 16q^b`. And `E≤6T₀^{1−α}/q²≤(6T₀^{1−α/8})X^{−ρ}≤sX^{−ρ}`. All fine.
  **Fix A1:** add that this paragraph relies on RECUR's parameter statements. RECUR is GRH-conditional and its cross-lab
  review is still owed (its §0). WRAP's theorem itself is unconditional and does not inherit either issue, but the
  Application does inherit RECUR's ranges.
* E=1 remark. Rankin at σ=2θ over squarefree `(log X)^B`-smooth P ≥ X^c gives `X^{−2cθ}exp(O((log X)^{2Bθ}loglog))`,
  which is `≪X^{−cθ}` for `θ<1/(2B+2)`. The split at `q≤X^{cθ/2}` and the `X log X/q⁴` tail are both fine.
* Orientation paragraph. `a₀=Gh₁u+j` is RECUR (8) rewritten. `a₀/s>h₁/(4v)` and `1/s≤1/(16Gjv²)` give
  `Σ≪η log³X`. η = X^{−.98ρ} is right since `a₀/s=q²E/s≤q²X^{−ρ}`. Correct.

## §2 Parametrisation and setup

* The identities are exact (sympy), and completeness matched brute force (above). `0<k<p` in Type I:
  `2Gac<p ⇔ 2Ga(b−a)>1`, using `p=c(4Gab−1)/(a+b)`, so the terse "since 4Ga(b−a)>2" is correct. Equal arms are
  impossible since k, r ≡ 3 (4) at p ≡ 1 (4). `Gab≍X` (II) and `Gac≍X` (I) are correct, and `c≤3p/7` gives
  `Gc²≪X²`.
* **Fix P1 (form).** The completeness derivation ("one or two slots use p by clearing …") is a cryptic sketch. Cite the
  standard Type I/II parametrisation (Elsholtz–Tao, *Counting the number of solutions to the Erdős–Straus equation*,
  Props. 1.3–1.4) and keep the sketch as a remark.
* Ranges: `δ+β≤1/4−99β` gives `S≤X^{.25−99β}`. `V≤32Q²s≤Z`. `Z²=o(d)` reduces to `S³Q⁴=o(X)`, which holds.
  `≪S/Q³` pairs (n,q) uses `Q⁴≤S`.
* Exclusion (i), `Vj−1∤n`: `hj≤B/(2q²)` and `s|h(4q²Ej−1)`, where `0<·≪BE≤sX^{−.99ρ}`. Valid.
  Exclusion (ii), no rational root: `v²|l`, `huv≤B/(2q²)`, `|h u(4q²Ev−u)|≪BE+B²=o(s)`, and the zero case forces u
  even. Valid.

## §3 Exact exceptions (5)

* Small j, l ≥ X^{10β}: cost `X^{1−10β+o(1)}+X^{1−ρ+β}`. Correct; the bound `SX^{−ρ}B/j` is generous.
* Small j, l < X^{10β}: I re-derived `Fui=q²(BE−l)`, `i=Bu−4q²lv`. Then i≠0 (E≥2), i>0 (`Fu≥q√s>q²l` since
  `√s≥X^{.49ρ}>ql`), and `0<i<BuX^{−ρ}`. The count `SBX^{−ρ}log X` and the total `≤X^{1−ρ+.01ρ+11β}` are fine.
* Large r: `q b(H)|C_r` follows from `q²H|C_r²` prime by prime. `b(Fu²)=Fu` exactly. `qb(H)≪QS≪X/S`. Total
  `X^{1−ρ+o(1)}`. Correct.
* **Fix E1 (wording).** "We may discard all inputs with …" should say what is discarded: *primes* p for which some
  data and some j or r with (5) exist number `O(X^{1−β′})`. The current phrasing hides the union over j, r.

## §4 Direct and static labels; the large Type I leg (priority item)

* **II direct.** `d|a+b`, `d|4Ga²−V`, `d|4Gb²−V` (via `r′k=p+4Gb²`). The vanishing case is `T|C_r²` with `r|n`, and
  it falls in (5). The count is `ZS X^{o(1)}`. Correct.
* **II static.** I re-derived `d|a−Vc`, `d|4Ga²−V`, `d|4GVc²−1`. Both vanishing cases reduce to (5) large r; in the
  case a=Vc, gcd forces c=1 and `T|V|C_r`.
  * a≤b: the c-large subcase costs `SZ²`, which is below the stated `Z√(XS)` since `S^{1.5}Q²≪√X`.
  * a>b: `(k−V)c−b≢0` (its vanishing is the a=Vc case). The `√d` threshold uses `Z≤√d`. The c-large subcase uses
    `d|(k−V)²−4GVb²`, which is nonzero by parity, plus unit square roots, with `(4GV,d)=1` automatic.
  * Total `≪X^{.875+.02ρ}`. Correct.
* **I direct, u=a.** `k|pa+c` (via `4Ga(pa+c)≡p(4Ga²+1)`, and `(k,4Ga)=1`). The case c=Vu gives `n=r₁(Vj−1)`,
  which is excluded. Cost `Z²S`.
* **I direct, u=b (the "unbounded Y" leg).** Checked fully. There is **no hidden height bound on y=Gbc**.
  * K > SZ²X^{5β}: `Y≪X²/K` is used only through `Gc²≪X²`, which follows from `c<p`. Cost `X^{1−5β}`.
  * K ≤ SZ²X^{5β} and C > ZX^{5β}: `(k−V)²+4Ga²V²≡0 (d)`. This is correct, from `4Gac≡k−V` squared against
    `4Gc²≡−V²`, and the modulus is nonzero. The congruence `c²≡−V²/(4G)` needs `(G,d)=1`; it holds because
    `d|k′|4Gb²+1`. Cost `XZ/C+ZS≪X^{1−5β}`.
  * C ≤ ZX^{5β}, w₀=0: `a|n`, `c|V²`, `c>aV`, `(n/a)|4Gc+V²/c`. The count per (n,V) is `1+X/(nc)`, and the total
    `(S²+XB)X^{−ρ}` is correct.
  * w₀≠0: `a≪CS` uses `4Gc²≥d−V²≫X/S`. `|w₀|≪CS²Z²X^{5β−1}`. The elimination identity was verified symbolically.
    Va=c would mean `d|Vak`, hence `d|k`, using `(c,k′)|p` so `(c,d)=1`; that is the u=a case. The second factor
    vanishing gives `aVp=c(k−V)`, which is impossible. Total `S⁸Q⁸X^{15β−ρ−1}≤X^{1−777β−.92ρ}`.
  * The cases are exhaustive. This is the strongest and most delicate part of the note, and it holds.

## §5 Inverse labels and double spacing (priority item)

* The dyadic relations `FAC≍X`, `K≍XA/(CR)`, `l≍RS/X` are correct. `C≪SA` follows from `4Ga²≥r−1≫X/S` together with
  `Gac≍X`; the note states it without proof.
  * **Fix S1:** add the one-line reason.
* **Shortening (7).** The identity was verified. e=0 is excluded by the root `z=k`, and a zero dividend by the root
  `z=e/(lc)`; the latter must then be positive, which is automatic. The cost `S⁴A²X^{−1−ρ}` is fine for A≤√X. In the
  case K≤Z the deduction `A≫X/(ZS)` from e≠0 is valid.
* **Spacing lemma.** For u,v∈[U,2U), `(u−v)²/(uv)<(λ−1)²/λ|_{λ=2}=1/2`. So distinct pairs give distinct fractions
  spaced `≥1/(√(8G)·2U)`. The integrality was checked numerically.
* **First modulus (8), u=d.** The identity `4Gc·a/d=n+(k−V)/d` is correct. The interval length `(K+Z)S/(XGc)` gives
  `1+(K+Z)/(c√G)`, summed to `FC+√F(K+Z)`. Correct.
* **Second modulus (9), u=r.**
  * `4Gy(c−y)=n/l−V/r+1/r²` is correct, and `J≥0` follows from `V<d`.
  * J=0: `G(a−b)²=Vr−1` is correct. The count `S√(ZX)` is fine.
  * J>0: `G(c−2y)²=J/l+V/r−1/r²≥J/l`. f is increasing and concave on the candidate range, so
    `f′≥4G√(J/(Gl))` there. The RHS range has length `≪Z/R`. That gives the interval length stated.
  * Weight sum `O(√S+S/q⁴)` per q, and `Q√S≤S/Q³` since `Q⁴≤√S`. Correct.
* **Balance.**
  * K≤Z: `FC≪SZ`, which gives `S³`.
  * K>Z with A>√X: `count(J>0)≤A₈+min(K₈,N₉)≤A₈+√(K₈N₉)`. This is legitimate: (8) and (9) bound the same box, and
    J=0 is added separately.
  * `KR≍X²/(FC²)`, which gives `√(XS)(F^{1/4}C^{−1/2}+√Z/C)`, and the final `X^{.625}S^{1.5}+√X S²` (up to `1/Q³`
    and `Q`). Both are at most `X^{1−148β}`.
* Correct. I confirm the note's remark that (8) alone fails at large K and that the second modulus is necessary.

**Savings table (per B; the target is > 2β):** §3: 10β, ρ/2, ρ. §4: ≥.12 (II direct), ≥.12 (II static), 5β (I u=b, large K and large C), ρ−β (w₀=0), ≫ρ (w₀≠0). §5: ρ, .25, ≥.12,
148β, 198β. After summing B ≤ X^β, the minimum is `X^{1−4β}` up to `X^{o(1)}`, so the claim O(X^{1−β}) holds with room.
The "β/100" choice is very conservative.

## §6 Deformation

* All arithmetic was verified exactly at i=0,1,2 with actual primes (see Coverage). 65537 is prime, so `(E,840)=1`.
* **Fix D1 (form).** In the solution, `a=u`, `c=v` are **not coprime**: `gcd(u,v)=2^{min(i+3,8)}`, which is 8, 16 and
  32 at i=0,1,2. This contradicts §2's normalisation "a,b,c pairwise coprime". The identity (3) still gives a valid
  solution with `4·Gab−p=D` and static label s, so the conclusion stands. Say "the identity of (3), unnormalised", or
  normalise it.
* Consistency with §1: E ≤ sX^{−ρ} needs v ≳ X^ρ (E/s≈16/v). Such a family puts `≲X^{1−ρ}` primes ≤ X in the classes
  mod 840s, which is consistent with the `O(X^{1−β})` exceptions. The note's "not a prescribed negative power of p" is
  accurate.
  * **Suggest:** state this consistency explicitly. It is the natural falsifier check of §1 against §6.

## Form (non-blocking)

* **F-1.** There are heavy symbol collisions:
  * C is both `(s+1)/4` and the dyad `c∼C` (§§4–5), next to `C_j`/`C_r`.
  * j is a static label (§3), a multiplier (§2 exclusion), `(4Gc²+V²)/d` in (6), and a variable of RECUR (8).
  * T is RECUR's `p^δ` and is also `q²(s+E)` here.
  * G, u, v are reused across §1, §§2–5 and §6.

  "Letters local to each calculation" is declared, but it makes hostile checking slow. Rename at least the dyad of c.
* **F-2.** §0 Review line: update to point at this review.

## Required fixes (by location)

1. §0 Result/Scope: state β explicitly (≤1/400) [H1].
2. Header paragraph: reword the "not all covered … see §1" sentence [H2].
3. §1 Application: note the dependence on RECUR's (GRH-conditional, cross-review owed) parameter statements [A1].
4. §2: cite Elsholtz–Tao for the completeness of (3)/(4) [P1].
5. §3: make "discard inputs" a statement about primes [E1].
6. §5: add the one-line proof of `C≪SA` [S1].
7. §6: flag that the (a,c) of the solution are not coprime [D1]. Optionally add the consistency count.
8. §0 Review line → this file.

None of these changes a claimed statement. The mathematics of (2) survives a full line-by-line hostile check.
