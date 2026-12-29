# REVIEW_ORBIT_OPUSD — hostile cross-lab review of the z128 ORBIT extension (§§0, 3–4)

Reviewer: Opus 5.5 (Claude), side agent `z128-rorbitd`. Author: Astra.
Object: `36f91b078:notes/z128/ORBIT.md`. `git diff 45117117d..36f91b078` touches only this note: §0 is rewritten and
§§3–4 are new. The lane added no scripts or data.
Upstream read at the same pin: TWO §1, BANK §0 and §8, CONTROL §4, CORE §1 (3), and COST §§0–2.
§§1–2 were reviewed at `45117117d` by Opus B (`d44103d7b:data/z128/xreview/REVIEW_ORBIT_OPUSB.md`, ACCEPT-WITH-FIXES).
Here they are used as inputs only, apart from the dependency audit in §3, item R5.

**Verdict: ACCEPT-WITH-FIXES.**
* Every identity in §3 and §4 that I could test replays exactly, with no counterexample: all five k=3 rows, all five k=7
  rows, the five cost-two lists, the dyadic `D−2` approach, the prefix (8) with the replacement (9), and the 68329 example.
* The deductions in (5)–(7), the shortening theorem, the confinement corollary, the central-cut corollary, the `|s−r|≤2`
  step, the TWO §1 consequence and the §4 orbit count all survive a line-by-line audit.
* The required fixes concern definitions, dependencies and wording. None of them changes a theorem.
* **There is no CLAIMED proof of ES and no major flaw.**
* Triage NULL (structural) is agreed. STATUS delta none is agreed.

## 1. Line-by-line audit

### §3, (5)–(6)
* **(5).** At `b=2u` between `a=k` and `c=h`:
  * S reads `4u | k+h`.
  * M reads `4u | p+kh`.
  * The mod-4 rule `k_i≡(−1)^i` makes `k+h≡0` and `p+kh≡1−k²≡0 (mod 4)`.
  * So (5) is (1) exactly. The bit is charged only at odd depths, as in (2). ✓
* **(6).** At an odd label k between `2u` and `2v`:
  * S is `k|u+v` and M is `k|p+4uv`.
  * Both say `u∈−C_k(v)`, which is equivalent to the set equation `C_k(u)=−C_k(v)`. I checked both directions.
  * The units claim holds because consecutive labels are coprime: `gcd | p` and `p∤k`. ✓
* **Two-switch approaches.** The approach `1,2w,k` exists iff `w|(k+1)/4` (bit 0) or `w|(p+k)/4` (bit 1). ✓

### §3, rule (7)
* **Length.** A replacement with fixed end labels changes the number of odd-label steps by an even amount, by the mod-4
  rule. So the saving is a multiple of 4. ✓
* **Interfaces.** Pieces with disjoint interiors that preserve the C class on their own side of each cut keep every (6)
  valid. This includes two pieces that share a cut. ✓
* **Linear algebra in F₂².** Any three nonzero vectors contain a nonempty zero-sum subset. Two vectors of the form (0,1)
  sum to zero. ✓
* **Intervals.** Pairwise-intersecting open intervals have a common point (one-dimensional Helly). ✓
* **Wording.** "Any three savings on **distinct** pieces" must mean pairwise disjoint interiors on one shuffle. The next
  sentence says this, but the theorem-like sentence should say it itself (R2).

### Shortening theorem
* **Signs.** C_k(w) is a pair with product `p/4`. That product is a square because `(p/k)=1`, so C_k(w) has a single
  character. Since `−1` is a nonsquare (`k≡3 mod 4`), (6) gives exactly one positive end and one negative end. ✓
* **Lengths.** k is at depth 2i with i odd, so `2i≡2 (4)`. On an odd leg, `L=4R≡4 (8)`, so the two approach lengths are
  congruent mod 8. ✓
* **Case 1 (positive end, length two).**
  * k=3 needs `w=1`. Then `C_3(1)={1}` is the square class, and `1|(1+3)/4` and `1|(p+3)/4` give both bits.
  * k=7 needs `w∈{1,2}`. Both bits work for `w=2`, because `8|p+7`.
  * The positive classes are `{1,4},{2}` at `p≡2 (7)` and `{1},{2,4}` at `p≡4 (7)`. These are exactly `C_7(1),C_7(2)`.
    The script reprints both partitions.
  * At `p≡1 (7)` the class {4} is uncovered, which is why that class is excluded. ✓
