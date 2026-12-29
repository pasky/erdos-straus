# REVIEW_MANY_OPUSD — hostile cross-lab review of z131 MANY at `889501821`

Reviewer: Claude Opus (side agent z131-rmanyd), independent of the Astra author. Object: `git show 889501821:notes/z131/MANY.md`,
diff `24920c116..889501821` (touches only `notes/z131/MANY.md`, +15/−7: D-prime range, C≥10⁹, `Φ_{su}` in (H), new §6). Interfaces
read in full: MESH at `dd56f954c` (§§0–5), INTERSECT at `23d29bcd8` (§§0–5), WIDE §§7–8 at `643c46606`, CHARGE §3 (lock (2)).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES and no major flaw found. The fixes below are form and scope fixes plus
one false side remark (§4) and one interface clarification (§2). Triage **NULL** and STATUS delta **none** are right.

## 1. Alignment of §§1–2 with INTERSECT §1 (1), checked line by line

| INTERSECT §1 requirement | MANY instance | check |
|---|---|---|
| `x=MN′∈[p^.049,p^.051]` | `x≍Xsu`, `X=p^.05`, `s,u≤z=2^{w−d/3}≤L^.7` | ✓ (`x=p^{.05}L^{O(1)}`) |
| `M,N′≥x^{1/(2w²)}` | m≥X^.18/2 (Q-pair forces a Q-prime in m/u); k>Z₀=X^{1/w²}>x^{1/(2w²)} | ✓ (this is why the Q-pair weight is there) |
| `0<|ν|≤L` | `ν=u−s`, `0<|ν|<z` | ✓ |
| K, bands, w₁, 16-ratio | identical | ✓; bands lie inside `[L^{10⁹},exp(L^{1−η})]` and are excluded from both 𝓛 and 𝓜* |
| 𝓛 ⊂ `[L^{10⁹},exp(L/exp(w^.98))]`, any subset | 𝓜*=`[L^C,exp(L^{1−η})]`, `C≥10⁹`; `L^{1−η}=L/exp(w^.98)` exactly | ✓ (fix of the earlier `C≥1000` is necessary and correct) |
| β: primes, interval, one class mod `d≤L^10`, `(−pg/k)k^{−σ+iτ}`, `g≤L^10` | class mod `4suB≤4L^{1.41}`, `g|D≤L^.007` | ✓ |
| ξ product of 1-bounded **band-prime** weights | split indicators for g′ on a∈𝒜 | ✓ (MANY omits the words "on band primes"; cosmetic) |
| ≤3 marks per r, `C(C+ν)≢0` | `C∈{−u, 4sub₀−u, 4sub₀′−u}` from `b≡0`, `b²≡−4pg₀` | ✓ by hand: `C≡0` ⇔ `r|1+64pg₀s²`, `C≡−ν` ⇔ `r|1+64pg₀u²`, and `−u` is never bad (`r>L>s,u`). **Replayed** (§5 below): 0 mismatches in 3930 (p,r,s,u,g₀) cases |
| F any Boolean function of the marks met by `mk` | `Φ_{su}((mk+u)/(4su))`: `b≡0 mod r` ⇔ mark −u; `r|F` ⇔ a root mark | ✓; `Φ_{su}` is a function of the met-mark list |
| identity `mk+ν=s(4bu−1)` | `u(4bs−1)+u−s=s(4bu−1)` | ✓ |

Cost of `Φ→Φ_{su}`: O(L/(Cw)) excluded primes ≥L^C, each hit w.p. ≤3/L^C, times truncated weights ≤L^{10}: `O(L^{11−C})` ✓.
Separation (§2): `mk≡u(4sv−1) mod 4suB` forces `u|m` (k>Z₀ prime) ✓; n_u's band part is unique, so `h′=s n_u/a` with `s|h′` ✓;
`C_g`, I_s, lists and Q-counts of n_s are functions of `m/u` because k>Z₀ ✓; R−1 identity ✓ (replayed). Normalized size: `xL^{−200}·L^{22}·B/X·z²` ≤ L^{−170}, well inside the claimed L^{−40} ✓.

## 2. §§3–5 deductions (hand-checked)

