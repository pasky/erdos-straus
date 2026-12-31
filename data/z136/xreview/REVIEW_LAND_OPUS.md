# Hostile cross-lab review: z136 LAND (`80bca9861:notes/z136/LAND.md`)

Reviewer: Claude Opus (side agent z136-rland). Author: Astra lane. Object: `git show 80bca9861:notes/z136/LAND.md`
(197 lines). The diff `fe0055107..80bca9861` holds **no** LAND scripts or data. Interface: CARRY at pin `fb77b64b8`.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and scope. I found no mathematical error in §§1–5. Label PROVED
(rel. the listed inputs) is justified, as are Triage BARRIER-SCOPED and STATUS delta none. Nothing here is a CLAIMED proof
of ES.

## 1. What I checked line by line

**Exit (1) and the low-c exits.** I re-derived `4/p−1/(mH)−1/(pH)=c/(pmb)` from `p+ac=nm` and `H=ab`. I checked criterion
(3) in both directions: the denominators `(pH+E)/n` and `pH(E+pH)/(nE)` sum correctly, integrality holds via
`16H²≡1`, `(E,n)=1`, and `uv|H` iff `Hρ,H/ρ∈ℤ` for coprime u,v. The three ratios `ac/(4H)^j`, j=0,1,2, give exactly the
three tests in (1). Upward switches give `E>H²`, so they cannot pay. On the marks:
* `(r/n)=1` for every prime r dividing H: by reciprocity with `n≡3 (4)`, and for r=2 because `n≡7 (8)`.
* `(ac/n)=(−p/n)=−(n/p)=1`, so `(c/n)=1`.
* c=2: `n≡7 (8)` forces 2|H. c=3: `(3/n)=−(n/3)` forces 3|H and `n≡−1 (12)`.
* The parity remark for c=2 holds: a odd uses 2|b, a even uses the middle test.
* 409 example: `409+9=11·38`, `(11/409)=−1`, and no E in {1,3,9} has `4E≡9 mod 11`. Replayed: no price-1 split at `p·3`.

**Side guard (§1).** `n/λ | 4Ti²+J` comes from multiplying `n/λ | i+j` by 4Ti and using `4JH≡J`. With T≥1,
`Ti²≤(JH/j)²`, and the dividend is at most `C²(1+1/n)²+C<5C²`. Correct.

**§2 construction.**
* ℓ≥11 on the six Mordell classes.
* Parity choice, against the characters χ₄ and (·/5): with `c≡12b−d (16b)` and `c≡−4bp (d)`, I get `χ₄(c)=−1` and
  `(c/5)=(−1)^t`. The parity rule then puts c/ℓ in `{z: χ₄(z)=(z/5)}`.
* Subgroup claim `⟨3,7⟩ = that index-2 subgroup` mod `2^{4+t}5^k`. I re-derived it from three facts: projection onto
  the 2-part, a kernel that contains the 1-mod-5 part via `3^{2^{e−2}}`, and a kernel element ≡−1 mod 5 from `7²·3^{4j}`.
* Avoidance of 3, 7 and ℓ: mod 3, `b≡d`; mod 7, the even case gives a square against `−d≡5`, a nonsquare; mod ℓ, ratios
  of 4 or 16 between the b's lose at most one choice.
* `r|c, r|a ⇒ r|4bp+d`, which gives `(c,H)=1`.
* `nd=4bp+c` and `p+ac=nm` both re-derived. `4|a`, `(n/p)=(c/p)=−1`, `n<p`.
* All-splits list: `n|λ(4bu−cv)`. The two multiplications reduce to `bJ=cTv² ⇒ ρ=ac` and `16bTu²=cJ ⇒ ρ=c/(16bH)`.
  Dividends are `O(cZ²)` and `O(c²Z²)`, both `≤p^.888=o(n)`. Prices c, c, 16bc check out.
* The direct-slot identity `4/p−1/x = 1/(pH)+c/(pHd)` holds.
* The s² variant: `c′²Z²≤p^.968`, and coprimality transfers.
* The Burgess+Vinogradov step: `log(.251/.154)=0.4885<1/2`. OK.

