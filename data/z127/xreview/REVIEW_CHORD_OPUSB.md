# REVIEW_CHORD_OPUSB — independent hostile review of `notes/z127/CHORD.md` at `3123390d1`

Reviewer: Opus 5.5 (Claude, other lab than the Astra author). Object: `git show 3123390d1:notes/z127/CHORD.md` and
`scripts/z127_chord.py` (the whole `446540a69..3123390d1` diff; no data files). Scope of this review: all of §§0–6,
with emphasis on §§3–6, the transfer of 3 in §6, the two 2521 cases, scope and novelty, and the late example.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, and no mathematical error found. Every checked assertion replays
exactly in an independent engine. The fixes are about scope and framing. The most important one is §6: its payment is
a classical divisor-class criterion that fails at more than half of its own class (F1-type). The note shows this with
one large example (176089) and leaves its frequency unstated.

## 1. Method and coverage

Scratch: `mktemp -d`. Each run used `ulimit -v ≤1.5 GB`, `timeout 90` and one process. The longest run took 61 s.

**Independent engine.** I wrote a new word engine (Appendix). It peels `G_x=[(1−4xb)/p,2x;−2b,p]` from the left into
`A^{s₁}B^{t₁}…` by nearest-integer division with `Fraction`. It reads each switch index as `t/(2u)` from the running
prefix `[r,s;t,u]`. Charts `o(P)⁻¹ΔA^x` come from explicit matrix products. They are not taken from CHORD's
two-row division. In each chart I assert `ad+4bc=p`, `a≡d≡1 (4)`, `−c/d≡x` and `−b/d≡`switch index. Batches restart
from the empty set and count occurrences, as in §1.

| check | coverage | result |
|---|---|---|
| lists `W_x`: my engine vs CHORD `switches()` vs SKEW `opposite()` | every x at p = 13, 17, 29, 41, 137, 1129, 2521, 3361 | identical |
| §1 table (all 12 cells) | 2521, 20521, 5829961, batches 0–3. Reflection was used at 5829961; it holds exactly at small p | exact match. Least nonresidues are q = 11, 11, 13; all three primes ≡ 1 mod 8 |
| §2 theorem: exactly one balanced switch chart, its switch index is the batch partner y, the partner's balanced chart is `(a,c,b,d)`, `m(x)=m(H)=m(y)>T(x)` with m by brute force, y occurs once, (1) at every nonpivot occurrence, (2) `L≤T−1≤m−2`, births invariant under `x↦−x` and `x↦1/(4x)` | **every** row at all 210 primes p≡1 (4), 13≤p≤3000 (≈295k rows), full unseeded elimination to completion | all hold |
| §4 recursion (4), uniqueness of v | 119,704 rows with `2m²<p`, same primes | C equals the actual birth in every case |
| §3: least negative height is q; each positive-k label of (3) is negative, has `m=q`, has balanced chart exactly `(a,j,−k,d)`, and is born by `2max(j,k)−1` | all p≡1 (8) ≤3000; 117 labels | all hold |
| §5 output chart `H′=(−S,ρ,−w,−R)` (S>2ρ): it is the balanced pivot of its row, `T=2ρ`, both forward positions are 2; payment identity checked as exact rationals | all balanced bc<0 pivots and all admissible R at primes <1200: 459 distinct H′ | 0 failures |
| §6 main claim: negativity ⇔ d≡5 (8); every positive-diagonal negative `(a,2,−4,d)` has two 7-entry lists with the pivot 4th, both members are born in batch 3, and it pays | all 120 primes 129≤p≤40000 with p≡25 (48), ±1 (5): 104 pivots | all hold |
| §6 extensions: negative diagonals (b,c)=(2,−4) give magnitudes ≡7 (8) and pay; (4,−4) with p≡1 (5): negativity ⇔ negative diagonals, and it pays | same primes: 108 and 114 instances | all hold |
| 2521, case 1: pivot `x=950,y=−475`, `(a,d)=(37,69)` | lists `(1,840,841,−475,−473,−629,−630)`, `(−1,504,505,950,945,631,630)`; R,S,n = 111,23,636; denominators `636,5611746,70588` | exact. `H′=(−23,4,−2,−111)` is the balanced pivot of `x′=−159↔318`; both are born in **batch 7**, positions (2,2), `W_{−159}=(−4,318,315)` |
| 2521, case 2: (3) at j=k=4, q=11 | `x=472`, chart `(−11,4,−4,−235)` | negative, born in batch 3 (bound 7), R=47, S=55, n=644, denominators `644,1217643,30252` exact |
| 3361 at K=4,15 | every divisor of 3377 and 3421 | no R ≡ −1 mod 8, resp. mod 60. Confirmed |
| 176089 | trial division; `176121=3³·11·593` | prime, p≡25 (48), ≡−1 (5); every divisor ≡1 or 3 (8). Confirmed |

