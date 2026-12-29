# REVIEW — z126 BYPASS R2 (§§8–11) at `bf773f574` — Opus D (hostile, cross-lab)

Reviewer: Claude Opus (Anthropic), side agent z126-rbypassd. Author: Astra (GPT). Object: `git show bf773f574:notes/z126/BYPASS.md`.
`git diff eb9b6ad05..bf773f574` touches only that note (+139/−6): §0 R2 block, F1–F4 screening additions, and new §§8–11. There are no
lane scripts or data in the diff, so every computation below is my own replay. Scratch: `mktemp -d` (`/tmp/bypassd.*`), one process,
under 2 GB, every script under 90 s apart from the two 4,000-prime sweeps (about 3–4 min each, `timeout` 600). Not committed.

**Verdict: ACCEPT-WITH-FIXES (minor; all fixes are wording or bookkeeping).** I found no mathematical error in §§8–11. Every
construction I could replay gives a genuine positive pair satisfying `D F = (J G J) D` exactly, with the claimed cost and diagonals. No
CLAIMED proof is made, and none is implied. Ordinary ES stays open, as the note says.

## 1. Coverage

**Replayed by machine.** Exact integers throughout. The words are `A^{f1}B^{f2}…` with `A=[1,0;2,1]`, `B=[1,−2;0,1]`. A pair passes when
`F₂₁≡0 (p)` and `J·diag(p,1)F diag(p,1)⁻¹·J = G` holds **exactly**, with sign `+` in every case.

| item | what | instances |
|---|---|---|
| §11 control | `p=62253361`, `q=47119`, `Q=47563` all prime (trial division), and `qQ=1+36p`. The old pair `(3927,1,1,1,1,1,3964)`+reverse is valid at cost 3. The new pair `(34,2,1,1,18,1,8050038)`, `(459776,1,1,136,1,4,2)` is valid at cost 3, with diagonals `47119` and `11205652543=Q+180p`. `m=19633=29·677` (c=2, a=34); (12) appends exactly 8050038 and 459776. `E(6,4)=31` by TILT (1) directly. All 49 old labels are ≥ 1 or ≥ 7854, so 31 is absent. `16p+1=31·32130767`, `p≡1 (16)`, `p≡121 (840)`. The three payments are exact `Fraction` identities: ★ `4/p=1/(4cB)+1/(4cp)+1/(4Bp)`; at `S=15563348` the pair `(p(2c)²,pb²)` gives two p-multiples (Type II) and `(p²A,S²/A)` gives one (Type I). | 1 |
| §8 (16) and the rule | 250 random primes `p≡1 (4)` below 10⁷. All odd `h≤k<16` with `h+k≡2 (4)`, **every** divisor `D≡3 (4)` of `N`, and **every** `tv=M`. Checked: f odd; `D≡1 (t)` ⇒ `f=t` with unit interior; `D≡−1 (t)` ⇒ `f=1`; otherwise `5f≤t+4`. With the parity proviso, the (12) construction is valid at cost `(f_t+f_v)/2` with diagonals `{D,N/D}`. | 8,876 constructions with `t,v∣L`; 5,028 nontrivial successes, 1,624 at equality |
| (18) | `s∈{5,…,53}`, `s≡1 (4)`, `t<400`, `2t≡1,2 (s)`, `D=2tw+s≡3 (4)`. Exact f matches (18). | 3,600 |
| (17) gcd drops | Actual diagonals q containing s, with `D=sQ`. The constructed pair is valid, at exactly the (18) price, and strictly cheaper. | 2,075 symmetric (R ≤ 39, including 528 drops from three to one); 144 asymmetric |
| §10 | 4,000 primes `p≡1 (120)` in `[10⁵,10⁹]`. The table rows (`K=3D`, `X=40`, `Y=5(D+1)/2`) give a valid cost-3 pair. §5.2 row 2 at `D≡31 (400)` is valid at cost 3. The `(3,7)` exit at `D≡47 (84)`, `t=1`, `v=21` is valid at cost 3. Every tied factorization has residues `{3,7}` or `{11,15}` mod 16. On the 2,522 primes with no listed cheaper route, every tie is `{11,15}`. The exception counts there are ≤6 (an empirically vacuous check of the ≤15 bound, since N is small). | 647 table, 230 row-2, 1,450 (3,7) |
| §11 (19) | 4,000 primes below 10¹⁰, every divisor `q≡7 (12)` of `1+36p`, every factorization (19). Checked: `K(L)=K(M)=q=48da−108c+7`, `X=24d`, `2dY=15q+3`; the pair is valid at cost 3 with diagonals `q, N/q+180p`; the prefixes equal L and M. | 1,264 (20 of them with `k∣16p+1`) |

