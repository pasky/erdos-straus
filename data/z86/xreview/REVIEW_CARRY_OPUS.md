# Hostile cross-lab review (Opus) — z86 CARRY

* **Assigned commit:** `a1c2bd49c` ("z86 CARRY: lift reciprocal anchors jointly and test simultaneous square digits"),
  audited in checkout `side-agent/z86-rcarry` (HEAD `23dabbb48` contains it; `notes/z86/CARRY.md`,
  `scripts/z86_carry.py`, `scripts/z86_carry_lift.py` are byte-identical to `a1c2bd49c`). Prior R1 commit `aa0387440`
  was read via the diff only.
* **Dependencies checked:** `notes/z84/SUMPROD_EXPAND.md` Lemmas 1–2 (opposite-divisor test; statement matches §1's
  I/II split); FHRSS arXiv:2504.20289v1 Thm 1.1(2) (`sources/sieve/2504.20289.txt` p.1, hypotheses re-checked
  below); `notes/z84/GEOM_LATTICE.md` Thm 1 (I.b) (priority for §5). **Not checked:** `Z68_U7O.md` §4, `Z68_U7F.md`
  Lemma 1, `notes/z85/FACTORS.md` §2 (only as cited for F1, and F1 was re-derived independently),
  `notes/z84/NONCRT_POINTWISE.md` (the primitive-norm argument was re-derived instead). The cited "z86 WILD" note is
  **not in this commit's tree nor in `side-agent/es-director`** (only on `side-agent/z86-wild`, `0be072590`): the WILD
  §1/§2/§4 comparisons in §§5, 7 were not checked.
* **Verdict in one line:** §§1, 2, 5–7 and the Type I half of §3 survive (one unsupported constant, harmless); **the
  Type II half of §3 is FALSE as stated — explicit counterexample below.** Only scoped promotion of the surviving
  parts after the fix. No ES proof/disproof is claimed or implied; no ALERT condition.

## 1. Replays (independent coverage)

| what | how | result |
|---|---|---|
| `scripts/z86_carry.py` | as in note, `ulimit -v 1e6` | exit 0; anchors at the four adversaries; 266401: counts [77, 62], min H 1941 (I) / 2959 (II) exactly as §4 |
| `scripts/z86_carry_lift.py` | `main()` | exit 0; every number quoted in §§5–7 (least rows, the two lift rows, trap cycle 19→…→54→47, blind covers and M-caps 228/148/319/3879, restricted covers {1} at 266401, panels 6/14, 28/38, 10/12, 132/285, odd-square controls empty) matches the note |
| §3 Type II bound | **own** search `/tmp`-scripts (code in §3 below), sympy `isprime` + trial division | **counterexample** |
| §3 algebra, no primality | own parametric stress tests over II (w≤12,u<160,m<40,k<400) and I (v<25,w<60,d<400) with B∈{1,3}/A∈{1,3} anchors | I: max p/H² ≈ 17 (B≤3), 16 (A≤3); max(|g|,|L|)/H ≈ 0.82 with L≠0. II: max p/H³ ≈ 3.3 **except** the family (B,w,m)=(3,2,1), where p/H³ is unbounded |

Both lane scripts are same-lane engines; my replays of §3 are an independent engine for the bound only (not for the
FHRSS population or the §7 covers, which I replayed only by running the lane script).

## 2. Section-by-section audit

**§1 (PASS).** 7-mod-8 shortcut, "all divisors 1 or 3 mod 8" (uses 3 | p+2), I/II reduction, j ≡ 3 (mod 4) in I,
j = m/u with (m,u)=1 and d | (h+1)² in II, and all identities (1) were re-derived: v | r uses (h,v)=1, which holds in I
because (d,v)=1; g ≠ 0 since k ≠ A; L = rB−sk = rb−sA; d = 2v+gL; g(jL+s) = v(B+1−2j). L ≠ 0 and B+1 ≠ 2j (I) are
correct. Also useful (implicit in the note): d(jL+s) = vR with R = (B+1)L+2s.

**§2 (PASS, rel. FHRSS).** Both enumeration branches re-derived: d | 2v−g(r+sA) with nonzero constant (else
g(r/v)j = 1, impossible as j ≥ 3) and d | (B+1)L+2s with nonzero constant (else j=(B+1)/2). Count ≪ H²X^{3/4+ε}
correct. FHRSS hypotheses checked against the source text: f = x²+8y² primitive, D = −32 non-square, a = 1 coprime to
2D; shift A = −2, multiplier 3, gcd = 1, 2 | AB; m = 805, gcd(m, 2DB = 192) = 1; l ≡ 1 (35), −1 (23) with gcd(l,m) =
gcd(l+2,m) = 1. Primitive representation ⇒ every prime of U²+8V² is 1 or 3 mod 8; U odd ⇔ p ≡ 1 (24); p ≡ 1 (840) is
Mordell-hard; p ≡ −1 (23) gives k = 23, d = v = 1. "Every k ≡ 7 mod 8 I pair is moving" correct. Preprint status is
labelled. Minor: the theorem uses the lower bound ≫X/log^{3/2}X only; fine.