**Checked by hand:**
* §3 parts:
  * the Vinogradov step `p>q(q−1)`;
  * the least negative height is exactly q;
  * the Fourier/Kloosterman count. Parseval gives `Σ|ŵ|/q=1`, the zero mode is `(q−1)J²/q²≥4√q(1−1/q)`, a mode with one
    zero coordinate is a sum equal to −1, and a mode with both coordinates nonzero is a Kloosterman sum `K(ξ,ηc)` with
    `c=−p/4≠0`, bounded by 2√q. This leaves at least about `2√q` pairs, and distinct j give distinct x.
* The §5 identity, including integrality (`w|ρ|n`) and `p∤n`.
* §6 parts:
  * Jacobi reciprocity, including the negative-diagonal case;
  * the residues mod 16;
  * the births `C(2,1)=0`, `C(3,2)=C(5,2)=1`, `C(4,3)=C(8,3)=C(8,5)=2`;
  * the role of `p≡±1 (5)`, which rules out a diagonal equal to 5.
* §2's monotonicity and balance argument, and the bound `p≥Mm−(m−1)²>M`.

**Not checked:**
* §3 numerically at large q, where it is asymptotic only. No explicit threshold is stated; I estimate q ≳ 4.2·10³
  from `4J≤q−1`.
* §4's prose proof line by line beyond the 119,704 replays.
* §1's statement that the engine uses no length cutoff (moot: my engine has none).
* At 5829961, batches 4 and later.
* No Lean.
* No literature or priority search (see §3 below).

## 2. Substance, section by section

**§1 (late case).** Correct and independently replayed. At 5829961 batches 0–2 have no negative and batch 3 has 212.
What it refutes is precisely the optional conjecture "a negative by batch 2 always" in
`data/z126/xreview/REVIEW_SKEW_OPUSD.md` (Optional), which was supported by data below 8000. That conjecture never
reached STATUS or FRONTIER. SKEW's R2 (§§9–11) is conditional on "first negative by batch 2", so it stays valid but
simply does not apply at 5829961. "Counterexample to the early-batch speculation" is accurate once it cites that file.

"Hard primes" is undefined. All three primes lie in Mordell's classes mod 840 (2521≡1, 20521≡361, 5829961≡361);
say so.

**Late control.** Lateness is not driven by q. I scanned the 148 primes p≡1 (8) with q≥13 and p<120001. Every one has
its first negative in batch 1 (143) or batch 2 (5): none is late. 5829961 itself has q=13. The §3 bound is a supply
bound with large slack, not a predictor.

**§2 (two-ended height).** Sound, and the strongest structural result of the note. The theorem should say "exactly
one balanced chart **among the switch charts of row x**" (the initial and final charts have a zero entry).