* (5): no-hit through (z,Z₀] gives `−w+O(log w)`; per 𝓜* block `e^{−hw}(hw/2)^j/j!≈2^{−hw}`; total `−w log2−(1−log2)w^.98` ✓, and `−2w log2−(1−2log2)w^.98` for two g ✓ (product character `(gg′/·)` nonprincipal as gg′ is a nonsquare ✓).
* `zm=2^{2d/3+o(d)}` ✓; Chebyshev on (6),(8) gives `π·log²z/(zm)=π2^{−2d/3+o(d)}` ✓. All absolute errors (L^{1−C} TV, L^{−80}, L^{−35}, L^{−45}, L^{−89}) stay below L^{−20} after division by `(zm)²/log²z=L^{o(1)}` ✓.
* Independent-copy comparison: incoming classes {0,±b₀} and label classes {1/(4s),1/(4u)} are disjoint off the excluded primes (same computation as the mark check) ✓; per-prime TV O(1/r²), product TV ≤ sum ✓. Off-diagonal no-hit ratio `1+O(1/z)` ✓.
* (4): smallest ⌊a/20⌋ large primes, `2^{qa}≤2^{19q}2^{20qω(e)}`, `e≤(8Xz)^{1/20}≤X^.06` ✓; at `q≤.04 log w`, `2^{20q}≤w^{.555}`, log cost `o(d)` ✓. Truncation at L⁵ via q=12: `4^a(2^a/L⁵)^{10}=2^{12a}L^{−50}` ✓.
* Transfer tail `(1+3^t)Σ_{i≥t/4}15^i(6w)^i/i!` at `t=⌈w^{3/2}⌉`: `exp(−(1/8)w^{1.5}log w+O(w^{1.5}))` beats `3^t` ✓.
* §4 distinct-s step (two-g discard `π z4^d2^{−2w}`, a_s>3d/q Markov with q=⌊.04 log w⌋, T≤2^{o(d)}) ✓. Reciprocity: for odd prime `q|g|b`, `(q/n_s)=(n_s/q)(−1)^{(q−1)/2}=(−1/q)²=1`, so `(n_s/p)=−1` ✓ (replayed: 0 failures/20000).
* §5 spacing: initial successes `(w−d/6+2)log2/log(2−ξ)=w−0.159d+2≤w−d/8` once d≥58 ✓; slack `m′−(w−d/8)−o(d)≥d/20` ✓; per-step failure ≤w^{−.04} in all three phases ✓; `binom(m′,l)w^{−.04l}=exp(−Ω(d log w))` since `m′/l≈10⁴ log w` ✓. Covering criterion (uncovered ≥3λ/4 if an open λ-arc is empty) ✓. CRT orientation shifts `2z_r(n_s/r)^{−1}/r` ✓ (replayed exactly). Union over `z2^d` pairs with the list cost `2^{−w+w^.98}` ✓.
* Lift: integrality, `k≡3 (4)`, `x=AV`, `n_sV=p+(A/g)c²`, `(V,c)=1`, `(U,x/g)=A/g` ✓ (replayed: 1735 toy instances, 5810 roots, all asserts pass). CHARGE (2) with `t=n_s, R=gU², W=c`: left sides `p^{.2+o(1)}`, `p^{.7+o(1)}` < `k≥p^{.95−o(1)}` ✓; W=c>1, g squarefree ✓. Debts `H>4b>b>X/2>c` ✓ strict.

## 3. §6 and the transition to actual arrivals

