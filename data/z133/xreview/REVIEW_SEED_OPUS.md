# REVIEW_SEED_OPUS — hostile cross-lab review of z133 `SEED.md` at `495db1976`

Reviewer: Claude Opus (side agent z133-rseed), reviewing Astra-authored work. Source: `git show 495db1976:notes/z133/SEED.md`
(178 lines). The SEED commit touches only the note: no scripts or data for SEED in `64dabdfcc..495db1976`. Hughes text:
local `h.txt`/`h.pdf` (SHA-256 `a30be129…5bda`, matching WIDE §0), pp. 23–33 (§§4–8 through (8.5)).

**Verdict: ACCEPT-WITH-FIXES.** The new step in §§2–3 is correct: a Singleton-type code bound for the dirty raw
Schur sum, which makes Hughes's band spacing unnecessary. I re-derived it line by line and found no mathematical error.
The required fixes are about presentation, onset and scope. **No CLAIMED proof of ES; no major flaw.**

Triage: NULL is acceptable (WAVES only, STATUS delta none). The label CONDITIONAL is correct.

## 1. Coverage

**Re-derived by hand**
* §2 in full: the new test (3), the bad-measure estimate replacing (8.5), the code step, and the Schur bound (5),
  including the numerology.
* §3 at ledger level: every parameter margin, the comparison and clean terms, the path and state counts, the
  major-arc exceptional-set moment, and the GRH conductor conditions.
* The inherited Hughes interfaces: (4.1)–(4.3), (5.2)–(5.6), Lemmas 25–27, (7.1)–(7.2), (U1)–(U5) and (8.5),
  checked against the text.
* The §1 integrality and gcd identities (2), the mod-4 classes and the debt sequence H > b > c.
* §4's m₀ bound, Chebyshev step, class-modulus bound and inversion truncation.
* §5's T^75 union count and interval condition.
* The use 1 and use 2 parameter compatibility.

**Toy replay** (exact rational arithmetic; `uv`, `ulimit -v 1000000`, `timeout 45`; scratch `mktemp -d`, one process,
under 1 s). The script is reproduced in §5 below. It builds random small "bands", source lists G′, excited sets E′
with random lines λ′, free tuples and slope ϱ. It enumerates all successful (omission, excited tuple, h), meaning
line conditions plus `h+jr∈[1/16,16]`, and for every pair agreeing on a proper subset C it checks three things:
* `j₁−j₂ = −H·T_f(DZ₁−D′Z₂)`;
* `h₁≡h₂ (mod H)`;
* `‖T_f(DZ₁−D′Z₂)r‖ ≤ 16/H`.

Result: 3246 successes, **10171 pairs, 0 violations**. One "violation" appeared in a first run that used floating
point; it was a precision artefact (N·r with N ~ 10²⁰) and disappeared under `Fraction`. This is evidence for the
algebra only; it says nothing about the asymptotics.

**Not checked**
* Hughes §8 Lemmas 31, 33–35 and (8.6)–(8.12), beyond confirming that the stated parameter dependences are the only
  changes.
* WIDE §7 and CORREL §6 internals, beyond comparing SEED's use with CORREL §6 (5) and its central-integral bound.
* The GRH input itself.
* The §1 minimality claim via CHARGE §3 (2).
* CUT §2 / DENSE §2 / PRIMITIVE §§1,4–6 internals in §5: the old-lock test, the CRT cosine discrepancy, the E-test
  and rank, and the distinct-c count with V₆, t₆.
* The KIT §1 bank comparability claims in use 2: only the counts N·D₀ ≍ |Ω|/l and the per-q bound ≪2^J₀/R₀ were
  checked.
* Priority; effective onset.

## 2. §2 — the code step, re-derived

Setting (Hughes Lemma 27, raw, I≠∅). Fix the source `t=(z′,G′,E′,λ′)`, good. Let `P=∏G′` and `j=det(z′,z)=P−Db`,
with `b=H·Z·T_f`, where H is the excited product on C, Z the excited product on I∖C, and T_f the free product.
Write `z=jw+hz′` with `h+jr_{z′}=τ(z)/τ(z′)∈[1/16,16]`.

