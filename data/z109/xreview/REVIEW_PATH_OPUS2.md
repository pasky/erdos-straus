# Independent hostile review (Opus, Anthropic lab) — z109 PATH R2 at `0d29441cc`

Reviewed: `notes/z109/PATH.md` at `0d29441cc645d7ebb8d797778a1df603a42ef102`, i.e. the range `main..0d29441cc`
(`212ecf9b6` R1 + `0d29441cc` R2). The R2 diff from `212ecf9b6` is +78/−0 lines in PATH.md only (§0 R2 lines, §§7–10);
`scripts/z109_path.py` is unchanged by R2. R1 (§§1–6, script) is reviewed separately (`REVIEW_PATH_OPUS.md.live`); I use it
here only as a stated dependency. Author files read via `git show`; no checkout.

## Verdict by claim

| claim | verdict |
|---|---|
| §7 (5): `Z_L=3L+x` ⇔ `px≡−1 mod L` under `x≡2 (4), x<L, L≡3 (4), p≡1 (4)` | **correct** (3L+x≡3 mod 4, <4L). 51769 instance `Z_23=75=3·23+6` replayed. |
| §7 pointwise criterion (6) ⇒ ≥`2^K/(4(r−1))` odd subset products t with `vt≡−p mod 8r` | **correct.** Group `F_r^××{±1}`; parity coefficient 0; for nonprincipal χ′ (either parity twist) `|∏(1±χ′(L))/2|² = ∏(1±Reχ′(L))/2 ≤ ((1±Re mean)/2)^K ≤ (3/4)^K` by AM–GM; inversion gives ≥½ of main term. Mod 8: `v≡p≡1`, L≡7, odd |J| ⇒ t≡7≡−p/v. Mod r and mod 8 together are the whole 4x=8r test. Funded distinct primes ∤v ⇒ `vt | px+1`. |
| §8 (7) family: linear forms, local solubility, residues, signs | **correct.** a,r,8r−5a,a+2r pairwise nonparallel; a=r=1 gives values 1,1,3,3 (fine off 3), a=1,r=−1 at 3, a≡r≡1 at 73 gives 1,1,3,3; all odd. `S/4=2r−a≡5 (8)`, `Z_a=a+2r≡7 (8)`, `Z_b≡3 (8)`, `Z_{2r}=2r+a′≡7 (8)`. Signs re-derived: `p≡−1/(2r) mod a` ⇒ `χ(a)=(r/a)` (a≡1 mod 8); `p≡−1/a_j mod r`, r≡3 (4) ⇒ `χ(2r_i)=−(r_i/a_j)`; both edge products −1 under common σ; row `χ(ab)=−(a/b)(b/a)=−1`. Labels in (1.630Y,1.633Y) (r∈(.4906,.4914)Y), odd, ≡3 mod 73; no selected a,b,r divides one (quotients ≈2.5, 2.4, 3.3 non-integral). |
| §8 extra CRT at (Y,2Y] harmless to all in-budget claims | **correct.** Type I/II, fresh rows, labels and signs at endpoints ≤Y depend only on p mod primes ≤Y; the polynomial-triple exclusion uses p mod 4xy | 4M² only. π is 1 off 73 to all orders (z99 §3), so v_ℓ(M²) = 2⌊logY/logℓ⌋ > v_ℓ(x+1) for unselected ℓ≤Y. `log p≍Y` holds (modulus product of primes ≤2Y; lower bound from untouched primes ≤.48Y). |
| §8 price bound (8): every label-supported t is `t₀∏_{J}L`, `t₀|x+1`, J ⊂ own bank | **correct.** Label prime factors >Y equal the label (label<2Y). Own bank: valuation exactly 1 by the mod-L² lift. Other bank: `L|p(x−x′)`, `0<|x−x′|<L`. Other primes in (Y,2Y]: p≡1, ℓ>x+1. ℓ≤Y: v_ℓ(px+1)=v_ℓ(x+1). 73 and 2 excluded by label residues. |
| §9 many usable pivots (4th moment via multiplicative LS) | **correct.** Coefficients `c_n=#{(s,t):L_sL_t=n}`, n<2.7Y², `Σc_n²≤2N²`; moduli distinct primes ≤Y, all nonprincipal characters primitive; (X+Q²)·2N² ≪ Y²N²; bad pivots ≪ Y²/N² = Y^{.55}. |
| §9 outdegree / connector counts via Heath-Brown | **correct.** Σ_j|Σ_{c∈C}(r_c/a_j)|² ≪ Y^{1+o(1)}N; deviation N/20 in symbol sum = N/40 in count; N/6 − N/40 − N/40 = 7N/60 ≥ N/10. Bad targets Y^{.275+o(1)} + O(Y^{.65+o(1)}) from deletions; per-source deterministic deletions Y^{.65}≪N. Reciprocity valid (a≡1 mod 4). |
| §9 sampling, Hoeffding, conditioning | **correct.** Exponents with N=Y^{29/40}, m=Y^{1/20}: m²/N, mY²/N³=Y^{−.125}, mY^{.65+o(1)}/N=Y^{−.025+o(1)} (thin but o(1)), forbidden triples m³Y^{.35}/N=Y^{−.225} (overcount; only consecutive positions matter), m⁴/N. Hoeffding: |mean|>½ & |E|≤¼ ⇒ a coordinate deviates >1/(4√2) ⇒ ≤4e^{−K/64}=Y^{−15.6}; union over ≤mY tests. Bank draws are independent of pivot draw, so conditioning on the pivot is legitimate; all bad events are bounded unconditionally and union-bounded — no conditioning on a rare event. Connector law: samples uniform, connectors ≤10/N each given samples ⇒ (10/N)^d at d distinct positions. |
| §9 short-hit exclusion | **correct.** Given t, `a_c≡(a_i t)^{−1} mod r_i` fixes ≤1 a in an interval of length .001Y<r_i, hence ≤1 c. List size τ(x+1)·Σ_{j≤.01logY}C(K,j) ≤ Y^{.125+o(1)} (eK/j = e·10⁵). It is fixed before c because p≡1 at every non-bank prime in (Y,2Y] (so the c-dependent outgoing label at the pivot cannot contribute) and ℓ≤Y data are c-independent. Total 10mY^{.14+o(1)}/N=o(1). |
| R2 conclusions: ≥.01logY own-bank primes per success, `log t=Θ(log²Y)`, `u=p^{1−o(1)}`, `x<u<p`, `d<p`, distinctness | **correct.** u=(px+1)/(vt) with log(vt)=O(log²Y)=o(Y); u<p ⇔ x<vt. Distinct via reduced slot ratio x/u (gcd(x,u)=1). |
| §10 comparison `gcd(u,V) | lx−1` | **correct** (u|px+1, p≡−l mod gcd). Comparison only, not a proof input. |
| §0 R2 label PROVED rel. §3 inputs + multiplicative LS + concentration; triage BARRIER-SCOPED; no ES/large-p claim | **accept.** Scope is honest: funding is supplied by CRT, not forced at arbitrary p; no CLAIMED trigger. |

