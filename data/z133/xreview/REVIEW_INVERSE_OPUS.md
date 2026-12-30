# Hostile cross-lab review — z133 INVERSE (`notes/z133/INVERSE.md` at `9c724ee52`)

Reviewer: Claude Opus (side agent z133-rinverse), independent of the Astra author. Read via `git show 9c724ee52:…`; the
commit `64dabdfcc..9c724ee52` adds only the note (no script, no data). Compared against [z127 WILD](../../../notes/z127/WILD.md)
§§2–2.1, [z132 FORCE](../../../notes/z132/FORCE.md) §1, [z132 ISLAND](../../../notes/z132/ISLAND.md) §§1–3,
[z132 FIVE](../../../notes/z132/FIVE.md) §1, [TRYHARD](../../../notes/z113/TRYHARD.md) §2 NF1, EIGHTH §§1,5 and HINGE §6.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no mathematical error found. All deductions in §§1–3 check by hand;
labels and conditionality are essentially right. The fixes are about **what the payment is**: every payment in the note is
an ordinary Type II / NF1 solution (in WILD terms a length-three negative HJ word) at a price above the screen ceiling, and
in §2 it is a linear congruence identity valid for every integer in a residue class. The note's "debt-three transfer"
vocabulary obscures this, and the "relative density one" of §3 converges at rate `(log X)^{−1/φ(k)}`, numerically vacuous.
Triage NULL is correct; STATUS delta none is correct.

## 1. Line-by-line checks (all by hand unless stated)

