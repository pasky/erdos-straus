# Hostile cross-lab review B of z133 COST (Opus, Claude lab; author Astra)

Target: `notes/z133/COST.md` at `e883bdcd8` (diff `64dabdfcc..e883bdcd8` touches only that note; no lane scripts or data).
Read against `notes/z131/SCALE.md` and `notes/z132/GLN.md` §3 at the same commit.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are presentational or scoping. I found no mathematical error in §§1, 3–5, assuming
(CM). Triage **NULL** agreed, STATUS delta none agreed, label CONDITIONAL on (CM) + Dirichlet GRH agreed. No CLAIMED proof,
no major flaw.

## 1. What was checked, line by line (by hand)

**Middle-level algebra (§1 (1)).** `x=(p+k)/4=N+B²=HC=qA`; `(4A−1)(b²+q)=4Ab²+4x−b²−q=4Ab²+p`. `k≡3 mod 8` from `16|b²`, `q≡3 mod 8`.
`q∤b` since `B²≡−N≢0 mod q`; `q∤A` from `q²∤B²+N`; `(k,x)|(k,p)=1`.

**Squarefree reduction (§5 first line).** `(G,u)=(g′a²,u)→(g′,au)`: `x/g′=a²x/G`, so `(au,x/g′)=a(u,a·x/G)⊇a(u,x/G)`; debt does
not increase, `Gu²` preserved. Correct; so minima over all coefficients equal minima over squarefree ones.

**Coefficient restriction given (7).** `f|k` (from `4B²≡−q mod f`), `4x≡p mod f` so `(A/f)=(p/f)(q/f)=−1`.
I: `−G` square mod f, `f≡1 mod 4`, `(q/f)=1` ⇒ `(e/f)=1` ⇒ `e=1`; `G=1` impossible at `k≡3 mod 4`; so `G=q`, which always has
roots because `−q≡b²`. II: `(−pG/f)=1` ⇒ `(e/f)=−1` ⇒ `(A/e/f)=1` ⇒ `A/e` square ⇒ `e=g` (both squarefree, `eg` square).
`G=qg`: `p+4qgu²≡4qg(λ²+u²) mod k`, `(qgλ,k)=1`, so `−1` would be a square mod `k≡3 mod 4`. Correct.

**II minimum b/r.** Displayed lift `G=A/r²`, `u=rb`: `d=(rb,qr²)=r(b,qr)=r²` (q∤b), debt `b/r`, credit A. Minimality: at
`G=g`, `u=dz`, `d|qλ²`, `z≤b`: `4g(u²−λ²b²)≡0`, `(4g,k)=1`, so `u²−λ²b²=jk` with `|j|<max(d²,λ²)` (note's `d²+λ²` is
fine), and `u²−(λ²+j)b²=jq`. If `j≠0` then `λ²+j>0` (else LHS ≥0 > RHS or `u²=jq<0`). Counting `(λ,j)` pairs
`≤p^{η}·p^{4η+o(1)}` (since `d≤qλ²`), each a norm equation with `p^{o(1)}` solutions: `p^{5η+o(1)}` b deleted. `j=0` gives
`u=λb`, `d=λ(b,qλ)=λr`, debt `b/r`. Correct.

**Deleting large λ.** `ρ(l^{2a})≤2l^{v/2}` if `v=v_l(N)<2a`, `=l^a` if `v≥2a` (odd l), so `ρ(λ²)≤4^{ω(λ)}(λ,N)` holds.
Middle range `p^{.5−η+o(1)}+p^{.4+o(1)}`; for `λ>p^{.4}`: `B²−qgλ²=−N`, `qg` squarefree nonsquare (`q∤g`), `qg≤p^{.2+o(1)}`.
Correct.

**Pell bound (§5, used four times).** `U²−mV²=d≠0`, polynomial heights: `U+V√m` is integral in `ℚ(√m₀)` with norm d; at most
`τ(|d|)²` (indeed `≤τ(|d|)`) ideals; generators of one ideal with both embeddings in `[p^{−C},p^{C}]` differ by `O(L)` units
(fundamental unit ≥ golden ratio, sign ±). Square m: nonzero factorization. Applies also when `qj` is a square (`j=qs²`),
covered by the factorization branch. Correct; no regulator lower bound needed beyond the absolute one.

