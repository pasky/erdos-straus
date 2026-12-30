# REVIEW_BACKBANK_OPUSB — independent hostile cross-lab review of z133 BACKBANK

Reviewer: Claude Opus (Pi side agent z133-rbackbankb). Author: Astra (GPT lab).
Object: `notes/z133/BACKBANK.md` at `b75bf05ae`. `git diff 64dabdfcc..b75bf05ae` touches only this note (190 lines). There are no scripts or data.
Sources consulted at `64dabdfcc`: CHARGE §3 (unrestricted lock), CUT §0–§1, KIT §0, §4 and §7.1–7.3.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error that changes a stated result. The required fixes concern wording, significance and scope (F1–F4). F5–F9 are recommended. No CLAIMED proof of ES. Triage NULL is confirmed. STATUS delta: none.

## 1. What I checked, and how

| part | depth | result |
|---|---|---|
| §1 parameters and orders of magnitude (L≤e^s, J, W, K, log A=(20+o(1))s^7, Q, m₀∈(1024X,2048X], H≥256X>4b) | line by line, by hand | correct |
| §1 residues: P≡1, m₀≡−p mod 64 (J even, r,q≡−1, h≡p), H integral and even, 2^{J+2} roots | by hand, toy | correct |
| §2 identities at k₀, k₁, t=h payment, t=1 level k₂ | by hand, toy replay | correct |
| §2 CHARGE §3 lock hypotheses (2) at k₀,k₁,k₂ (R,W,x/k sizes; left sides ≤p^{.56+o(1)}) | by hand against CHARGE §3 text; toy | correct |
| §3 arrivals: q-supply, t₀ launch second moment, Erdős–Turán CRT cosine averaging, Markov/union, sieve, multiplicities, incidence count, deletion conversion | line by line, exponent level | correct (minor form points F6) |
| §4 regularity 1–3 (Rankin, gcd lemma, smooth part), and the (3) inequality φ/λ≤∏gcd | line by line; (3) checked prime by prime and in a toy | correct |
| §5.1 random P, small conductors, normalisation by M and P-independence of the conditions on d | line by line | correct |
| §5.2 a>2 Kummer nonprincipality via complex conjugation; conductor/discriminant budget; a=2 reciprocity pairing; constant term with φ((A,a)); order sum; f-sum | line by line, exponent level; a=2 flip by toy | correct, conditional as labelled |
| §6 Fourier bound \|ĉ\|²≤2(F₊+F₋), Markov, Cauchy, orthogonality; Limit paragraph | line by line; toy | correct |
| exponent budgets end to end | by hand (table §4 below) | all close, asymptotically only |
| uniform Hecke explicit formula (KIT §7.2 input) | **not** reproved; checked only that the stated form gives √U·exp(O(J)) here | inherited caveat (F7) |
| CHARGE §3 lock proof | not reproved (reviewed 5× in z129); its hypotheses were checked here, and 12 brute-force minima were run at k₂-shaped toy levels | consistent |
| priority, effectivity, external formalisations | not checked | — |

## 2. Line-by-line audit, main deductions

**§1–§2 arithmetic.** All of these hold:
* `4N=4p+b²` and `4H≡1 mod m₀` give `m₀|p+4H²b²`, and `k₁≡p/(−p)≡−1 mod 64`.
* `m₀x₁=H(p+Hb²)` and `(m₀,H)=1` give `x₁=HV`. `(b,V)=1` because b<p, so `(Hb,x₁)=H`: credit H, debt b.
* `t₀x₀=p(t₀+1)/4+H²` together with `(H,p(t₀+1)/4)=1` gives D=1 at k₀.
* For t=h, `m≡−p mod 64` and `(m,z)=1`. A hit `m≡−p mod z` gives `64z|p+m` and `4b(V′+z)=N+m≡0 mod m`. The triple `x′, pbj, 16pV′j` is correct; I checked the identity `m/(px′)=(V′+z)/(pbV′j)` by hand.
* For t=1, `mx₂/16=p(m+1)/64+z²`, `d=(z,(m+1)/64)` and `(4z,x₂)=4d` (z odd).
* k₂ is direct because `m≥q>Q=1024X/A` and A/X→0.
* The CHARGE §3 instantiation at k₂ is `t=m, R=16z², g=1, U=4z, D=4d, W=z/d`. Its sizes are as stated: x/k≈m/4≤p^{.04+o(1)} and R≤p^{.08}. W>1 holds automatically, because `m+1<z` at t=1 (§6 magnitude), so d<z.

