# Hostile review B of z129 FILL at `6086cd697` (Opus, cross-lab on Astra work)

Target: `notes/z129/FILL.md` at `6086cd697` (lane diff `1de590e94..6086cd697`: FILL is the only lane note. No FILL scripts or data. The other diff entries are PIVOTS xreviews from the base). Dependency: `notes/z129/RELAY.md` §§2–7 at `397dfcfb6`, as the director asked. I also skimmed the integrated RELAY at `611d23906` for drift (below).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The fixes are about exposition, pinning and the STATUS wording. **Triage: RECORD**, merged into RELAY's §1D row as a sharpening, not a new row. I found no CLAIMED proof and no major flaw. ES remains open; this is an almost-all result.

## 1. What is claimed (restated)

Put U=log H, V=log U, W=log V, and fix A₀ and ε. Outside O(H/U^{A₀}) odd primes p in any H consecutive integers, one family of Type II triples of the form RELAY (5) has two properties. First, no two distinct triples in it share any denominator. Second, it meets these requests:

* (i) every locally liftable residue triple modulo every M≤U^{3/2}/V^{2+ε}, (M,p)=1, at least ≫U³d₀/(M²V³W^C) times;
* (ii) every admissible exact-valuation specification of height D_*≤U³/V^{4+ε}, at least ≫U³/(D_*V³W^C) times;
* (iii) with a fixed δ and a separate family: M²≤U^{3−δ} or D_*≤U^{3−δ} without the V³ loss.

Upper sides on dyads (density one): the liftable-triple count is exactly M²∏_{l|M odd}(1+1/l²). The least missed modulus is ≪U^{3/2}V, and the least missed height is ≪U³V⁵.

## 2. Line-by-line checks of the main deductions

**(2) with W-losses only (the logloglog vs loglog question).** RELAY's (log L)^{O(1)} losses become V^{O(1)} at L≍U/V, which would be fatal. I tracked down every source:

| source in RELAY | FILL's replacement | check |
|---|---|---|
| 1/φ(4Gd)≪(log L)/(Gd) (upper) | φ(4Gd)≥φ(4AD)φ(a)φ(g). Then average g/φ(g)=Σ_{v\|g}μ²(v)/φ(v) over a unit class mod Q≤s₀U^{O(1)}, and Σ_a 1/φ(a)≪L | ✓. The v≤Z^.002 terms give Y/(vQ)+O(1) with vQ≤Z^{.0041}≪Y≥Z^.011. The v>Z^.002 terms are ≤τ(g)Z^{−.002}. No V is lost |
| a, s₀ coprime to 6P (lower) | φ(6P)/6P≫1/log log P≫1/W, since P≤U^{10} | ✓ |
| g coprime to a | a/φ(a)≤W³ is imposed on the index list. The excluded mass is ≤W^{−3}Σ1/φ(a)=O(L/W³), against ≫L/W | ✓ |
| ∏_{l\|P}(1−δ_l) (r-side, 3-test, (1−3/l), n-tuples) | Mertens over primes dividing an integer ≤U^{O(1)}: split at V. The large primes number ≤O(V/W), so their product is O(1) | ✓, W^{O(1)} with an absolute exponent |
| squarefree and inclusion–exclusion errors | O(√Y τ(a)) against Y/(QW^{O(1)}), Q≤Z^{.002+o(1)} | ✓ |
| BV error | O_N(L^{−N}). The multiplicities are U^{O(1)}=L^{O(1)} because L≥U/V² | ✓ (exponent level only, as in RELAY) |

There is one gap in wording. "Only the upper bound is needed away from unit small digits", but the g/φ(g) averaging needs (v,Q)=1, which is true only because g is in a **unit** class modulo Q. This does hold on every eligible index at every digit: the pairwise coprimality of g and s₀ kills indices at nonunit s₀-digits, and g is prime to 6P. The note never says so (Fix F2). Without it, nonunit digits could carry a V^{O(1)} upper loss, and that would break the moment ratio.

**Moments (§3).** I = ⌈V⌉ and L = cU/I, so IL = cU. The transfer error is Z^{O(I)}/H = H^{O(c)−1} ✓.

