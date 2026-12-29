# Hostile cross-lab review B of z129 FLAT (Opus 5.5, side agent z129-rflatb)

Target: `notes/z129/FLAT.md` and `scripts/z129_flat.py` at `7e5ac0893` (diff `99168bf2a..7e5ac0893`: note and script only, no data).
Author: Astra. Reviewer: Opus 5.5 (other lab). Upstream inputs read for this review, not re-audited: ORBIT §§1,3, CORNERS §§1–3, MIDDLE §§3–5, TWO §1, MINWIND §0–1.

**Verdict: ACCEPT-WITH-FIXES** (form/scope fixes only; no mathematical error found). **Triage: NULL** agreed. STATUS delta: none agreed.
No CLAIMED proof of ES; no major flaw. The note claims no proof or disproof of ES.

## 1. What was checked by hand

**§1 gate lemma.**
* The instruction test (1) of ORBIT §1, the endpoint bit (2), and "free" at `1,2,c` with `c≡3 mod 4`: S needs `4|1+c`, M needs `4|p+c`; both hold since `p≡1 mod 4`. Hence both portals. ✓
* The central M at `m=37t`, `t|105`: `t|3360`, so `p≡1 mod t`, and `t|1+xy` gives `t|p+xy`; then `37|p+xy` iff `z≡−xy`. The modulus `m` divides `124320=3360·37`, so each test is an identity on the whole class `p≡p₀ mod 124320`. ✓ The script asserts exactly this (`3360*37 % modulus == 0`) for every M, including the free depth one (modulus 4).
* The arm generator: `c=⌈a/b⌉b−a` with an even ceiling is an S step (`2b|a+c`), with `0≤c<b`, and the parity alternates. A zero label terminates without a yield. "Ten steps" matches `len(path)<=10` (at most 11 labels). ✓
* The extra square path `1,2,3,28,37,26,15,4,1`: `56|p+111` (since `56|3360`), `37|p+728` iff `p≡12 mod 37`, and S at depths 2, 5, 6, 7 (`6|30`, `52|52`, `30|30`, `8|16`). The M at depth 3 is odd, so with the free depth 1 both bits occur. ✓
* The class lists: the 16 values for L=8 are exactly `QR₃₇∖{1,12}` and the 18 for L=12 are exactly the nonsquares. ✓
* Units: all labels are `≤1295<3361≤p`. ✓

**§2 high-price application.**
* `36p+1=qQ` with q, Q primes `≡7 mod 12`, and `37≡1 mod 12`. So `37∤qQ` and `p≢1 mod 37`. ✓
* The flat formula: with r=3, `X=3L+α`, `Y=3L−α` gives `L=(X+Y)/6`. So `1+iX+jY−ijL = 1+i(1−j/6)X+j(1−i/6)Y`. ✓ Also `q=1+6Y` and `Q=1+6X`, as in MIDDLE §4. ✓
* `p≡1 mod 7` gives `36p+1≡2 mod 7`, so no corner is 7. Y is odd, so `Y≥3`. ✓
* The coefficient sum is `i+j−ij/3`. For each i it is linear in j. The minimum is 0 only at `(0,0)` and `(6,6)`, and is otherwise `≥1`. So every non-corner label is `≥4`. ✓ I also checked this numerically for all odd `3≤X,Y<200` with `6|X+Y`: 0 violations.
* MIDDLE (6) at r=3 is `(3−1/15)√p+1`, as stated. Rigidity covers every exact-three O return, so any non-flat O three, or one with a label 2, contradicts it. This is not circular: the constructed return is a member of the minimized set. ✓
* In the high-price case: (p/37)=−1 would give an O three with label 2 at depth one, which is impossible. ✓

**§2 r>3 application.**
* Outside `1 mod 3360` within 𝔐, the ORBIT §3 donors read from the `3,2,1` end are:
  * `1,2,3,4,5,6,7,2u,1`;
  * `1,2,3,4,5,4,3,2,1`;
  * `1,2,3,…,8,1`;
  * `1,2,3,16,5,4,3,2,1`.

  All of them start `1,2,3`, so the start is free. ✓ The coverage of 𝔐∖(1 mod 3360) follows from 121, 289 ≡ 2 (7); 361, 529 ≡ 4 (7); 169 ≡ 4 (5); and 1 mod 840 splitting as 9 mod 16 or 17 mod 32. ✓
* Inside `1 mod 3360` with `z≠1`, nonsquare z would give an O three, contradicting r>3. ✓
* `r−2≤s≤r+2`: concatenation at a 1 join, using a cost-two E leg. ✓

**Five-step obstruction.**
* The mod-4 rule at even labels forces the label before 2 to be `≡1 mod 4`. At the join `(a,2,c)` with `a≡1` and `c≡3`, both S and M hold. So the join is a free odd depth (depth 5).
* Later depths shift by 4, so the parities of the bits are preserved, and the result is an O three with label 2 at depth 5. ✓
* E one plus E two gives O three: the bits add at the S-automatic 1 join. ✓ "Odd E minimum three or five" follows from `s≤r+2=5`, and r=3 because MIDDLE excludes Type II, i.e. the O one. ✓

