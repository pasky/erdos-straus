# Hostile cross-lab review B of z133 LEVEL (`notes/z133/LEVEL.md` at `2baf38f8e`)

Reviewer: Claude Opus (side agent z133-rlevelb), independent of the Astra author. Scope: form and substance of all of
§§0–4; `git diff 64dabdfcc..2baf38f8e` touches only `notes/z133/LEVEL.md` (108 lines; no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in the theorem of §1 or its proof in §§2–3. The fixes are
precision and scope repairs: the bilinear lemma is stated at a scale narrower than where it is used, one quantity is
undefined, the exact-test statement should say "bijection", and the sieve input should be pinned. No CLAIMED proof of ES;
nothing to alert. Triage NULL and STATUS delta none: agreed.

## 1. What was checked, and how

| item | method | result |
|---|---|---|
| (1) lift identity, integrality of j | by hand (multiply `k|T+4Gu²` by v, use `4Gdv=4x≡p`, `(T,k)=1`); replay with exact `Fraction` on 1902 lifts | ✔ |
| I needs `(G/q)=−1`, II needs `(G/q)=+1`; so r divides every I coefficient and no II coefficient | by hand (`(−1/q)=−1`, `(p/q)=−1`, `q∤x`); asserted on all 1902 lifts in 400 random instances of (2) | ✔ |
| II→I inversion `u′≡(2u)^{-1}`, coefficient `x/g` | by hand (`gu²≡−x mod k`) | ✔ |
| (3) is the complete test at x | by hand: `kDAB=px(A+B)`, `(k,px)=1` since `0<k<p`, `p∤x`; orientation; `z=gu²`, `gu|s` from `z|s²` (exponent `⌈f/2⌉≤e`); converse with `d=u`, `h=1` | ✔ |
| (3) numerically | brute force of **all** `4/p=1/x+1/y+1/z` at fixed x via `(ky−px)(kz−px)=(px)²`, against the number of `z|s²` in the two classes; 400 random instances with `p≡1 (8)`, `p<6·10⁴`, `k<3000`, any `q|k` as in (2) | **exact count match in 400/400** (so the map is in fact a bijection) |
| the four small examples of §1 | sign pattern; classes; brute force | ✔: `(409,19)`, `(2521,11)`, `(3361,11)` have no completion with that x; `(2521,23,53,12)` has exactly 2, at `z=9` (I) and `z=8` (II) |
| exponent bookkeeping of §2 | by hand: `p^{.48}≤|h|R/(MN)≤p^{.63}` for `N∈(Kp^{-δ},D]`, `.4≤a≤.5`; `.37<ν<6`; `j≤7`; second derivative in `[B^{-1.63},B^{-.45}]`; vdC loss `H^{-1/2^{j-2}}=B^{-.01/32}`, giving `≥p^{-3.4·10⁻⁵}≫p^{-10⁻⁶}`; Cauchy loss gives `p^{-5·10⁻⁷}≥p^{-3·10⁻⁷}`; rounding error needs `8δ<10⁻⁷` | ✔ with room |
| separation in (4) | by hand: unique sorted factorization, the first-crossing prefix `m∈[p^{.05},p^{.30})`, `n≥p^{.08}`; the only cross conditions are `min prime(m)>max prime(n)` and `m≤B(n)`; the Fourier `L¹` mass `O(L)` on `ℤ/Qℤ` | ✔ |
| Rosser support | `d≤D` is implied by the even conditions (harmless) | ✔ |
| semilinear `f` | independently derived from `F(s)=2√(e^γ/(πs))` (`s≤3`), `(√s f)′=F(s−1)/(2√s)`, `f(1)=0`; numerically integrated at s = 1.0001, 1.5, 2, 3 | ✔ formula; `f(1+6δ)≈3.7·10⁻⁶>0` |
| Bonferroni combination `U₀Σλ_d−(U₀−L₀)` | by hand: `U₀≥P≥0`, `Λ⁻≤S≤1`, `L₀≤P` give `≤P·S` | ✔ |
| gap mean `o(L^{-10})` | `(3log w+O(1))^{2w²}/(2w²)! = exp(−(4+o(1))w² log w) ≪ exp(−10w)=L^{-10}` | ✔ |
| odd multiplicity → exactly one inert prime, `r∤s` | `(x/q)=(p/q)=−1`; inert primes `<Z` are sifted; `Z³≥p^{1.2}>x` | ✔ |
| distinct r per k | `r≥Z>|I|=K/4` | ✔ |
| reciprocity `(t/n)=(t/k)=(p/t)=(t/p)` | by hand; 20 000 random replays of `(t/k)=(t/p)` with `k≡3 (4)`, `k≡−p (t)` | ✔ 0 failures |
| rank deletion | by hand: `f≠n` from the negative column; `j=min(f,n/f)∈[W,√(2K/q)]`; `2φ(B)/2^m` classes per residue of j mod 4; `J≥W/2>B`; `4Bqj≪K`; total `O(KL/(Bq2^m))`, `2^m≥L^{69}` | ✔ |
| roots in both types | `(−pg/q)=+1` and `(−rg′/q)=+1` automatically; rows by the span; Hensel at odd `ℓ∤x` | ✔ |
| `s<kp^{-δ}`, `k<√p` at `a=.5−δ` | `s≤p^{.5−3δ}/4<p^{.5−2δ}<kp^{-δ}` | ✔ |

Replays: two scripts, `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout ≤120 s`, one process,
under `mktemp -d` scratch directories (not committed; both under 15 s).

**Not checked:** the theorem number *Opera de Cribro* 11.13 against the primary source (I did not open it either);
the §4 claims about POINTWISE_SPECTRAL, TTL, HN and GLN beyond a grep confirming the quoted TTL factor and the `1/p`
tube width exist; the F1–F4 screen sentences beyond the hypothesis `p≡1 (8)`; anything at effective sizes (the
statement is asymptotic and numerically vacuous, as the note says).

## 2. Substance

**The idea is sound and is the right repair of SEAM's obstruction.** SEAM §2 ("Idea") noted that forcing x free of primes
through `√k p^ρ` would go beyond the `s=2` threshold of the linear sieve at interval-length level. LEVEL sifts only the
primes inert at q. That is a half-dimensional problem with `β=1`, so any level `D=Z^{1+ε}` gives `f>0`, and odd parity
of `(x/q)=−1` then forces one large inert prime. The only analytic price is a level slightly beyond the interval length
`K`, namely `D≈Kp^{7δ}`, paid by a type-I/II estimate for `e(hR/(Md))`. That is the standard kind of remainder estimate
used for almost-primes in short intervals. The note claims no priority; it should say "standard" (fix 6).

**The phase saving in §2 is correct but understated in one place and misstated in another.**
- Free sums. The van der Corput iteration in the stated range gives a saving of about `B^{-.01/32}`, which is far more
  than the claimed `p^{-10⁻⁶}`. Only `ν<6` and `j≤7` matter. The "integration of the j-th derivative" step is fine
  because `f^{(j)}` has constant sign and varies by at most `2^{j+1}` on `[A,2A]`.
- **Scale mismatch (fix 1).** The bilinear paragraph is stated for `mn≍N` with "longer variable of scale A at least
  `p^{.18}`". In the `l₁>p^{.25}` branch it is applied to the Vaughan type II terms with `mn≍P`, `P∈(p^{.25},D]`, after
  `d′` is absorbed into the phase. There the longer variable can be as small as `√P≈p^{.125}`. The argument still
  works:
  - `p^{.125}>p^{.11}`, the lower end of the free lemma;
  - the shorter variable is `≤√D≤p^{.26}`;
  - the pair amplitude lies in `[p^{.48−.26},p^{.63}]⊂[p^{.20},p^{.64}]`;
  - `ν≤.63/.125<6`;
  - the diagonal costs `p^{-.04}`.

  As written, though, the lemma does not literally cover its use.
- "Cauchy in the longer variable" means that the long variable goes outside and becomes the free variable. Say so.

**The exact test (3).** This is the most useful hard statement in the note, and it is right. It is in fact a **bijection**
between completions `{y,z}` at this x and pairs (class, `z|s²`). The orientation is forced in I. In II the orientation is
fixed by `r∤u`. z determines g, which is squarefree, and u. My brute force matches counts exactly in 400/400 random
instances. The note says only "complete list" (fix 3). The remark "Both targets have positive character at q … does not
place them in the divisor set" is the honest crux. The theorem moves r out of the candidate set but says nothing about
whether either class meets `Div(s²)`. The examples show both outcomes. The scope paragraph and the NULL triage reflect
this correctly.

**Label.** "PROVED rel. GRH, …, semilinear sieve" is acceptable under the campaign convention for Lean-checked Dirichlet
GRH (z84 LIT_SCOUT §2). Two caveats:
- GRH is genuinely needed. It finds a `t≤2L^{20}` with `(t/p)=−1`, and unconditional least-non-residue bounds are far
  too weak.
- The sieve theorem is quoted by number with "primary source not rechecked". A PROVED-rel label should rest on a pinned
  statement (fix 4). The hypotheses used are all met:
  - `Ω(κ)` with `κ=1/2` and absolute C, from GRH for `(·/q)` beyond `W=exp(w³)`;
  - lower weights with `β=1`;
  - `s=1+6δ≥β`;
  - `Σλ_d g(d) ≥ (f(s)+o(1))V(Z)`;
  - the formula for `f`, which I re-derived.

**Falsifier stress.**
- At odd squares `p=m²`, `(m²/q)=+1` for every q, so no marker q exists. ✔
- At composites, the reciprocity `(t/n)=(t/p)` and the root existence use only `p≡1 (4)`, `(p,k)=1` and `(p/q)=−1`
  (Jacobi). So the *orientation* part does not visibly need primality. Where primality really enters is (3): `p∤x`
  and `(k,px)=1` hold for any n with `k<n`, but the orientation "p in AB" in the completion analysis uses that p is a
  single prime. The F3 line ("primality enters sign independence") is therefore slightly off target. Clarify it
  (fix 5); this does not affect the result.

## 3. Required fixes (by location)

1. **§2, bilinear paragraph:** state it for any product scale `P∈[p^{.25},D]` with the phase amplitude `|C|/(mn)` in
   `[p^{.48},p^{.63}]`, longer variable `≥√P≥p^{.125}` (still `≥p^{.11}`), shorter `≤p^{.26}`; say the long variable is
   the outer one in Cauchy. Then the `l₁>p^{.25}` Vaughan application is literally covered.
2. **§1, "The minimum in either type separately is `<k/2`":** name the quantity, i.e. the least root u at an
   admissible coefficient, hence debt `h≤u<k/2`.
3. **§1, (3):** say "bijection between completions `{y,z}` with this x and `z|s²` in the I or II class". State
   explicitly the facts used: `(k,px)=1` (`0<k<p`, `p∤x`) and the uniqueness of orientation (I forced; II by `r∤u`).
4. **§0 Label / §3:** pin the semilinear sieve statement actually used: `κ=1/2`, `β=1`, the `Ω(κ)` hypothesis,
   `s≥1`, the displayed `f`. Either recheck *Opera de Cribro* (and Iwaniec, "Rosser's sieve", 1980) or label that input
   "as quoted in G11_OMEGA2 §7 / Teräväinen Thm 1.5".
5. **§0 screen F3:** relocate "primality" to the completion analysis (3) (single prime p in AB, `p∤x`), not sign
   independence. Optional: note that 131 fails the hypothesis `p≡1 (8)` already.
6. **§0 / §2 prose:** call (5) a standard short-interval remainder estimate (no novelty); mark the §4 comparisons
   with other notes as Assessment (not re-derived here).
7. **§0 Review:** replace "none" with this review and any companion review.

## 4. Triage and STATUS

NULL (one-prime orientation; no payment, no count) is appropriate; WAVES line only; STATUS delta none. A FRONTIER §6
line would be optional at most: "large-inert-prime forcing on the Type I side via the semilinear sieve leaves both payment
classes (3) uncontrolled". It is a reduction, not a barrier, so it is not a BARRIER-SCOPED entry.