**§3, Type I (PASS with a required wording fix).**
* Preliminaries correct: all four auxiliary primes force p ≡ 1 (24); k = 3 fails (all divisors of px are 1 mod 3);
  k = A impossible (residues 1, −1/2, −2, 1 mod p+2; the only vanishing sum −5/2 needs q = 5); k ≥ 7; b = B excluded.
* *B ≤ 3:* the sentence "It follows that |g|,|L| ≤ 8H in I … by (1)" is **not derived** in the note. A correct
  derivation: g(jL+s) = v(B+1−2j) with 0 < 2j−(B+1) < 2j gives |L| < 2v + s/j ≤ 7H/3; d | R gives
  d ≤ 4|L|+2s < 34H/3; |g| ≤ |d−2v| ≤ 34H/3. Then k ≤ 3H+|L|, A ≤ k+|g|H, p ≤ 3A ≤ 50H². So the **conclusion
  p ≤ 1000H² stands**; the stated constant 8H is unproved (my stress test never exceeded 0.82H, so it is probably true,
  but replace it by the derivation above or by 12H).
* *A ≤ 3:* verified. Trivial slip: |g| ≥ v(p−1)/(6H), not vp/(6H) (B−b ≥ (p−1)/6); the rest (|L| ≤ H for p > 100,
  b ≤ 4H, |g| ≤ 4vH, p ≤ 24H²+1) holds.

**§3, Type II, A ≤ 3 anchors (PASS).** Verified line by line: C = 0 ⇒ m = 1, c = A, killed by (p+1)/2 resp. (p+3)/4
prime; mt = u+C; g(As+r) = WuC+2 (this is the identity behind "WDE ≤ 2|g(As+r)|"); h = B impossible; |g| | WD²−2 via
u ≡ −C (mod g); |g| ≤ t ≤ 2E/m; E ≤ 8DH; WDm ≤ 16H; p ≤ 896H³.

**§3, Type II, B ≤ 3 anchors — FAIL (refuted).** The step "d divides the square of the nonzero right side of (2) …
It follows that |g|,|L| ≤ 36H² in II" is false. In II one has R = 4wu(mL+su), so d = 4wu² | R² carries essentially no
information. Explicit certificate (`/tmp/rc/cx_replay.py`, reproduced here):

```
u, c, w, m = 632954, 5, 2, 1;  p = u(8c−1) − c = 24685201      (p ≡ 121 mod 840)
p, q=(p+2)/3=8228401, (p+1)/2=12342601, (2p+1)/3=16456801, (p+3)/4=6171301   all prime (sympy + trial division)
x = wuc = 6329540, k = u+c = 632959 = 4x−p,  k | u+c (m=1),  (u,c)=1,  p/4 < x ≤ 3p/4
4/p = 1/6329540 + 1/31249193427508 + 1/246852010            (exact Fraction check)
b = h = 4wum−1 = 5063631,  d = 4wu² ,  kb = p+d
anchor (A,B) = (q,3):  (k−A)/(B−b) = −7595442/−5063628 = 3/2,   H = 3,   1000H³ = 27000 < p
```

Here g = −(4u−2), L = −(2u+1): both unbounded while H = 3. Five more §3-admissible primes in the same line (c = 5):
25078321, 29435401, 37255681, 37297801, 39254041, all with H = 3. So "all successes … p ≤ 1000H³ in II at every
ordered factorization" is false for infinitely-looking many §3 inputs, and the §0 Result's "≫p^{1/3} (II) from
**every** p+2 pair" is false for the §3 class. (Finitely many examples is all that is certified; I did not find one
in the Dickson-refined subclass p ≡ 1 mod 16, −4 mod 47 with u < 4·10⁶, c ≤ 20 — not searched further.)

*Root cause and a repair route (NOT reviewed, for the lane).* In II, G = |g| divides d−2, b−B, hence
Δ = u(B+1)−2m (≠ 0 exactly when R ≠ 0) and Φ = 8wm²−(B+1)². Φ = 0 iff (B,w,m) = (3,2,1), and that family is exactly
**8p+1 = (8u−1)(8c−1)** (k = u+c, x = 2uc) — the counterexample above. With Φ ≠ 0 my sketch gives
p = O(H³): case u ≤ m uses G ≤ 6m ⇒ Wu ≤ 6H+4 and G ≤ d−2; case u > m uses G ≤ 6u ⇒ Wm ≤ 6H+4, G ≤ |Φ|, hence
u/m ≤ 6H+1, |L| = O(H²), k = O(H²), A ≤ k+GH = O(H³). The stress test agrees (p/H³ ≤ 3.3 off the family). A natural
extra hypothesis killing Φ = 0 is **(8p+1)/9 prime** (note 9 | 8p+1 is forced: the other forms force t ≡ 0 mod 3 in
p = 840t+1; all divisors of 9P, P ≡ 1 mod 16, are 1 or 3 mod 8). With p = 2520t′+1 the six forms are all 1 at t′ = 0,
so Dickson admissibility survives, also with the mod-16/mod-47 refinement. This repair needs its own write-up and
review; alternatively restrict the II claim to the anchors A ∈ {1,3}.

