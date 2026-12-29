# Hostile cross-lab review (Opus) — z132 PUSH at `f4b35986b`

Reviewed: `git show f4b35986b:notes/z132/PUSH.md` (the only file in `471e59584..f4b35986b`; the lane committed no
scripts or data). Cross-read at the same pin: MESH §§1–2 (incl. §2 supply, discrepancy/Markov step, (5)), THREE §§0–2,
CHARGE §3 (unrestricted lock), WILD z127 §2/§2.1. MESH and THREE are byte-identical to the current master checkout.

**Verdict: ACCEPT-WITH-FIXES.** One genuine (repairable) proof error in the general §1 Lemma, which does not affect the
application; one material framing issue in §0/§4 (the "positive proportion" branch is almost entirely paid by
elementary exits); scope and notation fixes. No CLAIMED proof, no major flaw. Triage NULL agreed; STATUS delta none agreed.

## 1. §1 dual Type II lock — line-by-line

Checked by hand:
* Exhibited lift: `p(1+dy²) ≡ p+4Gd²y² (mod k)` from `4x≡p`; `a=(dy,d)=d`, credit `x`, debt `y`, `v=1`. ✓
* `W₂` lift `F=G/s²`, `u=dsy`: `4Fu²=4Gd²y²`, `a=(dsy,ds²)=ds²`, debt `y/s`, credit `x`. ✓
* `W₁` lift (`4|d`, `d/4=gt²`): `F=g,u=ty`, `k|1+dy²`, `a=t(y,4Gt)`, debt `y/(y,Gt)` (y odd), and `S(d/4)=t`. ✓
* Congruences: `py²≡−4G`, `xy²≡−G`; multiplying by `v` (using `Fav=x`, `(x,k)=1` as `k<p` prime) gives
  I: `k|y²v−4Gaz²`, II: `k|v+az²`. ✓ I-equality case ⇒ `dy²=4Fu²`, `F=ge²`, `ea|(ty,4Gt²)`, `z≥W₁`. ✓
* Large-a branch: `Fv²≤x²/a²≤16C²G²W⁴`; I: `Fv²y⁴+4G²z²` is exactly the LHS of (2) ⇒ impossible; II:
  `Fv²y²=Gz²` ⇒ `(y/(y,z))²|G` ⇒ `z≥W₂`. ✓
* Large-v branch, I: `1+4Fa²z²<k`. ✓ (in fact `y²v≥k`, so `Fa≤Cy²`.)
* **Large-v branch, II — ERROR (repairable).** The note bounds `Fa²≤4C²y⁴` from the unified `v≥k/(2y²)`, and then
  claims `k|Fa²z²y²−G` "forces equality by (2)". But `Fa²z²y²≤4C²W²y⁶`, and this is `<16C²G²W⁴y⁴` only if
  `y≤2GW`. When `W=W₂` this holds (`G≥s²` ⇒ `GW₂≥sy≥y`), but when `W=W₁<W₂` and `y>2GW₁` (allowed by the Lemma as
  stated, e.g. `G=1,2`, `y=15`, `W₁=3`) (2) does not imply it. **Repair:** in II the congruence `k|v+az²` gives directly
  `v≥k/2` or `az²≥k/2`. The second goes to the large-a branch (`a≥k/(2W²)≥k/(4GW²)`); in the first `Fa≤2C`, so
  `Fa²z²y²≤4C²W²y²<k` by (2), and equality `Fa²z²y²=G` gives `y²|G`, `W₂=1`. With this one-line change the Lemma holds
  in full generality. I found no counterexample: 7 constructed instances in precisely this regime (§5) all have minimum `W₁`.
* "An even y would never minimize": correct as a statement about the exhibited II lift (I lift `F=d,u=y/2`, debt `≤y/2`).
  Please phrase it that way.
* (3): `k=(py²+4G)/m`, `kh=1+dy²`, `4Gd=p+k`, `k≡3 (4)`, `k<p` if `m>y²`, `4G<p`; `C≤m/(2y²)`; with `G≍m/h` the
  condition (2) is `p^{4α+4β−2γ}` vs `k≥p^{1+2β−α}`, i.e. `5α+2β−2γ<1`. ✓

## 2. §2 prefix — locks, coefficients, gcds, thresholds

* `m≡11 (20)`, `H≡3 (10)` ⇒ `H²≡9 (20)`, `20|m+H²`. `p≡1 (8)`, `m≡3 (4)` ⇒ `d=(5p+1)/m≡2 (4)`, so `W₁=∞`. ✓
* `(H,m)=1` ⇒ `(H,G)=1` (H prime to 10) ⇒ `W=W₂=H`, and `GH≥y` so the §1 error above is not triggered. ✓
* `H≤16X+¼<17X`, `m≥1024X²>H²`; `4G<p`. Lemma (2) at `k₁`: LHS `≤m⁴H⁴/100·O(1)≤p^{.696+o(1)}`, `k₁≥64p^{.976}`. ✓
  (`1024` is more than needed for `m>H²`; it also gives `G/H>3X`.) ✓
