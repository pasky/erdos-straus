# Opus hostile review (supplement R1b): z102 RECORD §§7–9 and review fixes

Assigned range **4b11a14e1..a25971a3a** (single commit a25971a3a: `notes/z102/RECORD.md`, `scripts/z102_record.py`,
`scripts/z102_record_all.cpp`, `scripts/z102_record_jump.py`). Prior review of §§1–6: `REVIEW_RECORD_OPUS.md` (85195e9ea).
Reviewer: Claude Opus (cross-lab). Same independent engine as before (per-y cyclic-predecessor sweep, appendix), plus new Python.

**Verdict.** No mathematical error found. §7 (unique terminal record) is a correct elementary theorem. The §8 theorem
(arbitrary finite paid/unpaid word as consecutive strict records on the single shell T=2q, together with the z99 unpaid prefix
and the §3 multiplicity) is correct relative to the §3 inputs (sterile π of z99/WILD §4, Linnik, PNT in fixed progressions); I
checked every lift and every blocker class. §9 reasoning is correct and its finite claims replay exactly, partly independently.
Triage **METHOD-CX, STATUS delta none** stays right; FRONTIER §6 one-liner (merge with the z99/z102 record line) warranted.
One should-fix: a stale sentence in §5 (§6 below). Otherwise optional only.

## 1. §7 terminal record — PASS
* `G=16TW/[(p+j)(p²+pj+4T)]` with W=dj re-derived from `G=dT/(XY)` and `(4X−p)(4Y−p)=p²+4T`. ✓
* Monotonicity: increasing in T; at fixed T,W decreasing in j; `φ(z)=z/[(p+z)(p²+pz+4q)]` has log-derivative
  `p/(z(p+z))−p/(p²+pz+4q)`, positive iff `z²<p²+4q`. Case W>p, j≤p: G≥16qφ(p)≥16qφ(L). Case j>p: j≡3 (4) forces j≥p+2,
  X≥(p+1)/2, `G≥G/d=4−p/X−p/Y≥4/(p+1)`. ✓
* Terminal row: j=3,d=1 needs `p²+4T≡0 (3)` i.e. T≡2 (3); `X≡1 (3)`, `Y=(pX+T)/3` integral; least such negative T is t.
  t∈{q, prime<2q, 2q} (any negative n<2q is prime); 2q<p. W≥7 for every other (d,j): d=2,j=3 gives p≡5 (8). ✓
* Inequality: `6(p+7)(p²+7p+4q)<7(p+3)(p²+3p+8q)` follows from `6(p+7)²<7(p+3)²` (true for p≥47) plus `24q(p+7)<56q(p+3)`;
  `B(7)<4/(p+1)` needs only q<p/2, p≥15. Uniqueness: (d,j,T) determines the row. ✓
* Payment: t=2q ⇒ X, Y odd (p≡1 (8)) ⇒ never pays; t prime ⇒ pays iff t|X. Type II at X with l=3 needs a divisor ≡2 (3) of X²,
  i.e. a prime r≡2 (3) dividing X; otherwise all r|X have `χ(r)=(p/r)=(−3/r)=+1` (p≡−3 mod r), gcd(X,Y)|t forces gcd 1. ✓

**Replay (independent sweep):** all **89** primes p≡1 (24), 73≤p<6000 (62 with t=q, 15 with t prime<2q, 12 with t=2q), full tail
`Y_max=p(p/2+1)/3+p+2`: the last record is exactly `d=1, x=(p+3)/4, j=3, T=t, y=(pX+t)/3`, strict; its payment equals the
predicted rule; "Type II at X" equals "X has a prime ≡2 (3)". 0 failures. At 242617369 (q=13, t=26) the author's last record is
`(60654343, 4905265705694531, 1, 26)` = the §7 row, unpaid as predicted.

