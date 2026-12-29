# Hostile cross-model review of z126 `notes/z126/MIN.md` (Opus, reviewer C)

Target: `6e991fc9f:notes/z126/MIN.md` (Astra) plus `scripts/z126_min.py` (the whole lane diff `c284767f2..6e991fc9f`;
no data files). Focus as assigned: §§5–6 (the Dickson/Schinzel constructions), all quantitative and conditional scopes,
and §7. §§1–3 were audited separately; I only spot-checked them.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§5–6. Both conditional theorems hold as stated, and an
independent residue-level enumeration reproduces their combinatorial core. The fixes concern framing and triage (this is an
existing root cause), one missing citation, an unexplained hypothesis, notation collisions and a few threshold statements.
No CLAIMED proof or disproof of ES. The constructed primes satisfy ES (★, Type II), so nothing here is a counterexample.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §5.2 projection (box at p = parameter-1 graph plus the exceptional red edges at `uv=n`) | by hand from (6): `p≡1 mod 4m(1+4m)` gives `C_m≡1 mod 4m`; divisors of `HQQ′` have residues 1 and 19 mod 36; mates at `p≡1 (4u)` are inverses | correct |
| §5 item 1: box minimum 3, unique profile (5) | **independent** DFS on graph (2) at parameter 1 plus the exceptional edges `b≡−(2n+1)`, `uv=n`, all four selector/divisor combinations, B=9,12,16, up to 9 edges (the script is in §5 below) | windings 1 and 2: no walks. Winding 3: exactly one walk, `(1,1),(2,5),(3,5),(3,5),(2,5),(1,1)`, with the middle edge exceptional. |
| no return without the exceptional factor | the same DFS without exceptional edges, B=9, ≤9 edges | no T→T walk |
| Variant, n=13 (`53` prime), B=13 | the same DFS, ≤13 edges | nothing below 13 edges; at 13 edges exactly the two profiles `(1,13,…,2,1)` and its reverse |
| §5.2 "no second exception" (ratio induction `d≥D−j`, `x/d≤1+1/(D−j)`, backtracking to `D+1`) | line by line by hand, including `t=0`, the case split `1·9`/`3·3`/`9·1`, and the depth bounds `t≤6`, `t≤2`, `t≤2n−4≤D−2` | correct |
| attaining word: unit f-prefixes plus crossed `q=Q`, both contents 1 | by hand: `x=5`, `y=5p≡5 (12)`, `Q≡19≡−5 (12)`, `q′=37Q′`; F's A and B groups both nonempty, with gcd 1 | correct |
| §5 item 2: windows at `k≤B` and the 1+1 test | by hand: inventory residues reduce to divisors of `(k+1)/4`; red `q≡−1 mod 4·lcm(u,w)` forces `q′q″>1+4uw` | correct |
| §5 item 3: ★ | `p=4·1·Z·C−1−Z` with `(u,B,C)=(1,Z,(L₀+1)/4)` in FRONTIER §2.1 | correct; it is Type II |
| §5.1 Dickson admissibility | each prime class: `ℓ|M` (unit values), `ℓ=Q` (`m≠n`, odd k), `ℓ=L₀` (`p≡−1`, `k≥3`), other ℓ (unit coefficients, degree bound `<100+10B²`) | correct |
| §6: middle q set, outer q set `{3,K}` | by hand (straight `q=3` fails the residue test at `(3,5)`; `p+8=9C₂`, `C₂≡1 (8)`) | correct |
| §6: 2-adic valuations, residues of `p,S,X,Y` mod the four middle k and mod K, the identities in (8) | numeric instance with actual primes Q, L₀ and a toy `M=2⁸3³5²·7·11·13·17·37` | v2(S,X,Y) is `(0,0,0),(2,2,2),(0,0,0),(1,1,1)` for `Q,37Q,Q′,37Q′`, and every stated residue holds |
| §6: window misses | enumerated **all** ratio sets (exponents in `[−ν,ν]`, `a=0,1,2`, plus the K case) over ℚ | −1 never occurs; max `|num+den|=2303`, so any `k>2303` works |
| §6: Schinzel hypotheses | discriminants (52, nonsquare; Y discriminant `4a(324a−37Q)<0`), constant terms −9 and 1/4 at primes dividing `37Q+a`, stage-1 classes at 3, 5 and 7, stage-2 classes at Q and L₀ | correct |
| §4 numbers | reran the author engine (36 MB, <1 s): every printed number matches the note. Independently: `HF=GH` for all four listed pairs, absence of a formal one (a separate loop over `4Dabc=Nc+a+b`), 4549 prime, `4·148·14·17=31N+1`, the 4545 ES identity with denominators 2072, 2516, 160093080 | match |
| §3 (3) | price-list enumeration only (sums 17 and 18, the half-label inversion) | consistent |