* MANY's 𝓜* (bands O(w^.3) plus ≤const removals) is a legal MESH M (removal mass <w^.4, fixed before b varies, C≥10⁹≥20) ✓; same η,N,h,j, block convention ✓; MANY's progression with `D|v,D|B`, `B≤L^.01` is a legal MESH class ✓ (MESH allows any v mod B); D-range widened to `[w²,2w³]` covers MESH's `(w²,2w²]` example and keeps `D≤L^{.006+o(1)}` ✓. p in the six Mordell classes ⇒ p≡1 (4) ✓. `log g₀=o(d)` is exactly MESH (4)'s hypothesis ✓.
* Failure is a fixed b-event independent of Φ (fixed thresholds) ✓. MANY (2) = MESH (2) exponent `wI(t)` with error O(w^.4)=o(d) ✓.
* I≤10: `Σ_t e^{wI+O(w^.9)}(π_t2^{−2d/3+o(d)}+O(L^{−20}))≤2^{−2d/3+o(d)}+L^{−10+o(1)}` (w^.9=o(d), #profiles=L^{o(1)}) ✓. I>10: `μ≤L^{−10+o(1)}`, Cauchy with `𝔼W²≤L^{6+o(1)}` gives L^{−2+o(1)} ✓. Plus MESH's O(L^{−30}) ✓. Total `ν(E)≤exp(−c d_*)` with e.g. c=.4, and this is `≪ν(A)` because `d_*≫w^.98` ✓. MESH (4) second line then gives `(X/B)L^{−(2log2−1)−o(1)}` distinct good arrivals ✓. The closing caveat (no unweighted count at c) is correct and needed.

## 4. Required fixes (by location)

1. **§0 Result/Scope (form).** §6 — the actual-arrival count with two strict drops `(1,H)→(H,b)→(bs,c)` — is the note's main new deliverable but is absent from Result and Scope. Add one sentence with its hypotheses (six Mordell classes, squarefree g₀ with `log g₀=o(d)`, `D|v,D|B`, MANY's 𝓜* used as MESH's M) and its scope (fraction `L^{−(2log2−1)−o(1)}` of the progression, fixed p, no third drop, no count at c).
2. **§0 Label / Theorem (form).** The Theorem still says "Under (H)" while the label says PROVED rel. INTERSECT. Write "By INTERSECT (1) in the form (H)". Name Hughes §§4–9 **proof internals** explicitly (the decisive input, via INTERSECT), and state that INTERSECT `23d29bcd8` and MESH `dd56f954c` are themselves `Review: none`, so any master-file quote must carry "rel. unreviewed INTERSECT, MESH". Update `Review:` to cite this file.
3. **§4 sieve (false remark).** "the remaining primes through z (all exceed B)" is false in general: B≤L^.01 may have prime factors in `(z^δ,z]` when `z^δ<L^.01` (δ small). Either fix δ with `z^δ>L^.01` (e.g. δ=.02, still fine for the lower fundamental lemma at level z^{1/2}) or note that the O(1/δ) such primes have fixed digits and delete O(z^{1−δ}/δ)=o(z/log z) multipliers. Harmless, but it must be corrected.
4. **§2 interface (clarification).** α (via `C_g(m/u)`, I_s and the exact 𝓜*-lists of n_s) and γ (lists of n_u) depend on residues of m, h′ **at the marked primes**. INTERSECT (1) is stated for arbitrary 1-bounded α,γ and its Limit paragraph forbids only dependence on the observed mark list, so the use is within the statement; but say so explicitly, because INTERSECT's model starts with constants on the extra SL₂ space. Its reviewer must confirm that the masked difference is bounded uniformly in the endpoint vectors (INTERSECT §2 "endpoints (8.3) do not change"). I did not verify that.
5. **§6 first sentence (wording).** "take the progression and prime set above in MESH §1" reads backwards; write "use MANY's 𝓜* as MESH's M and MANY's class v mod B as MESH's ℬ, with the same C≥10⁹".
6. *Optional.* Mention that the `o(d)` absorptions (e.g. `w^.98=o(d)`, `w^{−.1}/ξ≤w^{−.04}`) only start at `log w≳650` (`log log log p≳650`); "Ineffective" already covers this. Add Stirling/Chebyshev/Markov to the elementary inputs. Add "on band primes" to ξ in (H).

## 5. Replays and coverage

Scratch `mktemp -d /tmp/manyrev.XXXXXX`, `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 120`, one process, under 10 s:
(a) Type II lift identities on 1735 random toy (p≡1 mod 4 near 10⁶, g|b squarefree, all-split n_s) instances and all their 5810 roots;
(b) `(g/n_s)=1` for g|b, 20000 cases; (c) mark/exclusion equivalence, 3930 cases with r∈[10³,3·10³]; (d) the R−1 = Σλ(k)C(n/k) identity and the `2^{1+a}` absolute bound, a≤200; (e) the exact CRT subset-sum/orientation formula at n=44659=17·37·71.
Parameter arithmetic (exponents, spacing count, onset scale) was done by hand plus a short float check.

**Not checked:** INTERSECT's proof (Hughes internals, SL₂ register model, transfer); MESH §§2–5 proofs (only its stated interface (1)–(4) was used); COVER §1's near-period bound in the middle phase; CORREL §3 Perron and §2 prime-character inputs; WIDE §8.2/8.3, only compared structurally. There is no numerical falsifier at feasible scale (d≥1 needs w≈4300).