## 2. §8 pointwise switch criterion — PASS
Blockers of a d=1 row have T′=s<t (§2); G′<G<B(L), 4/(p+1) ⇒ W′<L, k≤p; s<t≤2q negative ⇒ s prime ⇒ d′>1 gives n′=1, paid;
d′=1 with k<j: k≤j−4, `p²(j−k)≥4p²>4tk` (t<p, k<p) ⇒ Y′>Y. So unpaid blockers need k∈[j,L) on a negative shell s<t. ✓ The
row itself pays since `t|X²⇔t|XY` (§9 equivalence, re-derived: every prime of T divides both X,Y; `jY=pX+T`, j a unit mod T).

## 3. §8 theorem (arbitrary consecutive words) — PASS relative to §3 inputs
Checked in detail:
* Character constraints: `(−2q/L)=(−1/L)(2/L)(L/q)=−(L/q)`, L≡7 (8), q=73≡1 (4) ⇒ need u nonsquare mod 73; −π is a nonsquare
  (−1 square). Paid ⇔ q|X ⇔ L≡−p≡−π (73); X even (8|p+L) so 2q|XY ⇔ q|X. ✓
* All primes <219 other than 73 lie in M (S⊂(H,1.2H]) so are residues; negatives below 3q are exactly q,2q; q≡1 (3) ⇒ t=2q,
  terminal unpaid. ✓
* Marked gaps ≤ (12/5)·16qH/p³ < B(10H)≈160qH/p³ and < 4/(p+1) ⇒ every row at or below the largest marked gap has W<10H. A label
  j<10H of p²+4q (resp. p²+8q) avoiding S, 73 and the §3 primes has all prime powers in lcm(1..10H) ⇒ p≡1 (j) ⇒ j|293 (resp.
  j|585): T=q impossible there, so (§2) all marked rows are strict records. ✓
* Interlopers in the window: y≥p²/(4W) and y≤(1+o(1))p²/(4H) ⇒ W≥(1−o(1))H; T≥3q ⇒ G≥(3−o(1))16qH/p³ > (12/5)16qH/p³ ⇒ T=2q;
  W≤(6/5+o(1))H<2L ⇒ a label with no prime from S gives j|585, d|146, W bounded (contradiction), else W=j=L, d=1. **All lifts covered**,
  including d∈{2,73,146}. Note the d=2 lift of each marked row exists (X,Y both even) but has W=2L, budget ≈p²/(8L) < window, and
  larger G — consistent with the proof (and visible as interleaved `T=26, d=2` records in the 242617369 tail). ✓
* Simultaneous z99 prefix/drops and §3 multiplicity: lcm(1..H)|M; z99 needs only p≡π mod 4·lcm(1..H)², p>H, log p≪H; drop
  moduli s≤√H avoid S. The §3 primes sit in (10H,CH], coprime to all else; `log p≥(1−o(1))H` survives deletion of S provided
  c·(word length) is small, as stated ("c sufficiently small"). §3 records have y≲p²/(40H), before the window. ✓
* Run version: ⌊cH/log H⌋ primes per interval by PNT in a fixed progression mod 584; budgets ≍p²/H≍p²/log p. ✓
Not replayable numerically (moduli ≈e^{10H}); constants checked by hand only.

## 4. §9 switch evidence — PASS, replayed
* Equivalences (`r≡T mod j` for Type I at X; r=T is the same-shell payment; d=T lift via the §4 slope argument yields blockers
  only on shells s<2T, valid whenever T<p, since `jy=px+1>T`) re-derived. ✓
* Author pipeline reruns green (3.8 s): identical output to the note.
* **Independent:** my sweep reproduces 2521 (23/2) and 5209 (22/4) record lists; my own label/exit code (Type II by brute force
  over M, Type I by divisors) gives exactly 12/47 and 10/35 shells/labels, hits `(68,31)` [II, I r=3509] and `(11,1655)` [I r=11],
  `(1106,27)` [I r=539], source indices [8] and [2,4,14,16,18,20,22]. ✓
