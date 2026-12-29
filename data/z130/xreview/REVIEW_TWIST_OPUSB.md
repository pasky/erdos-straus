# REVIEW_TWIST_OPUSB — hostile cross-lab review of z130 TWIST at `95967d104`

Reviewer: Claude Opus 5.5 (Pi side agent z130-rtwistb). Author lab: Astra.
Object: `notes/z130/TWIST.md` at `95967d104`. The diff `17a4f6ec8..95967d104` contains only this note and HEIR
(`bdaa9c043`). There are **no scripts or data**, so there was nothing of the author's to replay.
Dependencies read: BIT §§1–4, SIGN §§1–4 and CHARGE §3 at `17a4f6ec8`, and HEIR §§1–4 at `bdaa9c043`. I confirmed that
none of these files changes between those commits and `95967d104`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. The theorem is correct as stated, relative to
its inputs. §4 is a correct application of HEIR §§2–3 with rescaled parameters. However, HEIR is unreviewed, and the
inheritance it gives is far weaker than the note's wording suggests. The fixes concern labels, scope wording,
quantification and presentation.

**No CLAIMED proof or disproof of ES. No major flaw. No service issue.** Triage: **NULL**, agreed. STATUS delta: none.

## 1. What is new

At a BIT arrival `b`, with a favorable bit `(n/p)=−1` at `n=4bs−1`, SIGN §4 already produces a drop to debt
`≤4bs/(A+1)`. That drop uses the coefficient `G=g a²` together with Dirichlet approximation. TWIST does something
different:
* it takes `G=g` and credit **exactly** `bs`;
* it takes the debt to be a **root** `c` of `c²≡−4pg (mod n)` itself;
* it chooses `c` in a prescribed short interval and residue class.

To get the class control, the note randomises the **sign-correction coefficient g itself**: a uniform element of the
fibre of the Legendre-sign map. It shows that g mod F is close to uniform on the correct square coset. Here F is a
product of `j₀≍log log p` primes that divide `n` exactly once. The key trick is in §3: for `|z|=1`,
`|(1+z)/2|≤exp(−(1−Re z²)/16)`, and squaring kills every quadratic twist λ coming from the conditioning. Characters
with `ψ²=1` are pinned exactly by the conditioning, because F is squarefree and its primes divide n. This is a genuine
and tidy idea, and I checked it in detail (§3 below).

**The trade-off is not stated in the note and should be.** The guaranteed drop is only

    b/c > X/(2Y) = L^{.0001}/2,

compared with SIGN/BIT's `(A+1)/(4s) ≍ L^{1−o(1)}/s` at the same favorable bit. TWIST buys class control by giving up
almost all of the drop.

## 2. Line-by-line checks of §§1–2

**§1 setup.** Every parameter matches BIT §1. The range `s≤L^.0001` lies inside BIT's `S≍L/(4·10⁸w)`, so BIT's
simultaneous rank deletion covers it. The condition `H>8X` follows from `m=4H−1>32X`.

**§2, divisibility counts.** For `d` coprime to `sPB`, the condition `d|4bs−1` is one class mod d. Combined with the
exactly `2^J` classes of Ω mod `PB`, this gives the proportion `1/d+O(PB/X)`. The error is additive and uniform in d. ✓

**§2, the event `Z<j₀`.**
* Even-order truncation of `(1−½)^Z` is an upper bound. I checked this both by the Lagrange remainder and by machine,
  for `Z<60` and orders `<40`.
* There are `exp(O(w L^.06))=p^{o(1)}` terms, so the CRT error is negligible.
* Bonferroni for the independent model bounds the truncation error by `e_r≤(μ/2)^r/r!`. ✓
* Mertens gives `μ=(.06+o(1))w`.
* Hence `Pr(Z<j₀)≤L^{−.03(1−log 2)+o(1)}=L^{−.0092}`. Multiplied by `L^.0001` multipliers this is still `o(1/w)`. ✓

**§2, the side conditions.**
* Square divisibility: `∑_{l>L²}l^{−2}+π(e^{L^.06})·p^{−.045}`. ✓
* `ω(n)≤L^.3`, by Markov from the mean `w+O(1)`:
  * primes of P cannot divide n, by BIT's `1+64ps²` exclusion;
  * primes of `Bs` cannot divide n;
  * at most O(1) primes above `p^.01` can divide n.
* The proportions are relative to Ω. The arrivals have density `≫1/w` in Ω, so the deletion is relatively negligible,
  as claimed. ✓
* The prime 2 and the primes of M lie below `L²`, so F is odd and coprime to `gM`. ✓

## 3. The mixing lemma (§3): attacked and holds