**§3 Dickson clause.** For I: admissibility (five forms 1 at t = 0; mod 2 odd under p ≡ 1 (16); units mod 47 under
p ≡ −4) and the payment-4 hit at k = 47 (I with d = 4, v = 1, 4 | x) are correct. For II it currently conditions a
false statement.

**§4 (PASS).** Replayed exactly; the per-input assertion `H**(2+i)*1000 >= p` at 266401 is correct but a single
input cannot detect the refuted family (it needs p ≡ −c mod 8c−1).

**§5 (PASS; not new).** Re-derived: S = bR−C, aS = R+pC, the shift rules, equivalence of the four tests
(g = gcd(R,S) = gcd(R,C) = gcd(S,C), (b,C) = 1), N = Mg, decoded triple and positivity, the converse from an
arbitrary Type I solution (E | Xy since p ∤ E; b, D integral; M = gcd(X,Y) gives the congruences), the T v²/Tvw
normal form, symmetry Y′ = Y under X ↔ y, prime-seed statement, min(X,y) ≤ 2p/3. This is the Elsholtz–Tao Type I
parametrization = `notes/z84/GEOM_LATTICE.md` Thm 1 (I.b) with (e,b,m) = (T,v,a) — the note says "symmetric
normalization, not a new equivalence"; I suggest citing GEOM_LATTICE Thm 1 (I.b) explicitly.

**One-step carry (PASS).** (Md/a) = χ_p(Md) via a ≡ 3 (4), a ≡ −p (ℓ), and a ≡ 7 (8) when 2 | M (uses p ≡ 1 mod 8);
(D/a) = (−1/a) = −1; (C,a) = 1; e = 2 ⇒ a ≡ 7 (8) ⇒ R even; e = 3 ⇒ a ≡ 2 (3) ⇒ 3 | R. "C ≤ 3 pays at negative M"
correct; 9601 sharpness and 2031121 example replayed.

**§6 (PASS).** All rows replayed; the "every multiple below p misses" checks are least-residue only, as stated.

**§7 (PASS; criterion elementary).** C | MR² ⇔ rad(e) | R ⇔ p ≡ −a (mod rad e) (uses e | L², L squarefree, (e,M) = 1).
The union-cover logic is valid and correctly scoped (it only shows ES at inputs already covered; no emptiness claim
at arbitrary p). Sign law (z/ℓ) = −χ_p(Md) and "M ≥ least nonresidue when all hidden signs are positive" correct.
Completeness statement correct (L-free part of D is M·d with d | M by D | N²). The script's factor-pair scan is
complete (both residue classes up to √n, cofactor class follows from ab ≡ 1); CRT representatives are decoded by
exact integer identity. F1 (odd squares: (D/a) = +1 forced, contradiction) re-derived.

**Falsifier table.** F1–F4 claims replayed through the lane script; wording is properly scoped. The F4 line "Neither
type is restricted to (★) … examples, not a threshold extrapolation" is fine, but §3's II universality was exactly
such an untested extrapolation.

## 3. Required fixes / optional changes

Required:
1. **Withdraw §3's Type II bound at the anchors B ≤ 3** (i.e. (q,3), (3q,1)), citing the certificate above; keep it
   for A ∈ {1,3}, or add a hypothesis such as (8p+1)/9 prime with a full proof (then re-review). Update §0 Result
   and Label accordingly ("≫p^{1/3} (II)" must not say "every p+2 pair" for the §3 class); the Dickson clause then
   covers I (and II only after repair).
2. Replace "|g|,|L| ≤ 8H in I … by (1)" by an actual derivation (e.g. |L| < 7H/3, |g| ≤ 34H/3 ⇒ p ≤ 50H²).

Optional: fix |g| ≥ v(p−1)/(6H); cite GEOM_LATTICE Thm 1 (I.b) / Elsholtz–Tao for §5; mark the WILD pointers as
"unmerged sibling lane"; add the counterexample to the falsifier table as a scope warning for per-input height
claims.

## 4. Promotion verdict

* §2 (Type I, almost-all with FHRSS population): PROVED rel. FHRSS preprint — OK for a FRONTIER §6 one-liner
  (BARRIER-SCOPED), as the note proposes.
* §3 Type I per input + Dickson: PROVED / CONDITIONAL after fix 2 — OK, same line.
* §3 Type II: **REFUTED** for B ≤ 3 anchors; PROVED only for A ≤ 3. Do not promote the II statement until fixed.
* §§5–7: correct but essentially reorganisations of the known Type I parametrization plus finite covers (NULL/DATA +
  METHOD); no STATUS change. STATUS delta "none" is right.
* Nothing in master files quotes CARRY (checked `side-agent/es-director` README/STATUS/WAVES/FRONTIER/paper/OPERATIONS),
  so no immediate master correction is due; the lane should fix the note before export.

## 5. Not checked
WILD comparisons; `Z68_U7O/U7F`, `FACTORS` §2, `NONCRT_POINTWISE` texts; the §7 panels beyond rerunning the lane
script (no second engine); the repair sketch in §2 above is a sketch, not a proof; broader literature priority.