* **Case 2 (negative end, length six).** I hand-checked every row of both tables and then replayed each one over **all
  residues** of p modulo `lcm(class modulus, 2·labels)`, not over prime samples. Results are in §2.
  * The classes cover 𝔐: 121 and 289 are `2 mod 7`; 361 and 529 are `4 mod 7`; 169 is `4 mod 5`; 1 mod 840 splits into
    `9 mod 16`, `17 mod 32` and the exception `1 mod 3360`. ✓
  * The k=7 negative classes: `{3,6},{5}` at `p≡2 (7)` and `{3,5},{6}` at `p≡4 (7)`. They match the table's `w mod 7`
    column, and the path `1,…,7` handles w=3. ✓
* **Consequences.**
  * Replacing a length `≡ℓ (8)` by ℓ saves a multiple of 8. This keeps odd winding, and the free bit fixes O. ✓
  * Confinement at the minimum r: in case 1 the positive end has length exactly 2, so the depth is 2 or `4r−2`. In case 2
    the negative end has length exactly 6, so the depth is 6 or `4r−6`. ✓
  * "No odd E leg below r contains k" follows because the result has odd cost at most `R<r` and lies at O. ✓
  * The R=r=3 remark refers to cost-one E legs. It is correct but cryptic.
* **Cost two at both portals.** I checked the row lists joined to `3,2,1` by S at 3 and S at 2 symbolically and by replay
  (§2). Read from the `…,2,1` end, each starts with digit 2, i.e. power one. ✓
* **Concatenation and `|s−r|≤2`.** At the junction label 1 the S test `2|2u+2v` always holds, and the bits add. At the
  matrix level the composite O∘X is immediate. E∘E needs the color exchange, as the note says. In the label model no
  exchange is needed once §1's converse is granted (R5). ✓
* **TWO §1.** The cost-two O-return starting with a power-one A gives `j_A=2`. A five-step A arm (`h_A=1`) gives
  `r≤h_A+j_A=3` by TWO (1). K4 enters through TWO's "any five-step A arm" clause, or directly by `s=1⇒r≤3`. ✓
* **Comparison with COST and TWO.**
  * Row `p≡4 mod 5` is already covered: `5|p+1` with `5≡5 (8)` puts it under COST §2 and TWO §1.
  * Rows `9 mod 16` and `17 mod 32` lie in COST's range.
  * Hence the only new range is indeed the mod-7 branch at `p≡1 (32)`. It is a sufficient range, as the note itself says.
* **Central cut.** `d_{2r}≡3 (4)`. For r≥5, the depth 2r is none of `2,6,4r−6,4r−2`. ✓
* **Dyadic remark.** The approach `1,D,D−1,…,3` has length `D−2`. Its M step holds because `2D|p+D−1` when `(p−1)/D` is
  odd, and the last step at 4 is free.
  * Replayed for `D=2^5…2^11` with seven odd cofactors each.
  * With `3,2,1` it gives cost `D/4`, which equals COST (3)'s bound. "Not an improvement" is accurate. ✓

### §4
* **The congruence for Z.** `Z≡−u² (mod k)` follows from `4GZ≡p≡−4Gu²`, with `G` a unit because `gcd(X,k)=1`. ✓
* **The prefix (8).**
  * M at depth 1 is `4G|p+k`, i.e. `G|X`.
  * M at depth 2 is `k|p+4Ga`, i.e. `a≡u²`.
  * Through the TILT recurrence, `(1,0,0,−p)` passes through F digit 2G, then G digit `2Z`, giving state `(k,2Z,2G,1)`, and
    then F digit `2(Z+a)/k`. Hence "F starts `G,(Z+a)/k`, the other tape starts `Z`". `u|Z` is not needed. ✓