**Type I bound (2) > p^{1/8−ε} (the "direct complementary" bound).** Case 1 `u≤p^{.75−ε/2}`: `j=(1+4qu²)/k≤p^{.5−ε+o(1)}`
since `k>X²=p/L^{120}`; `(2qu)²−qjb²=q(jq−1)`, `jq≠1`: checked identity. Case 2 `u>p^{.75−ε/2}`, `z≤p^{1/8−ε}`:
`v=A/d=Az/u≤p^{3/8−ε/2+o(1)}`; `4qv²(1+4qd²z²)=4qv²+(4qA)²z²≡4qv²+p²z² mod k` (from `4qA=4x≡p`), so (8) holds; `(z,v)` pairs
`p^{1/2−3ε/2}`, each with `p^{o(1)}` divisors k, k determines b. The two cases cover all `z≤p^{1/8−ε}`. Balancing the two
costs (`U₀²/p` vs `pZ²/U₀`) shows 1/8 is the optimum of this two-case method, not an artefact. Deletions are
`p^{1/2−Ω(1)}` against `X/(M₀L^{C₀+20})=p^{1/2−o(1)}`. Correct. Note the 1/8 bound genuinely depends on (7): with an
unknown squarefree `G` up to `x`, case 1 collapses (j ≈ Gu²/k).

**Supplies and banks (§3).** `q≡4−p mod 16`, `p≡1 mod 8` (all six Mordell classes) ⇒ `q≡3 mod 8`, `N≡1 mod 4`; `p≡1 mod 3`
⇒ `N≡2 mod 3`; `q≡l₀−p mod l₀²` ⇒ `l₀∥N`; `(−N/q)=(−p/q)=−(p/q)=−(q/p)=1` (p≡1 mod 4). GRH count: modulus `48l₀²p`, main
`≍L^{6K}`, error `O(L^{4K+2})`. F-bank independence: for `f≡1 mod 4`, `f↦(h/f)` coincides with a product of the constraint
characters only if the squarefree kernel `h₀` is in `⟨−1,p,q,−N⟩` mod squares; `h<p`, `(h,q l₀)=1` and `l₀∥N` force `h₀=1`,
contradiction. Probability `≤.51`, union bound `2e^{n(.01+ln .51)}→0`, collisions `O(n²/L^{49})`. Correct.
Exponent hierarchy `.75>.70>.65>.6` checked: each tested sub-product has log `o(·)` of the next cutoff; the P-bank losses
`(X/P)L2^{−L^{.70}}` beat the F-cost `exp(−O(wL^{.65}))`. Correct.

**Packet count (5).** Triples: `φ(9PF)` (H unit, B fixed) × at `q²`: `φ(q²)` H, `q−1` B-lifts, C determined × at t: one H,
t B's. Total `φ(9PF)q(q−1)²t=φ(M₀q)t(q−1)≍Mq`, `I_J≍M²`, density `≍1/(M₀t)`. Mass: `dμ=dB dH/(√N H)` ⇒ `≍X/√p=L^{−60}`;
`h(−4N)≫√p/L²`; gives `X/(M₀L^{10})`. `(5)–(6)` ⇒ `X/(M₀L^{C₀+20})` distinct b. Deleting `l₀|B`: `(X/M₀)L^{C₀/2−K/2}`,
negligible for `K>C₀+100`; C₀ is independent of K (no Euler factor at q/l₀ enters). Correct.

**Second CM count (§4), the actual packet import.** `[h,2B,x/h]` has determinant N because `x=B²+N`; content y odd, `y|B`,
`y²|N`, `(y,M₀)=1` as `(N,M₀)=1`; `N′≡1 mod 4`, nonsquare, splitting at `M₀` unchanged; point `z` unchanged by dividing out y;
`(B,h)` recoverable for fixed y. Height `√p/U∈[√q, L^{60}M₀]`, so ≥2 and `p^{o(1)}` (not polylog: this is why (CM) needs subpower
support). Strip masses `O(U/√p)` × `O(1+X/U)` strips, or one narrow cutoff of mass `X/√p` if `U>X`; invariant derivatives cost
`√p/X=L^{60}`. Triples `2φ(M₀)2^{−n}`; main term `(X/(yM₀))2^{−n}L^{O(1)}`; per-triple error is absolute
(`h·N′^{−δ}`), total `p^{1/2−.98δ+o(1)}` since #triples, strips, y's, dyads are subpower. Small divisors: Hölder with
`∑ρ^{3/2}/h≤exp(O(√L+w))` (at `l|N` local factor `1+O(l^{−1/2})`, from `ρ(l²)≤4l`) and `∑1_{pattern}/h≪L2^{−m}` (period
`F_m=exp(O(wL^{.6}))<exp(.01n)`). Correct.

**(CM) extension (§2).** Translate-disjointness verified: for `γ` with `c≠0`, `Im γz≤1/(c²Im z)≤1/2`; integer translates of a
width-≤1/2 strip are disjoint; so the stabilizer-periodization is injective and the main term `μ(Φ)/I_J` and Sobolev norms are
translation invariant. Ledger (4): Cauchy–Schwarz count `J^{2}(2+R)^3`, `4s>2a+3`, `I_J^{−1/2}` probability norm, relative cost
`N^{−δ}J^{β+3/2}`, `J=N^{2α}` ⇒ `(2β+3)α<δ`, `α<1/12` at `β=0,δ=1/4`; norm/mass `L^{120s+30}`. Arithmetic correct.