1. **h mod each excited prime.** At an excited `q=b_i` we have q | b, so `j≡P≢0 (mod q)`, since q∈E′ and E′∩G′=∅.
   The map `h ↦ [Pw+hz′]_q` is injective on F_q and misses only `[z′]_q`. So `[z]_q=λ′_q` is impossible or fixes
   `h mod q`. The class depends only on (z′, P, q, λ′_q), not on D, Z or T_f. This is correct and matches Hughes p. 28.
2. **CRT.** The primes on C lie in distinct bands, hence are distinct. Two successful pairs that agree on C therefore
   have `h₁≡h₂ (mod H)`.
3. **Subtraction.** We have `j₁−j₂=−H T_f(DZ₁−D′Z₂)`. Subtracting the two ratio conditions gives
   `|(h₁−h₂)+(j₁−j₂)r|<16`. Dividing by H gives `‖T_f(DZ₁−D′Z₂)r‖<16/H`. Every band prime exceeds e^W, so
   `H>e^{|C|W}`, and the bound `<16e^{−|C|W}` contradicts (3) unless `DZ₁=D′Z₂`. This is correct.
4. **Unique factorization.** D, D′ are products of primes in G′; Z₁, Z₂ are products of primes in E′, which is
   disjoint from G′. So D=D′, which gives the same omission because `D=P/a`. Also Z₁=Z₂, and since the bands are
   disjoint this gives the same b_i on I∖C. This is correct.
5. **Code count.** The map (omission, tuple) ↦ C-projection is injective, so the number of successful pairs is at
   most `∏_{i∈C}|E′∩P_i| ≤ B_*^{|C|} ≤ B_*^{.9k+1}`, since `|C|=k−⌊k/10⌋≤.9k+1`, with equality at k=10. Each pair
   has ≤16 positions by (4.2).
   * Equivalently, the successful tuples form a code of minimum Hamming distance >⌊k/10⌋, and the count is the
     Singleton bound.
   * **Only one C is needed** for the count. Imposing (3) for all such C is harmless (cost 2^k) but unnecessary.
6. **Measure (replacement for (8.5)).**
   * Per free tuple and fixed C, there are ≤`(J+1)^{2K}e^{4mW}` tests, with `m=k−|C|` and `|P_i|≤e^{2W}`. Each
     fails on measure `≤200e^{−|C|W}`, because the multiplier is a nonzero integer.
   * Exponent: `4mW−(k−m)W=5mW−kW≤−.5kW` when `m≤k/10`.
   * For k<10, m=0 and the bound is `e^{−kW}`. Uniformly the cost is `≤2^K(J+1)^{2K}·200e^{−W}=f^{−1+o(1)}`,
     using `K log λ=λ^{o(1)}=o(W)`.
   * Then Markov at f^{−.25} on the free mass (total mass exactly 1 by (U4)) gives `f^{−.75+o(1)}` per I. Summing
     over 2^K sets I gives `f^{−.75+o(1)}`, which is ≪f^{−1/3}.
   * The first test costs `2(J+1)^K Y′^{−1/2}`. This is correct, with ample margin.
7. **Schur bound (5).** In (7.2) the omission weight is (J+1)^{−K}, the excited weight `1/V_i≤3K`, and the free
   masses `ν_i≤` test masses. The exceptional branch allows all omissions (average 1) and B_*^k tuples. Log of the
   first term:
   * the leading part is `−.37K log λ + .9K(.40 log λ+log 2K) + K log 3K + .4 log λ + O(log K)`;
   * this equals `−.01K log λ + O(K log K) + .4 log λ`, which is ≤ `−.008K log λ` once K→∞ and
     `log K=o(log λ)`.

   The second term is `exp(O(K log λ)−W/4)`, which is negligible. The margin `.9·.40=.36<.37` is tight but correct.
   * The mirror for Bk uses goodness of the target state s. Hughes's A(s,t) has 1_good(s)1_good(t), so this is
     correct.
   * At least one of F, Bk is small when (S,I)≠(∅,∅). Using `K log λ≥10⁸ log U`, the norm is
     `≤4e^{−.004K log λ}≤U^{−4·10⁵}`, which is consistent with "saves more than U^1100".
