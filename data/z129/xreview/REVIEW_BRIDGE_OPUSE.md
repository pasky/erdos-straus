# Hostile review of BRIDGE §6 (z129) at `197668234`, plus the pruning it relies on (Opus, reviewer E)

Object: `git show 197668234:notes/z129/BRIDGE.md`. The only change in `f14f0984b..197668234` is to the note: a third §0
Result line, the Label extended to "§§4,6", and a new §6. There are no script or data changes. Context:
[RELAY](../../../notes/z129/RELAY.md) at `397dfcfb6`, §§1–7. Author: Astra. Reviewer: Claude Opus (other lab).
Scope of this review: **§6 only**, plus the parts of §4 that §6 calls ("deletion 1", the `V(G,d)` moment, the pruned
centring) and §1's parametrisation (1).

**Verdict: ACCEPT-WITH-FIXES.** The algebra of §6 is correct. The three deletions behind (4) are correct as estimated, and
they fit RELAY's exception allowance and §4's deletion-1 mechanism. No CLAIMED proof, no major flaw. The fixes concern
framing and scope. The "transfer" is the target's own tied test in disguise: the `p−q` condition is redundant. The window
(4) is an artefact of the method, not a "sharp" gap. The selection modulus M is only informative well below `H^B`.
**Triage: METHOD-CX**, merged into BRIDGE's FRONTIER §6 line (not a separate BARRIER). STATUS delta: none (agree).

## 1. Algebra, line by line

* **(1)**: `1/y+1/z=(C+d)/(qGdCj)=k/(qGdC)`, so the sum is `(q+k)/(qGdC)`. Setting this equal to `4/q` is equivalent to
  `q=4GdC−k=mk−4Gd²`. ✓
* **`k≡−q mod 4Gd`**: from `m≡−1` and `4Gd²≡0 mod 4Gd`. ✓ For "t a unit" you need `(q,4Gd)=1`. That holds for a prime
  `q>4Gd`, which is the case here (`q≍H`, `Gd≤Z⁶`), but **§6 does not state it**. For composite q the equivalence can
  fail, although the sufficient condition `4Gd|p+h` still works.
* **`q≡pt ⇔ 4Gd|p+h`**: `q≡−ht`, and t is a unit. ✓ The same holds for any common divisor h, as the note says. ✓
* **`h|p+4Gd²`**: `h|k` gives `q≡−4Gd² mod h`, and `h|p−q` then gives the claim. ✓ **`(h,4Gd)=1`**: because `h|k` and k is
  a unit. ✓
* **Integrality**: `h|C′+d` is equivalent to `h|4GdC′+4Gd²=p+h+4Gd²`, using that 4Gd is a unit mod h. ✓ **Reinsertion**:
  `C=j′h−d=C′` and `m′h−4Gd²=4Gd(C′+d)−h−4Gd²=4GdC′−h=p`. ✓ This gives the positive triple
  `(GdC′, pGdj′, pGC′j′)` at p.

**Replayed** (`mktemp -d`, `uv`, `ulimit -v 1e6`, under 90 s; script in §5). For 133 prime donors and 20 001 prime pairs
`q<p≤2q`, with small `G,d≤6`, `j≤8`, `k≤400`, the script checks five things:
1. identity (1);
2. `q≡pt ⇔ 4Gd|p+h`;
3. every one of the 2 387 transfers yields an exact ES identity at p;
4. the redundancy below;
5. the equivalence below.

All assertions pass.

## 2. Substance: what the "transfer" really is (required framing fix)

Write `Lev_p(G,d)={h≥1 : h|p+4Gd², 4Gd|p+h}`. By the computation above, every `h∈Lev_p(G,d)` is a level-h point of family
(1) **at p itself**, with the same `G,d`. Conversely:

* **Redundancy.** If `h|k` and `h|p+4Gd²`, then `q≡−4Gd²≡p mod h`, so `h|p−q` holds automatically.
* **Equivalence.** Hence "some common divisor of `(k,p−q)` transfers" holds exactly when `Div(k)∩Lev_p(G,d)≠∅`. Replay
  item 5 checks this directly.

So the donor adds no arithmetic. A success requires p to *already* have an ES solution in family (1) with the donor's
`(G,d)`; the donor answer only certifies one of p's levels by divisibility of k. This is the tied test of the Assessment
paragraph with the `p−q` decoration removed. For fixed h it is also a §1 reading with all slots independent of k:
`x′=(p+h)/4` is old, while `y′=p(p+h+4Gd²)/(4h)` and `z′` are non-old. So deletion (b) is exactly §4's k-free pruning for
the menu `{h≤Z^{2δ}}`. "Nonalgebraic" really means a **menu of algebraic readings indexed by h, too large for §4**.