* `k₀`: `t x₀=p(t+1)/4+G²`, `t≡3 (8)` ⇒ `(t+1)/4` integral; `(G,x₀)|(G,(t+1)/4)=1`; `k₀≡3 (4)`; CHARGE §3 (2):
  dominant term `≈4t³G⁸/p≤p^{−.008}L^{48}·20^{−8}` → holds eventually (0.992<1 is the binding exponent; it is what fixes
  `.124`). `t|G` impossible (else `t|p`). ✓
* Orientation: `(2G)²≡−p (t)` ⇔ `H²≡−m±10z`; product `m²+100p`; nonresidue ⇒ exactly one factor a nonzero square;
  `4H−1` unit for one of `±H₀`. ✓ `m²+100p≡5 (8)`, `≡1 (5)`, prime to p; squarefree part `≡5 (8)` so `∉{1,3}` ⇒ the
  t-character is ramified outside `{2,3,5,p}`, independent of the class mod 120 and of `(t/p)`. With `t≡3 (8)`,
  `(−p/t)=−(t/p)`. Joint density `1/4` in one class mod 120; reciprocal mass over `(L⁸,L¹⁶]` `≍1`. ✓
* `t≡1 (15)` ⇒ `3,5∤(t+1)`, so sieve primes of `(t+1)/4` are `≥7`; primes of m: never 2,5; at 3 one of two classes. ✓
  Coincident exclusion at `r|m,(t+1)/4` collapses to `H≡0`. ✓ Survival `∏(1−2/(r−1))≫w^{−2}`; Bonferroni order
  `≈100w`, `exp(O(w²))` terms and moduli, GRH errors `p^{−.025+o(1)}` (q-range `p^{.05−o(1)}`). ✓ Second moment
  `O(1)`, mean `≫w^{−2}` ⇒ fraction `≫w^{−4}`. ✓ Large `r|m`: `r|P` or `r=q` impossible (`r|4H−1`); `(L²,L⁴]`
  costs `O(L^{−1})`, `r>L⁴` costs `O(L^{−2}+L²/Q)`. ✓
* `Pq≡11 (40)` ⇔ `H≡3 (10)`, compatible with MESH's `Pq≡−1 (4)`. ✓

## 3. §3 assembly

The replacement of MESH's old-t population is sound as argued: MESH §2's Markov step makes the discrepancy-failing q an
**absolute** `≤L^{−.2}` fraction of all conditioned q (computed before any old-lock test), hence `o(w^{−4})`, so the
`≫w^{−4}` (5)-subfamily keeps `≫2^J/B` roots each. The weight lower bound (MESH (5)) changes only by constants; MESH's
upper bounds (2),(3) are on the ambient progression; the (P,q,b) multiplicity argument is unchanged. THREE §2 uses H
only as the credit at the MESH second level; I found no use of the old t at H downstream. `X L^{−.391}` distinct b
follows from MESH (4) with `B=D=L^{.004+o(1)}`. Not re-audited: MESH's own internals, MANY/REACH/SIDESTEP/INTERSECT and
the Hughes adaptations (inherited CONDITIONAL, correctly labelled).

## 4. §4 density and the earlier exits — material framing issue

The BV/PNT incidence count is correct (one class mod `840m`, `Σ1/(m−1)∼log(12/11)/8`, `≤9` such m per p), so the
branch has positive lower relative density in each hard class. **But this proportion is essentially all paid
elementarily:**
* `p≡4 (5)` (hard classes 169, 289, 529): for **every** m in (4) there is the explicit ES solution
  `4/p = 1/(5N)+1/(sN)+1/(5spN)`, `N=(m+p)/20`, `s=(5p+1)/m` (TRYHARD NF1 with X=5,Y=1; I re-derived it; 318 exact toy
  checks). No sign or primality of m is needed.