## 2. Independent replay (toy scale, reviewer-side)

`uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, single process, <2 s, scratch `mktemp -d`
(`/tmp/costrev.tdaSTR/toy3.py`, not committed). 600 random middle levels: 400 shuffled primes `p∈(2·10⁵,2·10⁶)`,
`p≡1 mod 8`, `p≡1 mod 3`, ±1 mod 5, QR mod 7; first three primes `q≡3 mod 8`, `(q/p)=−1`, `q<400`; even B with
`q‖B²+N`, `b²+q<p`, 15 % sampling. For every divisor G of x (not only squarefree) and both types, exact minimum debt via all
square roots mod k and all `d|x/G`. Results:

* identity (1) and `x=qA`: 600/600; squarefree reduction (min over all G = min over squarefree G, both types): 600/600;
* (8) on the minimal I lift at G=q: 600/600;
* (7) relative to the primes `f|k`, `f≡1 mod 4`, `(p/f)=−1` held in 32 cases (170 had such f); in **32/32** the squarefree
  coefficients with a lift were exactly `{q}` (I) and `{g}` (II);
* II minimum `=b/r` in 534/600; the 66 others decompose as 62 minimizers at another G with (7) failing and 5 at `G=g` with a
  valid `j≠0` equation `u²−(λ²+j)b²=jq`, `|j|≤d²+λ²`, `λ²+j>0` (one case has two minimizers). No counterexample to §5.
* Type I minimum `<b/r` in 96/600 (57/156 when `b²<p/16`, 39/444 otherwise). Toy sizes say nothing about p^{1/8}; this only
  shows the remaining I competitor of §6 is not vacuous.

## 3. Challenges and debate

1. **Is the unrestricted bound worth stating?** `p^{1/8−ε}` vs the target `b/r≈p^{1/2−o(1)}` is a large gap; the heuristic
   (root spacing: Type I min `≈k/(2^{ω(k)}τ(A))=b^{2−o(1)}`) predicts the lock for almost all b. The note correctly does not
   claim it. The bound is honest but its interest is mainly that it is unconditional *given* (7).
2. **Is (CM) "mild"?** Translations: yes, trivially. Subpower support height and test norms: the error in SCALE's careful
   sketch is `N^{−δ}[J(2+|ν|)]^{C}` times Sobolev norms, so subpower inputs stay subpower — but this is precisely where a
   specialist must re-check uniformity of the cusp contribution (the test now sits at height up to `L^{60}M₀=e^{O(wL^{.75})}`).
   The note says "assume (3) directly" — right call; keep it.
3. **GLN.** The Ledger answers GLN §3's go/no-go: the new residue constraint (F) costs only subpower level, so any fixed δ
   suffices and a sharper exponent buys nothing here. That conclusion is buried; state it.
4. **Falsifier for the remaining lock.** §6 should name it concretely: the distribution of the least root of
   `1+4qd²z²≡0 mod b²+q` over `d|A` against `b/r`.

## 4. Required fixes (by location)

* **§0 Review:** update to this review (and any others). **§0 Result:** add the quantifier "for `p^{1/2−o(1)}` b in (X,2X)".
* **§2 Ledger:** mark as Assessment, not used by the theorem; add one sentence: "since M here is subpower, any fixed δ>0
  suffices; the GLN-type exponent improvement buys nothing for this construction."
* **§3:** state `q²∥M` explicitly (M₀ already contains q) and that (CM) is used at non-squarefree level, covered by SCALE §2's
  `l^e∥M` paragraph; spell out the F-bank independence in one line (`h₀∉⟨−1,p,q,−N⟩` because `h<p`, `(h,ql₀)=1`, `l₀∥N`).
* **§5:** replace "Take η<.01, also if a larger bound was requested" by "the proof uses η<.01; λ≤p^{η} for smaller η implies it
  for larger"; optional: `|j|<max(d²,λ²)`.
* **§6 (optional):** add the heuristic and the toy observation that the Type I competitor beats `b/r` at small scale.

Optional: §4 `ρ(l)≤2` at `l|N` is in fact `ρ(l)=1`; harmless.

## 5. Not checked

SCALE §2's period/spectral derivation of (1) and hence (CM) itself; the uniformity of BBK/MV inputs at subpower level and
support; GRH prime-character constants; the block lemma's absolute constant C; SCALE §4 (CHARGE) guard at k₀ and the k₂ exit
beyond exponent bookkeeping; priority; no Lean. Toys are not in the asymptotic regime (no F-bank, k not ≍ p/L^{120}).