## Independent replay

`data/z109/xreview/rev_path2_toy.py` (reviewer-written, no packages; 7 s, <1 GB):
```
(ulimit -v 900000; timeout 600 uv run --offline --no-project python -B data/z109/xreview/rev_path2_toy.py)
```
Builds one pivot `v→x=2r→a_c` with K bank primes L≡7 (8), L>x, CRT `px≡−1 (L)` but not mod L², `v|px+1`,
`pa_c≡−1 (r)`, p≡1 (8), Miller–Rabin prime p. Checks (5) at every bank prime; DP count over (residue, parity) equals
a **brute-force** count of all 2^16 subsets with `vt≡−p mod 8r` (r=3,7); count ≥ `2^K/(4(r−1))` whenever (6) holds
(r=3,K=16; r=7,K=26; r=103,K=60,70); every brute-force success has odd |J|; sampled successes give exact
`4/p = 1/(dx)+1/(du)+1/(pdxu)` in Fractions. All green. Author script (R1) rerun at `0d29441cc`: green.

## MUST fixes
None for R2.

## SHOULD / minor (author follow-up, not applied by me)
1. §9 short-hit paragraph: say explicitly why the list (8) is independent of c — the pivot's outgoing label
   `2r_i+a_c` depends on c, and it is excluded only because p≡1 was fixed at all non-bank primes of (Y,2Y] before
   successors (§8). One clause.
2. §9 the margin `mY^{.65+o(1)}/N = Y^{−.025+o(1)}` is the binding constraint for m=Y^{1/20}; note it so a later edit of
   ε, β or m does not silently break it.
3. §7: the pointwise criterion is a standard Fourier/AM–GM subset-product covering lemma (Erdős–Rényi/Olson type);
   (2) is the classical n=1 Type I test `k|px+1, k≡−p mod 4x` restricted to `v|k` (as the R1 reviewer noted). A
   one-line attribution avoids an implied novelty claim for the method; the novelty is the family/price bound.
4. §0 R2 label could list Heath-Brown's quadratic large sieve explicitly (used anew in §9 for the connector counts),
   although it is among the §3 inputs.
5. Forbidden-triple count in §9 is an overcount (only consecutive positions form an edge); harmless.

## Non-covered dependencies
* R1 §§3–6 (Type I step-graph exclusion, Type II deletions in §§5–6, fresh-row consecutiveness, §6 edge deletions and
  label-coincidence counts) — reviewed separately; R2 re-uses them with ε=3/10, β=.65 and N=Y^{29/40}, and I checked
  only that the exponents re-instantiate correctly (independent set Y^{.7625}/log⁴Y ≥ N).
* External inputs taken as stated: GTZ finite-complexity, Heath-Brown quadratic LS, multiplicative LS, Linnik, PNT,
  z86 WILD §4 sterile point (π = 1 off 73 to all orders, per z99 §3).
* R1 §2 open remark (other reviewer): at 51769 the edges 73→6 and 6→17 are same-sign; not used by R2.