**Checked by hand, line by line.**
* §8 proof:
  * oddness of h,k from (5) and `h+k≡2 (4)`;
  * `q,Q≡3 (4)`, both ≡1 mod L, and `M≡1 (4)` (since `h≡k (4)`);
  * the dependence on `D mod 4t` only;
  * the mod-4 law `D≡(−1)^{m/2}`;
  * the all-twos tail giving exactly `D≡2t+1 (4t)`;
  * the increment `e·i(m−i)`, and the superadditivity from multilinearity of the tridiagonal determinant in its diagonal (principal minors positive);
  * the single-end-raise parity exclusion, `2t≥5m−8`, and the equality example (`m=6`, `t=11`).
* Redistribution: `t=ge, v=gf` divide L, `t≡v (4)`, so the half-sum is odd. A square `hk` forces `h=k`.
* §9 (17): the s≡3 (4) branches are classical cost-one exits, namely `s∣4p+1` and ★ with u=1. In the s≡1 (4) branch, `s∣N` and `D=sQ≡s (L)`, with w odd. Expanding `[w+1, 2^{n−1}, (s+d)/d]` gives (18). `f_h≡f_k (4)` because `s∣h−k` and `4∣h−k`. Both prices are nonincreasing, and at least one strictly decreases.
* Subgroup bound: `x∈H` implies `x, qx∈C`, with opposite mod-4 signs and the same projection mod L, so `H mod L` misses F. C̄ ≠ G/H because `−1∈F`. A non-growth step would give a nontrivial stabilizer of the final set. Hence at most `|G/H|−2 ≤ 2φ(L)−2` exceptions.
* §10 allocations `(1,9),(3,7),(5,5)`:
  * The `(1,9)` refit is `t=v=3`.
  * For `(3,7)`: `5∣1+84p`, `D=5Q≡47 (84)`, and `f_1=1`, `f_21=5` give price 3. The `D/14` failure checks out.
  * For `(5,5)`: `N≡5 (16)`, so the tied mod-16 pairs are only `{3,7}` or `{11,15}`. `N≡2 (3)` gives a D that is 1 mod 3 and lands in 151 or 211 mod 240. `1+pXY=D(D′+100p)` and `3∣D′+100p`.
* §10 items 1–3:
  * ±1 mod 5 via (16);
  * the residues `{1,5}` and `{1,13}` from `15⁻¹=15`, `11⁻¹=3` mod 16;
  * `5²,11²,5·11 ≡ 9,9,7`, and `11·13≡15` (so one 11 and one 13 are allowed on the Q side);
  * the group `{±1 mod 16}×{1 mod 5 in (ℤ/25)×}` of order 10, with the forbidden `31Q⁻¹` in the order-5 subgroup, and every generator with a nontrivial C₅ part generating that subgroup;
  * the row-2 drop needs only `D∣1+100p` with `D≡31 (400)`, since `XY=4(R²+D)`.

  So 4+3+8=15 is correct. "Two classes mod 400" are `{1,351}`.
* §11 payments:
  * `k∣16p+1` ⟺ `k∣p+c`;
  * `b≡−2c`, `4A≡−1 (k)`, and `gcd(S,k)=1` because `k<p`;
  * the p-multiplicity counts.
* §11 realization:
  * `840∣8c_{B₀}` (so `p≡1 (840)`, a hard class);
  * `k_i ≡ −1` mod 2, 3, 5, 7, so d is a unit modulus;
  * `q` is coprime to c, so `(q,d)=1` and the mod-q and mod-d conditions are independent;
  * `m≡3 (100)` ⇒ `q≡7 (240)`;
  * `d_i≡−1 (20)` ⇒ `m/d_i≡−3 (20)`;
  * `log(cd) ≤ (0.69+o(1))·log log X + O(√log log X)`, polylogarithmic as required;
  * the main term is `X/(log X)^{O(1)}`.

  The new denominators do not fall in §5.3's additive windows: `uw=(p+5λ+1)/4` while `S=(p+k)/4` with `k=X^{o(1)}≪λ`. The new static labels are not old ones. So §11 does not conflict with §5.3.