* 242617369: my sweep (on-demand Jacobi) to y=48702096 reproduces the author's first **44 of 83** records exactly, and shows both
  lifted payments `(419015,48702096,146)` (T=146) and `(99707,1801212,642)` (T=642) are **strict paid records**. Own blocker
  re-implementation: 4 and 71 strict lift-one blockers, 0 at d=T. Own exit table from the author's rows: 26 shells, 290 labels,
  the six listed (T,j) hits, source indices [37,42,47,49,51]. ✓
* Not independently checked: records 45–83 at 242617369 (author engine only; last row cross-checked by §7). The engine's
  overflow/skip arguments read correctly (cross-products ≤1e11·p³<2¹²⁷; dyadic skip only on a strictly smaller earlier gap).

## 5. Review fixes from 85195e9ea
(a) CERTIFIED relabel ✓; (b) Linnik/PNT named, c_δ dependence ✓; (c) §4 d=19 sentence ✓; (d) §5 census clause ✓; (e) script
asserts 27 ✓ (reruns green).

## 6. Required / optional
**Should fix (wording, not mathematical):** §5 still says "Replay (one Python engine, no independent check)", contradicting the
§0 CERTIFIED label; change to cite the Opus sweep/sympy coverage.
**Optional:** (i) §0 Result: say "at infinitely many constructed hard primes (q=73)" for the word theorem. (ii) §8: mention the
d=2 lifts explicitly (they exist and fall before the window). (iii) §9 table: mark that 242617369 records 45–83 are single-engine.
(iv) Since CERTIFIED now cites the reviewer sweep, the appendix below makes it replayable; adopt it into `scripts/` if desired.

## 7. Not checked
Inputs of §3 (WILD §4, ET Prop 1.9, R17_WALK, Linnik exponent); full independent record list at 242617369 beyond y=48702096;
no numerical instance of §8 (infeasible); no census extension.

## Appendix: independent sweep (`/tmp/opus_r1a/sweep2.cpp`, not committed), usage `sweep2 p Ymax`
```cpp
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 L; ll P;
struct Pt{ ll num, den; };
struct Cmp{ bool operator()(const Pt&a,const Pt&b)const{ return (L)a.num*b.den < (L)b.num*a.den; } };
int main(int argc,char**argv){ P=atoll(argv[1]); ll Ymax=atoll(argv[2]);
  auto J=[&](ll a)->int{ll b=P;int s=1;a%=b;while(a){int v=__builtin_ctzll(a);a>>=v;
    if((v&1)&&(b%8==3||b%8==5))s=-s; if(a%4==3&&b%4==3)s=-s; ll t=b%a;b=a;a=t;} return b==1?s:0;};
  set<Pt,Cmp> S[2]; L bn=4,bd=1;
  for(ll y=2;y<=Ymax;y++){ ll x=y-1; if(x%P) S[J(x)==1?0:1].insert({P%(4*x),x});
    if(y%P==0) continue; auto &O=S[J(y)==1?1:0]; if(O.empty()) continue;
    Pt t={4*y-P%(4*y),y}; auto it=O.lower_bound(t); if(it==O.begin()) it=O.end(); --it; ll xx=it->den;
    L s=(L)P*(xx+y), q4=4*(L)xx*y, d=s/q4+1, n=d*q4-s;
    if(n*bd<=bn*(L)xx*y){ bool strict=n*bd<bn*(L)xx*y; bn=n; bd=(L)xx*y;
      printf("REC y=%lld x=%lld d=%lld n=%lld paid=%d strict=%d\n",y,xx,(ll)d,(ll)n,
             (int)(((L)P*d%n*xx%n*y%n)==0),(int)strict); } } }
```
Tail bound for full lists: `Y_max=p(p/2+1)/3+p+2` (z99 §2 reduction x≤⌊p/2d⌋+1, j≥3). All runs <90 s, `ulimit -v`≤5.5 GB.