**Not checked:** the §2 walk↔return correspondence and the residue convention for (2), which I used as given (the residue-level DFS
relies on it); §1; §3 beyond (3) and the bullet list; the TILT/EISEN/SWITCH inputs; EISEN's "Type II = winding 1"; the
WILD_ES §6 square-class exclusion (rel. ET Prop. 1.9); the PIVOT §5 window lemma (I read it and checked the three
first-denominator identities `4/p−1/x₁=k/n`); an independent re-enumeration of the 70 unit pairs at 4545 (only the author
engine was run); priority.

## 2. Substantive findings

**S1. Root cause: this is not a new barrier class (triage).** The box data at `p≡1 mod M` project exactly onto parameter 1,
where every ordinary step strictly increases the label. So with *all* `p+4m=(1+4m)C_m`, including `m=n`, the box would
contain **no** return at all; I checked this computationally above. The only content beyond "bounded windows die under
Dickson" is the single engineered factorisation `p+4n=HQQ′`. That factorisation gives exactly one exceptional red transition
and hence the forced profile with aligned optima. This is the same root cause as FRONTIER's "Rooted constructions and bounded
windows die under Dickson" ((J)106, (J)83), `Z58_WITNESS` Prop. 3.1, `Z53_FORESTCLASS` Cor. 1.1 and the FRONTIER §6 line
"bounded menus fail i.o. under Dickson". Proposed triage: **BARRIER-SCOPED, merged into that existing line**; no new
FRONTIER §3/§4 entry. The new elements are the alignment and uniqueness of the box optimum and (§6) the window misses at
the unbounded bridge labels `K,Q,Q′,37Q,37Q′`, which are still controlled by H. STATUS delta: none (agreed).

**S2. §§5–6 are correct.** I found no gap in the projection, the uniqueness argument, the attaining construction,
admissibility (Dickson, and Schinzel in two stages), or the window misses. The one step the note leaves implicit is that the
rational-ratio argument needs `k` above an explicit constant; see fix F5.

**S3. The novelty is narrower than §0 suggests.** "At primes, the entire optimization restricted to arbitrarily large finite
boxes … can stop at three" holds only for primes chosen *after* B, with `p≫B`, and only conditionally. The global optimum
at those primes is winding one, at the label `(L₀+1)/4`, which lies outside the box. §7 says this honestly. §0 and the
§5 preamble ("need not include a global optimizer") understate it: here the box *provably excludes* every global optimizer.

## 3. Required fixes, by location

* **F1 (§0 Triage, §5 preamble, §7):** name the root cause (S1). Say that without the factor `HQQ′` the box would contain no
  return, and route the triage as BARRIER-SCOPED merged into the "bounded windows die under Dickson" line.
* **F2 (Scope; §5 item 3):** cite EISEN ("Type II is exactly winding 1") for "the constructed primes have unrestricted
  minimum one", and give the ★ triple `(u,B,C)=(1,Z,(L₀+1)/4)`. Replace "need not include a global optimizer" with "contains
  no global optimizer at these primes".
