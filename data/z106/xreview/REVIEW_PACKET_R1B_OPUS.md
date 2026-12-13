# Hostile cross-lab review (Opus), supplement R1b: `notes/z106/PACKET.md` §§3–8 + `scripts/z106_packet.py`

Assigned range: `54485b049..daeecb3ca`, i.e. `b7b7d168e` (F1 correction) and `daeecb3ca` (§§5–8). I read both via
`git diff` and `git show`. Reviewer: Claude Opus, 2026-12-14. The earlier report is `REVIEW_PACKET_OPUS.md`
(`d120ebec3`).

Dependencies:
* the R1 inputs: Lean-checked Dirichlet GRH (unrefereed), Weil–Estermann, Mertens, the linear sieve and Shiu;
* `notes/z102/RECORD.md` §5, the exact Type I/II slot criteria;
* the §1 identity of this note.

**Verdict: ACCEPT.**
* **F1 is fixed correctly.**
* **§6 Lemma, §7 Theorem and the §8 bound (4) and slot count hold as stated.** I checked every exponent.
* **The finite tables replay exactly.**
* **Changes needed.** No required changes; only optional clarifications (O1–O3).
* **No ES claim**, so no CLAIMED.
* **Triage.** BARRIER-SCOPED and `STATUS delta: none` are appropriate.

## 1. F1 correction (`b7b7d168e`)

* **Filter.** The script now uses `(p+k)%(4D)==0`, `y%(4D²)==D`, matching §2/§3.
* **§3 table.** Every entry equals my earlier `%16` rerun (1129: 2/0/0; 2521: 0; 29761: 31/1/0; 3361: 2; 5569: 3;
  9601: 7; 83449: 92/0; 102001: 92/2). 409 and 577 are now marked non-hard.
* **Text.** The pivot text now cites 9601 (5 signed, 0 exits), 3361/5569 (no signed rows) and 29761 (15/3). All of
  these agree with the replay.
* **Optional points from R1.** Both are taken up: "at most once" in the sieve text, and the G11_OMEGA2 pointer.

## 2. Proofs checked

**§5 (higher lifts vs same-y moves).**
* **Lifts beyond p.** For `j=4X−p` a II exit needs `j≤u+v≤X+1`, so `j≤(p+4)/3`. Lifts beyond p are therefore
  unnecessary. ✓
* **Denominators.** `1/X + ju/(pX(u+v)) + jv/(pX(u+v)) = 4/p`, and all three are integral given `uv|X`, `j|u+v`. ✓
* **Restriction in (3).** `k′<p ⇔ x′>y`, since `k′=p` is impossible. ✓

**§6 Lemma (actual unpaid primes in [R,2R]).**
* **Exponents.**
  * `z=p^{.09595}<R=p^{.096}` holds, but only barely.
  * `L=p^{.29165}`.
  * The Estermann error sum is `p^{.5}L^{1.5}=p^{.937475}`, against `N≫p^{.94−o(1)}`, since `A≤1.03p^{.01}` and
    `D=p^{o(1)}`.
* **Sieve parameter.** `s≥(.29165−.096)/.09595=2.039>2`, so `f(s)>0` and this is a fixed constant. ✓
* **"All but o(R/log p)" primes.** Each modulus `mℓ` is used once, since ℓ is the only prime ≥z. So the number of ℓ
  with `R_ℓ≥½·main` is `≤p^{.9375}·R log p/N=R·p^{−.0025+o(1)}`. ✓
* **Discards.**
  * Repeated large factors cost `p^{.854+o(1)}`.
  * Deficient sign matrices cost `D³2^{−r/2}polylog·N=o(N/log^C p)`, because `exp(−.014√log p)` beats every
    power of log p.
  * The "at most ten times" multiplicity holds since `log H₀/log R<10`. ✓
* **Ω(t)≤9 and properness.** `Ω(t)≤9` follows from `log t/log z<9.9`. ℓ is a proper factor since `ℓ≤2R≪t`. ✓
* **Unpaid orientation.** The `2^r` products of chosen members are distinct and `≤1.02Q^r=p^{o(1)}<ℓ`. K is a unit at
  ℓ, so at most one orientation pays ℓ. With `2^{r−9}≥2` good choices, an unpaid one exists. ✓

**§7 Theorem (two exact removals on a new row).**
* **Choice of m.** `b=1+4Dℓ₁m` is never `≡1 mod ℓ₂`, since `m<ℓ₂`. So only the residues 0 and −1 are bad, and one
  of the three values of m works. The note's "neither 0 nor ±1" holds a fortiori. ✓
* **Coprimality.** `gcd(Q,4E)=1`. ✓
* **Congruences.** `c²,b²≡1 mod 4D`, so every `k_i≡−p mod 4D`. ✓
* **Payment pattern.** `1<c²<ℓ_j` and `b≢±1 (ℓ₂)` give exactly the stated pattern. ✓
* **Exponents.**
  * `E=p^{.192+o(1)}`.
  * `p^{.384}≪Q≤p^{.399+o(1)}`, because `K≤8Ep^{.015}`, `b²≤p^{.192+o(1)}` and `c²=p^{o(1)}`.
  * The main term is `(H/E)/φ(4DQ)≥p^{.8079−.399−o(1)}=p^{.4089−o(1)}`, against a GRH error of `p^{.40395+o(1)}`.
    This leaves at least `p^{.408}` primes u. ✓