* **The replacement (9).**
  * At the new depth 3, `(k,2a,c)` gives S: `4a|k+c` and M: `4a|p+kc`.
  * The instruction at depth h+1 involves `(2a,c,·)` and is unchanged.
  * The saving is `(h−3)/4`, which is even. ✓
  * The endpoint options are: both congruences hold; another free odd depth exists; or `G|(p−1)/4`. The last is depth 1
    being free (`1≡p mod 4G`). ✓
  * The `h≥19` claim uses the cost-two E leg: cost `R−(h−3)/4+2<R` iff `h>11`. ✓
  * Two replacements from opposite ends need changed instructions at depths `≤h₁` and `≥L−h₂`. Disjointness is
    `h₁+h₂<4R`, as stated. ✓
* **The orbit count.**
  * The labels 2G, k and 2a are all below √p. By CORE (3), `qQ>pj²`, so each is the unique minimum on its antidiagonal.
    By the §2 orbit theorem, distinct `(G,a)` at either end therefore give distinct profiles, hence distinct orbits. ✓
  * CONTROL §4's hypothesis `d≤c_ε√p` holds for `2a≤2p^{1/2−ε}` and large p. CONTROL states that runs at opposite ends are
    disjoint. ✓
  * The count is `(p^{1/2−ε}/k)²≥p^{1−2θ−4ε}`. Pigeonholing over `≪p^ε` costs gives `p^{1−2θ−5ε}`. ✓
  * Padding gives the common cost `2Σ_c c + c_odd`, independent of the chosen return. The outer copies carry its two ends.
    ✓ (R6: write the formula.)
* **The 68329 example.** All of the following replay exactly:
  * primality to 261;
  * `p≡289 (840)`;
  * the four lists, their instruction strings and endpoint bits (O5, E3, E3, O1);
  * no free depth;
  * strict `b²<p+ac`, so t=0 and the orbits have exactly two members by (3);
  * `X=17085=5·17·201`;
  * `C₁₁(5)={5,7}` and `C₁₁(17)=C₁₁(83)={4,6}`;
  * root `u=2` with `2∤3417`;
  * the undoubled powers `(5,402,17);(3417,2,1005)`, recomputed by the recurrence.

  The "no divisor of 3 in either class" argument is right.
* **Gap.** The paragraph is honest, and its dichotomy is correct. By `|s−r|≤2`, either `s≥r` or `s=r−2`. In the latter
  case the legs are black-free (otherwise O at r−2) and omit 3 and 7. A wrong-end shortening contradicts either r or s. ✓

## 2. Independent replay (exact integers)

Setup:
* `uv run --offline --no-project python`, one process, `ulimit -v` ≤ 1.5 GB, `timeout` ≤ 300 s, scratch from `mktemp -d`.
* Scripts are in the appendix: `check.py`, `ex.py`, `gen.py`, `sec4.py`.

Results:
* **Tables, all residues.**
  * k=3 rows: 8, 8, 4, 2 and 1 residue classes, respectively, modulo `lcm(3360, 2·labels)`.
  * k=7 rows: 1196, 17, 34, 13277 and 8 classes modulo `lcm(1680, 2·labels)`.
  * Five cost-two lists.
  * 0 failures.
* **The 68329 example.** All claims in §1 above. 0 discrepancies.
* **Generative test of the theorem (`gen.py`).**
  * Setup:
    * Eight primes in 𝔐 with `p≢1 mod 3360`: 1009, 1129, 1201, 1801, 2521, 2689, 3049, 3529.
    * All label lists satisfying (1) with labels ≤60, cost 3 and 5. The DFS was capped at 4·10⁵ nodes, so these are samples,
      not complete enumerations.
    * Every occurrence of 3, and of 7 where `p≡2,4 (7)`, on lists of either portal.
  * Checks:
    * the positive and negative sides satisfy (6);
    * the two lengths agree mod 8;
    * the matching library approach exists;
    * the spliced list is valid, of odd cost, and admits bit 0.
  * **489,314 replacements, 0 failures.**
* **Generative test of §4 (`sec4.py`).**
  * Setup:
    * Six primes `≡1 (8)` in 1009…1153.
    * Levels `k∈{11,19,23,31}`, `G|X` with `G<20`, and all roots u.
  * Checks:
    * 99 prefix checks of (8), including `k|Z+a`;
    * then every occurrence of such a 2a at `h∈{11,19}`, read from either end, on enumerated cost-3 and cost-5 lists;
    * each occurrence was tested with (9) and spliced.
  * **771,153 replacements, all valid, of odd cost, saving exactly `(h−3)/4` in winding, 0 failures.**