**§1 setup.** `{1,121,361} mod 840` are exactly the Mordell classes with `p≡1 mod 5`, all `≡1 mod 8` (ISLAND's hypothesis).
First side = ISLAND with `m→Q`, `d=6m`, `y=3`: `4x₀−p=(54m+1)/5=k₀` ✓; ISLAND (2) at `U=y=3` reads `81Q⁵≤9p/10⁴`, i.e.
`9·10⁴Q⁵≤p` ✓; `(3,Q)=1` since every prime of Q is `1 mod 5`, hence `≠3` ✓; third slot `5pG₀/9` nonintegral iff
`3∤Q+9` ✓. Opposite side: `4·6QG−p=(54Q+1)/5` ✓; `k<p ⇔ 3Q(m−9)>1` (the note's `6Q(m−9)>2`) ✓; `k≡3 mod 4`, `k≡2 mod 3` ✓.

**(3)⇒(4).** `p+4FA²≡4FAV+4FA²=4FA(A+V)≡0 mod k` ✓; (4) is the two-term split `k/(px)=(A+V)/(pFAVh)` ✓ (also replayed on
2000 random rational instances). Credit `FA=x/V`, gcd A, debt 1 ✓.

**First use (`A=6Q`, `V=V₀`).** `p≡4x−k≡−6Q≡1/4 mod V₀` ✓; converse: `4p≡1 ⇒ 6Qm≡9/4, 6Q≡−1/4 ⇒ m≡−9 ⇒ V₀|G` needs
`(V₀,30Q)=1` ✓. Positive symbols of `V₀`'s primes ✓. `Q≡1 mod 25 ⇔ 5|V₀`, then `p≡−6Q≡4 mod 5` ✓ contradiction.

**Second use (`A=3a`, `V=b`).** `(G,k)|p` and `k<p` ⇒ `(G,k)=1` ✓. Sign: `(b/p)=(−k/b)=(b/k)=(−3/k)=(k/3)=−1` (k≡3 mod 4
supplies the `(−1/b)` cancellation; Jacobi with composite k fine) ✓.

**§2.** CRT compatibility of the classes for Q, `Q≡11 mod 20`, `V₀≡3 mod 5`, `5V₀≡25 mod ℓ`, `(V₀,Q)=1` ✓. Unit checks at
`ℓ≤B`, at Q (`0<|5b−a|≤5J<Q`), at primes of `V₀` (`a+4b≤5ab≤5J<B`; `p+Q≡5/24`; `5p+1≡9/4`) ✓. Integrality of m, `(p+Q)/4`,
`(ap+b)/(a+b)` and `m≡11 mod 20` ✓. Distinct roots `0,−1/5,−Q,−b/a` ✓; admissibility since `t=3+|S|<B` ✓. Inactivity of S
(prime cofactor, factors of `a+b≤J+1` positive) ✓. NF1 at price ≤J: `p≡1 mod 4ab` merges types, `f≡−1 mod 4ab` forces
`χ(f)=−1` (FORCE sign lemma), impossible on S, and at `(5,1)` divisors of `6Qm` are `1,2,3 mod 5` ✓; nonprimitive reduction ✓.
Labels Q,m: WILD §2.1 kills m since `m≈5p/(6Q)≥7.5·10⁴Q⁴>400Q²` (already under (1), not only "for large m") ✓; at Q Type II
dies by WILD §2.1, Type I needs `X/Y∈{1,P′,1/P′}` with `P′=(p+Q)/4≡−1/20 mod Q`, and `X≡5Y` would need `Q|4`, `Q|101` or
`Q|25` ✓ (`Q>101`).

**§3.** For `|I|` odd: `Q≡3 mod 8`, `Q≡11 mod 20` (`11²≡1 mod 20`), `m_Q` has an even number of `Q_i` times W so
`≡11 mod 20`; s odd needed for `W≡11` ✓. (Products are **not** `11 mod 25`; harmless, §3 never uses `V₀`.) Units of `p+Q` at
`Q_i∤Q`: `Q≡Q′:=∏_{j∈I,j<i}Q_j`, `0<5Q′−1<Q_i` ✓. Negative `3 mod 4` labels = `𝒬∪{m_Q}` ✓; WILD §2.1 does not use
primality of the label ✓. `G=(p+k)/(24Q)` integral on the progression (`p+k≡0 mod 8,3,Q`) ✓; `10Q<k<11Q`, subset products
separated by factors `>100J` ⇒ new root ✓. Selberg upper bound with `ρ(r)=t+1_{r≡c}`, support `X^{0.1}`, sieve level `X^δ`
via Rankin/Markov, remainders `X^{0.2+o(1)}`, Mertens in the class ⇒ `≪X/(log X)^{t+1/φ(k)}` ✓ (standard; not reproved in
detail). Against the quantitative lower bound `≫X/(log X)^t` the exceptional proportion is `O((log X)^{−1/φ(k)})` per dyad,
finite union over `2^{s−1}` Q ✓. `r≡−3 mod k ⇒ r>3, (r,k)=1`, then (3) with `A=3,V=r` ✓.

**F-screens.** F1 `(−5/Q)=−1` ✓. F2: 131, 241 not in classes; `1206=6·3·67` ✓. F3: `105≡105`, `4545≡345 mod 840` ✓.
F4: `409≡4 mod 5` ✓; `2521≡1 mod 840`, `2101=11·191` with both `11 mod 20`, so 2521 **is** in the all-one branch, and I
checked (3) fails at both orientations (`Q=11`: `x=660,k=119`; `Q=191`: `x=1146,k=2063>x+1`) ✓; `2801` prime `≡1 mod 20` ✓.

## 2. Independent replays (scratch `mktemp -d`, sympy 1.14 via `uv --offline`, `ulimit -v 2000000`, each <90 s)

* Relaxed §2 instances, `J=5`, `Q=211` (`211≡11 mod 100`, `V₀=1013` prime, `k=2279=43·53`), p in `1 mod lcm(1..20)`,
  `5p+1≡0 mod Q`, `4p≡1 mod V₀`, `p≥9·10⁴Q⁵`, with p, m, `(p+Q)/4` prime (but **not** the S list): `p=38050075459796401`,
  `41980940091810721`. Verified `V₀|G`, (4), brute-force minimum debt 3 at `k₀` over all `AV|x₀`, `z≤3`, both types (ISLAND
  replay), no NF1 at label Q or m at any price (full divisor enumeration of `(q+1)/4`, `(q+p)/4`). Small shifts were active,
  as expected without the S primality; a fully screened instance is out of reach (≈`0.2⁸` inactivity odds), so **no
  end-to-end realization of the §2 list** was checked.
* `Q=11` gives no instance in 2·10⁵ tries: `p+11≡0 mod 3` — confirms that the `Q≡1 mod ℓ` prescriptions are needed.
* §3 congruence skeleton with `s=3` small `Q_i` (relaxed B): all `Q∈𝒬` are `11 mod 20`, `3 mod 8`; `k_Q∉𝒬`, `10Q<k<11Q`;
  `p+Q` units at every `Q_i`; minimal ratio of distinct subset products `1.8·10⁸>500` ✓. Primality not attempted.
* **Rate test (unplanted).** 400 primes `p≡1 mod lcm(1..20)` with `Q=211‖5p+1`, all-one branch (m composite allowed),
  `p≈4·10¹⁶`: prime `r≡−3 mod k` dividing G in **0/400**; `V₀|G` in 1/400; but **some** (3)-solution (any `AV|x`, `k|A+V`,
  `3|x/V`) in **168/400** (101/222 with m prime). Analytic: `(log X)^{−1/2184}=0.9975` at `X=10¹⁰⁰`, `0.9970` at `10³⁰⁰`.
* WILD reading of the §2 payment on both instances: `q=4G−1=(m+4)/5`, `p+V₀=6Q·q`, `(q/p)=−1`, `q≡−1 mod V₀`, and the HJ word
  of `p/q` is `[[6Q, ·, V₀]]` of **length three**.

Not checked: Dickson/Bateman–Horn inputs, the Selberg constants, any full §2/§3 prime tuple, priority.

## 3. Critique — substance

1. **The payment is classical.** (3)–(4) is exactly FORCE §1's all-credit converse at `(b,d,y,α)=(V,A,1,1)`, i.e. TRYHARD NF1
   Type II at shift `hp+V` with divisor `q=4hFV−1≡−1 mod 4hV` and cofactor A (check: `A(4hFV−1)=4hx−A=hp+V`). In §2 this is
   shift `p+V₀`, price `V₀=(24Q+1)/5>480J`, label `(m+4)/5`, `D=1`, HJ length 3 (replayed). In §3 it is price `h r≥k−3>10Q`.
   So "WILD tests fail first" means precisely: ceiling J below the planted price. Nothing contradicts WILD — WILD's open case
   is `λ(p)>3`; these primes have `λ(p)=3` and are not candidates for WILD §4's "next test".
2. **§2 needs no Dickson for the payment.** `G∈ℤ` and `V₀|G` ⇔ `p≡−k mod 24QV₀`; then (4) is a linear identity in p valid for
   **every** integer in that class — a Mordell-type covering congruence. Dickson is used only for the screens. The sentence
   "the AP deliberately plants this particular payment" is true but understated.
3. **"Debt three" is bookkeeping.** `3|x/V` ⇔ `v₃(V)≤v₃(G)`; automatic in both applications (`3∤V₀`, `r≠3`). Hence "pays
   debt three" = "level k has a Type II solution". The only link to the ISLAND vertex is the shared factorization `6Qm` (the
   note says the middle representation is bookkeeping; the §0 Result should too).
4. **§3's density one is asymptotically right but numerically vacuous**, and uses the weakest special case (`a=1`). The
   general test (3) hits ≈42–45% of unplanted all-one instances at `p≈4·10¹⁶`, the `a=1` case 0%. For `Q=Z` the exponent is
   `1/φ(k_Z)` with `k_Z≈10.8∏Q_i`.
5. **FORCE consistency.** No conflict: FORCE excludes lifts at price `≤Jℓ` on its own families (first activation near
   `2ℓ/C`), INVERSE's families have least active price 5 and payments above `J<Q`; the note's least nonresidue is not
   controlled (`≤` least prime of Q). EIGHTH/HINGE are evaded as claimed, by releasing `pC`.

## 4. Required fixes (by location)

1. **§0 Result + §1 after (4):** state that (3)–(4) is TRYHARD NF1 Type II / FORCE §1 converse at `y=1`, shift `hp+V`,
   price `hV`, label `4hFV−1`; that `3|x/V` holds automatically in §§2–3; replace "pays the other orientation's debt three"
   by "gives a Type II ES solution at the reversed level k (credit divisible by 3)".
2. **§1 first bullet / §2 end:** add the price `V₀=(24Q+1)/5`, label `(m+4)/5`, length-three HJ word `[[6Q,·,V₀]]` (WILD (3),
   `D=1`), and that the payment holds for every integer `p≡−k mod 24QV₀` — Dickson only for the screens.
3. **§2/§0 scope:** these primes have `λ(p)=3`; not a WILD unpaid case; the direct branch `p+5` (WILD §4's examples) is
   untouched.
4. **§3 end:** state the rate `1−O((log X)^{−1/φ(k_Q)})`, `φ(k_Q)≫Q/log log Q` (2184 at `Q=211`), i.e. meaningful only for `log log X≫Q`; add the
   numerical contrast above (or own replay); say that "quantitative Dickson" = Bateman–Horn/Hardy–Littlewood lower bound
   for linear forms.
5. **§2:** "except possibly Q for large m" → the m-label is excluded already under (1) (`m>400Q²`).
6. **Review line:** record this review; note no script/data, no full prime-tuple realization.

Optional: one line on why §3's `Q` products need not be `11 mod 25`; mention that 2521 lies in the branch and fails (3).

Triage: **NULL** (agree). STATUS delta: none. FRONTIER §6 at most one merged line ("inverse-five residual: reversed
orientation pays by classical Type II/NF1 at price > J; planted or log-power-typical; WILD λ=3").