**§3 (1).**
* The arm `1,2,k,2v,l,2` satisfies the test at every depth:
  * depth 1 is free (`k≡3`);
  * at depth 2, S holds iff `k|v+1` and M holds iff `k|B`;
  * at depth 3, M holds iff `4v|p+kl`;
  * at depth 4, S holds iff `l|v+1` and M holds iff `l|B`;
  * all labels are units when `p∤v` and `p∤kl`, and `p∤B` is automatic.

  ✓
* The orientation is legitimate because k and l range over the same divisor sets. ✓
* Divisors of `B²` are exactly products `kl` with `k,l|B`. `gcd(B,4v)=gcd(p,4v)=1` and `B≡p mod 4v`. So `kl≡−p` iff `k≡−B/l` (opposite divisors). ✓
* Mixed products are handled by the same substitution `l↦B/l`.
* The S option at depth 3 (`4v|k+l`) adds nothing new: for B-divisors it is equivalent to M via `l↦B/l`, and for two `v+1`-divisors `k+l≤2v+2<4v` once `v≥2`. So (1) is the complete u=1 slice (see O1).
* Gap paragraph: `36B=qQ+cD=D(c+qQ/D)` and `gcd(D,36)=1` give `D|B`. ✓

## 2. Independent replay (own code, exact integers, matrix realization)

Scratch: `mktemp -d` → `/tmp/tmp.kEVx6RUbtK`. Each run used `ulimit -v 900000`, `timeout ≤85`, one process, <1 s to ~40 s.

0. The author script reproduces its two lists and `12: extra path OK`.
1. **Own realization engine.** It is written independently of the author script and uses the ORBIT §1 recurrences `(d,x,y,z)→(td−x,d,ty−z,y)` (exchanged for G). It does the following:
   * derives every digit `t=(c+neighbour)/d` for **every** combination of allowed instructions and both initial tapes;
   * asserts positive even digits, `xy−dz=p` and the label at every step;
   * closes with the final neighbours;
   * multiplies `F=A^{t₁/2}B^{t₂/2}…` (`A=[1,0;2,1]`, `B=[1,−2;0,1]`);
   * tests `HF=±GH` (O) and `HF=±GH′` (E).
2. **All 35 gate words** (one per `z∈{2,…,36}`), collected from the author's generator and tested at an actual prime `p≡1 mod 3360` with that `p mod 37`, the least such above 1295:
   * every realization ends at a portal;
   * **bit 0 ⇔ `HF=+GH`** and **bit 1 ⇔ `HF=+GH′`**, never a sign −1;
   * both portals occur for every word;
   * the step counts are 8 for squares and 12 for nonsquares.

   This confirms the dictionary convention and the gate at the matrix level, not just via (1).
3. **(1) ⇒ an actual three.** I took all 395 primes `p≡1 mod 3360` below 10,080,001 with `p mod 37 ∈ QR∖{1}`:
   * each has a hit of (1) at some `v≤40`;
   * the word `[1,2,k,2v,l,2]+donor[2:]` (12 steps) was matrix-verified to reach both O and E;
   * all realizations have `n+m=12`, and O ⇔ bit 0.
4. **r>3 branch donors.** I tested the first 400 primes in 𝔐 outside `1 mod 3360` (≤162289):
   * the ORBIT donors realize both portals and start `1,2,3`;
   * 200 arm+donor words cover 50 each of the four kinds `(k,l) ∈ {B,v+1}²`, and every one matrix-verified to reach both portals.
5. **E one + E two → O three.** I made 36 concatenations at 12 primes (E ones from a bounded search with labels <120). All of them realize O.
6. **Corollary check (O2 below).** At 119 primes with a divisor `D≡3 mod 4` of `p+1`, the arm `1,2,v+1,2v,1,2` with `v=(p+1)/D`, plus the donor, verified to reach both portals.
7. **Exploratory, not a claim.** The same single-M construction with `ℓt` in place of 37t covers most nonsquare classes mod other primes ℓ. Uncovered nonsquares per ℓ:

   | ℓ | 29 | 41 | 53 | 61 | 73 | 89 | 97 | 101 | 109 | 113 |
   |---|---|---|---|---|---|---|---|---|---|---|
   | uncovered | 1 | 2 | 4 | 8 | 3 | 2 | 11 | 3 | 14 | 14 |

   For ℓ=37 there are none; the extra square path is needed only for even cost.

Replay core (`rep.py`):
```python
def realize(word,p,tapes):          # ORBIT §1 recurrences
    d,x,y,z=1,0,0,-p; Fd,Gd=[],[]
    for s,c in enumerate(word[1:]):
        if tapes[s]=='F':
            t,r=divmod(c+x,d); assert r==0 and t>0 and t%2==0
            d,x,y,z=t*d-x,d,t*y-z,y; Fd.append(t)
        else:
            t,r=divmod(c+y,d); assert r==0 and t>0 and t%2==0
            d,y,x,z=t*d-y,d,t*x-z,x; Gd.append(t)
        assert d==c and x*y-d*z==p
    assert d==1; return Fd+[x],Gd+[y]
# tape(digits)=prod A^(t/2),B^(t/2) alternating from A; H=[[0,1],[p,0]], H'=[[0,p],[1,0]]
# portal: O iff H*F==±G*H, E iff H*F==±G*H'; enumerate all S/M choices allowed by (1), both initial tapes.
```