**§3 rigidity (6).**
* (7) and (8) are symbolically verified (sympy): the definition of W, `nD=16ef−K²`, `K²ef=DW+r²`, `r=Buz`, `BT=4KUV`, and
  `v(BuR−K²V)=Kz(Bu²−V)`.
* By hand: U and V are positive integers (coordinate differences divided by n); `e,f|r²`; D>0 (only needs n>K²); r<0 is
  impossible by `n<16r⁴<K⁸`; r=0 and D=0 give the ratios 4H and (4H)².
* `f|Ku²U²` (via `Bvz≡−KU mod f` and `f|Bu²U`), which gives `H<K⁴v³/64`.
* Case `BuR<2K²V`: `Bz<K⁴/2`, so `H<K⁸u³/4`.
* Case `u≤2R²`: `z<K²u/4≤K²R²/2` (this step uses V≥1 and is not stated in the note), so `H≤K⁷u³/2`.
* Case `u>2R²`: `u|4KVT+R²` (from `KT≡Rz`, `4Vz≡−R` mod u), so `H≤2K⁸u³`.
* Reciprocation `(1/ρ′,1/ρ)` swaps e and f. 3.2 uses only (7), `e,f|W` and `xy|KH`, so the bounds in x and y follow. Sound.
* Necessity of (1) at `H>2c⁸`: the donor has v=1 and K≤c, `n>8c⁸−1` meets both the `5C²` and `K⁸` hypotheses, and
  relatives with j<0 cannot pay. Correct.

**§4 count (9).**
* `KH/5≤W≤K²H`, and `m=UV≤K²W/(4r)≪K⁴N^{1/3}`.
* The Pell identity is verified symbolically: it equals `−4L·(W²+mnW−mK²H²)`.
* Ideal and unit counting: polynomially bounded embeddings, a nonzero norm, a fundamental unit ≥ the golden ratio. OK.
* `P₀∈ℤ`. `D | K²(16P₀−K⁶)` holds via `16r⁴≡K²P₀`, then `16K²P₀≡256r⁴≡K⁸`. It is correct, but the note's one-line
  justification skips this step.
* `|j|≪K³N^{1/3}+K⁸`, which is sharper than the stated `K⁶N^{1/3}`. `P₀|(K²(K⁶+j))⁴` comes from `256j⁴r⁴≡0`, with
  `K⁶+j>0`.
* j=0: `n=(s⁴−1)/(s+1)=s³−s²+s−1`, s integral by monicity.
* Summing over `K≤C²` gives `C¹⁴`.

**Sharpness (end of §4).**
* Hand-checked: `n=s³−s−1`, `(n,840s)=1` (n≡−1 mod 105), `n≡7 (8)`, `(n/p)=(−2/n)=−1`, `4ts⁴≡1`, both J=2 with λ=1, the
  ratio lies strictly inside (1,4H), and price one is excluded by parity of the residues s² and ts² below n.
* Replayed at t=105: both residues ≡−2s², J=2, mark −1, no E|H² pays, and the slack in (6) is `4.9·10⁻⁴`.

**§5.**
* At most three related splits.
* The price-two parity: `(p/n)=−(2/n)^{h+1}=−(2/n)`, so a mark forces h≥1, and the exponent gap 2h+2 is neither h+2 nor
  2h+4.
* ★ identity `qB−1=p`. Mark ⇒ n>T.
* Deletion arithmetic: `C¹⁴N^{1/3}≤N^{.42}`; per entry `≪ΔN^{−.97}`; the dyad sum is `ΔT^{−.55}=o(Δ/log T)`.
* For H≥p: `l≪K²`, `e|K²(l+Kp)²`, `H≪K⁶p²`, so `H≤P^{2.2}`. The tail is `≪P^{.924}=o(P/log P)`.
* Only sketch level checked: the Brun–Titchmarsh class-compatibility bookkeeping (factor `2^{ω(n)}`) and the
  Bonferroni lower bound `≫Δ/log T` for "some q in (T,2T]". Both are standard and look right.

## 2. Independent replays (scratch `mktemp -d` → `/tmp/landrev.w9cS`, sympy via uv, ulimit ≤3 GB, each <2 min, one process)