**Not checked:**
* §§1–2 beyond their use here (see Opus B).
* The proofs of BANK §8, CONTROL §4, CORE (3) and TWO (1). Only their statements and interfaces were checked.
* The asymptotic count, except by hand.
* The color-exchange matrix identity for E∘E.
* Any prime with `r>1`: none is known, so every minimum-r assertion is vacuous on data.
* Priority, beyond the internal COST and TWO comparison.

## 3. Required fixes (by location)

* **R1 (§0 Result and Scope: "deep").**
  * The Scope says "the precise meaning of deep [is] in §3", but §3 never uses the word.
  * Define it there. An occurrence of k is *deep* if the relevant end has length >2 when both approach lengths are `≡2
    (8)` (positive end), or >6 when they are `≡6 (8)` (negative end). Equivalently, for the minimum, the occurrence is
    outside depths `2,6,4R−6,4R−2` with the stated signs.
  * The same paragraph should also say that case 1 for k=3 holds on **all** of 𝔐, including `1 mod 3360`. The exclusion
    enters only through case 2. As written, §0 understates case 1 and invites misreading.
* **R2 (§3 (7)).** Replace "any three savings on distinct pieces" by "on pieces with pairwise disjoint interiors of one
  shuffle, each preserving its side's C class at every cut". State that the two bits live in F₂².
* **R3 (§3 theorem, last paragraph).** "With no hypothesis about J": J is undefined in ORBIT. Define it with a pointer, or
  delete it.
* **R4 (§3, COST/TWO comparison).** Add one clause saying that the `p≡4 mod 5` row is already covered (`5|p+1`, COST §2
  and TWO §1), and that rows `9 mod 16` and `17 mod 32` lie in COST's range. Then "the extension is the mod-7 branch" can
  be read off directly.
* **R5 (Label and dependencies: E legs).** §§3–4 rely on E legs:
  * the cost-two E leg;
  * `|s−r|≤2`;
  * the E-leg half of the shortening theorem;
  * the Gap dichotomy;
  * the example's "only E at three even after arbitrary reflections".

  These rest on §1's E-leg converse (every (1)-list ending odd/odd is an actual leg to E). The example's orbit statement
  also needs (3) for E, i.e. the MIN/DIAMOND extension to E. Opus B's R3 (write the E extension out and mark it "proved
  here") and R5 (positivity of the G digit) were **not** applied at `36f91b078`, which is a sibling commit of that review.
  Apply them, and say in the Label that §3's E statements use that extension.
* **R6 (§4, counts and padding).**
  * Retitle "Independent orbits really supplied" as "Distinct orbits supplied". "Independent" suggests a disjointness
    the note itself disclaims.
  * State that the `p^{1−2θ−4ε}` count uses only one BANK level with a root for two fixed G's. BANK's
    `exp(c log p/log log p)` many G are not needed for it. Any level `k` with a root gives the exponent `1−2log_p k−4ε`.
  * Write the padded common cost as `2Σ_c c + c_odd`.
* **R7 (§4, Replacement).** Say explicitly that the occurrence must be a `2a` with `a≡u² (mod k)` for one chosen `(G,u)`
  at this level, and that the instruction at depth h is the one re-chosen by (9).
* **R8 (§0 Review and screens).** Update the Review line. Add one F1 sentence for §3: the tables are residue identities,
  formally valid at odd squares in 121 mod 840, but they are conditional shortenings or even donors with no existence
  content, and realization uses primality. Add an F2 note that the cost-two donors use `p≡1 (8)` only through
  `8|p+7` and `8|p+15`.

## 4. Optional

* Notation overload grows beyond Opus B R4:
  * k is both a generic label and BANK's level;
  * G is both a tape and a coefficient (flagged in the note);
  * X is both `(p+k)/4` and §2's residue;
  * D is both `2^{v₂(p−1)}` and TWO's state `(2,5)`;
  * S/M are instructions, 𝔐 is the Mordell classes, and `S_j` are TWO's state sets.
* Commit a 30-line replay script for the two tables and the 68329 example. They are currently stated as hand-checkable
  only.
* Case 1 at k=3 also excludes `d_{2r}=3` at `p≡1 (3360)` whenever `r≡1 (4)`.

## 5. Triage