**Not checked.**
* The EISEN positive-pair dictionary (odd winding ↔ ES return), WINDSEMI/TILT foundations, and §§1–7 beyond what R1's Opus A and B covered.
* §2's balanced-end deduction, which §§9–10 invoke for the "one break-free tape" extensions.
* ABL Thm 2.1 hypotheses beyond the modulus sizes and the unit and coprimality bookkeeping.
* The §5.3 counts.
* Priority. The cost-one exits (`D≡−1 mod t, v`) and the §11 payments are classical Mordell/★-type identities. The note claims no priority, which is correct.

## 2. Assessment of the sharpest claims

* **§8 price rule.** Correct and clean. The rule actually works for **every** `tv=M`. I replayed 1,760 valid constructions with `t∤L` or `v∤L`. The restriction `t,v∣L` is unnecessary, though harmless, because it only weakens a necessary condition. When `f_t≢f_v (4)`, (12) still gives a valid pair (2,312 instances), but of **even** winding. The proviso is about oddness, not validity, as the note implies.
* **§10 global five.** Correct as scoped: these are necessary conditions on an unbroken (or §2-balanced, single break-free) five at `p≡1 (120)`. They do not show that such a minimum exists or fails to exist. The ≤15 bound is genuine group arithmetic. It does not exclude prime or almost-prime N-factors, which the note says itself. A possible sharpening, not required: row 1 of §5.2 (`D≡71 mod 300`) could also be used in item 3.
* **§11 tied three and both exit types.** Correct. The headline "unboundedly many fresh labels paying Types I and II" is honestly scoped ("on §11's family", "not global minima", "construction of soluble primes"). It is a METHOD-CX: a refit of equal cost can move the paid static and additive windows to labels that no old rectangle contains. It says nothing about supply at an arbitrary p. The p-family is soluble trivially via `k₁∣16p+1`, so it does not bear on ES itself.

## 3. Required fixes (minor)

1. **§8 proof, "The representative −1 mod 4t gives a two-digit list ending in 2."** This is wrong. `D=4ts−1` gives the digits `(2s,2t)`, i.e. the powers `(s,t)`. Replayed for t = 3, 5, 7, 9. Write "two-digit list `(2s,2t)`".
2. **§11 proof, notation clash.** `B₀=⌊√(log log X)⌋` collides with §6's fixed exponent `B₀` in `H=⌊(log X)^{B₀}⌋`. Rename it, e.g. `n₀`, and say that `H=⌊log X⌋` is §6 with exponent 1.
3. **§11 proof, the factor 7 in `Z=7K_*∏d_i`.** It is unexplained. As far as I can see its only effect is `q≡4 (7)`, a unit class mod `7∣840∣d`, which the lift to a unit class already gives. Either justify it or drop it.
4. **§8, "§9 gives the same sharp slope … on §6's primes for R≡1 mod 5".** This needs `p≡1 (5)`, i.e. the hard classes 1, 121, 361 mod 840 only. Say so.
5. **§0 Label (R2).** Add the dependence on (5) and EXIT §6 (the oddness of h,k, and §2's slopes when invoked), and on §5.2's (12) construction (EISEN §9) for every R2 refit.
6. **§0 Triage (R2).** "Structural reductions" is not a triage class. Suggested: R2 = **BARRIER-SCOPED** (§§8–10: necessary conditions on unbroken odd minima) plus **METHOD-CX** (§11). That is at most one merged FRONTIER §6 line, no STATUS entry, `STATUS delta: none` (agreed).
7. **§0 Review (R2).** Record this review (Opus D, coverage as in §1 above). Note that it covers §§8–11 only, not the R2 F1–F4 table edits beyond reading them. Those read correctly.

Optional: note in §8 that the rule holds for every `tv=M` (fix-free), and that a parity mismatch gives a valid even-winding pair.

## 4. Falsifier and scope screen

* F1–F4 R2 additions: accurate.
* §§8–11 use specific divisors of `1+4Mp`. They make no claim at every nonsquare, involve no numerator eight, and rely on no unit-label-only premise.
* No uniform supply or ES claim. No conditional result is hidden. Labels are PROVED rel. the cited notes, which is appropriate given the replays above.