I recomputed the ratio. b ≍ L³/(RW^C) and B′ ≍ L³W^C/R give IB′/b² ≍ I⁴RW^{2C}/(c³U³):
* for (ii), R≤D_*≤U³/V^{4+ε} gives V^{−ε}W^{O(1)} ✓;
* for (i), R≤2M²/d₀·M/φ(M)≪M²W/d₀ gives V^{−2ε}W^{O(1)} ✓;
* I²/b² is negligible.

Markov then gives (CV^{−ε}W^{O(1)})^{V} = exp(−(ε−o(1))VW) = U^{−(ε−o(1))W} per request. That beats every U^{−N}, so the union over U^{O(1)} requests is fine. The stated O(H/U^{A₀}) is therefore conservative but correct (Fix F3: say what is actually proved).

The centered moment uses the actual Λ(digits) with the uniform B′. It is zero off the active or eligible set. R is independent of the digits because K depends only on the residues and M, not on p ✓. A hit count below b/2 forces |N−Λ|≥b/2, since Λ≥b at active unit digits ✓. The p≤Z^{100}=H^{100c/V} discard is negligible ✓.

For (iii), a fixed I gives the ratio U^{−δ}W^{O(1)} and the bound U^{−δI+o(1)}; choose I large ✓. The multiplicity b ≍ U³/(I³RW^C) loses no V³ ✓.

**R bound (§3).** A non-all-zero column costs l^{2u−γ}/(1−1/l), with γ = ord_l d₀. All-zero columns cost l^u at odd l and 2^{u+1} at 2 (column (u+1,u+1,u), A·D=2^{u+1}). Hence R≤2M²M/(d₀φ(M)) ✓.

**Disjointness (§3), checked by hand.**
* Slot ranges: x<p<y≤pZ^{2.002+o(1)}<pZ³<pZ^{99}<z, so different slots never coincide.
* Equal x: then k is equal, and m=⌈p/k⌉ because 0<4Gd²<k.
* Equal y: then m is equal, and k=⌈p/m⌉ because 4Gd²≤Z^{.06+o(1)}<m.
* Equal z: I verified 4z/p²=(j/d)(1+k/p) and 0<(j/d)(k/p)≤(1/4Gd²)(1−1/(4Gdj))^{−1}(1+4Gd²/p)≤1/(Gd²).
  * |ε₁−ε₂|d₁d₂<max d/(min d·min G)≤Z^{.009+o(1)}/Z^{.011}<1. The extra o(1) comes from D≤U^{O(1)}, which varies between requests and is correctly absorbed.
  * So j/d is equal, hence k is equal.

  The narrowing g≥Z^.011, a≤Z^.019 is exactly what is needed: RELAY's own ranges give ratio Z^{.01}/Z^{.01}, which is borderline. The four-s moment still has s₀⁴≤Z^.008<Z^.011 ✓.
* Distinct r give distinct m, because r is the unique prime factor of m above Z. So hits are distinct triples ✓.

The robustness corollary (fewer forbidden denominators than the multiplicity cannot block a request) follows from disjointness ✓.

**Exact liftable count (§4).**
* Mod l, there are 3(l−1) one-unit points and (l−1)²−(l−2) all-unit points (unit w), or (l−1)²−(l−1) (nonunit w). In both cases these points are smooth.
* The totals are l² (unit w) and l²−1 (nonunit w).
* The origin recursion (w→lw) gives l^{2u}+l^{2u−2} for odd l prime to p, and 2^{2u} at 2 (v₂(4/p)=2) ✓.
* Nonzero lifts are available at the one-unit points, as the note says ✓.

Numerical replay: see §4 below.

**Upper comparisons (§4).**
* ET Thm 1.1 (Σ_{p≤N}f(p)≪N log²N log log N) together with Markov gives ≤U³V² solutions off O(π(X)/V) primes. Pigeonhole over ≥M² liftable triples gives a miss at M≍U^{3/2}V ✓.
* Valuations: there are ≫U³V⁴ primes in (U³V⁵,2U³V⁵], against O(U³V³) incidences of (1,1,0) columns, given ω(least x)=O(V) off o(π(X)) by SCARCITY §2. RELAY's "O(log V)" is the same thing under the shifted notation ✓.
* The windows are therefore [U^{3/2}V^{−2−ε}, U^{3/2}V] and [U³V^{−4−ε}, U³V⁵]. These are consistent; the note claims nothing sharper ✓.

