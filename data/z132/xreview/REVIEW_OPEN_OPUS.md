# Hostile cross-lab review: z132 OPEN (`bf65f51ed`, `notes/z132/OPEN.md`)

Reviewer: Claude Opus (side agent z132-ropen). Author lane: Astra. Commit reviewed: `bf65f51ed` (diff vs `471e59584` is the note only; **no script or data was committed**, so there was nothing of the lane's to replay).

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive error. §§2–4 check line by line. A bounded exact enumeration of the invariant set and a virtual-prime replay of the whole directed closure both agree with the note. The fixes are about exposition, precision and verifiability. One of them, F4 (list the invariant set explicitly, and say what actually blocks the short arrivals), is substantive for readers. The label CONDITIONAL on Dickson is correct. I propose triage **METHOD-CX**: it is a conditional counterexample to the z127 WILD §4 shortening walk. The lane's BARRIER-SCOPED is acceptable too, since both go to one FRONTIER §6 line. STATUS delta: none (agree). Not a claimed proof or disproof of ES, and no alert was needed.

## 1. What is claimed, and scope against z127 WILD §4

WILD §4 asks whether, on active price-five shifts surviving WILD §2, the directed two-deletion/reversal walk with ceiling six can be trapped away from length ≤3. OPEN answers this conditionally on Dickson. There are infinitely many `p=6ZW−5` (Z,W primes ≡11 mod 20, p≡1 mod 840) with H=5, only `p+5` active through price five, and a closure of length ≤6 from all eight negative divisors `hZ,hW` containing no label of length ≤3. A ★ length-three negative label `f` nevertheless exists.

The scope is correct and, if anything, stronger than WILD's question in two ways:
* It starts from all eight labels, not only WILD's length-four starts.
* It allows any number of moves, every cut `2≤i≤len`, and every divisor (composites included), which is exactly WILD's rule.

Scope points to state explicitly (fix F8):
* The family is not the z126 `R=5` prefix that WILD §4 suggested as the first test. Here Z and W are both free Dickson primes with `Z≫W`, and the least nonresidue is large (p≡1 at every prime of M).
* Nothing is said about WILD §2.1 (NF1) payment at W.
* The ceiling 6 enters only through §2: `|P|+|M|+|T|≤4` drives the case split. The §3 item-2 count would work for any fixed ceiling.

## 2. Line-by-line checks (by hand)

**§1.**
* Identity (1) holds. I replayed it exactly on 20000 random words, all cuts.
* The start lengths are right: `HJ(5/[−h]_5)` has length 4,2,2,4 for h=1,2,3,6.
* The signs are right: χ(Z)=(−5/Z)=−1 for Z≡11 mod 20, and χ(2)=χ(3)=1.
* The profile (2) is consistent with Z,W≡11 mod 20 and ZW≡1 mod 7 (hence p≡1 mod 840): 3 and 1/3 are both ≡3 mod 8, and ZW=1 locally everywhere.

**§2 (finiteness).**
* `C·p = K(P,A,M)K(M,B,T) − UV`: replayed exactly on random words.
* The vanishing linear terms force the factors to be `hZ, jW` with `hj=6C, UV=5C`.
* The slopes are integral (Z,W are local units at every prime).
* The 5-adic argument is right: from `min(u,c)+min(v,c)=c` and `u+v=c+1`, one of u,v is 0. The note then jumps to `U=5a, V=b, C=ab, h=ea, j=fb, ef=6` without the ℓ≠5 valuation step. I checked it: for ℓ∤30, `v_ℓ h = v_ℓ U`; at ℓ=2,3 the surplus goes into e or f (fix F3).
* (4) and (5) are correct (`6≡(ib+5t)(ka+z)`, `tz≡1` gives `1≡ibz+5kat`).
* C=1: i∈{2,3,4}, so P≠[5] and the length is ≥4. Correct.

*Case b=1.* I checked all sub-cases: one-digit M; one-digit P (t=z=1); both two-digit with `i=t+h₀a`. In the `h₀=0` case `t|4`. For `h₀≥1`, `n≤4` and `a≤5t` gives z≤6.

*Case b>1.* The four divisibilities are right (`fWb≡fWt≡−1 mod a`, using t≡b; `eZ·5a≡eZz≡−5`, then cancel 5).
* b odd: `b|5u−e²` with `e²∈{1,4,9,36}`, never ≡0 mod 5. Then u>0 eventually, t≫ab and z is bounded, a contradiction.
* b even (so a odd): `a|v−f²`. The v=f² branch gives f=1, t=a−1 and `b=5a²−5a−1`, which is odd, a contradiction.

All correct. "For large" is legitimate because the sequence argument has both a,b→∞ along a subsequence once one is unbounded.

**§3 shapes.**
* `UQ=Lp+jW` holds: `Li−Um=1`.
* The prefix formulas are right in both ranges. Before B: `(C₀/C)hZ+UC₀(t/C−t₀/C₀)`. From B: `(V₀/V)p+hZV₀(k/V−k₀/V₀)`. I re-derived both from the two-block split. The signs follow from HJ convergents decreasing.
* Irreducibility and profile-nonvanishing are correct.
* "No square in one variable" is correct: if P is empty, every prefix contains A.
* Constants and `κZW` have χ=+1. Correct.

**§3 item 1 (key specialization step).**
* `p=UD−ijW`, D is integral, and `p/d=[[P, D/(jW)]]` (checked via `LD−d=mjW`).
* A is the stated ceiling, s∈[0,Uj), and A is affine once Z mod Uj is pinned.
* `CR−tjW=5C/U=V`, `D′=(jW+zV)/C`, and the remainder `BV−D′=k` (equivalently `s′=kC`).
* The two polynomial identities hold, and with `UV=5C` they give `K=6ZW−5`. The arrival is therefore literally a word of S.
* The other orientation holds by the same algebra. It needs only W large against bounded constants for `D>jZ`.

**§3 item 2.**
* `R=ad−cp=aD₁+5c`, and the three-case `R≫W`, `gcd(g,R)=O(1)` analysis is correct.
* The split `HJ(a/c)+HJ(D/R)` with `D=(p+a′R)/a` mirrors item 1.
* The word count holds: the digit product lies in `[R,2⁶R]`, the largest digit is ≥R^{1/6}, and the last digit is forced. log⁴ already suffices; log⁵ is harmless.
* The step `g` per Z-step, giving a bad-class fraction `≤gcd·#bad/R`, is correct.

**§4 (Dickson bookkeeping).**
* W step, then Z step: correct.
* The Z-step claim that no form vanishes identically at a prime ∉M is true, but only because of a shape fact the note does not state. I checked every mixed factor on the list: Q (`6LZW+jW−5L`), prefixes from B (`6α′ZW+β′Z−5α′`), their interchanges, p, `p+k` and `kp+1`. Each has **either no pure-Z term or no pure-W term**. A general mixed form would need its resultant primes `AD−BC` in M (fix F6).
* The density comparison is over all residues mod N. The good fraction is ≥(fixed index)·(log N)^{−O(1)} and the bad fraction is O(W^{−1/6}log⁵W). It does work, including when R shares primes with M.
* ★:
  * `K(v,(f+1)/7,7)=vf−7=p`.
  * The label f has χ(f)=(−7/f)=(f/7)=−1 for f≡6 mod 7.
  * The middle digit is ≡4 mod 8 for f≡27 mod 56.
  * The hyperbola `6ZW≡−2` avoids all forms (`p+k↦k−7`, `kp+1↦1−7k`).

## 3. Independent computations (all in `mktemp -d`, uv, ulimit, one process, each <2 min)

1. **Identities.** (1) and the §2 two-block expansion: exact on 20000 random words (digits 2..30, length 2..8), all cuts. PASS.
2. **Bounded exact enumeration of S (§2).** I used only the definitional constraints:
   * `UV=5C`, `hj=6C`, `|P|+|M|+|T|≤4`;
   * A and B integral at the profile, with both 2-adic assignments (3, 1/3);
   * all blocks with continuant ≤5·10³ and C≤1000.

   Result: exactly **20 polynomial words per orientation, 40 in all, max C=24, minimum length 4.** Length 4 occurs only at C=1 (the starts `2Q,3Q` and their reversals); length 5 occurs at C=2,4. The orientation-3 list as (P,M,T,h,j):
   * `(),(),(2222)` with (h,j)=(1,6),(6,1)
   * `(),(),(23)` (3,2); `(),(),(32)` (2,3)
   * the four reversals with P and T swapped
   * `(),(2),(422)` (3,4); `(2),(2),(32)` (12,1); `(2),(2),(5)` (4,3)
   * `(23),(2),(2)` (1,12); `(5),(2),(2)` (3,4); `(224),(2),()` (4,3)
   * `(3),(22),(5)` (9,2); `(5),(22),(3)` (2,9)
   * `(4),(4),(5)` (24,1); `(5),(4),(4)` (1,24)
   * `(5),(24),(55)` (1,144); `(55),(24),(5)` (144,1)

   The list is closed under reversal. This is consistent with §2: nothing exists between C=25 and 1000.
3. **Virtual-prime replay of §3.** This is the strongest check:
   * Specialize Z,W at the profile to precision `ℓ⁸` for every prime ℓ≤200, with `W≈10⁹⁰·…` and `Z≫W` (`p≈10²⁷⁰`).
   * Treat the {ℓ≤200}-coprime part of every Q and every prefix D as a prime (the Dickson outcome).
   * Generate **all** divisors of `Q·D` at **every** cut, plus reversal, with no sign filter. The only exceptions are the sign exclusions the proof itself uses: smooth constants, and `κZW`.
   * Close under ceiling 6 from all eight starts.

   Result, for seeds 1, 2, 3: closure of **36 labels, lengths 4/5/6 = 8/8/20, none ≤3**. I checked exactly that all 36 lie in the set of the 40 specialized labels of the item-2 list. The four C=24 words are not reached.

   With the sign exclusions removed, the closure contains constants 2 and 3 (lengths **2, 3**) and `κZW` for κ=1,2,3,4 (lengths 6,4,4,6). So the trap rests on χ=+1 for small primes and for ZW, exactly as §3 says, but this deserves emphasis (F5).
4. **Real small instances (evidence only, not a falsifier).** I tested every p in the family (with p+k, kp+1 inactive) reached within a 70 s scan, W≤400. All three tested exit at ceiling 6:

   | p | W | Z | exit |
   |---|---|---|---|
   | 1977361 | 31 | 10631 | 4346 |
   | 2472121 | 31 | 13291 | 29791 |
   | 7559161 | 311 | 4051 | 5111 |

   WILD's 1423321 (W=151, Z=1571) also exits. There the escaping step `906→111` uses the cut with D=`1138971=3·31·37·331`, a **composite prefix** with χ(37)=−1 (p≡5 mod 37). This is precisely what §4's primality and profile at 37 forbid. So the hypotheses are genuinely needed, and the note realises no explicit instance (F9).

**Not checked:**
* Dickson itself, and any explicit realisation.
* The item-2 density estimate (read only; not stress-tested at small W).
* Exhaustiveness of the §2 enumeration beyond C≤1000 (proved by hand above, not by computation).
* That M as described literally contains every needed prime. I accept it via §4's first bullet; see F2.
* Priority.

## 4. Required fixes, by location

* **F1 (§0 Result).** "hard primes" is undefined. Say "primes with H=5 (active price five, Mordell class p≡1 mod 840)".
* **F2 (§1, profile (2), and §4 first bullet).** The profile is stated "at every prime", but the specialization matches it only at primes of M. Say this, and list what M must contain:
  * the primes of all digit denominators in S;
  * the item-1 moduli Uj and CV;
  * all coefficient and denominator primes of the candidate list;
  * the c_F.

  Currently this is implicit in "all fixed congruences … of §§1–3".
* **F3 (§2, after the 5-adic step).** Add the two-line valuation argument giving `U=5a, V=b, C=ab, h=ea, j=fb`.
* **F4 (§2 end).** State the set explicitly. It is small: 20 words per orientation, max C=24 (list in §3.2 above). Add a replay script (an enumeration plus the virtual-prime closure) under `scripts/`. The note currently has no computation at all.
* **F5 (§3, after "All constants have positive character").** Say explicitly that the only short arrivals in the unsigned closure are the constants 2 and 3 and the `κZW`. The trap is therefore exactly the character condition plus primality of every Q and D factor.
* **F6 (§4, Z step).** State the shape fact: every mixed factor lacks a pure-Z or a pure-W term, so no resultant primes arise. Then the "either … or" sentence becomes a proof.
* **F7 (Approach paragraph).** It is hard to parse ("Factoring these … is not enough for this shortening rule"). Rewrite it in two sentences.
* **F8 (Scope).** Add three things:
  * this is not the z126 R=5 prefix;
  * the starts include the length-six labels;
  * nothing is said about NF1 at W or about ceilings above 6.
* **F9 (Scope or Review).** Say that no explicit instance is known, and that small members of the family do exit (1423321 through a composite prefix with a negative 37).
* **F10 (§0 Review).** Record this review.

Minor: in item 2, log⁴ suffices. "M includes all primes up through the number of forms plus 7" needs one word of motivation.

## 5. Triage

METHOD-CX (conditional), one FRONTIER §6 line, merged with the WILD §4 directed-walk entry if one exists. Suggested wording: "the height-six two-deletion walk from price-five labels can be trapped (CONDITIONAL on Dickson; z132 OPEN)". No STATUS delta.
