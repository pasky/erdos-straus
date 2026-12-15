# REVIEW_INVERT_OPUS — z109 independent hostile review (Opus) of INVERT

Reviewed: `a5e62a4c6f97eec077a9888c3eb054247921352d`, range `main..a5e62a4c6` = one commit, one file
`notes/z109/INVERT.md` (97 lines; no scripts/data in the range). Read via `git show`; no checkout.
Context read: `notes/z108/GEOM.md` §§1–2, 7, 8, 11 (main); `02301bb80:notes/z109/RETURN.md` §1 (statement only — RETURN
is under separate review, its proof is **not** covered here); `899619655:notes/z109/PAIR.md` §0 (overlap check).
Replay: `data/z109/xreview/rev_invert_replay.py` (pure integers), output `rev_invert_replay.out`
(args `200 80 1500`, 3.8 s, 26 MB).

No ES proof or disproof is claimed by the note or found here. No CLAIMED alert.

## Verdict by named claim

| Claim | Verdict |
|---|---|
| §1 set-up (1): two-pole rows ⇔ `hAB | 1+k_j p^j`, `k_j|N`, p-units; `c=(η/h)²`; `log k_j=o(j)`; bounded N ⇒ E under `j→1` | **ACCEPT.** Rederived from GEOM (3): `t₁=hAkP/((kP+1)N)`, so `A/N=t₁/(t₁+t₂)≥η/h`. One-pole rows ⇒ E by GEOM §8 (elementary when the order →1). |
| §2 relation (2) `hAB | p k_r k_t + k_u` for `r+t=u+1`; inputs ≫N, output bounded | **ACCEPT.** Checked by hand: `p^u≡p^{-1}(k_rk_t)^{-1}`; `(k,h)=1` from the congruence; `g=(k_r,k_u)|hE` via `(N,AB)=1`, `k_u/g | d_r`. Replayed exactly (`k_u≤hEd_r`) on every relation in the panel. |
| §2 incompatibility for `1+M,1+2M,1+4M` and `1+M,1+2M,1+3M` (common ratio) | **ACCEPT** (arithmetic, PROVED). 1+2M is an output of `(1+M)+(1+M)` and an input of the next sum. |
| §2 timing bound (3) `N ≪ p^{a₋}+p^{b₋}+p^{a₊+b₊/2}` | **ACCEPT.** Rederived with explicit constants `N≤max(2p^{a₋}/(hc'),2p^{b₋}/(hc'),√8(hc')^{-3/2}p^{a₊+b₊/2})`, `c'=AB/N²`; holds on all 270,506 supported triples of the panel (max N/bound 0.29). `(2/3−ε)log_pN` corollary and `s/j` bounded (since `log_pN≤j/2+o(j)`) check. |
| §3 dyadic pair: (4) `CAB=pN²+ld²`, `C>4p`; `v` is `Θ(N^{-2})` from a root of `v+2+1/v=C/p`; no `o(N^{-2})` approach to any fixed real; `k_j≫N`, `k_s` bounded | **ACCEPT.** Root ≠1 since `C>4p`, so derivative nonzero; disc of `pv²+(2p−C)v+p` is `C(C−4p)=D`, consistent with "square D ⇒ finite". Geometric `log N=o(j)` (d bounded, `log k=o(j)`) makes power contact `o(N^{-2})`. |
| §3 Pell form (5) and count `O_{p,h,c}(1+log X)` ratios | **ACCEPT.** Identity verified symbolically and on every panel pair; orbit finiteness is the standard reduction into `[1,ε)`. Relaxed census (no order needed) at `(h,p)=(4,5),(4,13),(8,131)`, `N≤1500`, `AB≥.05N²`: 2–12 ratios per dyadic shell, bounded parameter sets — consistent with O(log X). |
| §4 profinite holes: each integer index has an excluded ℤ̂-neighbourhood at phase `j≡1 mod Q(n₀)`; residual closed nowhere dense, ⊂ ℤ̂∖ℤ | **ACCEPT.** Periodicity of the Pell matrix mod m, closed-open integrality/coprimality/p-unit conditions, positivity from (4), then `hA₀B₀|1+pk₀`, `k₀|A₀+B₀` ⇒ E by GEOM (3). Only the j-row is used. |
| §4 uniform holes in `log N` | **ACCEPT.** Symmetric run `[−R,R]` mod common period, `log N=|n|logε+O(1)`, backward nesting over finitely many orbits, leftover fixed ratios killed by phase. Non-emptiness of the residual is correctly left open. |
| §1 geometric sparse tests 1–2 (power contacts ⇒ E) and forward lifts | **ACCEPT at stated label CONDITIONAL**, but see dependency D1. Forward direction (GEOM §2 lifts along `M=n!`, rate `Θ(P^{-1})`) checks. |
| §5 control `h=4,p=1153,17:46,j=3,s=5,k=63,l=7` | **REPRODUCED** exactly: `p³,p⁵≡993,2681 mod 3128`, both congruences, `1+63p,1+7p≢0`, `E=1463,d=1,C=5852,F=1240,D=7256480` nonsquare, (4),(5) hold, `4/1153=1/289+1/(102p)+1/(1734p)`. |
| §5 screens F1–F4 | **ACCEPT.** F2: 8/131, 8/241 rebrute-forced insoluble (8/11 too). GEOM §11 blocks have fixed `k` and ratio inside a block, so the dyadic/triple patterns are excluded there arithmetically at large N; across blocks needs RETURN. |