**§3 (supply).** Correct. The trivial bound from (2) is batch ≤ q−2. The Kloosterman refinement to `O(q^{3/4})` is
fine, but "large q" needs an explicit threshold or "q ≥ q₀ effective". With Burgess this gives a first negative in
batch `≪ p^{1/(4√e)·3/4+ε}`. The note never claims payment from this supply, and it says so ("Nothing has yet supplied
a divisor in a payment class"). Good.

**§4 (birth recursion).** Exact in every replay. The range condition `2m²<p` matters and is stated.

**§5 (transfer).** The identity is correct. It is the standard Type II test at `n=(p+S)/4` with additive window
`e=S` and opposite divisors `w, n/ρ`: SKEW §2's moving class, i.e. the classical Type II parametrisation. The note
says the window part but should also state that the payment criterion itself is classical. The new content is the
chart `H′` and its position (2,2), which held in all 459 replays. The batch increase (3→7 at 2521) is confirmed.

**§6 (the transfer of 3, both 2521 cases).** Every assertion is correct as stated, including "any balanced
`(a,2,−4,d)` with a,d>0, negative x ⇒ (4,4), batch 3, pays". There is a scope problem in how strong this looks.

* *The exact arithmetic content.* Assume p≡25 (48), and combine the positive-diagonal family with the first extension
  (negative diagonals, same (b,c)). The K=8 route then pays **iff p+32 has a prime factor ℓ≡5 or 7 (mod 8)**. That is
  equivalent to `(p/ℓ)=(−2/ℓ)=−1` for some ℓ | p+32.
  * Proof: divisors built from primes ≡1, 3 (8) stay in {1,3} mod 8 and never reach 15 mod 16. Conversely ℓ≡5 gives
    the positive chart with d=ℓ, and ℓ≡7 gives the negative chart with |d|=ℓ.
  * I checked the equivalence for all 4888 primes p≡25 (48) up to 10⁶.

  So the route is a Mordell-type divisor-class criterion with the textbook F1 obstruction: it fails whenever p is a
  square modulo every prime factor of p+32. The F1 row in the §0 screen table should say this rather than only discuss
  §3.
* *Frequency.* Among the 2420 primes ≤10⁶ in §6's class (p≡25 (48), ±1 (5)):
  * the K=8 route fails at **1325 (55%)**, the smallest being **601** (`633=3·211`);
  * adding the (4,−4) K=16 extension (p≡1 (5)), 982 still fail, the smallest being 1129 (where K=16 does not
    apply) and 1321 (where both routes fail).

  "Not a covering: for example 176089" is true, but it badly understates how often the route fails. Replace it with
  these figures, or with the smallest example 601.
* *Where the divisor input goes.* §6 needs no factor search once the pivot is given, but the pivot exists iff the
  divisor does ("converse direction"). The divisor input has only moved into pivot selection. The note's final line of
  the preamble already says so; the Result line should too.
* The payment needs only p≡25 (48) for the positive sector and p≡9 (16) for the negative one. The conditions p>128 and
  p≡±1 (5) are needed only for the positions and batch 3. Separate the two sets of hypotheses.

**2521.**
* Case 1: correct.
  * The pivot is in batch 3 and the first negatives are in batch 2 (8 of them), as stated.
  * The output `(−23,4,−2,−111)` is born in batch 7, where (2) is tight.
  * The divisors 2 and 159 sum to 7·23.
* Case 2, the (4,−4) extension on (3) with j=k=4: correct. The label is born in batch 3, well inside its (3) bound of 7.

## 3. Novelty, labels, triage

* **Novelty.**
  * §5 and §6 as ES payments are classical in form: Type II through a divisor of `p+4K` in a class mod `4ρ`. Without a
    priority search I would not call any arithmetic statement there new.
  * What is plausibly new, within the campaign, is the *location* of these payments: the batch-3 (4,4) pivot and the
    position-(2,2) output.
  * The same applies to the m/T height theorem (§2) and the birth recursion (§4).
* **Labels.**
  * PROVED for §2 and §4–§6 (elementary) is justified.
  * §3: PROVED rel. Weil, asymptotic.
  * §1's CERTIFIED now has two independent engines: CHORD's and this review's.
  * Update `Review: none`.
* **Triage.**
  * METHOD-CX is right. It refutes the review-floated "negative by batch 2" conjecture.
  * Add BARRIER-SCOPED: the §6 K=8 and K=16 routes are F1-limited divisor criteria and fail at a positive proportion
    of primes in the range tested.
  * The rest is NULL/DATA-level. STATUS delta: none. A FRONTIER §6 line at most.

## 4. Required fixes (by location)

1. **§1 / §0 Result.**
   * Define "hard" (Mordell classes mod 840).
   * Cite `data/z126/xreview/REVIEW_SKEW_OPUSD.md` (Optional) as the conjecture refuted, and say that SKEW §§9–11 stay
     valid as conditional results.
2. **§6, "What remains", and the §0 F1 row.**
   * State the exact criterion: the route pays iff some prime ℓ | p+32 has ℓ≡5,7 (8), i.e. p is a nonresidue mod ℓ.
     Call it F1-limited.
   * Replace the lone 176089 example with the frequency: K=8 fails at 1325/2420 primes ≤10⁶, smallest 601; with K=16
     still 982, smallest 1129 and 1321.
3. **§6 hypotheses.** Separate those for payment (p≡25 (48); p≡9 (16) for the negative sector) from those for
   position (p>128, p≡±1 (5)).
4. **§5.** Say that the payment test is the classical/SKEW §2 Type II moving class, and that the new part is `H′` and
   its (2,2) position.
5. **§2 Theorem.** Say "exactly one balanced chart among the switch charts of row x".
6. **§3.** Give an explicit q₀ for "large q" (about 4.2·10³ from 4J ≤ q−1). Add one line saying that q does not
   predict lateness (late control above).
7. **§0.** Fill in the Review line and the two-engine CERTIFIED coverage. Optionally rename S (it clashes with SKEW's
   `S=L₀`) and the reused k and m.

## Appendix: the core of the review engine (replayable)

```python
from fractions import Fraction
def cen(x,p): x%=p; return x-p if x>p//2 else x
def mul(X,Y): return (X[0]*Y[0]+X[1]*Y[2],X[0]*Y[1]+X[1]*Y[3],X[2]*Y[0]+X[3]*Y[2],X[2]*Y[1]+X[3]*Y[3])
def powers(p,x):          # G_x = A^s1 B^t1 ... ; A=[1,0;2,1], B=[1,-2;0,1]; yields (power, prefix)
    b=cen(pow(4*x,-1,p),p); M=((1-4*x*b)//p,2*x,-2*b,p); P=(1,0,0,1); isA=True
    while M!=(1,0,0,1):
        a,bb,c,d=M
        if isA:
            s=round(Fraction(c,2*a)); M=(a,bb,c-2*s*a,d-2*s*bb); P=mul(P,(1,0,2*s,1))
        else:
            s=round(Fraction(-a,2*c)) if c else -bb//2; M=(a+2*s*c,bb+2*s*d,c,d); P=mul(P,(1,-2*s,0,1))
        assert s; yield s,P; isA=not isA
def wlist(p,x):           # switch index t/(2u) of each nonfinal prefix [r,s;t,u]
    prev=None
    for _,P in powers(p,x):
        if prev: yield cen(prev[2]*pow(2*prev[3],-1,p),p)
        prev=P
def births(p,maxb=None):  # unseeded batches, occurrence counting, early break at 2nd outside entry
    born,part,i={}, {},0
    while len(born)<p-1 and (maxb is None or i<=maxb):
        now={}
        for x in range(-(p//2),p//2+1):
            if not x or x in born: continue
            new=None
            for z in wlist(p,x):
                if z not in born:
                    if new is not None: break
                    new=z
            else: now[x]=new
        assert all(now[y]==x for x,y in now.items())
        for x,y in now.items(): born[x]=i; part[x]=y
        i+=1
    return born,part
```

The test drivers (§2 and §4 sweeps, §3, §5 H′, §6, the late scan and the K=8 equivalence) are thin loops over these
functions and the brute-force `m(x)`. They were run from a `mktemp -d` scratch directory and are not committed, per the
brief.