NULL (structural) is agreed. The result is:
* a new sufficient congruence range for `j_A=2` and `m≤2` (the mod-7 branch at `p≡1 mod 32`);
* small-label confinement on hypothetical minima `r≥5`;
* a replacement criterion with no forcing.

No STATUS row is affected. A WAVES line is enough. A FRONTIER §7 pointer is optional, beside the existing BANK §8 "pay
for one square root" item, noting that (8)'s third label avoids `u|Z` but (9) is unforced.

## Appendix: replay scripts (verbatim)

### check.py
```python
from math import gcd, lcm
def S(p,a,b,c): return (a+c)%(2*b)==0
def M(p,a,b,c):
    if (p+a*c)%b: return False
    return (p+a*c)%(2*b)==0 if b%2==0 else True
def check(p,labels,instr):
    # instr: string of chars for internal depths 1..n-1: 'S','M','*' (both)
    assert len(instr)==len(labels)-2, (labels,instr)
    for s in range(1,len(labels)-1):
        a,b,c=labels[s-1],labels[s],labels[s+1]
        i=instr[s-1]; okS=S(p,a,b,c); okM=M(p,a,b,c)
        if i=='S' and not okS: return f"S fails at {s}"
        if i=='M' and not okM: return f"M fails at {s}"
        if i=='*' and not (okS and okM): return f"* fails at {s} S={okS} M={okM}"
    return None
def parity_ok(labels):
    for s,d in enumerate(labels):
        if (d%2)!=(1 if s%2==0 else 0): return False
    return True
# rows: (class residues, modulus, labels, instr, extra cond)
rows3=[([r for r in range(3360) if r%840 in (121,289) ], 3360, [1,2,7,6,5,4,3],"*MSS*"),  # p=2 mod 7 -> u=1
       ([r for r in range(3360) if r%840 in (361,529)], 3360, [1,4,7,6,5,4,3],"*MSS*"),
       ([r for r in range(3360) if r%840 in (169,)], 3360, [1,2,3,4,5,4,3],"*SSM*"),
       ([r for r in range(3360) if r%840==1 and r%16==9], 3360, [1,8,7,6,5,4,3],"MSSS*"),
       ([r for r in range(3360) if r%840==1 and r%32==17], 3360, [1,2,3,16,5,4,3],"*SMS*")]
rows7=[([r for r in range(1680) if r%840 in (121,289)],1680,[1,4,23,42,13,10,7],"*SMSS"),
       ([361],1680,[1,2,15,28,17,40,7],"*SMSM"),
       ([529,1201],1680,[1,4,15,56,17,12,7],"*SMSS"),
       ([1369],1680,[1,120,71,22,17,12,7],"MSSS*"),
       ([r for r in range(1680) if r%840 in (121,289,361,529)],1680,[1,2,3,4,5,6,7],"*SSSS")]
def run(rows,k):
    for res,mod,lab,ins in rows:
        assert parity_ok(lab)
        Q=1
        for b in lab: Q=lcm(Q,2*b)
        N=lcm(mod,Q)
        bad=0;n=0
        for r in res:
            for t in range(N//mod):
                p=r+mod*t
                n+=1
                e=check(p,lab,ins)
                if e: bad+=1; print("FAIL",k,lab,p%N,e); break
        w=lab[-2]//2
        print(k,lab,ins,"residues tested",n,"bad",bad,"w mod k",w%k)
run(rows3,3); run(rows7,7)
# classes C_k(w) for k=7
def C(k,p,w): return sorted({w%k, (p*pow(4*w,-1,k))%k})
for pr in (2,4):
    print("p mod 7 =",pr,{w:C(7,pr,w) for w in range(1,7)})
# full cost-2 returns: row + 3,2,1
for res,mod,lab,ins in rows3:
    full=lab+[2,1]; ins2=ins+"SS"
    Q=1
    for b in full: Q=lcm(Q,2*b)
    N=lcm(mod,Q); bad=0
    for r in res:
        for t in range(N//mod):
            p=r+mod*t
            if check(p,full,ins2): bad+=1
    print("cost2",full,"bad",bad, "len",len(full)-1)
# omitted progression D-2 replacement
import random
for v in range(5,12):
    Dd=2**v
    for m in (1,3,5,7,9,11,13):
        p=1+Dd*m
        lab=[1]+list(range(Dd,2,-1))
        ins="M"+"S"*(len(lab)-2-2)+"*" 
        e=check(p,lab,ins)
        if e: print("Dfail",Dd,m,e)
print("D-2 checked")
```