**Point the note leaves implicit:** v∤d is **not** needed for the lock (W>1 is automatic). Prescribing a value ≠−1 at v is therefore cosmetic. It only certifies that the residual debt is at least v>W.

**§3.** Each of these checks out:
* The t₀ launch: (t₀+1)/4 is odd for t₀≡3 mod 8; l and t₀ are below every prime of A; there are two root classes, at most one of them the zero class. The second moment uses moduli t₀t₀′l≤L^{32}.
* The CRT cosine factor at r depends on q only through `(hqP/r)^{-1}`, which is uniform and independent across r as q runs over units mod P. The mean of cos² over units is `1/2−1/(2(r−1))≤1/2` (toy, 13,808 (r,c) pairs).
* At most `.001J/(20s)=o(J)` primes r divide a frequency ≤W^{1000}, so the saving is `2^{−J/2+o(J)}=e^{−.35J}≪W^{−999}=e^{−.001J}`. Union over W^{110} values of d after Markov: ✓.
* The sieve main term `≍2^J/(W^4)` dominates the summed remainder `2^{J+2}W^{−400}`. The sieve level W^{100} with sifting range W puts the sieve parameter at 100.
* Ω(z)≤10⁶s², so multiplicity O(s⁴) and `2^J/s^{10}` distinct z per q.
* Incidences ≫X2^J/(As^{18}), and the pair cost of a deleted z is ≤L/log X≤e^s/s^8. Deleting O(Me^{−5s}) ambient z therefore costs o(M/s^{18}). ✓
* The ambient conversion is robust: it uses only q|N and the size of N, not an average over q chosen after z (as the note says).

**§4.**
* (1): the Rankin exponent `α log X/4 = s log s/1600` beats `O(√s log s)`.
* (2): the bound `∑_{r>e^{10s}}(A,r)/r² ≪ e^{−10s}` is correct. Write r=gm with g=(A,r). Every prime of A exceeds e^{20s}, so the only g≤R is g=1, and the rest is `∏(1+1/r)−1≈Je^{−20s}`.
* (3): proved by the valuation inequality `∑_{i≥2}v_i ≤ ∑_{i<j}min(v_i,v_j)`. Also checked on 3,000 random prime sets.
* B has order exp(O(s^5)). Its joint image with G_u×G_v is exactly the compatible set `{(β,g_u,g_v): g_u^{sm}=β_u, g_v^{sm}=β_v}`, of order ≤|B|W⁴. G_v has a nontrivial non-smooth part (smooth part of v−1 is <e^{s³}<v−1), so a value ≠−1 at v that is compatible with B exists.
* One harmless slip: the exceptional-ψ term in §4.2 should read `D(A,r)/(φ(A)φ(r)²)`, not `r²`. The loss r/φ(r)≪log log r is absorbed (F6).