* **Unbalanced rows.** `x_i>p` because `y>Q`. The §1 identity gives positive integral denominators for any x>0, so
  unbalanced rows are legitimate. ✓
* **Signs.**
  * `χ(x_iy)=χ(K)χ(E)χ(u)=−1` by the request on u.
  * The square multipliers keep `(k_i/ℓ_j)=(−p/ℓ_j)`.
  * The §2 product identity then gives the test at u. It applies because `t=Lu≡1 mod 4D`, `k_i≡7 (8)` and `p≡1 (8)`. ✓

**§8.**
* **Bound (4).**
  * For `x≥y`, `d≪p/H` and the determinant factorization apply. ✓
  * For `x<y`, multiplying by p and using `py≡−1 (Q)` gives `Q|x(p²+4d)`. I verified this.
  * The two estimates `T/m` and `1+pm/(TQ)` and the inequality `min(a,1+b)≤1+√(ab)` are correct. Summing over
    `p^{o(1)}` choices of m and dyadic T gives `p^{o(1)}(1+p/H+√(p/Q))`.
  * For `Q≥p^{.384}` this is `≤p^{.308+o(1)}`. ✓
* **Slot count for the last prime u.** The exit test `j|4s+p^b` agrees with z102 §5: `r≡−X` (II) or `r≡−pX` (I) mod
  j, multiplied by 4, with j odd.
  * The substitution `(4v)^a(4s₀u^a+p^b)≡4s₀p^a+p^b(4v)^a mod j` is a correct necessary condition.
  * `v<(p/2)/(H/E)=p^{.1921+o(1)}<u`.
  * In total this gives `≤p^{.1921+o(1)}` primes u. ✓
* **Residual (5) and the charge release.**
  * `gcd(K,C)=1` and K is odd, so multiplying by 4d is reversible. ✓
  * Exactly one d fits because `d≪p^{.0001}<K`. ✓
  * Counting K via `K|p²+4d` gives `p^{.0001+o(1)}` values. ✓
  * With charge n: `4dxy=p(x+y)+n` follows from `Kx=py+n` and `4dy=p+K`, and `n|d` makes `pdxy/n` integral.
  * The correspondence `s|C² ↔ (d=gcd(C,s), n=s/d)` gives `n|d`, which I checked prime by prime. ✓

## 3. Replays (all well under 60 s)

* **Assigned script at `daeecb3ca`.** It runs in 2.0 s and reproduces the §3 table, the §4 pivot figures, every cell
  of the §5 table, and both §8 I-lift lists: 29761 has none; 66529 has `(191,44480)` and `(6551,812)` at ℓ=5, both
  with `s∤C²`.
* **Independent sympy engine** (`/tmp`, not committed).
  * **§5 table.** At (29761,2), (29761,4) and (66529,6) the counts of rows, primes, distinct lifts, II-hit lifts,
    unpaid places and all (3) moves match exactly: 8/15/2151/5/12/2, 1/2/70/0/2/0 and 1/2/556/0/2/0.
  * Not covered: the "retained moves" column, and 83449/102001 on this engine.
* **Toy instance of the §7 algebra.** Setting: hard `p>10¹²` (≡121 mod 840), D=2, primes ℓ₁≈10³ and ℓ₂≈5·10³, one
  lift K, five prime u from the stated congruences. All of these hold for every i:
  * all three `k_i|py+1`;
  * `x_i>p`;
  * `4D|p+k_i`;
  * `χ(x_iy)=−1`;
  * separate signs at ℓ₁, ℓ₂ and u;
  * the payment pattern "exactly the first i primes".

  This instance does not test the scales.

## 4. Optional clarifications

* **O1 (assessment).** The §7 proof uses nothing about ℓ₁, ℓ₂ beyond being primes in `[R,2R]`: it needs
  `ℓ_j>(1+4D)²`, `ℓ₂>3` and the size bound. Their §6 provenance ("actual unpaid primes of balanced rows") is therefore
  interpretive, not load-bearing. Saying so would stop a reader from believing that §6 feeds the analytic estimate.
* **O2.** In §8 the retained-row count should also subtract the `p^{.1921+o(1)}` primes u with a successful slot. This
  is absorbed by `p^{.308+o(1)}`; the conclusion is unchanged.
* **O3.** The implication in §8 is conditional on "no II exits at the old primes". The note says so explicitly. Keep
  that hypothesis visible in any WAVES/FRONTIER line.

## 5. Scope and promotion

* **Scope.**
  * The R1b result, the "not on arbitrary initial y" caveat and the "implication under stated misses" caveat are
    accurate.
  * Nothing forces the final divisibility `d|C, 4d≡−p² mod K`. The note says this, and (4) correctly blocks inferring
    it for every common row.
* **Promotion.** A merged FRONTIER §6 line is warranted, with the same root cause as z102 §§18–21: an unsampled final
  label on an equally large new modulus. STATUS is unchanged.

## 6. Not checked

* The z80 `ES_JUGULAR` §11 exit definitions, beyond their agreement with z102 §5.
* Sharp sieve and Shiu constants.
* The Lean status of GRH.
* The "retained moves" column and the 83449/102001 §5 rows on the independent engine; only the assigned script was
  run there.
* The asymptotic scales of §7 numerically: the toy test checks the algebra only.