* **F3 (§0 Result):** write "at primes chosen depending on B (`p≫B`), conditionally on Dickson, or on H for §6". Define "no
  exit at its bridge labels" as: the three first-denominator windows `pX`, `Y`, `pS` miss at every `3 mod 4` even-depth label
  of every box shuffle of winding three.
* **F4 (§5 Variant, §5.2):** say that exceptional edges can occur only at red positions `s≡1 (4)`, since `R≡3 (4)`; state the
  ε bookkeeping. Explain that `n≡1 (4)` is needed so that the reversed profile's exception at depth `2n−1` is red. The
  hypothesis is currently unexplained.
* **F5 (§6, last paragraph):** state the explicit threshold. Every ratio set has `|num+den|≤2303`, so `k>2303` suffices; K,
  Q and Q′ are larger. Also note that the composite moduli `37Q`, `37Q′` and `K=3C₂` are harmless, because the rational
  residues `−36,−9,−8,−2,1/4` are units modulo them.
* **F6 (§5 statement):** for item 1 at `n=9`, `B≥3` suffices. Either relax `B≥9` or say what it is for.
* **F7 (form, whole note):** fix the notation collisions. H is both the matrix in §1 and `4n+1` in §5. K is both the
  continuant and `(p+8)/3`. L is `4ν`, `L_k` and the switch count in §5.2 ("L≤12" is never defined there). j is both the
  winding and a grid index. k is both the §1 offset and the window modulus. M is also TILT's modulus. Rename at least H and K
  in §§5–6, and define L in §5.2.
* **F8 (Label, §4):** keep "single engine". You may cite this review for the replay of the author engine plus the independent
  spot checks listed in §1; there is still no independent re-enumeration of the 70 pairs.

## 4. Falsifier screens (§§5–6)

* F1 odd squares: not engaged (no claim at squares).
* F2 numerator 8: not engaged.
* F3 composites: the construction is prime-only (`p+4n=HQQ′` with all three factors prime, and the `C_m` prime).
* F4 restricted vs full: the box is a restriction on the *method*. Full ES (★) holds at every constructed prime, so the theorem
  is a method barrier, correctly labelled.

## 5. Replay

The scratch directory came from `mktemp -d`, with `ulimit -v ≤1.5 GB`, `timeout ≤120 s` and one process. The author engine
(`(ulimit -v 680000; timeout 60 uv run --offline --no-project python -B z126_min.py)`) printed output identical to the note.
Independent box DFS (core):

```python
from math import gcd
def run(B, n, maxlen, exc=True):
    V=[(u,z) for u in range(1,B+1) for z in range(1,4*u,4) if gcd(z,4*u)==1]
    def E(col):
        out={}
        for u,z in V:
            w=pow(z,-1,4*u)
            for v,Z in V:
                W=pow(Z,-1,4*v); ok=False
                for m in (u+v,1+4*u*v):
                    for q in range(1,m+1):
                        if m%q or q%4!=(3 if col=='r' else 1): continue
                        b=-q if col=='r' else q
                        ok|=(b%(4*u),b%(4*v)) in ((z,Z),(w,W))
                if exc and col=='r' and u*v==n:
                    ok|=((-2*n-1)%(4*u),(-2*n-1)%(4*v)) in ((z,Z),(w,W))
                if ok: out.setdefault((u,z),[]).append((v,Z))
        return out
    Er,Eb=E('r'),E('b')
    for L in range(1,maxlen+1,2):
        walks=[]
        def dfs(P):
            if len(P)==L+1:
                if P[-1][1]==1: walks.append(tuple(P))
                return
            for nv in (Er if len(P)%2 else Eb).get(P[-1],[]): dfs(P+[nv])
        for u in range(1,B+1): dfs([(u,1)])
        if walks: return L, walks
    return None
# run(9,9,9) -> (5, [((1,1),(2,5),(3,5),(3,5),(2,5),(1,1))]); run(9,9,9,exc=False) -> None
# run(13,13,13) -> 13 edges, half-label profiles (1,13,...,2,1) and (1,2,...,13,1)
```