**§5.1.**
* Conditions on d: W-rough (hence coprime to every possible A, since A's primes are <2e^{21s}<W), the bound (3), and d≤√X≤X/A. All are P-independent. The deterministic count `#{z∈Z(P): d|z}≤3M/d` therefore justifies exchanging E_P with the z-sum after dividing by M(P).
* The pool mean of χ is o(1). The twist by (−p/·) and by the mod-64 class stays nonprincipal because d is odd and prime to p. The relative error is `e^{−10s}(L+log X)²s`.
* Conditioning on distinctness costs (1+o(1)) because F≥0.
* Result: `(.4−log 2+o(1))J = (−.293+o(1))J`. ✓

**§5.2, a>2.** This is the one genuinely new analytic step relative to KIT §7.2. KIT obtained nonprincipality from q∤P₀; here every radicand prime divides A. The replacement argument is correct:
* `(B/σ𝔶)_a = σ((B/𝔶)_a)` for rational B, so `η∘σ=η^{−1}`, whereas ψ∘Norm is σ-invariant.
* If `η·ψ∘N` were principal, then `η=η∘σ=η^{−1}`, so η²=1. This contradicts exact order a>2.
* Exact order a holds because each prime with c_r≠0 is unramified in ℚ(ζ_a) (r∤a after deletion) and has valuation ±1.
* The degree-one prime bijection with the exact-order-a characters θ is as in KIT.

Budget: log of (discriminant × conductor) is `O(a³log A + a log a + φ(a)log A)`, so the squared bound is `√U·exp(O(J))`. Summed over f this is `2^{J+1}Xe^{O(J)}/A^5`, negligible against M because `log A/J=20s→∞`.

**§5.2, a=2.** Since r≡3 mod 4, `(B_c/y)=(−1)^{n(y−1)/2}∏_{c_r≠0}(y/r)`. Flipping the root at one r with c_r≠0 preserves admissibility mod A and the class mod 4, and changes the sign because (−1/r)=−1. Main terms mod 4A are class-independent, so they cancel in pairs. The flip was replayed in a toy on 2,000 (r,y,y′) triples.

I also confirmed the note's claim that this needs both root classes. Take χ=(·/z). For the 2^{1−J} fraction of classes in which all (r/z) are equal, every even product lies in ker χ, so coverage of an index-2 quotient **fails** at every such z. The toy found 282 examples. So "1−o(1) of pairs" cannot be upgraded to "all pairs in a class".

**Constant term and order sum.**
* `φ(lcm(A,a))φ((A,a))=φ(A)φ(a)` gives (7).
* `∑_{j≤K}j(A,j)≤K²·#{d|A: d≤K}`, and that divisor count is `≤(J+1)^{.01J/s}=e^{o(J)}`.
* `∑_f X/f=O(X log X)`.

**§6.** The even-subset coefficient is `∏(1+χ(r))/2+∏(1−χ(r))/2`, so `|ĉ|²≤2(F₊+F₋)` (500 random toy checks). After that:
* Markov at e^{−.24J} leaves Me^{−.04J} exceptional z.
* Cauchy gives `√(2Ke^{−.24J})=√2e^{−.02J}`.
* Orthogonality then gives every class in every quotient of order ≤K, with the subset depending on the quotient and the class.

## 3. Simultaneous claim vs separate quotients; genuine vs partial credit; transfer

* **Simultaneity is correctly scoped.** There is coverage in each quotient of order ≤K separately. The only "simultaneous" statement is coverage in the single quotient that is the image of G_z in B×G_u×G_v, of order ≤|B|W⁴<K. No claim joins different quotients, and the Scope says so explicitly. ✓
* **Genuine credit.** At k₂ the credit 16d belongs to an actual unrestricted minimiser (CHARGE §3). It is genuine but **partial**: the new debt z/d divides the old debt b=16z, and v (indeed any unhit prime) stays unpaid. At t=h, the small-quotient hits on B, u and v give **no** credit at all. Only the full −p mod z hit pays, and that is not supplied. The note states both facts.
* **Transfer to a smaller debt: significance is overstated (F2).** The drop is by the factor 16d>16W. But W=X^{10^{−6}/s²}=X^{o(1)}, so "much smaller" means a subpolynomial factor. More importantly, the **existence** of such a locked transfer does not need §§4–6:
  * Take S=∅ (m=q, t=1) and choose a prime u|(q+1)/64 with u∈(W,W²].
  * For a positive proportion of the eligible q this is a routine GRH-in-progressions count.
  * Then require u|z, and v∤(q+1), in the §3 sieve. This is the same sieve with the same discrepancy input.
  * The result is a locked level k₂=N/q with credit 16d, u|d, v∤d, and debt z/d | z.

  What §§4–6 actually add is **universality**: u and v may be *any* primes of z in (W,W²] chosen after the arrival, jointly with B. This is an equidistribution statement about the tied bank, not a stronger debt transfer. The §0 Result should say so.
* **Structural ceiling (recommend in Limit, F5).** The ceiling is not an artefact of the choice of J. Any one-use product from a single divisor m₀≤2048X uses at most `ω(m₀)≤(1+o(1))log X/log log X` letters, hence at most `X^{(log 2+o(1))/log log X}=X^{o(1)}` labels. That is far below φ(z)=X^{1−o(1)}. Under the GRH letter floor r≥e^{20s} it is X^{O(1/s)}. So no parameter change inside this architecture funds the residual single-class question. The note's Limit paragraph states this only for (1) as chosen.

## 4. Exponent budget table (asymptotic; all hold)

| quantity | value | needed |
|---|---|---|
| small and large conductor main terms | K²2^{−J}e^{o(J)} = e^{(.4−.6931+o(1))J} | ≤e^{−.28J} (margin .013J) |
| Markov exceptional z | Me^{−.04J} | ≪Me^{−5s} |
| Cauchy coverage error | √2·e^{−.02J} | o(1) |
| φ/λ, characters per order | exp(≤5·10^{12}s^5) | e^{o(J)} within the .013J margin ⇒ s≳4·10^{14} |
| \|B\|W⁴ | exp(10^6 s^5+4·10^{−6}J) | <K=e^{.2J} ⇒ s≳5·10^6 |
| discrepancy | 2^{−J/2+o(J)}·log W^{1000} | ≤W^{−999}=e^{−.000999J} |
| Hecke and GRH errors after the f-sum | 2^{J+1}Xe^{O(J)}/A^5 | o(Me^{−J}); uses log A/J=20s→∞ |
| §4 Rankin | e^{−s log s/1600+O(√s log s)} | o(e^{−10s}) ⇒ log s>16000 |

The note's onset remark ("even log P/log X<.01 … requires s above 2000") is true but far from binding. The binding constraints sit at s≳10^{14}, plus log s>16000 for the Rankin step in §4.1. "Numerically vacuous" is correct (F8).

## 5. Labels, scope, falsifiers

* **Label.** CONDITIONAL on Dedekind ERH plus the uniform Hecke explicit formula (KIT §7.2) and Dirichlet GRH: appropriate. Hughes is not used; I verified that nothing in §§1–6 calls CUT §§2–4 or KIT's dichotomy. Missing from the input list: Rankin's trick (elementary), and Artin reciprocity for the power-residue Hecke character (KIT lists "abelian class field theory"). KIT §7.2 explicitly says the degree dependence of the uniform explicit formula was "not independently checked". BACKBANK uses degrees up to e^{.2J} and should repeat that caveat (F7).
* **Scope.** "No ES, no whole-debt transfer, no minimum over levels" is accurate. Fixed-p sampling is accurate: every GRH call includes the (−p/·) twist, and L≤e^s is used.
* **Screens.**
  * F1: no r≡3 mod 4 is split for −n². ✓
  * F2: the 4, the 64-classes and 4H−1 are essential. ✓
  * F3: primality is used in gcd(b,V)=1, the twist and the locks. ✓
  * F4: no integral solution is asserted. ✓
* **Triage.** NULL (pointwise partial payment) is confirmed. In the AGENTS §3 sense the result is a scoped equidistribution statement with no STATUS impact. A FRONTIER §6 line is optional. The only possibly reusable item is the complex-conjugation nonprincipality trick for radicand primes that divide the modulus; at most a WAVES mention.

## 6. Required fixes (by location)

* **F1 (§1 "Thus at t=h…" paragraph).** "but **not** −1 at v" reads as an impossibility claim. Replace with "and a prescribed value ≠−1 at v, compatible with B". Add that v∤d is not needed for the lock, because W>1 already follows from m+1<z.
* **F2 (§0 Result, §1 last paragraph).** Replace "much smaller" and "prescribed large factor" with the actual size: a factor 16d>16W=X^{o(1)}. State that some locked transfer with credit 16d, u|d|z, v∤d, is already elementary from the §3 sieve (S=∅, u|(q+1)/64). The contribution of §§4–6 is that u and v may be arbitrary primes of z in (W,W²], chosen after the arrival, jointly with B.
* **F3 (§2, t=1 paragraph).** "Here too a full −1 mod z pays" should add "(never available here: m+1<z, §6)".
* **F4 (§3).** "For each surviving q fix distinct primes u,v" is followed by "Summing over unordered pairs". Make the sum over pairs explicit from the start.

## 7. Recommended (non-blocking)

* **F5 (§6 Limit).** Generalise the ceiling as in §3 above: any one-use family from one m₀≤2048X has X^{o(1)} labels. This is an architectural barrier, not a parameter choice.
* **F6.** In §4.2 the exceptional term should have φ(r)² in place of r². The §1 count s^{20} versus the §3 count s^{18} is harmless but should be made consistent.
* **F7 (Label).** Add Rankin and Artin reciprocity to the inputs. Repeat KIT §7.2's caveat that the degree dependence of the uniform explicit formula was not independently checked; here the degrees go up to e^{.2J}.
* **F8 (§1 onset sentence).** Say that the binding constraint is (3) inside the .013J margin (s≳4·10^{14}), not s>2000.
* **F9 (notation).** Several symbols are overloaded:
  * r: bank primes vs integers in §4.2.
  * a: sieve modulus vs local order.
  * d: credit gcd vs conductor vs sieve multiplier.
  * h: bank prime vs the Erdős–Turán frequency in prose.

  Rename where they meet.

## 8. Toy replay (independent; uv, ulimit -v 2 GB, timeout 170 s, single process, 40 s run, scratch `mktemp -d`)

Results of `toy.py` (sympy 1.14, seeded):
`{'payment_identities': 31, 'instances': 120, 't0found': 40, 'k2checks': 960, 'lock_hyp_ok': 960, 'bruteforce_locks': 12, 'bruteforce_no_smaller': 12, 'lemma3': 3000, 'fourier': 500, 'a2flip': 2000, 'cos2': 13808, 'index2_examples': 282}`

* **31 payment identities.** Brute force over p∈[10⁵,2·10⁵) in the hard classes and odd z<40: every divisor m|p+64z² with m≡−p mod 64z gives the exact identity `4/p = 1/x′+1/(pbj)+1/(16pV′j)`.
* **120 structural instances**, with p≈10^{320} in the hard classes, J=4, h≡p mod 64, all letters split. Each instance checks `m₀|N`, `m₀≡−p mod 64`, integrality and `k₁≡3 mod 4`, `x₁=HV`, `(b,V)=1` and `(Hb,x₁)=H`.
* **40 t₀ launches** (small t₀ search only): k₀≡3 mod 4 and D=1.
* **960 t=1 levels k₂ over all even S.** Each checks `16|x₂`, the d formula, `(4z,x₂)=4d`, and that the CHARGE (2) hypotheses hold. All 960 t=h products had m≡−p mod 64.
* **12 brute-force unrestricted minima** at k₂-shaped levels, with p≈10^{18}, small z, m≡63 mod 64 dividing N and (2) satisfied. No lift of either type, any G|x, any d, has debt below W=z/d.
* **Lemma (3)** (3,000 cases), the **Fourier bound** (500 cases), the **a=2 flip** (2,000 cases), the **cos² bound** (13,808 cases) and the **index-2 obstruction** (282 examples).

Not toy-tested: any asymptotic range, the sieve or discrepancy statements, the Hecke bound, and the t₀ range [L⁸,L^{16}].

<details><summary>toy.py</summary>

```python
import random, itertools, math, cmath
from sympy import isprime, nextprime, divisors, factorint, legendre_symbol, jacobi_symbol, sqrt_mod, primerange
from sympy.ntheory.modular import crt
random.seed(133)
HARD = {1,121,169,289,361,529}
def split(r,p): return legendre_symbol((-p) % r, r) == 1
res = {}
# 1. t=h payment identity
cnt=0
for p in primerange(10**5, 2*10**5):
    if p % 840 not in HARD: continue
    for z in range(1,40,2):
        N=p+64*z*z
        for m in divisors(N):
            if m>=p or (m+p)%(64*z): continue
            xp=(p+m)//4; b=16*z; assert xp%b==0
            V=xp//b; assert (V+z)%m==0
            j=(V+z)//m
            from fractions import Fraction as F
            assert F(4,p)==F(1,xp)+F(1,p*b*j)+F(1,16*p*V*j)
            cnt+=1
res['payment_identities']=cnt
# 2. structural toy instances
def mkinst():
    while True:
        p=840*random.randrange(10**317,10**318)+random.choice(sorted(HARD))
        if not isprime(p): continue
        rs=[r for r in primerange(100,20000) if r%64==63 and split(r,p)]
        if len(rs)<6: continue
        rs=random.sample(rs,4)
        hs=[h for h in primerange(20000,60000) if h%64==p%64 and split(h,p)]
        if not hs: continue
        h=hs[0]; P=math.prod(rs); A=h*P
        qs=[q for q in primerange(1000,5000) if q%64==63 and split(q,p) and q not in rs]
        q=random.choice(qs); m0=A*q
        roots=[]; mods=rs+[h,q]
        loc=[sqrt_mod((-p*pow(64,-1,l))%l,l) for l in mods]
        for signs in itertools.product([1,-1],repeat=len(mods)):
            z,_=crt(mods,[(s*a)%l for s,a,l in zip(signs,loc,mods)]); z=int(z)
            if z%2==1 and math.gcd(z,m0)==1: roots.append(z)
        return p,rs,h,q,A,m0,roots
inst=0; k2checks=0; t0found=0; lockok=0
for _ in range(6):
    p,rs,h,q,A,m0,roots=mkinst()
    for z in roots[:20]:
        b=16*z; N=p+64*z*z; assert N%m0==0
        assert m0%64==(-p)%64
        H=(m0+1)//4; assert 4*H==m0+1
        k1n=p+4*H*H*b*b; assert k1n%m0==0; k1=k1n//m0; assert k1%4==3 and 0<k1<p
        x1=(p+k1)//4; assert x1%H==0; V=x1//H; assert m0*V==p+H*b*b; assert math.gcd(b,V)==1
        assert math.gcd(H*b,x1)==H
        for t0 in primerange(3,200000):
            if t0%8==3 and (p+4*H*H)%t0==0 and math.gcd(H,(t0+1)//4)==1:
                k0=(p+4*H*H)//t0; x0=(p+k0)//4
                assert k0%4==3 and t0*x0==p*(t0+1)//4+H*H and math.gcd(H,x0)==1
                t0found+=1; break
        inst+=1
        for t in (1,h):
            for S in itertools.chain.from_iterable(itertools.combinations(rs,k) for k in (0,2,4)):
                m=t*q*math.prod(S); assert N%m==0
                if t==h: assert m%64==(-p)%64
                else:
                    assert m%64==63
                    k2=N//m; x2=(p+k2)//4
                    assert k2%4==3 and x2%16==0
                    assert m*x2//16==p*(m+1)//64+z*z
                    d=math.gcd(z,x2//16); assert d==math.gcd(z,(m+1)//64)
                    assert math.gcd(4*z,x2)==4*d
                    R=16*z*z; W=z//d
                    if W>1:
                        c1=1+16*x2*x2*W*W/(k2*k2)+4*R<k2
                        c2=64*x2*x2*R*R*W**4/(k2*k2)+4*R*R*W*W<k2
                        lockok+= (c1 and c2)
                    k2checks+=1
res.update(instances=inst,t0found=t0found,k2checks=k2checks,lock_hyp_ok=lockok)
# 3. brute-force unrestricted minimum at k2-shaped levels
def mindebt(p,k,Wcap):
    x=(p+k)//4; best=None
    for G in divisors(x):
        for d in divisors(x//G):
            for hh in range(1,Wcap):
                u=d*hh
                if math.gcd(u,x//G)!=d: continue
                for T in (1,p):
                    if (T+4*G*u*u)%k==0:
                        best=hh if best is None else min(best,hh); break
                if best is not None and best<=hh: break
    return best
bf=0; bfok=0
for p in primerange(10**18, 10**18+10**6):
    if p%840 not in HARD: continue
    for z in (3,5,7,9,11,13,15):
        N=p+64*z*z
        for m in divisors(N, generator=True):
            if m%64!=63 or m>4000: continue
            k2=N//m; x2=(p+k2)//4; d=math.gcd(z,(m+1)//64); W=z//d
            if W<=1: continue
            R=16*z*z
            if not (64*x2*x2*R*R*W**4<(k2-4*R*R*W*W)*k2*k2 and 1+16*x2*x2*W*W+4*R*k2*k2<k2**3): continue
            mb=mindebt(p,k2,W); bf+=1; bfok+= (mb is None)
    if bf>=12: break
res.update(bruteforce_locks=bf, bruteforce_no_smaller=bfok)
# 4.-8. lemma (3), Fourier, a=2 flip, cos^2, index-2 obstruction
ok=0
for _ in range(3000):
    ys=random.sample(list(primerange(3,3000)),random.randint(1,6))
    phi=math.prod(y-1 for y in ys); lam=math.lcm(*[y-1 for y in ys])
    rhs=math.prod(math.gcd(a-1,b-1) for a,b in itertools.combinations(ys,2))
    assert phi//lam<=rhs and phi%lam==0; ok+=1
res['lemma3']=ok
ok=0
for _ in range(500):
    J=random.choice([2,4,6,8]); ph=[cmath.exp(2j*math.pi*random.random()) for _ in range(J)]
    subs=[S for k in range(0,J+1,2) for S in itertools.combinations(range(J),k)]
    c=sum(math.prod(ph[i] for i in S) for S in subs)/len(subs)
    Fp=math.prod((1+w.real)/2 for w in ph); Fm=math.prod((1-w.real)/2 for w in ph)
    assert abs(c)**2<=2*(Fp+Fm)+1e-12; ok+=1
res['fourier']=ok
ok=0
for _ in range(2000):
    r=random.choice([r for r in primerange(100,3000) if r%4==3])
    y=nextprime(random.randrange(10**6,10**7)); y2=None; t=y
    while True:
        t=nextprime(t)
        if t%4==y%4 and (t+y)%r==0: y2=t; break
        if t>y+40*r*4: break
    if y2 is None: continue
    assert jacobi_symbol(r,y)==-jacobi_symbol(r,y2); ok+=1
res['a2flip']=ok
ok=0
for r in primerange(3,400):
    for c in range(1,r):
        mu=sum(math.cos(2*math.pi*c*u/r)**2 for u in range(1,r))/(r-1)
        assert mu<=0.5+1e-12; ok+=1
res['cos2']=ok
ex=0
for _ in range(2000):
    rs=random.sample([r for r in primerange(100,2000) if r%64==63],4)
    z=random.randrange(10**5,10**6)|1
    if any(math.gcd(z,r)>1 for r in rs): continue
    sg=[jacobi_symbol(r,z) for r in rs]
    if len(set(sg))==1:
        assert all(jacobi_symbol(math.prod(S),z)==1 for k in (0,2,4) for S in itertools.combinations(rs,k))
        ex+=1
res['index2_examples']=ex
print(res)
```
</details>
