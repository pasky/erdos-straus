# Hostile cross-lab review (Opus) — z128 REVERSE §6 at `f1ce270e5`

Target: `git show f1ce270e5:notes/z128/REVERSE.md`, the diff `0d5d15017..f1ce270e5` (15 added lines: a second §0 Result line and the new §6). The diff contains only the note: no scripts or data. Per the brief, §§1–5 are taken as reviewed at the initial pin. I read them only to check the guarantees §6 relies on. I did not re-review them.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form, scope and consistency. I found no mathematical error in §6. **No CLAIMED proof. No major flaw.** Triage: NULL (positive bookkeeping corollary). STATUS delta: none. I agree with the note on both.

## 1. What §6 really is (substance)

With `F′=F/w`, `w|B`, `G|QB/w`, the congruence `4F²r²≡−TGw²` is the same as `4F′²r²≡−TG mod k`, since w is a unit mod k (`k≡−p mod 4BQ`). Also `x=F′·(wV)`. So §6 is **§1 applied to the sub-product `B′=B/w` with residual `V′=wV`**, taking the union over all `w|B`. It adds one observation: with `(r,w)=1`, the test `r|wV` is `r|V`. In ES terms, each prime b of B is used in one of three ways: in G, in the paid part d of u, or not at all (b∤Gu). Only the third option is new relative to §1. The "3^n" is `Σ_{w|B}2^{n−ω(w)}=3^n`, up to the sign constraint. It is not a new mechanism. The note should say this plainly (Fix 2). The note does not oversell elsewhere. "It is not a count at one unchanged paid factor" and "neither the number of roots nor the size of the paid part controls which classes contain an actual divisor of V" are both correct and necessary.

Critique of the value: every successful r is still a divisor of V coprime to `kw`. The candidate pool is still ≤ τ(V) ≤ L^C divisors. §6 enlarges the set of congruences each divisor may satisfy from about 2^n to about 3^n. It does not enlarge the set of divisors. Heuristically, the expected number of hits per level stays about `τ(V)·3^n/k`, which is tiny. This is consistent with the note's own disclaimer, and with SCARCITY's message that polylogarithmic menus at one level do not force a hit. Nothing is claimed beyond that.

## 2. Line-by-line check of §6

| claim | check | result |
|---|---|---|
| menu (7) ⇔ §1 test with F′ | `4F′²r²=4F²r²/w²≡−TG` | ✓ |
| `J=(wV+a d r²)/k` integral, identity (3) with F′,wV | `4F′G(V′+adr²)=G·4F′V′+4aF′²r²≡Gp−pG`. The identity is §1's with F→F′, using `4F′V′=4FV≡p` | ✓ (also replayed exactly, §3) |
| "integral iff r|wV", hence iff r|V given (r,w)=1 | §1's valuation argument, unchanged. Needs only `(r,k)=1` and `l≠p`. Both hold since `r<(n+1)k<p` | ✓ |
| reserved basis containing Q | Jacobi `(Q/k)=−1` ⇒ some Legendre sign −1 ⇒ nonzero column. A nonzero vector of a spanning set extends to a basis inside it (exchange). Full rank is the §3 survivor property | ✓ |
| count `3^{n+1−s}2^{s−1}` | free primes are all from B (Q reserved), 3 choices each. The reserved subset is unique by basis. `2^s` roots of a unit square mod odd k with s prime factors, halved for sign | ✓ (a **lower bound**: reserved primes are barred from w) |
| `≫_ε 3^n`, `>L^{1.64}` | `3^n(2/3)^{s−1}` with `s≤1/c(ε)`. `(3/2)log 3=1.6479>1.64` | ✓ |
| disjoint classes | same r² ⇒ `G₁w₁²≡G₂w₂²`. `Gw²≤QBw≤QB²≤Y p^{o(1)}<K` since `ε/4<ε/2−4ρ`. Integer equality plus G squarefree with `(G,w)=1` recovers (G,w) | ✓ (the note writes `Gw²≤QB²`; the middle step `QBw` is implicit) |
| lift coprime to w within `j≤n` | primes of w are `≥L³>n` and units mod k ⇒ each forbids ≤1 j. `ω(w)≤n+1−s≤n<n+1` | ✓ |
| distinct u | `4Gu²=4F²r²/(Gw²)≡−T`. u is a unit mod k (the note does not say so; needed). `G≤QB<k` ⇒ `G₁=G₂`. Then `r₁/w₁=r₂/w₂` in lowest terms ⇒ equal (r,w) ⇒ equal choice and class | ✓ |
| `F′≥Qz>kp^{3ρ}`, `d≥z≥p^{ε/4}` | `Qz>U=Kp^{4ρ}≥kp^{4ρ}/2` | ✓ |
| `F′²(n+1)²k²=o(p)` and compact chamber | `F²k²≤p^{4θ+2ε−8ρ+o(1)}`, with `4θ=0.6065`. v>u needs `x/(F′(n+1)k)≫F′(n+1)k`, exactly this | ✓. Type I identity `4G(uv+te)=1+pt` re-derived by hand, independent of w ✓ |
| gcd reduction ("costs no payment") | `g=(r,w)`, `r′=r/g`, `w′=w/g`. Then `(r′,w′)=1` by squarefree w; `G|QB/w⊂QB/w′`; congruence ÷g²; u preserved; `r′|w′V` ⇒ `r′|V` | ✓ (hand. The toy found no divisor hits on which to replay it) |
| across levels: `≥Kp^{-o(1)}` prices Gu | `F′|Gu=F′r`, `4F′|p+k`, `k<4F′` ⇒ fibre ≤ τ(Gu) = p^{o(1)} (`Gu<p`) | ✓ |
| `≥(K/Y)p^{-o(1)}>p^{ε/5}` u | number of possible G ≤ `Y p^{o(1)}`. Exponent `ε/4−4ρ>0.21ε` | ✓ |
| fixed-ℓ: `(K/ℓ)p^{-o(1)}` for both | G lies in `{g, ℓg : g≤p^{o(1)}}`. B varies, but every B is `p^{o(1)}`, so there are p^{o(1)} values of G | ✓ (this reading is needed: "a divisor of B" with B varying) |

