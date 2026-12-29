# Review C of `notes/z126/TWINS.md` at `f5a4d1fe7`, an independent hostile cross-model review (Opus, reviewing Astra)

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor: wording, notation, one erratum pointer and a replay script. None of
them changes a theorem, an exponent or a label.
**Triage: agreed, BARRIER-SCOPED (main theorem) + METHOD-CX (§1).** No STATUS delta. Proposed: one FRONTIER §6 line merged
with the existing OFFAXIS/CORNERS twin-transfer line.

No CLAIMED proof of ES. No major flaw found.

## 1. What was checked

| part | depth | outcome |
|---|---|---|
| §0 claims, label, scope, screens | line by line against §§1–7 | consistent (F1, F6) |
| §1 identities | by hand and exact replay | correct |
| §2 compression lemma | **taken as stated**, per brief. Interface and falsifier replay only (§3 below) | no counterexample |
| §3 tail lemma | the interface with §2 and every exponent; not the mark combinatorics | correct (F3 wording) |
| §4 | line by line | correct |
| §5 | line by line, plus a symbolic check of the discriminants | correct |
| §6 (hostile, whole unreduced branch) | line by line; every derivative re-derived; high-precision numeric check of (12) | correct |
| §7 / global assembly | the partition of branches and the exponent bookkeeping | correct |

The diff `c284767f2..f5a4d1fe7` touches only the note: there are no lane scripts or data. All replays below are my own
throwaway scripts in `/tmp`, run with `uv` under `ulimit -v ≤ 3 GB`, each in one process taking under 5 s. They are not
committed, per the brief.

## 2. Line-by-line findings

### §1
* Integrality of `3p=4K(36K−1)b(b+3)−(36K+1)` forces `Kb²≡2 (3)`, so `K≡2` and `3∤b` ✓.
* `m=(36K−1)b(b+3)−9` ✓.
* Both triples sum to `4/p` exactly ✓. The general identity (1) holds by substitution ✓. The second reading has
  `m≡−b²≡2 (3)` ✓.
* The equivalence with the (I.b) test at `(e,b)=(K,1)` holds: `3p≡−1 (4K)` ✓.
* Replay at 753001 (prime) gives `m=51341, u=4, C=17114`. Both triples are exact ✓. The table rows of CORNERS satisfy (1)
  of OFFAXIS and are reduced ✓.
* The phrase "pays at a different trace" is never computed in the note. By OFFAXIS §4 the traces are `m(K+1)²` and
  `K(m+1)²`, giving `7393104` and `11·51342²` at 753001. Both differ from `N=11·1191²` ✓ (F1).

### §2 interface
The tail lemma uses (3), (4), the count "≤2k values of H" and `(x,h)=1`.
* `(x,h)=1` follows from (2) and `(r,h)=1` ✓.
* Falsifier replay. I enumerated **all** reduced packets of OFFAXIS (1) at primes `p≤6500`. The enumeration ran over
  `K,n,x,r` with `Knxr<p` and over `h | 4Kx²+r²`. It found 23802 packets, 23794 traces and 8 traces with two reduced
  orbits (none with three): `p=397,733,2393,3461,3917,5261,6133,6197`.
* All 8 satisfy (3) with `v=3, k=1`. All 8 also satisfy (4) on both packets.
* I checked (4) by hand at the OFFAXIS §5 trace (`H=14257`, `99817−18≡0`, `11−99810≡0`) and on both CORNERS rows (`H=397`).
* This is EVIDENCE for §2, not a review of its proof.

### §3
* `Kn²h≪T²` holds. From `h≤4Kx²+r²` and `xr≤2T/(Kn)` we get `4Kx²≤16T²/(Kn²)` and `r²≤4T²/(K²n²)` ✓.
* For `k≥2`: `Kn²·vH ≥ K³n⁶v⁵`, so `K≪T^{2/3}n^{−2}v^{−5/3}` ✓.
* For `k=1`: `H≤x+nvr` holds because `x≠nvr`, which needs `v|h` and `(x,h)=1` ✓. Then `K²n²v≪T` and `Kn²v^{3/2}≪T`. The
  combination giving `K≪T^{3/4}n^{−3/2}v^{−1}` is the **weighted** product `(K²n²v)(Kn²v^{3/2})²≪T³`, not a plain
  geometric mean (F3). The tuple count is `T^{3/4+o(1)}` ✓.
* The slope-separation count `≪1+UV/h` is correct ✓. It relies on primitivity, `(r,x)=1`, and on the determinant being
  ≡0 and nonzero mod h ✓.
* `N^{1/6}/(Knh)≤K^{−3/2}n^{−2}v^{−2}` uses `h≥Kn²v³` ✓. The resulting bound is uniform in Y ✓.

### §4
* (6) holds. For Type I, `HF=4gA²+1` with `D=gA²|X²` ✓. For Type II, `fF=b+d` in GEOM_LATTICE notation, so
  `D=ed²=Xd/b` divides `X²` and `F|X+D` ✓.