## 3. Form, labels, scope, falsifiers

* The label "PROVED relative to RELAY §§2–7 … no GRH; ineffective" is appropriate. The scope says almost all only, inverse-log interval loss, no single-triple simultaneity and no pointwise result ✓.
* F1–F4: acceptable for a refinement that reuses RELAY's identity. F1 is valid at hits (m | p+4Gd² ⇒ (−p/m)=1) ✓.
* RELAY drift: RELAY was revised after its audits (`d08f9eaf3`, integrated at `611d23906`): wording, the local criterion, the index-listing detail and the disjointness write-up. (5) and (8)–(12) are not changed in substance, as far as I skimmed. FILL pins the pre-fix `397dfcfb6`. On the lane tree `notes/z129/RELAY.md` is absent, so the relative link is dead there; it is fine after merge.

## 4. Independent replay (scratch `mktemp -d`, uv, ulimit −v 2 GB, <90 s, one process)

The script enumerates integer x,y, sets z=pxy/(4xy−px−py) exactly, keeps the triples that are l-adically integral, and reduces them mod l^u. The first pass used a full box [1,l^N]². It had not stabilised at (3,2) (87→88) or (2,3) (61→62), because high-valuation lifts were missing. A structured pass then sampled valuations 0..3u+2 × unit parts.

| l^u (p) | count | predicted |
|---|---|---|
| 3 (7, 5) | 10 | 10 |
| 9 (7) | 90 | 90 |
| 27 (7) | 810 | 810 |
| 5 (7) | 26 | 26 |
| 7 (3) | 50 | 50 |
| 2 (3) | 4 | 4 |
| 4 (3) | 16 | 16 |
| 8 (3) | 64 | 64 |
| 16 (3) | 256 | 256 |

All counts match the prediction. (0,3,3) mod 9 was confirmed absent. This tests the exact count in §4 only; nothing asymptotic was run.

## 5. Required fixes (by location)

* **F1 (§0 Label).** Repin RELAY to the integrated version `611d23906`, or state that the items used ((5), (8)–(12), the §3 moment and transfer, the §7 K-count) are unchanged from `397dfcfb6`.
* **F2 (§2 "Free factors, upper bound").** Say explicitly that on every eligible index, at every small digit, g is a unit modulo Q. The reasons are pairwise coprimality with s₀, g prime to 6P, and the unit classes from §6.1. This is what justifies (v,Q)=1 and hence the upper bound at nonunit digits. Also say that the a/φ(a)≤W³ restriction defines the index list used in both bounds and in the moment.
* **F3 (§3 Markov).** State the per-request bound exp(−(ε−o(1))VW), and that O(H/U^{A₀}) is a weakening of it.
* **F4 (§0 / STATUS delta).** Define log₂ as the iterated log in §0. Write the delta as the two windows of prime probability, with supply O(H/log^A H) per interval and the upper sides only on dyads off o(π(X)).
* **F5 (minor notation).** W clashes with RELAY's W=rad(Mh), and b clashes with RELAY's b=ord_l B. Say so, as RELAY's §6 notation paragraph does.

## 6. Coverage and what was not checked

* **Checked by hand:** every main deduction in FILL §§1–4 listed above, including all the W- and V-loss accounting, the moment exponents, the R bound, disjointness, the §4 local count and the upper comparisons.
* **Replayed:** the §4 count only.
* **Taken from RELAY's eleven audits, not re-audited:**
  * RELAY §§2–7 internals beyond the interfaces FILL uses: the weighted BV/Cauchy error and four-s moment (exponent level only), the §6.1 singular algebra, and disjointness across K alternatives;
  * the Bernstein moment inequality;
  * the statements of ET Thm 1.1 and SCARCITY §2;
  * priority.
* **Not run:** no numerical test of the asymptotic ranges was possible.