**Required fixes.**
* (F1) The §0 Result line "A nonalgebraic gcd transfer survives the algebraic test. To force this one via a whole cylinder,
  there is a specific remaining range of unplanted divisibility" is vague, and "survives" reads as viability. Replace it
  with a precise statement, roughly: "§6: a donor answer gives ES(p) iff k has a divisor in `Lev_p(G,d)`, i.e. a level of a
  family-(1) solution of p with the same `G,d`. For `0<α<1−2η`, off exceptions of RELAY size that depend on p and a fixed
  modulus M, the RELAY terminal tables can be pruned, keeping supply, so that every such divisor h on a surviving answer
  satisfies (4)."
* (F2) In §6 "Actual implication", state the redundancy and the equivalence above, and state that ES(p) from a transfer is
  a family-(1) solution of p.
* (F3) In "Sharp gap", replace "controlling the divisors of the realized k against `p−q`" with "against `Lev_p(G,d)`". Note
  that any such argument exhibits a family-(1) point of p directly. The route is at least as hard as proving that p has a
  family-(1) solution with h in the window, so it is B2 at p unless averaging over donors adds something. That is the only
  conceivable lever, and it should be named.

## 3. The deletions behind (4)

The setting is `γ=(3−α)/4−η>β=(1+α)/4`, i.e. `α<1−2η`.

* **(a)** removes `(G,d)` with `gcd(p+4Gd²,M)>Z^δ`. `4d²G+p` is primitive: p is an odd prime and `d<p`. Each
  `v|p+4Gd²` has at most one G-class (`ρ(v)≤1`, since a common prime of v and `4d²` would have to be p). The
  large-prime/small-divisor split works:
  * **Large-prime side.** At most `O(log M/(δU^β))=O(U^{1−β})` primes `ℓ|M` lie above `Z^{δ/2}`. Each contributes
    `W/ℓ+1`, so the fraction is `O(U Z^{−δ/2}+U/W)`.
  * **Divisor side.** `v∈[Z^{δ/2},Z^δ]` with `Z^δ<W`, so `W/v+1≤2W/v`. This is bounded by `W Z^{−σδ/2}Σ_{v|M}v^{σ−1}`,
    and `Σ_{v|M}v^{σ−1}≤exp(O(U^σ/log U))=Z^{o(1)}` for `σ<β`.

  ✓ The fraction is `Z^{−c(δ)}`. Note that c depends on δ, which the text leaves implicit.
* **(b)** removes `(G,d)` with `4Gd|p+h` for some `h≤Z^{2δ}`. For fixed `h,d`, G is a divisor of `p+h` in `[W,2W]`, and
  there are at most `(2W)^{1−σ}Σ_{v|p+h}v^{σ−1}` of them. ✓ Summing over h gives the fraction `Z^{2δ+o(1)}W^{−σ}`. With
  `W≥Z^{.01}` (RELAY `g≥Z^{.01}`) and `2δ<.008σ` this is `Z^{−.001σ+o(1)}`. ✓ (`σ<β` suffices; the stated `σ<β/2` is
  harmless but not needed.)
* **Conclusion of the lower end.** On survivors every `h∈Lev_p(G,d)` has `h>Z^{2δ}` and `gcd(h,M)≤Z^δ`, so
  `h/gcd(h,M)>Z^δ`. ✓
* **(c)** discards donors q with an answer where `h|k`, `h|p+4Gd²` and `h≥X=exp(KU^γ)`. Per `(G,d,j)` the count is
  `≤N X^{−σ}Σ_{v}v^{σ−1}+τ(p+4Gd²)`. ✓ The total k-length is `Σ H/m=O(HU^{3β})`, and the `τ` terms number at most
  `Z^{O(1)}H^{o(1)}`. With `σK>2` the total is `≪H exp(−(2−o(1))U^γ)`, which is inside RELAY's `H exp(−U^γ)`. ✓ This
  covers every table and request at once, because it sums over all `(G,d,j)`. ✓
* **Interface with §4.** (a) and (b) depend only on `(G,d)`, p and M, not on q, so they are §4 "deletion 1".
  * The pruned intensity loses at most `L·Σ_del V/(Gd)≤L(ΣV²/(Gd))^{1/2}(Σ_del 1/(Gd))^{1/2}=U^{O(1)}Z^{−c/2}`, uniformly
    in the small digits. ✓
  * I re-derived the pieces. A j-dyad has weight `O(1/(Gd))`: there are `J/s` values of j, each of r-weight
    `s/(GdJ)`. In the `V` moment, two `s₀` values fix G modulo `l=lcm≤Z^{.004}<G_min`, which gives harmonic `O(U/l)`.
    ✓
  * This is negligible against RELAY's lower intensity, which is at least `L³/(Y(log L)^B)` in §§4–6 (and `L³/M²` in §5).
    ✓
  * Disjointness at r and the periods are untouched, since the pruning only takes subsets of indices. ✓ The §7 `α′`
    bookkeeping (`η′=η−(α′−α)/4`) keeps `γ` unchanged. ✓