**The inequality.** `|(1+z)/2|²=1−(1−Re z)/2`, and `1−Re z²=8sin²(θ/2)cos²(θ/2)≤4(1−Re z)`. Together these give the
exponent `1/16`. The worst-case slack over 10⁵ angles is 0 (equality at z=±1). ✓

**Twists.** The twist `λ(r)=±1` for every `r≤A`, because `B|b` makes n coprime to every prime `≤A`. So `z²=ψ²(r)`,
including when λ involves the primes of F themselves. ✓

**GRH uniformity.**
* ψ² is a nonprincipal character with conductor `≤F≤exp(.03wL^.06)`.
* The imprimitive and primitive forms differ only at primes of F, all of which exceed `L²>A`.
* `√A log²(AF)=L^{.62+o(1)}=o(R)`, where `R=π(A)≍L/(4·10⁷w²)`.
* The bound is uniform over all ψ mod F. ✓

**Conditioning.**
* The indicator of (1) is `2^{−ω}∑_S ε_Sλ_S`, and `Pr((1))=2^{1−ω}` exactly. BIT/SIGN rank gives a hyperplane image,
  and the target lies in it since `(−p/n)=−(n/p)=1` by reciprocity.
* The loss is therefore `≤2^{ω−1}`.
* Total variation: TV `≤φ(F)2^ω e^{−(.0625−o(1))R}≤e^{−.05R}`, since `log F+ω=o(R)`.
* Under the coset law, the characters with ψ²=1 are exactly the products of Legendre symbols at primes of F. These are
  pinned by (1). ✓

**Orientations.**
* The CRT factorisation is correct: the factor at l is `cos(2πj u_l M^{−1}(n/l)^{−1}/l)`, and the translation v only
  contributes a phase.
* Under the coset law, `−4pg` is uniform on the squares at each `l|F`, independently.
* `E cos²=½−1/(2(l−1))` for `l∤2j` (checked exactly). `j≤L^{.0006}<l`. So the mean is `≤2^{−j₀/2}+O(TV)`.
* Markov plus the union bound: exponent `(.02+.1−½log 2)j₀=−.227j₀`, so the failing fraction tends to 0. ✓
* Erdős–Turán gives `O(e^{−.02j₀})=O(L^{−.0006})`.
* This compares with the normalised target length `≥L^{−.0003}/8`. ✓

**Counting.**
* Distinct g give distinct c, because `g≤e^{(1+o(1))A}<n`. ✓
* The good g number at least `2^{R−ω}`, which is `≥e^{.5R}`. ✓

**Lock.** I re-derived the algebra:
* `p+k=4bs(p+dc²)/n`, and `n|p+dc²` because `dc²≡−4bsp≡−p`;
* `(c,V)=1` because `c<p` and p is prime;
* `(u,x/g)=d(c,V)=d`, giving credit `gd=bs` and debt c;
* `k≡3 (4)` because `n≡3` and `p≡1`.

The CHARGE (2) left sides are `≤p^{.2+o(1)}` and `≤p^{.7+o(1)}`, against `k≥p^{.95−o(1)}`. ✓

**Converse.** By the SIGN §4 reciprocity argument, which holds for any b. ✓

## 4. §4 (HEIR rescaled) and the implications for the actual launch

**Every rescaled HEIR condition holds.**
* `log M₁′=O(w^.8(log w)^4)=o(w)`, so `M₁′≤L^.0001`.
* All primes of `M₁′` are `≤2w^40<A`, at exponents ≤3. So `M₁′|B|b`, which is coprime to n.
* The GRH bank existence is at scale `w^40`, with moduli `≤exp(.02N′)` and `N′=w^.8log³w`: an error of
  `w^{20}N′²=o(w^{40})`.
* Collisions: `N′²/w^{40}=o(1)`.
* `log M_{i+1}′=o(J_i′)`, and `log S′=o(J_i′)`.
* At most `O(J′/w′)` bank primes divide a frequency.
* The locks hold with `p^{o(1)}` slack.
* No twist ramified at p enters HEIR §§2–3.
* The bank primes lie among TWIST's letters `≤A`, but they constrain c only through its class. There is no conflict.

**What §4 leaves unsaid.**
1. **Strength of the inheritance.** The rescaled stage has:
   * `J₁′=⌊w^.8⌋`;
   * `⌊.04 log w/log log w⌋` rounds;
   * a total log-gain of `O(w^.8)=o(log log p)`.

   HEIR's own launch gives `J₁≍L^.8`, `.04w/log w` rounds, and a log-gain of `O(L^.8)`. The bottleneck is intrinsic: n
   has only `≍log log p` usable primes, so F mixes only to `L^{−O(1)}`. Hence M must be `≤L^{O(10^{−4})}`, which forces
   `L′=w`. TWIST cannot be iterated either: at c, the letters `≤.00002w` are too few for any mixing, since
   `log F′≥L²≫w`.