| check | result |
|---|---|
| sympy: (7), (8), the Pell identity | all residuals 0 |
| 409 slot, price ≤1 | none; mark −1 |
| 400 random (p≡1 mod 8 in [10³,10⁶], H<3000, C≤6), full split enumeration | side guard never fails; no unrelated pair with n>K⁸ arises at random p |
| collision search over residues of ρ mod n, λ=1, J≤2, 65≤H<6000 | 14 unrelated pairs with n>K⁸; (6) never violated (max `H/(2K⁸min³)=0.125`); integer identities, `e,f|W` and r>0 hold for all; the only marked price-2 unrelated pairs are H=546 (t=3) and H=2310 (t=5) of the sharpness family |
| the same with J≤3, 150 sampled H in [4.3·10⁵,10⁶] | no collisions (expected) |
| §2 construction at three Mordell-class primes near 10²⁴ | all identities hold; at ℓ=19, prices `(c,c,16c)`, c=2.18·10¹¹. At ℓ=11 and ℓ=13 the **least** admissible c is 8.4·10²⁷ and 3.8·10⁴⁵, so `n<p` fails there |

## 3. Critique and required fixes

1. **§0 / §2: the implied constant in `c≪ℓ` is astronomical** (replay above). The least `c/ℓ` in `⟨3,7⟩` hitting the class
   mod `16bd≤1.6·10⁶` can be about 10²⁷ to 10⁴⁵. That pushes the onset of §2 to roughly p ≳ 10²⁰⁰ or beyond. "Price ≍ℓ"
   is asymptotically true but numerically misleading. Fix: add one sentence giving the scale of the constant (or use a
   larger generating set of small primes to shrink it), and keep "no effective onset".
2. **§0 "hard prime" is undefined.** Write "prime in the six Mordell classes mod 840" (as §2 does).
3. **★ is undefined in the note** (§4 sharpness, §5). Point to `FRONTIER.md` §2.1. Say that ★ primes are already ES-soluble,
   so §5 is a method barrier on soluble primes. §0's "selected soluble primes" implies this but does not explain it.
4. **Interface scope with CARRY.** The necessity half of (1) needs `H>2c⁸`. CARRY's descent steps have `H≤n^{1.01}` and
   `c≍n/Δ`, i.e. `H≪c^{1.01}`, which is disjoint. Say explicitly that (1)'s necessity does not constrain CARRY's own steps
   (CARRY §2 covers that regime). Also, the link `CARRY.md` does not resolve in the tree of `80bca9861`: fb77b64b8 is not
   an ancestor. The pin is given, and the link resolves after a rebase on main. Check this at merge.
5. **§4: define "entry/possible collision"** formally. It is a tuple (H,K,e,f) from two reduced stripped ratios with
   `uv,xy|KH`, `K≤C²`, the congruence `e≡e′ (mod n)` (so the (7) integrality holds), and r>0. Make clear that (9) counts
   these tuples, not pairs (p,slot).
6. **Two micro-gaps to spell out** (both correct as I re-derived them):
   * §3.2: "use `z≤K²R²/2`" comes from `4z≤4Vz<K²u≤2K²R²`.
   * §4: divisibility of j comes from `16r⁴≡K²P₀ (mod D)` before raising to the fourth power. The current one-line
     justification does not show it directly.
7. Optional: in §4 the bound on |j| can be stated as `K³N^{1/3}+K⁸`. The note may also want to say that the sharpness
   family already shows up at t=3 and t=5 (H=546, 2310) without the 105 condition, which is needed only for p≡1 mod 840.

Triage: agree **BARRIER-SCOPED** (static same-slot mixing; merge with the SMALL and CRUX line in FRONTIER §6). STATUS delta
none. No ES conclusion.

## 4. What I did not check
* SMALL §2's "three positions" comparison.
* The fixed-progression PNT and Brun–Titchmarsh constants beyond the sketch.
* The Burgess exponent beyond the standard `1/4+ε` input.
* λ>1 collisions in the numerical stress test (only λ=1 was enumerated).
* A full split enumeration proving minimum = c at any actual p. This is not feasible, because the onset is astronomically
  large (fix 1).
* BILATERAL.md and the z135 review files in the same diff (out of scope).