## 4. Scope and labels (required fixes)

* (F4) **M range.** "Fix any `1≤M≤H^B` … e.g. the entire modulus used to select donors" is literally true, but it says
  nothing about a selected donor family that is no larger than the exception set. A progression mod M has `≍H/M` members,
  so it constrains such a progression only when `M≤exp((1−ε)U^γ)`. Add this, as §4 does for its rare families. Requests
  must also be active on the progression.
* (F5) **"Sharp gap" → "Remaining gap".** The window `(Z^δ gcd(h,M), exp(KU^γ))` is not shown to be necessary.
  * Its lower end is the menu limit of §4-type `(G,d)` pruning.
  * Its upper end is the donor-exception allowance.
  * A q-periodic pruning ("drop the answer if `h|k`", a congruence of q mod h) is not excluded from narrowing the window.
    Heuristically, RELAY's interval transfer tolerates per-event periods up to about `exp(cU^{1−γ})=Z^{cU^η}`, which is
    far above `Z^δ`. Whether this survives the private-prime/small-digit separation is unchecked; I do not claim it works.
    The note should not imply that the window is intrinsic.
* (F6) **§6 hypotheses.** State in §6 itself:
  * q prime, with `(q,4Gd)=1`;
  * "answers" means the **pruned RELAY terminal-table answers**, not arbitrary family-(1) solutions of q;
  * the exceptions depend on p and M;
  * q<p is used only for sizes.
* (F7) **Review line.** Update it to cite this file. The §0 Label line is fine for §6: PROVED relative to RELAY
  §§2–7 at `397dfcfb6`.
* **Triage.** METHOD-CX: a no-go for one construction, which is equivalent to the target's own tied test. Merge it into a
  single BRIDGE line in FRONTIER §6. No STATUS change; no new TARGET.
* **Falsifier screens.** The §6 implication is an exact identity for any p with the data. It makes no family-coverage
  claim, so screens F1–F4 are unaffected.

## 5. Coverage

* **Checked:**
  * all §6 algebra, by hand and by the replay;
  * the estimates (a), (b), (c) by hand;
  * §4's deletion-1 path as used by §6: the j-dyad weight, the `V` second moment, Cauchy, the pruned centring, and
    compatibility with RELAY §3;
  * the consistency of γ, β and α′ with RELAY §§4–7.
* **Not checked:**
  * §§1–3: the determinant line test, rational functions, and the hypersurface reduction;
  * §4's deletion 2 and its k-dependent `H^{1−c₂}` part;
  * §5;
  * RELAY internals (BV/BT, the moment transfer), which I took as given at `397dfcfb6` per the brief;
  * whether the window can be narrowed (F5).

Replay script (run in a `mktemp -d` scratch dir; output `133 20001 2387 2403 20001`):

```python
import random, math
from fractions import Fraction as F
random.seed(1)
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
nid=tot=ntr=nred=nequiv=0
for it in range(200000):
    G=random.randint(1,6); d=random.randint(1,6); j=random.randint(1,8); k=random.randint(1,400)
    m=4*G*d*j-1; q=m*k-4*G*d*d; C=j*k-d
    if C<=0 or q<=1: continue
    assert F(1,G*d*C)+F(1,q*G*d*j)+F(1,q*G*C*j)==F(4,q); nid+=1
    if not isprime(q): continue
    for p in range(q+1,2*q+1):
        if not isprime(p): continue
        tot+=1; g=math.gcd(k,p-q); t=k//g
        assert ((q-p*t)%(4*G*d)==0)==((p+g)%(4*G*d)==0)
        lev=[h for h in range(1,k+1) if k%h==0 and (p+4*G*d*d)%h==0 and (p+h)%(4*G*d)==0]
        for h in lev: assert (p-q)%h==0; nred+=1          # p-q condition redundant
        anyc=any((p+h)%(4*G*d)==0 for h in range(1,g+1) if g%h==0)
        assert anyc==bool(lev); nequiv+=1                    # transfer <=> Div(k) meets Lev_p(G,d)
        if anyc:
            h=lev[0]; Cp=(p+h)//(4*G*d); assert (Cp+d)%h==0; jp=(Cp+d)//h
            assert (4*G*d*jp-1)*h-4*G*d*d==p
            assert F(1,G*d*Cp)+F(1,p*G*d*jp)+F(1,p*G*Cp*jp)==F(4,p); ntr+=1
        if tot>20000: break
    if tot>20000: break
print(nid,tot,ntr,nred,nequiv)
```