* `p≡1 (5)`: by WILD §2 (quoted, its mechanism not re-checked here) payment unless all prime factors of `(5p+1)/6` are
  `1 mod 5`. Such p have relative density **zero** among primes (upper-bound sieve of dimension 3/4 on shifted primes;
  Assessment, standard, not written out). Sample: 199 of 1,462 random hard `p≡1 (5)` in `[10⁵,10¹⁰]` are residual; the
  naive X=5 identity alone covers 787 of the others (WILD's extra cases use its labels, not that identity).

So the §0 sentence "positive relative proportion ... not necessarily on a positive proportion without the easier
exits" understates: without the exits, the branch is (expected/standard-sieve) density zero. This does not affect any
proved statement, but the §0 Result should say it.

## 5. Replays (all `uv run --offline --no-project`, `ulimit -v 2000000`, one process, < 2 min each, mktemp scratch)

Brute-force minimum debt over both types, all `F|x`, all `a|x/F` with exact `gcd(az,x/F)=a`, all `z≤W` (complete for
debts `≤W`):
* (A) 60 random §1/(3) instances (`p` hard, `10⁷–10¹¹`, `h∈[1,40)`, `y∈{1,…,15}`) satisfying (2): minimum `=W` in all,
  full-credit minimizer present whenever `W=W₂`; 2 had `W₁<W₂`.
* (A2) 7 constructed instances in the regime of the §1 error (`4|d`, `1<W₁<W₂`, `y=15>2GW₁`, `G∈{1,2}`, (2) true,
  `p≤4·10⁹`): minimum `=W₁` in all — the Lemma is true there; only the proof step fails.
* (B) 40 §2-shaped prefixes (`m|5p+1`, `m≡11 (20)`, `H≡3 (10)`, `(H,m)=1`, `m>H²`): all identities, `d≡2 (4)`,
  `(H,G)=1`, `k₁≡3 (4)`, `0<k₁<p` asserted; 5 satisfy (2) and have minimum H with full credit.
* (k₀) 30 CHARGE locks `k₀=(p+4G²)/t`, `t≡3 (8)` prime, `(G,(t+1)/4)=1`, CHARGE (2) true, `G∈[2,8)`: minimum G with
  a credit-1 Type II minimizer, `t x₀=p(t+1)/4+G²`, `(G,x₀)=1`.
* (D) 593 orientation checks mod `t≡1 (15)` with `(−p/t)=1`, `((m²+100p)/t)=−1`: exactly one square factor, a root
  with `4H−1` a unit, and `p+4G²≡0 (t)`.
* (C) 318 exact-fraction checks of the `p≡4 (5)` identity; WILD residual sample as in §4.

**Not checked:** asymptotic ranges numerically (vacuous); GRH/BV/Hughes inputs; MESH/THREE internals beyond the
interfaces in §3; WILD §2's `p≡1 (5)` payment mechanism; the dimension-3/4 sieve bound; priority.

## 6. Required fixes (by location)

1. **§1 proof, "For large v … In II":** use `v≥k/2` from `k|v+az²` (or add the hypothesis `y≤2GW`); as written the
   step fails for `W=W₁<W₂`, `y>2GW₁`. Note that the application has `W=W₂`.
2. **§0 Result and §4 "Earlier exits":** state that for `p≡4 (5)` the whole branch is paid by the explicit identity
   above, and for `p≡1 (5)` it is unpaid only on WILD's residual set, of relative density zero (Assessment/sieve);
   replace "not necessarily on a positive proportion" accordingly.
3. **§0 Scope / §3:** say explicitly that the new decrease is prepended at the **top** of THREE's chain: the terminal
   debt z and its interval are unchanged, so "four vs three" is not progress toward debt one.
4. **Notation:** m (divisor of `5p+1`) vs MESH's `m=Pq`; t in `W₁` (`d/4=gt²`) vs the prime t of §2; in §2 "(2) follows"
   say §1 (2) (CHARGE also has a (2)).
5. Minor: "An even y … would never minimize" → "the exhibited II lift would not minimize"; consider committing a toy
   script for §1 (none in the lane).

Triage: **NULL** (partial descent on a branch), STATUS delta none — agreed.

## Appendix: replay script (core; `k0.py`/`wild.py` reuse its helpers)

Core helpers: Miller–Rabin + Pollard rho factoring, `divisors`, `S(n)`, and
```
def mindebt(p,k,Zmax):            # unrestricted min debt <= Zmax at direct level k
    x=(p+k)//4; best=None; wit=[]
    for F in divisors(x):
        xf=x//F
        for a in divisors(xf):
            for z in range(1,Zmax+1):
                if best is not None and z>best: break
                u=a*z
                if math.gcd(u,xf)!=a: continue
                for T in (1,p):
                    if (T+4*F*u*u)%k==0:
                        if best is None or z<best: best=z; wit=[]
                        if z==best: wit.append((T,F,a,F*a))
    return best,wit
```
Instances generated from (3): choose y,h, take `m|ph+1` with `4h|m+y²`, `m>y²`, `G=(m+y²)/4h`, `d=(ph+1)/m`,
`k=(py²+4G)/m`; compute `W₁,W₂`, test (2), compare `mindebt(p,k,W)` with W. Seed 132.