### ex.py
```python
import sys; sys.path.insert(0,'.')
from check import S,M,parity_ok
p=68329
print("prime",all(p%q for q in range(2,262)), p%840)
L=[1,8,7,26,37,26,7,44,81,10,11]; Lp=[1,10,11]
R=[1,8,7,26,37,26,7,8,217,166,11]; Rp=[1,34,11]
def analyze(lst):
    assert lst[0]==1 and lst[-1]==1 and parity_ok(lst)
    out=[];bit=0;free=[];prof=True
    for s in range(1,len(lst)-1):
        a,b,c=lst[s-1:s+2]; oS=S(p,a,b,c); oM=M(p,a,b,c)
        if not(oS or oM): return None
        out.append('*' if oS and oM else ('S' if oS else 'M'))
        if oS and oM: free.append(s)
        if not b*b<p+a*c: prof=False
        if s%2==1 and oM and not oS: bit^=1
    return ''.join(out),bit,free,prof,(len(lst)-1)//4
for nl,l in (("L",L),("L'",Lp)):
    for nr,r in (("R",R),("R'",Rp)):
        lst=l+r[::-1][1:]
        print(nl,nr,lst,analyze(lst))
X=(p+11)//4; print("X",X, X==5*17*201, p%11)
def C(k,w): return sorted({w%k,(p*pow(4*w,-1,k))%k})
print(C(11,5),C(11,17),C(11,83))
print([u for u in range(1,6) if (4*5*u*u+p)%11==0], 3417%2, X//5)
```

### gen.py
```python
import sys
from check import S,M,parity_ok
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
primes=[p for p in range(100,20000) if isprime(p) and p%840 in (1,121,169,289,361,529) and p%3360!=1][:8]
print(primes)
B=60
def legs(p,L):
    out=[]; nodes=[0]
    def nxt(a,b,s):
        par = 1 if (s+1)%2==0 else 0
        res=set()
        for c in range(1,B+1):
            if c%2!=par: continue
            if S(p,a,b,c) or M(p,a,b,c): res.add(c)
        return res
    def dfs(lst):
        nodes[0]+=1
        if nodes[0]>400000: return
        s=len(lst)-1
        if s==L:
            if lst[-1]==1: out.append(list(lst))
            return
        if s==L-1:
            if lst[-1]%2==0 and (S(p,lst[-2],lst[-1],1) or M(p,lst[-2],lst[-1],1)): lst.append(1); dfs(lst); lst.pop()
            return
        for c in nxt(lst[-2],lst[-1],s):
            if c==1 and s+1<L: pass
            lst.append(c); dfs(lst); lst.pop()
    for d1 in range(2,B+1,2):
        dfs([1,d1])
    return out
def bit(p,lst,choose=None):
    # returns set of achievable endpoint bits
    bits={0}
    for s in range(1,len(lst)-1):
        a,b,c=lst[s-1:s+2]; oS=S(p,a,b,c); oM=M(p,a,b,c)
        if not(oS or oM): return set()
        if s%2==1:
            opts=set()
            if oS: opts|={x for x in bits}
            if oM: opts|={x^1 for x in bits}
            bits=opts
    return bits
def C(k,p,w): return frozenset({w%k,(p*pow(4*w,-1,k))%k})
def isqr(k,x): return pow(x,(k-1)//2,k)==1 if k in (3,7) else None
tested=0;fails=0
for p in primes:
    # replacement library: (k, class) -> list of approaches (len2 positive / len6 negative), from tables
    lib={}
    cand=[[1,2,3],[1,4,7],[1,2,7]]
    six3=[[1,2,7,6,5,4,3],[1,4,7,6,5,4,3],[1,2,3,4,5,4,3],[1,8,7,6,5,4,3],[1,2,3,16,5,4,3]]
    six7=[[1,4,23,42,13,10,7],[1,2,15,28,17,40,7],[1,4,15,56,17,12,7],[1,120,71,22,17,12,7],[1,2,3,4,5,6,7]]
    for ap in cand+six3+six7:
        k=ap[-1]
        if k==7 and p%7 not in (2,4): continue
        full=ap+[ap[-2]]  # dummy; validity checked within approach only (internal depths)
        ok=all(S(p,*ap[s-1:s+2]) or M(p,*ap[s-1:s+2]) for s in range(1,len(ap)-1))
        if ok: lib.setdefault((k,C(k,p,ap[-2]//2),len(ap)-1),[]).append(ap)
    for R in (3,5):
        Ls=legs(p,4*R)
        for lst in Ls:
            bs=bit(p,lst)
            if not bs: continue
            for i in range(2,4*R-1,2):
                k=lst[i]
                if k not in (3,7) or (k==7 and p%7 not in (2,4)): continue
                left=i; right=4*R-i
                cl=C(k,p,lst[i-1]//2); cr=C(k,p,lst[i+1]//2)
                assert cl==frozenset((-x)%k for x in cr)
                posleft = isqr(k,min(cl))
                if left%8==2:
                    assert right%8==2; want=2; side='L' if posleft else 'R'
                else:
                    assert left%8==6 and right%8==6; want=6; side='R' if posleft else 'L'
                cls = cl if side=='L' else cr
                aps=lib.get((k,cls,want),[])
                if not aps: fails+=1; print("NO APPROACH",p,k,sorted(cls),want,lst); continue
                ap=aps[0]
                new = ap+lst[i+1:] if side=='L' else lst[:i]+ap[::-1]
                nb=bit(p,new)
                tested+=1
                if 0 not in nb or (len(new)-1)%8!=4: fails+=1; print("FAIL",p,lst,new,nb)
        print(p,R,"legs",len(Ls))
print("tested replacements",tested,"fails",fails)
```