* The decomposition `D=d·t₁t₂²` covers all divisors. It works prime by prime even when `(r,n)>1`, because d absorbs the
  rest. Covering the r-part needs `⌈c/2⌉≤v_q(r)` ✓.
* No common root:
  * `D+X` has real roots: 0, or the negative of the linear coefficient divided by the leading one. The roots of `hF(z)`
    are purely imaginary and nonzero ✓.
  * `4D+1` is a nonzero constant at `i=0` and has a real root at `i=1`. At `i=2` the parity obstruction
    `(t₀t₁)²=16Kx²dt₁` uses that r is odd. This holds at every orbit point, because `r↦4Ksx−r` preserves parity ✓.
* The Bézout step `Res∈(hF,P)·ℤ[z]` is valid without dividing by leading coefficients ✓.
* `U^{5/3}=T^{0.9167+O(ε)}` ✓.
* The bound `x,r≤U` holds for unreduced packets from `4Kx²,r²≤hF≤4hT^{1.1}` and `h≤T^{ε/2}` ✓.

### §5
* Type II is excluded because the p-unit satisfies `X≤p/2` ✓.
* (8) agrees with GEOM_LATTICE Thm 1(I) under `(e,b,t,d)→(g,A,B,C)`. Here `C|A+B` because `p∤C` ✓.
* `Hj=4gB²+1` and `Fj=p²+4gC²` hold ✓, replayed exactly on the §1 solution (`F=15, j=38659841455`).
* (9) is an exact identity. It was replayed on the 753001 packet ✓.
* At `C=0` we have `F=j`. At `C=B/H` we have `F=1/H` and `p=−1/H` ✓ (sympy).
* The discriminants are `16g(gB²−N∓√N)`, confirmed with sympy ✓. The leading coefficient is `16Kg²H²(N−1)≠0` ✓.
* The sieve step is sound:
  * `#{q∼L^{1/3}: q|Q(C)}=O(1)` because `Q(C)≤T^{O(1)}` and `q≥T^{1/60}/2` ✓;
  * the Weil bound for a separable quartic gives `≤3√q` per prime; the product over two primes comes from CRT ✓;
  * the incomplete sum is `L/√(qq′)+qq′` ✓;
  * this gives `≪L/P+L^{2/3}` ✓.
* The total is `T^{1−1/60+o(1)}`. It is the bottleneck of §7 (`0.98334<0.984`) ✓.

### §6 (hostile, complete)
* **Coordinates.**
  * `ph=2√N UV−U²−V²=(λV−U)(U−λ⁻¹V)=d²ab` ✓.
  * Positivity: `a+b=U>0` and `ab>0` ✓.
  * Exchanges act as `U↦2√NV−U` and `V↦2√NU−V`. This is the recurrence `W_{i+1}+W_{i−1}=2√N W_i` with `W₀=U` and
    `W_{−1}=V` ✓, replayed to 10⁻⁵⁰ on the 753001 orbit.
  * a and b are **orbit invariants**, so (11), which is proved at the reduced point, holds at every index. This is the
    key to "no loss for the height of the retained slot" ✓.
* **Bounds (11).**
  * The reduced ratio `U/V∈[1/√N,√N]` and `UV≤4T/(√Kn)` give `U,V≤2T^{1/2}h^{1/2}` ✓.
  * `ab=ph/(4(N−1))≥T^{1−ε}/4` gives `a,b≫T^{1/2−5ε/4}` ✓.
* **Index range.** `F≪T²` in this branch holds by (8) ✓. Hence `|i|≪log T` ✓.
* **F formula.**
  * F is **symmetric** in the two coordinates, so the "in some order" ambiguity is harmless; p is fixed by the orbit ✓.
  * `R,S` and `RS=4N/h²` were checked symbolically and numerically ✓.
* **R, S sizes.** With `R≥S`, we have `S≤2√N/h`. Then `Sb²+4ab/h≪T^{1+3ε}≪L`, so `Ra²≍F`. This gives `R≫T^{0.1−2ε}` and
  `S≪T^{−0.1+3ε}` ✓.
* **Derivatives** (re-derived).
  * `a′=−b′` and `b′=1/d` ✓.
  * `φ₀=d⁴b²/(h²R)` gives `φ₀′/φ₀=2/(db)` and `φ₀″/φ₀=2/(db)²` ✓.
  * `(b/a)′=U/(da²)=(b/a)(1/d)(1/a+1/b)` ✓, and the same factor applies to `(b/a)²`.
  * All cross terms in φ′ and φ″, relative to the main ones, are `O(E(1+b/a)²)≪T^{−0.1+12ε}` ✓.
  * φ″ has constant sign ✓.
  * **Numeric check** at `T=10⁴⁰`, `(K,n,h)=(2,1,219)`, `F∈[T^{1.1},T²]`, `|i|≤8`, three `(u,V)` shapes: the ratios
    `φ′:J/(db)` and `φ″:J/(db)²` came out exactly `2(p/T)²` to 6 digits, as predicted.