8. **Spacing is used nowhere else.** Hughes (U5) states that spacing "is used only for good states below", i.e.
   only in (8.5) (p. 33). Lemma 27's comparison term needs only `p_*∤D` and `p_*>f`, not that p_* be largest. So the
   §2 claim "This is the only use…" is **correct**.

Parameter margins (§2 display), checked for `K=⌊.01Z/log Z⌋` and `log U=10¹²Z(log Z)²` under
`w≥10²⁴(log Z)³` and `w≤Z` (the §1 condition `w²≤Z` is not needed for these):
* `K log λ≥10⁸ log U` needs `w≥10²²(log Z)³` ✓;
* `K log K≈.01Z=o(log U)` ✓;
* `log Z≤(w/10²⁴)^{1/3}=o(w)`, which gives `K, log U=λ^{o(1)}` ✓;
* `log f=W=e^{.01w}/2≫log U` ✓.

Mertens: `V_i=log(1+1/(K+i−1))+O(1/W)∈[1/(3K),2/K]` ✓.

## 3. §3 — the determinant transfer at ledger level

**Model moment**
* Clean part. `Y′m(a)≤(Y′/a)(3K)^K≤(3K)^K` on supp ψ₀, so the stated `4(3K)^K` is conservative.
* The Fourier bound with arcs (T_arc, 2T_arc/Y′) is correct: Dirichlet with `Q=Y′/T_arc≥1` gives a denominator
  `>T_arc`.
* The tail beyond `T_arc/2` is negligible against the normalized trivial bound O(1).
* Forced prime `≤3K/f`.

**Comparison terms**
* `B_*^K T_arc³(f^{−1}+Y′^{−.1})` with `K log B_*=o(W)`.
* The geometric mean is `≈e^{−.05W}`, which beats every fixed U power ✓.
* Sum over `4^K=U^{o(1)}` sectors, giving `M_R^{1/(2R)}≤U^{−950}` ✓.

**Lemma 32 ledger**
* `log d₀≤2WKJ=λ^{.38+o(1)}≤λ^{.39}` ✓ and `log Y′≤2KW=λ^{.01+o(1)}` ✓.
* Path joint modulus: log `≤2WK(J+1+2R)=λ^{.41+o(1)}` ✓.
* Path mass: `RKJλ^{.02}=λ^{.79+o(1)}` and `R log d₀=λ^{.79}` ✓, both o(λ).
* (8.11): `KJ log λ=λ^{.37+o(1)}=o(R)` ✓.
* Test boundaries. The new goodness indicator is a threshold on a step function of r′. Its breakpoints are those of
  `exp(O(KW))=exp(o(λ))` distance tests with integer multipliers `exp(O(KW))` ✓.
* `UY′<exp(λ^{.95})` (primitivity) ✓; band primes `>e^W>S≥|ν|` ✓; arc denominators `UT_arc<f` ✓.

**Major arcs**
* The mechanism is that of CORREL §6 (5): an exceptional-set high moment for B_λ, then GRH on the large-prime
  polynomial N_β.
* SEED's K-growth bookkeeping `(j!)^K(e^{O(K log 3K)}/Y′)^j` is correct: coefficients are `≤(3K)^K` per factor and
  the bands are disjoint.
* With `j≈2λ/log Y′=O(λ^{.99})`, we get `j(log U+K log λ)=o(λ)` ✓.
* Conductor: `4U⁴T_arc<p` ✓.
* `L≤x^{.001}` holds even at `Y=X=L^{1000}`; it is stronger than CORREL's `log p≤x^{.011}`. Then
  `1/24−2·.0011>.015` ✓.
* This is necessary, not cosmetic: at use 2, `W≈(1000t)^{.01}/2≪t=log L`, so the WIDE §2.3 band-prime GRH saving
  would fail, and the switch to the large-prime saving is the right repair.