**Not checked:**
* the upstream theorems themselves, i.e. MIDDLE rigidity, the CORNERS primality and the `1 mod 3360` forcing, and the ORBIT §1 sufficiency/realization proof beyond the matrix outputs above;
* any prime in either hypothetical situation (none is known);
* an exhaustive search for alternative gate words, or minimality;
* priority.

## 3. Critique and required fixes

The mathematics is right. The weaknesses are in exposition and attribution: the sharpest consequence is not stated, and part of the r>3 branch is prior work.

* **F1 (§0 Result, sharpest consequence missing).** State the congruence content explicitly. It is cleaner than "37 supplies a donor":
  * (a) Unconditionally, every prime `p≡1 mod 3360` with `(p/37)=−1` has O and E returns of cost three starting `1,2`. So `r≤3`, and also `s≤3`. If `(p/37)=1` and `p≢1 mod 37`, there are cost-two returns to both portals starting `1,2`.
  * (b) Hence high price at exact three forces `p mod 37 ∈ QR∖{1}`.
  * (c) r>3 at `p≡1 mod 3360` forces `(p/37)=1`. This needs no exclusion of `1 mod 37`, since 1 is a square. The `124320` exclusion is needed only for the donor and (1).

  This is a Mordell-type identity on a nonresidue class, consistent with F1. Say so in the F1 row.
* **F2 (§0 and §2, attribution).** For `r>3` **outside** `1 mod 3360`, the five-step obstruction, the absence of K4 and `|s−r|≤2` are already in ORBIT §3 and TWO §1 ("a five-step A arm there implies r≤3; in particular K4"). Mark these as rederived. FLAT's new content is:
  * the 37 gate;
  * its high-price application;
  * the extension to `1 mod 3360∖1 mod 124320`;
  * (1) for all v.
* **F3 (§2, second paragraph).** Put the Mordell-class hypothesis in the sentence "suppose merely that…". At present it appears only in §0 and in "at these Mordell primes". ORBIT §3's donors need 𝔐.
* **F4 (§1 listing).** Label the two rows: they are step lengths `L=8` (cost two, squares) and `L=12` (cost three, nonsquares). Replace "(the script checks only the respective target signs)" with "the script searches L=8 only for square z and L=12 only for nonsquare z, and asserts coverage of all of them except the square 12".
* **F5 (Label and Review lines).** Write "§1 table CERTIFIED: identities by substitution, author script plus this independent matrix replay; §§2–3 PROVED rel. …". Update `Review:` to cite this file. Drop "no independent replay yet".

## 4. Optional remarks

* **O1.** (1) is the `u=1` slice of the full five-step family `1,2u,k,2v,l,2`. That family is tested with `4u|1+k` or `4u|p+k`; `k|u+v` or `k|p+4uv`; `4v|k+l` or `4v|p+kl`; and `l|v+1` or `l|p+4v`. All of these are excluded in both situations. The note says "for any v", which is correct; it could add that the S choice at depth 3 is already included, by the substitution `l↦B/l`.
* **O2. A sharp explicit corollary of (1) is worth one line.** Take `k=v+1`, `l=1` and `v=(p+1)/D` for any `D≡3 mod 4` dividing `p+1`.
  * Then `v≡2 mod 4`, so `k≡3`, and `4v | p+v+1=(D+1)v`.
  * Hence in both situations every odd prime factor of `p+1` is `≡1 mod 4`. This is replayed at 119 primes.
  * Combined with the `l=1`, `kl=v+1` family, this gives `(4j−1)∤p+4j` for all j. That contains CORNERS (5) at b=3.
* **O3.** The single-M gate appears to extend to many other primes `ℓ≡1 mod 4` (item 7 above). This would force `(p/ℓ)=1` for many ℓ in the r>3 branch at `1 mod 3360`. By F1 such Mordell-type coverage can never close the square classes, so this is a refinement, not a route to a contradiction.
* **O4 (context and falsifier).** MINWIND §0 reports K4 at all primes `≡1 mod 4` up to `10⁸`. That is reviewer-sieve EVIDENCE. FLAT's "no K4" therefore implies that neither situation occurs below `10⁸`, which is consistent with their being hypothetical. Worth a scope sentence.

## 5. Coverage summary

* By hand: §0 claims, §1, §2, §3 and the Gap paragraph, all line by line.
* Upstream statements used at face value: MIDDLE §§3–4, CORNERS §§1–3, ORBIT §§1,3, TWO §1 and MINWIND §1.
* Independent exact matrix replay:
  * 35 gate words;
  * 395 (1)-built threes;
  * 400 ORBIT donors with 200 arm+donor words;
  * 36 E1+E2 concatenations;
  * 119 `p+1` arms.
* Bounded exploration for O3.
* No upstream re-audit, no priority check, no test at a prime in either situation (none known).