## Non-covered dependencies

* **D1 (decisive for every geometric claim).** The step "contacts with bounded `s/j` ⇒ same reduced ratio" is RETURN §1's
  *bounded-multiplicative-gap* factor theorem (`02301bb80`), unreviewed and conditional on (V). The reviewed GEOM §8
  repulsion lemma (Opus ACCEPT, z108) covers only fixed delay and `s/j→1`; it does **not** reach `s≈2j`. So if RETURN §1
  fails review, tests 1–2 in geometric form, the §0 "cannot approximate one arbitrary fixed real target", and the F2
  "§11 blocks cannot supply these patterns" (across blocks) lose their basis; all common-ratio arithmetic (§§2–4) stands.
* (V) itself, Hu (Hexagon 2612.02171v1) and the narrative "why not Hu" paragraph: not audited (Assessment only).

## Fixes (none MUST for correctness; prioritized)

1. **SHOULD — phase in the arithmetic versions.** §1 says the arithmetic statements need neither height bound nor
   comparability; it should also say they still need `j→1` profinitely (or `j≡1 mod ord_{hAB}p` on bounded-N
   subsequences) to turn "N bounded" into E. Without it, a fixed ratio with `hAB|1+kp^{1+M}` gives triples/pairs with no
   E. Proposed text: "…neither a height bound nor comparability of orders is needed there; the profinite phase is."
2. **SHOULD — scope of the timing tolerance.** Test 1 "Even growing timing errors about doubling are allowed (§2)": (3)
   covers the `1:2:4` (doubling) pattern only (`a=2j−s, b=2s−r`); no tolerance is proved for `1+M,1+2M,1+3M`. Say so.
3. **SHOULD — dependency line in §0.** Add "geometric versions rest on RETURN §1 bounded-gap extension (unreviewed), not on
   the reviewed GEOM §8 repulsion", so a RETURN downgrade propagates (AGENTS §5).
4. **NICE — overlap.** Cross-cite `notes/z109/PAIR.md` (fixed delay), which uses the same gcd elimination
   (`hAB | (…)²/g`) and finds Pell-type quadratic limit exceptions; INVERT's dyadic (multiplicative-2) regime is
   distinct, but the shared mechanism should be acknowledged in one sentence.
5. **NICE.** "take `c=(η/h)²` since `t₁+t₂≤h`" → "since `A/N=t₁/(t₁+t₂)≥η/h`".

Triage BARRIER-SCOPED, STATUS delta none: agreed.

## Coverage

Full read of the 97-line note; every displayed identity/inequality (1)–(5) rederived by hand; §4 topology argument
checked step by step. Replay panel: `h∈{4,8}`, `p∈{5,7,11,13,131,241}`, coprime `A,B`, `N≤200`, `AB≥.02N²`, orders
`j≤80`: 11,652 additive relations, 270,506 triples, 654 dyadic pairs, all consistent; no relations/dyadic pairs at the
failing `(8,11),(8,131),(8,241)` in range (consistent, not a proof). Finite checks are corroboration only.