## 3. Replay (toy algebra, not asymptotic sizes)

Scratch `mktemp -d` → `/tmp/revopusd.7L0mL5/toy2.py` (sha256 prefix `61dc47bb8b66049b`), `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 90`, one process. Random setup: `p≡1 (8)` in `[10^5,10^7]`; `k≡3 (4)` in `[10^4,2·10^5]` with all prime factors >20; Q = the first prime of x that is negative at p; B = up to 4 other small simple primes of x; z=1. I checked both T. Output:
`cases 39 (78 type-instances); full-rank 68: count ≥ 3^{n+1−s}2^{s−1} in 68/68 (equality 50); disjointness when QB²<k 6/6, and no collisions seen when QB²≥k either; short lift coprime to w found and all u distinct 78/78; identity (3) with F′,wV exact 7548/7548; integrality ⇔ r|wV 7548/7548 (j≤5 lifts); actual divisor hits 0`.

**Not checked:** asymptotic size conditions (`B` primes `≥L³`, `p^c`-roughness), which cannot be realised at toy sizes. §§1–4 themselves (pinned earlier). The gcd reduction on a real hit (none occurred; it is checked by hand only). The Lean side of the GRH clause.

## 4. Required fixes (by location)

1. **§0, second Result line.** "per type per window" → "per type **per level k** (each fixed (1))". A window (K,2K] reading is weaker and confusing. Optionally state the exact lower bound `3^{n+1−s}2^{s−1}`.
2. **§6, first paragraph.** Say explicitly that the menu is §1 applied to `B/w` with residual `wV`, unioned over `w|B`. The only new ingredient is "`(r,w)=1` ⇒ test `r|V`". The count is a lower bound (reserved primes excluded from w; sub-products may lose sign rank). This is the honest size of the step.
3. **§6, distinct-u sentence.** Add "u is a unit mod k". Write `Gw²≤QBw≤QB²`.
4. **§5, bullet 3 (consistency).** "exactly 2^n distinct u per type per k" is now true only for the §1 (w=1) menu. Qualify it and point to §6. The "next test" there (every `Qz|F′|x`) is **partly** executed by §6 (only `F′|F`). Say that what remains is F′ using other divisors of `x/F`, where the residual integer genuinely changes.
5. **§6 "Across levels", fixed-ℓ sentence / §6 Result label.** The fixed-ℓ bound inherits the §0 GRH caveat for "all sufficiently large such p". Say so, or point to the main Label.
6. **§0 Review:** update from "none" to cite this file (orchestrator, at export).

Minor (optional): the "Recall s=O_c(1)" remark could sit before the count it justifies. In "fixed-ℓ … G is a divisor of B or ℓ times such a divisor", say "of the (varying) B, each `p^{o(1)}`".

## 5. Scope, labels and falsifiers

The label "PROVED rel. §§1–4 and the elementary divisor bound" is appropriate (plus the GRH caveat inherited for the ℓ-clause, Fix 5). Scope is correct: no hit, no first-success bound, no ES. The §0 F1–F4 screens are unaffected: §6 changes neither the integral price structure, the numerator 4, primality, nor the restricted-prime independence. No averaging over p is introduced.