* **Counting.**
  * There are O(1) intervals because all constraints are polynomial in V once a and b are linear ✓.
  * For `J≤T^{0.2}`: the count is `O(J)` nearest integers times `1+T^{−.05}db/J` ✓.
  * For `J>T^{0.2}`: the van der Corput bound gives `T^{.5+ε}·T^{.46}/T^{.5−2ε}+T^{.5+2ε}/T^{.1}≤T^{.4601}` ✓.
  * The Erdős–Turán bound gives `T^{.48+ε}` ✓.
  * Summing over `u≤T^{.5+ε}` gives `T^{.982}` ✓.
* **Inputs used.** Only (10) and real constraints are used. Primality and integrality of p are not ✓.
* **(10)** follows from `4gC²≤8T^{1.05}` and `F≥4T^{1.1}−2T` ✓.
* **Uniformity.** Every implied constant is absolute once `p/T∈[1,2]`. Every "large T" threshold is effective. The `o(1)`
  terms are divisor-bound terms ✓.

### §7 / assembly
* The branch partition is complete: §4 covers `X≤T^{1.1}` for all types; §5 covers `X>T^{1.1}` with `C>T^{1/20}`; §6
  covers `X>T^{1.1}` with `C≤T^{1/20}` ✓.
* The parameter sum over `Kn²h²≤T^ε` costs `≤T^ε` ✓.
* The tail at `Y=T^ε` is `T^{1−1/600000+o(1)}=O(T^{1−10⁻⁶})` ✓.
* The y-slot is the x-slot of an orbit neighbour, so it is covered ✓.
* The OFFAXIS (7) corollary holds, because a hit there pays with `1/(Knrx)` retained ✓.

## 3. Required fixes

* **F1 (§0, §1).** Display the two payment traces `m(K+1)²` and `K(m+1)²`, so that "pays at a different trace" is shown.
  Add an erratum pointer in [CORNERS §4](../../../notes/z125/CORNERS.md) ("How to make more tests"). Every member of that
  family is Type I soluble by TWINS §1, so it only tests the reduced-mark method and never tests ES. Proposed text:
  `> **Erratum (z126):** every member is Type I soluble by TWINS §1; tests the reduced-mark method only.`
* **F2 (§§3,4,6, notation).**
  * U, D, H and i are reused with different meanings: U in §3, §4 and §6; D in (1) and (6); H in (3) and (8); i as the
    derivative order in §6 and as the orbit index.
  * Rename the local ones, for example `U₄` in §4 and `E^{(1)},E^{(2)}` in §6.
  * State δ explicitly in (10): `δ=4gC²/F≤8T^{1.05}/F`.
* **F3 (§3, k=1).** Replace "geometric mean" with the explicit weighted product `(K²n²v)(Kn²v^{3/2})²≪T³`.
* **F4 (§0 Label/Scope).** Add "for T≥T₀ (effective)". Optionally note that ε is not optimised: the §6 constraints allow
  ε of order 10⁻³, which would give a saving of about 1/6000. This is not required.
* **F5 (replay).** Commit a small replay script, or cite this review's checks, for:
  * the §1 identities;
  * (3) and (4) on the small twins (the 8 twins at `p≤6500` listed above);
  * the §5 discriminants.
* **F6 (§7, last sentence).** For a Type I solution read as an `r=1` packet, `X=Knx≤Ks²=N`. Since `X>p/4`, its trace
  automatically has `N>T/4`. "Must generally be at a large trace" is therefore immediate, not a consequence of the
  theorem. Reword it, so that the content of the small-trace theorem is placed in the `r>1` and unreduced slots.

## 4. Not checked
* The proof of the §2 compression lemma: the mark/sign-rule combinatorics, `H>0` and the growth `H≥(t−1)^{2k}`. Only the
  falsifier replay above was done.
* The OFFAXIS §§1–3 upstream proofs, the GEOM_LATTICE Thm 1 proof and external priority.
* The finite-range claims in the F2 screen beyond the 241 and 753001 arithmetic.

## 5. Triage
* **Main theorem: BARRIER-SCOPED.** It is a power-saving no-go for twin-trace slot transfer, including all exchanges and
  OFFAXIS (7). Proposed FRONTIER §6 line: "Twin-trace (two-mark) slot transfer, including unreduced exchanges and
  OFFAXIS (7): pays only on `O(T^{1−10⁻⁶})` primes in `[T,2T]`; for every packet when `N≤T^{10⁻⁵}` (PROVED, TWINS
  §§3–7)."
* **§1: METHOD-CX.** The CORNERS control family pays identically.
* **STATUS delta: none.** This agrees with the note.
