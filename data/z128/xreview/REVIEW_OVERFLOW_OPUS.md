# Hostile cross-lab review: z128 OVERFLOW (Opus) — candidate `b5f76135a`

Reviewer: Opus (Claude), side agent z128-roverflow. Object: `notes/z128/OVERFLOW.md` at `b5f76135a`. The diff `752b47eba..b5f76135a` touches only that note: no scripts or data. Interfaces I read: `notes/z127/LEAST.md` (§§2, 5–8), `notes/z85/CAP.md` (Prop. D, §§3–4), `notes/z81/CAP_ZERO.md` Cor. P, `notes/z127/BANK.md` §0 and STATUS §1B at the candidate.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap in the main deduction. All the fixes below are about form, comparison or the STATUS export. Nothing here is a CLAIMED proof of ES; the result is a capped relaxation.

**Triage:** RECORD, as a qualifier merged into the existing z127 §1B row (not a new row).

## 1. What is proved, restated

At large `p≡1 (8)` and every `N≥N₀` there is a packet with `k=4x−p≤p^{θ+ε}` and `den z=r²`. Here r has at most N prime factors, all `≤(log p)^C`, and `log(1+cap) ≤ (2θ+ε)log p/N + O((log log p)^C)`.

The mechanism is `w=W∏v_i^{2d_i}`, where `W=x/b` is the **entire** cofactor and is spent once. The large unknown primes of x therefore have zero excess. All excess sits on the planted `v_i`.

Against existing results:
* **LEAST §§5–8.** Same window and the same polylog log-cap when `N≈log p`, but LEAST's root support is unbounded: the kernel W is raised to `(1+2d₀)T₁`.
* **BANK.** Polylog-size root primes, but only `log(1+cap)≪√(log p log log p)`.

So OVERFLOW at `N=⌊log p⌋` **strictly contains** LEAST (3) and BANK's packet clause.

## 2. Line-by-line checks (by hand)

**Packet algebra (§§1, 6).**
* `y=px(1+w)/k` is integral because `(k,x)|(k,p)=1` and `k` is squarefree with `w≡−1` at each prime.
* `z=pb((1+w)/k)/∏v_i^{2d_i}`. Each `v_i|w` because `v_i|x`, `v_i≠b`. So `v_i∤pb(1+w)/k` and `den z=∏v_i^{2d_i}` exactly.
* At b, z has valuation +1. This works whether or not `b∥x`, and also when x is even.
* `rad r|y` holds since `v_i|x`.
* The identity holds: `1/x+(k/px)(1/(1+w))(1+w)=4/p`. ✓

**Signs.**
* At q: `(x/q)=(p/q)=−1` and `(b/q)=−(−1/q)`, so `(W/q)=(−1/q)` and `−1/W` is a square mod q.
* At `t|S`: `(x/t)=(p/t)=1`, `η(t)=−1` and `t≡3 (4)`, so `−1/W` is a square mod t. ✓
* I also checked the parity consistency myself. `qS≡3 (4)` holds iff `(−1)^{ω(S)}=−(−1/q)`, and `η(S)=η(−p/q)=(b/q)=−(−1/q)`. So fixing the parity for mod 4 automatically gives the η coset. The note asserts this; it is correct.