### sec4.py
```python
from check import S,M
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
B=60
def legs(p,L,cap=300000):
    out=[]; nodes=[0]
    def dfs(lst):
        nodes[0]+=1
        if nodes[0]>cap: return
        s=len(lst)-1
        if s==L-1:
            if S(p,lst[-2],lst[-1],1) or M(p,lst[-2],lst[-1],1): out.append(lst+[1])
            return
        par=1 if (s+1)%2==0 else 0
        for c in range(2-par,B+1,2):
            if S(p,lst[-2],lst[-1],c) or M(p,lst[-2],lst[-1],c):
                lst.append(c); dfs(lst); lst.pop()
    for d1 in range(2,B+1,2): dfs([1,d1])
    return out
def bits(p,lst):
    bs={0}
    for s in range(1,len(lst)-1):
        a,b,c=lst[s-1:s+2]; oS=S(p,a,b,c); oM=M(p,a,b,c)
        if not(oS or oM): return set()
        if s%2: bs=(bs if oS else set())|({x^1 for x in bs} if oM else set())
    return bs
primes=[p for p in range(1000,6000) if isprime(p) and p%8==1][:6]
tot=0;bad=0;pref=0
for p in primes:
    starts=[]
    for k in (11,19,23,31):
        if not isprime(k): continue
        X=(p+k)//4
        for G in range(1,20):
            if X%G: continue
            for u in range(1,(k+1)//2):
                if (4*G*u*u+p)%k==0:
                    Z=X//G
                    for a in range(1,B//2+1):
                        if (a-u*u)%k: continue
                        pr=[1,2*G,k,2*a]
                        ok=M(p,1,2*G,k) and M(p,2*G,k,2*a) and (Z+a)%k==0
                        pref+=1
                        if not ok: bad+=1; print("prefix fail",p,k,G,u,a)
                        starts.append((k,G,a,pr))
    for R in (3,5):
        for lst in legs(p,4*R):
            if not bits(p,lst): continue
            for (k,G,a,pr) in starts:
                for h in range(11,4*R,8):
                    for l2 in (lst,lst[::-1]):
                        if l2[h]!=2*a: continue
                        c=l2[h+1]
                        if (c+k)%(4*a) and (p+k*c)%(4*a): continue
                        new=pr+l2[h+1:]
                        nb=bits(p,new); tot+=1
                        if not nb or (len(new)-1)%8!=4 or len(new)-1!=4*R-(h-3): bad+=1; print("FAIL",p,lst,new)
print("primes",primes,"prefix checks",pref,"replacements",tot,"bad",bad)
```