2. **Launch.** The only benefit over HEIR §4 is that Ω is not thinned. The first sign is BIT §3's unproven estimate.
   It is no easier on BIT's Ω than on HEIR's thinned Ω: both are progressions of modulus `p^{o(1)}`. TWIST proves no
   favorable sign, and every later round is still the multi-sign test (1), unproven.

   So the actual launch is no closer. TWIST relocates the class constraint from Ω to the debt after a first drop, at
   the cost of downgrading the bank from L-scale to w-scale.
3. **The example** `M=lcm(1..⌊.00002w⌋)³, v=0` has no stated purpose. It might serve, say, as letters for a SIGN
   §4-type step with `A′=.00002w`, but no rank deletion is proved for that. Either explain it or remove it.

## 5. Required fixes, by location

1. **§0 Result and §1 Theorem.** State the drop bound `c<2XL^{−.0001}`, i.e. a factor of at least `L^{.0001}/2`. State
   that this is far weaker than the `(A+1)/(4s)` drop that BIT/SIGN §4 already gives at the same bit, and that the gain
   is class control only.
2. **§0 Label.** Mark §4 as relative to HEIR §§2–3 at `bdaa9c043`, **which is unreviewed** (HEIR's Review is "none").
   Optionally list the elementary inputs: reciprocity (used for `(−p/n)=1` and for the converse), Fourier inversion on
   `(Z/F)^*`, Bonferroni and Markov.
3. **§0 Scope.** Add "numerically vacuous". Already `j₀≥4` needs `log log p≥134`; compare BIT §1's note that `S≥1` needs
   `J≥10⁵`.
4. **§4.** Quantify the rescaled strength, using the numbers in §4 point 1 above. Say explicitly that this is much
   weaker than HEIR's own launch, and that the launch sign problem is unchanged. Justify or delete the lcm³ example.
5. **§2 opening.** Write "simultaneously for all `s≤L^.0001`", not "for each s".
6. **§3.**
   * Write "(2)" as "CHARGE (2)".
   * Rename this note's R=π(A) and F, which clash with CHARGE's `R=Gu²` and with HEIR's R (rounds) and `F=bs`.
   * Write `E_μf≤E_Uf+2TV`, a convention-level point.
   * Write `k≥p^{.95−o(1)}` rather than `p^{.95+o(1)}`.

## 6. Replays

All in `mktemp -d` scratch, using `uv`, `ulimit -v ≤3 GB` and a single process. Every script ran in under 60 s. Nothing
was saved to the repository.

* **Elementary checks:**
  * the twist inequality on a 10⁵-point grid;
  * the exact cosine second moment for `l∈{7,11,101}`, `j∈{1,2,5}`;
  * even-order Taylor/Bonferroni upper bounds for `Z<60`;
  * the exponent arithmetic: `−.0092` for the L-exponent and `−.227` for the j₀-exponent.
* **Lock and minimality toys.** Parameters: `b=216=lcm(1,2,3)³`, `s∈{1,2,3}`, n prime or composite (`1727=11·157`), and
  `g∈{1,2,3,6}`. I chose `p≡1 (840)` in the class making c a root. For each toy I asserted:
  * `(n/p)=−1`, integrality, `k≡3 (4)`, `0<k<p`;
  * `nV=p+dc²`, `(c,V)=1`, and credit bs with debt c.

  I then brute-forced the minimum debt over both types and all `G|x`, `d|x/G` and `h<c`:
  * **Lock regime** (p up to 10^37, c up to 59; 9 instances; CHARGE (2) verified): no competitor.
  * **Without the lock** (46 instances, p from 10^9 to 10^24): one competitor (`n=1727, c=29`, debt 25), so the lock is
    load-bearing.
* **Mixing toy.**
  * Setup: 21 letters `≤73`, four "n" primes, `F=103·107`. I enumerated the full 2²¹ cube, giving a fibre of 131,072.
  * Characters with ψ²=1 are pinned exactly, with coefficients ±1 matching the coset.
  * The maximum `|coef|` over ψ with ψ²≠1 is .032.
  * TV to the coset-uniform law is .045, below the sampling scale .14.

  This illustrates the mechanism only. At toy R the note's bound is not yet below 1 (3.75).

**Not checked:**
* the asymptotics themselves;
* the GRH inputs and the z84 Lean report;
* BIT §2 and SIGN §3 internals beyond their use here (I relied on their earlier reviews);
* HEIR §§1–4 beyond the parameter rescaling of §§2–3, and HEIR §4's launch;
* any realization with an actual BIT arrival or a rescaled bank;
* onset and priority.