**§2, disjoint order blocks.**
* The cross-pool coprimality decomposes as letters/letters (disjoint alphabets), letters/a (a avoids every alphabet) and a/a (later pools avoid earlier a's primes). ✓
* Each `de` (e a product of odd primes up to M) lies in z85's 𝒟. The range is kept and the family is squarefree, since letters exceed `Z/2>M`.
* Inclusion–exclusion: the main term carries V, and the Gallagher error is uniform in de, so the relative error is `exp(−c/δ)·Σ1/φ(e)/V ≍ exp(−c/δ)log²M`. ✓
* Exceptional conductor:
  * If it has an odd prime factor in an alphabet, that prime is omitted.
  * If all its odd prime factors are `≤M`, it is one of finitely many fixed characters, and those are not exceptional for large X.
  * Otherwise it cannot divide 4de. ✓
* BT costs, measured against `V≍1/log M`:
  * Avoiding alphabet primes: o(1).
  * Markov on the harmonic weight: `M^{−2/3}`.
  * Avoiding earlier a's: about `J M^{−1/3} log M`.
* With `J≈5·10^{14}γ^{−3}` and `M=γ^{−40}`, that last cost is `≈γ^{10.3}·log(1/γ)·const`, which is small for small γ. So the parameter order works, but the note does not display it (fix F6).
* Pigeonhole exponent: `.5+1.5δ−(.5+1.5δ)δ/100 ≥ .5+δ`. ✓

**§3.**
* Thin-bad large sieve, checking `(C₂iX^{.02}log P)^i≪L^{.1}`:
  * at `i=1`, `L≥X/2` gives `X^{.1}≫X^{.02}`;
  * at `i≥2`, `L^{.1}≥P^{(i−1)/20}` with `log P=EA log U` dominates. ✓
* The q-discard covers conductors q and 4q, which is what the b-selection needs, and `qd≤Q²` for block divisors d. ✓
* `b≤Y^{γ/100}` follows from `E≥1000B/γ`. ✓
* Collision count `Σ_q C_q≪RI²`; the Markov and averaging deletion has reciprocal mass `≪1/U³` per dyad, which is summable from `Q≥ℓ/2`. ✓
* Burgess mass without the `p^κ` cutoff holds because every negative prime is at least ℓ. Burgess gives `ℓ<p^{θ+ε/4}` eventually, so the range is nonempty. ✓
* All auxiliary primes are below `U^{AE}<ℓ`. ✓

**§4.**
* For `χ∉{1,η}`, both χ and χη have pool-good inducers: conductor b by (4), or v-involving by admissibility.
* Dropping one block, the product bound beats `F^{−3}`: `ρ(J−1)m/2 ≈ 5000En ≥ 3(B+nE)`. ✓
* Conditioning ratio: `P(B_j=A | S≡a) = P(A)·P(S_{−j}≡a/A)/P(S≡a) = (1+o(1))P(A)`, because the η coset of `a/A` is forced. ✓

**§5.**
* Prime-order characters live on q plus a single block. ✓
* `λ(v)=χ(v²)` has order r, and every power has the same primitive conductor. ✓
* Majorization: `P(adm ∧ fail_j) ≤ 2·P_{L⊗B_j indep}(fail_j)`. This is legitimate because the unconditioned block law depends on b (via q), not on L.
* Small r: `Σr^{m+2−.9n}`. Large r on a block: `X^{m+3−.005n}2^{O(n)}→0` once `N₀≳10³`. The q-alone case needs `O(U)` large r. ✓
* Total failure is at most `1/10+1/10+o(1)`. ✓

**§6.**
* Cayley-diameter: `≤3|G_q|/|T|+O(1)≤6RU³`, so `B₀=6R²U³`. ✓
* Schreier generators span the q-kernel, and that kernel maps onto `G_S`. ✓
* Doubling chain: `≤log₂S` generators.
* "Reduce coefficients mod H" is correct **only** read as the multipliers `a_j` of the kernel generators κ_j. Reducing coordinates would destroy triviality at q (fix F3).
* Box radius gives `log(1+2B₁)≤2U/n+O(D^C)`. ✓

**Small ℓ (`ℓ≤(log p)^{AE+2}`).** z81 Cor. P at `s=ℓ`: the root is a power of ℓ, the cap is `≤13(q'−1)/4=O(ℓ^L)`, and the shift is at most `q'F_a=O(ℓ^{L+12})`. That is polylog, inside the window, with `ω(r)≤1≤N`. ✓

**Labels and scope.** The dependency list is complete as far as I can tell (Burgess, Mertens, BT, PNT/fixed-AP, large sieve, z85 D/§3/§4 incl. (G), QR, effective Linnik). "No effective onset" is consistent with the use of (G). The scope correctly excludes fixed N and ES.

**Screens.**
* F1 holds (Jacobi positivity of every prime of x at odd squares).
* F2, F3 and F4 are correctly non-inferential.
* The 2521 example in §7 is correct (see §3 below).
* The §7 self-barrier `(1+max d)^n≥(q−1)/2` is correct.

## 3. Computational replays

Run in mktemp scratch `/tmp/ovf_rev.2Kngey`, single process, `ulimit -v` ≤3 GB, uv + sympy.

| check | result |
|---|---|
| `p=2521, k=11` | `x=633=3·211`; the 8 divisors of `px` give residues `{1,2,3,4,6}` mod 11; their negatives are `{5,7,8,9,10}`. Disjoint, as §7 claims. ✓ |
| F1 at odd squares | Random `m<3000` odd and `k<20000`, `k≡3 (4)`, coprime: 16,265 windows. Every prime factor of `x=(m²+k)/4` has Jacobi `(r/k)=+1`; 0 violations. ✓ |
| toy packet replay (exact S-search, discrete-log/HNF digits, Fraction identity check) | **Not completed.** Run 1 found no S (moduli F too large for random search). Run 2 (meet-in-the-middle) hit the 600 s timeout. Per the director's instruction it was not rerun. |

The packet algebra and sign identities are therefore checked **by hand only** in this review; other reviews carry the replays.

**Not checked:**
* z85 Prop. D, Gallagher (G) and the z85 §4 internals, beyond their interfaces;
* the constants for `N₀` and the p-onset;
* external priority;
* toy replays of §§2–5;
* the asymptotics in general.

## 4. Required fixes

* **F1 (STATUS delta, required).** Do not append a sentence "after LEAST". Merge into the existing §1B z127 RECORD row.
  * Replace "no effective onset or three-prime support asserted" with the OVERFLOW support statement: `≤N` root primes, all `≤(log p)^C`, `log(1+cap)≤(2θ+ε)log p/N+O((log log p)^C)`. At `N=⌊log p⌋` this recovers LEAST's polylog log-cap with polylog-size root primes.
  * Adjust STATUS line 28, "Without that support constraint…", accordingly.
  * This is the AGENTS §3 rule: replace, don't add.
* **F2 (§1 comparison).** State explicitly that the result at `N≥log p` contains LEAST §5 (3) and BANK's packet clause. "Trades, not improvements to the cap alone" is true but undersells the strict containment.
* **F3 (§6).** Write "reduce the multipliers `a_j` of the chosen kernel generators modulo H (each `Hκ_j` is trivial on (6))". As written, it can be read as reducing coordinates, which is wrong.
* **F4 (§4, wording).** "each character mod F other than 1,η and its η twist have nonprincipal inducers" is garbled. Write "for every χ mod F outside {1,η}, both χ and χη have nonprincipal pool-good inducers".
* **F5 (§7 or §1).** Note that the factor 2 in `2θ` is an artifact of the `R²` diameter step. The method's counting floor is `θ/N`.
* **F6 (§2).** Display the parameter check `J M^{−1/3}log M ≪ 1` (with `J≍γ^{−3}`, `M=γ^{−40}`) that makes the earlier-a avoidance cost small relative to `V≍1/log M`.
* **F7 (notation, minor).**
  * B is both the §2 constant and the free exponent in §1's `(log log p)^B`.
  * P is reused for the population scale.
  * C plays several roles.
  * Rename where cheap.
* **F8.** Fill the Review line with this report and the companion reviews.