**§4 interfaces**
* Class modulus `4suB`: log `≤4Z+4·10¹⁰Z(log Z)²<log(4U³)` ✓.
* `N′≥Y^{.18}≥x^{1/6}` ✓.
* `m₀≥e^{−.01Z−o(Z)}≥T^{−.02}` ✓; the exact exponent-one model mass `V_i∏(1−1/q)` is exact ✓.
* Chebyshev: `T^{−1.98}`; ≥E/24 distinct s, which is ≥T^{1.9} ✓.
* Inversion with `r=⌈100 log U⌉`: tail `U^{−Ω(log r)}` ✓.
* Union `S·2^{100Z}·T²=T^{73.3}≤T^{75}` ✓.
* `Mn_sT^{−8}≤8YT^{−5}` ✓.

**§1 identities** (all ✓)
* `rx₀=p(r+1)/4+H²`;
* `mx₁=H(p+(H/g₀)b²)` via `m+1=4H`;
* `nx₂=bs(p+d₂c²)` via `G₂d₂²=bsd₂`;
* integrality of k₁, k₂ via `16H²≡1 (m)` and `4G₂d₂²≡d₂ (n)`;
* gcds `(H,x₀)=(b,V₁)=(c,V₂)=1`;
* credits H and bs, and debts H > b > c, since `4b<8Y<H` and `c<2Y/T<b`;
* all k_i ≡3 mod 4, using `(r+1)/4` odd and `g₀|H`.

**Use 1 and use 2 counts**
* From (1), `#{b:I_b≥1}≫|Ω|/L`. The exceptions `|Ω|L^{−1.95}` are o of this ✓.
* Use 2: `n_*^{.95}≫l`, so the exceptions are `o(|Ω|/(l n_*))` ✓.
* Bank totals `N D₀≍|Ω|/l` ✓.

## 4. Required fixes (by location)

1. **§0 Scope / §1: onset.** State, as PRIMITIVE §0 does, that this is purely asymptotic.
   * Use 1 is nonempty only when `exp(10²⁴(log t)³)≤.05e^t`, i.e. `t≳10²⁹`.
   * The §2 margin `.002K log λ≥1.9K log K+.4 log λ` (from the .36 vs .37 gap) and `W≫3000 log U` need further
     astronomically large onsets.
2. **§2, code step: spell out the CRT step and the code fact.**
   * Write the CRT step explicitly: h mod H from the individual `h mod b_i`, with the classes independent of D, Z
     and T_f.
   * State the bound `H>e^{|C|W}` and the strict inequality `<16/H`.
   * Say that a single C of size `k−⌊k/10⌋` suffices for the count. The all-C requirement amounts to minimum Hamming
     distance >⌊k/10⌋ (Singleton).
   * The count is `∏_{i∈C}|E′∩P_i|≤B_*^{|C|}`.
3. **§2, bad measure.** "even summing over C the cost is ≤exp(−.5kW+o(W))" is right only for k≥10. For k<10 the
   bound is `exp(−kW+o(W))`. State the `2^k` and `|P_i|≤e^{2W}` factors. (This is a cosmetic fix: the uniform
   f^{−1+o(1)} conclusion is correct.)
4. **§3 major arcs.** Cite CORREL §6 (5) and its central-integral split explicitly. The text says only "WIDE §§2.3,7
   and CORREL §6".
   * Write the exceptional-set contribution `≪s₀^{−2}x^{−.03+o(1)}` with the normalization used. The reader
     otherwise cannot see why measure `exp(o(λ))` against `x^{−.015}` per copy suffices.
   * Note that the band coefficients are `≤(3K)^K`, not `O_K(1)`.
5. **Notation (§§1–3).** Several symbols collide between §1, Hughes's notation and §§2–4:
   * x (ES denominator vs `MN′`);
   * D (the §1 prime product with `a|D` vs Hughes's omission products);
   * P (launch product vs `∏G′`);
   * Z (spacing parameter vs Hughes's sifting level vs the products Z₁, Z₂);
   * r (launch prime, the excited primes `r=b_i`, the slope r′);
   * W vs W₀; j (determinant vs moment exponent); λ (`log x` vs the register lines λ′);
   * B (launch modulus vs Hughes's B); T vs T_arc.

   At minimum, rename §2's "r=b_i" and the §1 product D, or add a local symbol table.
6. **§0 Label wording.** "Dirichlet GRH (external Lean check reported …)" reads as if GRH itself were checked. Clarify
   what LIT_SCOUT §2 reports, consistently with the campaign convention. The note correctly stays CONDITIONAL.
7. **Export (orchestrator).** The WAVES line should do two things:
   * say that use 1 supersedes the `exp(exp(10²⁰√w log w))` scale quoted in the z131 WAVES line (PRIMITIVE);
   * record the spacing-free code bound for Hughes's dirty raw sum as a reusable analytic input, scoped
     "CONDITIONAL; growing K, comparable bands; cross-review owed beyond this review".

   No STATUS change. PRIMITIVE's scale is not quoted in STATUS or FRONTIER.

Optional: Lemma 26's `4(3K)^K` can be `(3K)^K`. "O(1) for empty I" is in fact `≤16` with no K-dependence; saying so
would pre-empt uniformity questions.

## 5. Toy script (verbatim, run from `mktemp -d`)

```python
import itertools, random, math
from fractions import Fraction
random.seed(1)
def primes(a,b): return [n for n in range(a,b) if n>1 and all(n%d for d in range(2,int(n**.5)+1))]
pr=primes(5,200); K=4
bands=[pr[i::K][:8] for i in range(K)]
def line(z,q):
    a,b=z[0]%q,z[1]%q
    if b==0: return ('inf',)
    return (a*pow(b,-1,q))%q
def dist(x): return abs(x-round(x))
viol=0; checked=0; succ_tot=0
for trial in range(1500):
    Gp=[random.sample(bd,2) for bd in bands]
    rest=[[q for q in bd if q not in g] for bd,g in zip(bands,Gp)]
    I=sorted(random.sample(range(K),random.choice([2,3])))
    Ep={i:random.sample(rest[i],4) for i in I}
    lam={q:random.randrange(q+1) for i in I for q in Ep[i]}
    lam={q:(('inf',) if v==q else v) for q,v in lam.items()}
    free={i:random.choice([q for q in rest[i]]) for i in range(K) if i not in I}
    Tf=math.prod(free.values())
    rho=Fraction(random.randrange(-15*10**12,15*10**12),10**13); r=-rho  # z'=(1,0), w=(0,1)
    P=math.prod(math.prod(g) for g in Gp)
    succ=[]
    for om in itertools.product(range(2),repeat=K):
        Dm=P//math.prod(Gp[i][om[i]] for i in range(K))
        for tup in itertools.product(*[Ep[i] for i in I]):
            b=math.prod(tup)*Tf; j=P-Dm*b
            lo=math.ceil(Fraction(1,16)-j*r); hi=math.floor(16-j*r)
            for h in range(lo,hi+1):
                if all(line((h,j),q)==lam[q] for q in tup):
                    succ.append((Dm,tup,h,j))
    succ_tot+=len(succ)
    for x,y in itertools.combinations(succ,2):
        for c in range(1,len(I)):
          for C in itertools.combinations(range(len(I)),c):
            if all(x[1][t]==y[1][t] for t in C) and (x[0],x[1])!=(y[0],y[1]):
                H=math.prod(x[1][t] for t in C)
                Z1=math.prod(x[1][t] for t in range(len(I)) if t not in C)
                Z2=math.prod(y[1][t] for t in range(len(I)) if t not in C)
                N=(x[0]*Z1-y[0]*Z2)*Tf
                assert (x[3]-y[3])==-H*N
                assert (x[2]-y[2])%H==0
                checked+=1
                if not dist(N*r)<=Fraction(16,H): viol+=1
print("successes",succ_tot,"pairs-checked",checked,"violations",viol)
# output: successes 3246 pairs-checked 10171 violations 0
```
