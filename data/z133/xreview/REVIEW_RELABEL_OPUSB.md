# Independent hostile review B — z133 RELABEL §§4–5 (`notes/z133/RELABEL.md` at `865080ec6`)

Reviewer: Opus (Claude), cross-lab review of Astra work. Diff `292690e35..865080ec6`: only the note changed (+74/−4).
There are no scripts or data. §§1–3 were reviewed at `292690e35` by
[REVIEW_RELABEL_OPUS.md](REVIEW_RELABEL_OPUS.md) (`3ec1d1804`). Here I checked only that the §0 edits leave the §§1–3
scope unchanged. My focus is the new §0 text, §4 (the criterion (8)/(9)) and §5 (the CRT/progression separation from ★).

**Verdict: ACCEPT-WITH-FIXES.** I re-derived every step of §4 necessity and sufficiency and every step of §5, including
the ★ exclusion. I found **no mathematical gap**. The fixes are about scope and wording: what "all three denominators"
means, the hidden ceiling `B ≲ log p` on the cutoff, the quantifier on K, and the Review line. **No CLAIMED proof of ES.
No major flaw.** I agree with the triage: METHOD-CX for §§4–5 (WAVES line or one FRONTIER §6 line at most), STATUS delta
none.

## 1. §4: the criterion (8), checked line by line

**Setting.** We have an old lift (1) with `hv, y ≤ T ≤ p^.06`, `(h,v)=1`, unrestricted minimum `y>1`, and credit `C=Gd`. We
also have a new debt-one lift (2) at `z=1`: `x′=FDV`, `KH=V+D`, with `C | FD` and `y | FD`.

**Identities (10).**
* `FD=Cw`, `W=wV` gives `x′=CW` ✓.
* `x, x′ ∈ (p/4, p/2)` gives `v/2<W<2v` ✓.
* `K=4CW−p=k+4C(W−v)` ✓.
* `hK=hk+4hGd(W−v)=v+dL` ✓.

**The two divisibilities.**
* `hD·Gw = Gw(Hv−hV) + HL·(Gdw)`. Since `D | FD = Gdw`, we get `D | Gw(Hv−hV)` ✓.
* `dw·D = dw(Hk−V) + 4HGd·dw(W−v)`, which gives the second ✓.

**Nonvanishing** is the only use of primitivity. `Hv=hV` with `(h,v)=1` gives `v|V|W`. With `W∈(v/2,2v)`, `W≠v`, that is
impossible ✓. My bound: `Gw·Hv ≤ 2GHT²` and `Gw·hV = GhW < 2GT`, so `D ≤ 4GHT²` (≤ the stated `6GHT²`).

**Case W>v.**
* `D ≥ 4HCJ−V ≥ 2HC` because `C>p/(4T)` ✓.
* Hence `C ≤ 3GT²`, `d ≤ 3T²` and `k ≤ T+3T⁴` ✓.
* `|dw(Hk−V)| ≪ HT⁷`, while `D ≫ Hp/T`. This needs `T⁸=o(p)`, which holds since `T⁸ ≤ p^.48` ✓. So `V=Hk` and `D=4HCJ` ✓.
* `DV | CW` gives `4H²Jk | W` ✓. Then `v/J = W/J−1 ≡ −1 (mod k)` and `v/J | x` ✓.
* This gives a debt-one Type II lift at the old level: `h′=(v/J+1)/k`, `d′=y′=1`, `G′=x/(v/J)`. Equivalence (1) holds via
  `(k,x)=1` ✓. This contradicts minimality ✓.

**Case W<v.**
* `4hG(v−W) < Y+v/d ≤ T²+T` ✓.
* `d > p/(4Gv) ≫ p/T³` forces `L ≥ 0`, because `L ≤ −1` would give `v−d>0` ✓.
* `L ≥ 1` gives `D ≥ Hd/h−V ≫ Hp/T⁴`, which contradicts `D ≪ HT⁴` ✓.
* `L=0` gives `h | Y`, and `(h,y)=1` (from `hk=v+dY`, `(v,y)=1`) gives `h=1`, `K=v` ✓.
* `k<p` is equivalent to `A<W` ✓.
* Squarefree G by the debt-reduction `(G/q², q²d, y/q)`. I rechecked that the new gcd is exactly `q²d` ✓.
* `y²=4GA` with G squarefree gives `y=2Gb`, `A=Gb²` ✓.

**Sufficiency.**
* `(K,W)=1` from `p=4CW−K`, `K<p` ✓.
* `K≡3 (4)` ✓. `(K,A)=1` and `G | C` through `(G,W)=1` ✓.
* Old data: `hk=K+(C/G)·4G²b² = K+4CA` ✓, and `4x−p=k` ✓.
* The third denominator `pK/(4A)` is nonintegral (K odd) ✓.
* `y=2Gb ≤ 2A < K ≤ T`, so the HINGE §2 hypotheses hold and give a unique unrestricted minimum ✓.
* New data satisfy (2) with credit `CW/V`, a multiple of both C and y ✓.
* (9): `V=W` gives `D ≡ A (mod K)`, `D=A+jK`, `H=1+j` ✓. `j=0` is exactly HINGE (15) with `C=At` and parity `2|bt` ✓.

**Structural remark (recommended for the note).** The new payment is the Elsholtz–Tao Type II solution with
`(a,b,c,d)=(D,V,H,F)`: multiplying `p=4FDV−K` by H gives `Hp = 4DVHF − D − V`. So `j=0 ⇔ c=1 ⇔ ★` (FRONTIER §2.1 calls
★ "the c=1 line"). §5 is thus a separation of the `c=H>1` line from `c=1` at bounded `u+w`, attached to a genuine unique
old minimum. This one sentence would make the triage self-explanatory.

## 2. §5: the progressions and the ★ exclusion

**Parameters.**
* `t₀≡5 (324)` gives `G=(2t₀−1)/9≡1 (72)` ✓.
* `G≡1 (8)` gives `t₀≡1 (4)`, and then `s≡3 (4)` ✓.
* `(G/s)=(s/G)=(−2^{-1}/G)=(−1/G)(2/G)=1` ✓, so `(−9G/s)=−1` ✓. The F1 sentence is correct: no odd square lies in the
  class `p≡−9G (s)`.
* `K+1=2(s+t₀)` gives `16|K+1` ✓.
* `K+1≡2s+1≡3 (9)` gives `3∥K+1` ✓. Also `G|K+1` and `K≡2 (3)` ✓.

**Progressions.**
* `q≡3 (K)` is a unit class, since `(3,K)=1` ✓.
* `q>B` gives `q∤4M` ✓. The three moduli in (11) are pairwise coprime and every class is a unit (`s>9G`, `q>K`) ✓.
* `16·3·G·s·q | p+K` with `3∥` ✓.
* `C=(p+K)/(8s)` ✓. `6G|C` ✓. `D=3Gq=A+3GλK | C` ✓. `H=1+3Gλ>B` ✓.
* The new p-slots `pCH` and `pFWH` both differ from `pC` (`H>1`; `WH` even, D odd) ✓. Also `x′≠x` ✓.

**★ exclusion (12).**
* `(u,w)=1` since `p>B` ✓.
* `s∤uw` gives `uw | M/s^e`, so `4uw | 1+u+w`, which is impossible ✓.
* Otherwise `u=s^j a` with `j≤e`, and the three congruences of (12) follow from (11) ✓.
* `w=9G`: then `a|2t₀`, so `a ≡ 1,2,5,1 (9)`, never `−1` ✓.
* `w≠9G`: then `w ≥ s^j+9G` (since `9G<s`), and `w | s^j+c` with `s^j+c < 2w` gives `c=w−s^j` ✓. Then `c | s^j+1` and
  `c≡9G (s^j)` with `9G ≤ c ≤ s^j+1`, so `c=9G` ✓. But `9∤s^j+1≡2 (9)` ✓.

**Squarefree-G supply.** One forbidden unit class mod `l²` for `l≥5`. Fixed-AP PNT on an initial segment. BT at modulus
`324l² ≤ 324√N` keeps `log(N/q) ≫ log N` ✓. The integer tail is `≪N^{3/4}` ✓. This is needed only for "arbitrarily large
G": `G=1` (`t₀=5`) satisfies every other requirement.

**Quantifier order (the "moving cutoff").** The order G → K → B → q → p is respected. The ★ exclusion is uniform only in
the B fixed before p, and B may depend on K, so it beats any fixed function `f(K)`. That is the correct METHOD-CX content.

**Unstated ceiling.** The class `p≡1 (4M/s^e)` with `M=lcm(1..B)` forces `p ≥ e^{(1+o(1))B}/B`, i.e.
**`B ≤ (1+o(1)) log p`**. So this construction can never exclude ★ beyond logarithmic level. The note's "no absence
through `p^.06` is claimed" is true but understates this. The replay below found a ★ at `u+w=167` just above `B=47`.

## 3. Independent replays

Scratch: `mktemp -d`; `uv run --offline --no-project --with sympy`; `ulimit -v 2000000`; `timeout 45`; one process.

**(a) §5 instances with G=1, exact Fraction arithmetic.** In every instance I checked:
* the stated divisibilities, `p≡1 (840)`, and that both identities (1) and the payment `4/p=1/(CW)+1/(pCH)+1/(pFWH)` hold;
* that the old third denominator is nonintegral and that the old and new denominator sets are disjoint;
* that there is **no ★ with `u,w ≤ B`**. I searched w in the forced class mod `4u` for each u, which is complete.

Results:

| (s, K, B) | p | q | H | other checks |
|---|---|---|---|---|
| (19, 47, 47) | 25 digits | 1319 | 85 | brute-force minimum below |
| (19, 47, 47) | 64 digits (≥10⁶³, lock regime) | | | first ★ above B at `(u,w)=(21,146)` |
| (19, 47, 200) | 95 digits | | 265 | no ★ in `(B, 4B]` |
| (163, 335, 335) | 149 digits | | 373 | no ★ in `(B, 4B]` |

**Brute-force minimality** at the 25-digit p (non-asymptotic, `p^.06<K`):
* I factored `x=CK` (τ=256) and enumerated all `(F,a,V)` with `x=FaV`, `z ≤ 6`, Type I and II, with no gcd restriction (a
  superset).
* Only hit: `z=6`, `(F,a,V)=(1,C,47)`, which is exactly the old lift. So 6 is the unique minimum here too.

**G=145 (`t₀=653`, `s=13267`, `K=27839`).** The full class (11) is infeasible (`lcm(1..27839)`). I checked only the
transfer algebra: in the class mod `16·9·G`, s, q (`q=1781699`, `λ=64`, `H=27841`), the divisibilities and the exact
payment identity hold. ★ exclusion and `p≡1 (840)` were not tested at G>1.

**(b) §4 necessity, bounded check at non-asymptotic p.**
* Old lifts: I enumerated **all** lifts with `hv ≤ T`, `2 ≤ y ≤ T`, `(v,y)=1` through the divisors `m | hp+v`,
  `m ≡ −y² (4hv)`, which covers every G and d. I kept those with no lift of debt `<y` at level k (Type I/II superset).
* Payments: for each kept lift I enumerated all debt-one Type II payments with `x′=CW`, `W∈(v/2,2v)∖{v}`, `C|FD`, `y|FD`.
* Each payment was tested against (8): `h=1`, `K=v`, `y²=4G(v−W)`, `A<W`, G squarefree, `V|W`, `y | CW/V`.

| T | primes | p range | minimal lifts | pairs | violations | j>0 | V≠W |
|---|---|---|---|---|---|---|---|
| 6 | 400 | `p≡1 (4)` from 10⁹ | 14041 | 3534 | **0** | 3234 | 2337 |
| 10 | 48 | from 10¹¹ | 5454 | 978 | **0** | | |

At T=10, primitive pairs occur only in the shapes `(h,v,y,G) ∈ {(1,3,2,1),(1,7,2,1),(1,7,4,2),(1,7,6,3)}`, all as
predicted. 242 non-primitive minimal lifts occurred (30-prime T=10 subrun), but **none had a qualifying payment**. So I
have no evidence either way on what the primitivity hypothesis excludes.

**Not checked.**
* §§1–3 (review A).
* HINGE §2 itself (relied on; reviewed by HINGE H).
* HUB/COSINE inputs.
* §5 at G>1 with the full M-class.
* Asymptotic constants in the §4 necessity (hand-checked only).
* The priority or novelty of §5 (it is a METHOD-CX, so this is low stakes).

## 4. Required fixes (by location)

1. **§0 second Result and §5 bullet 1, "changing all three denominators".** The old third "denominator" `pK/(4A)` is
   nonintegral, so changing it is vacuous. Say instead: "both integral old denominators x and pC are abandoned. Neither
   orientation of the payment reuses pC or x."
2. **§5 Theorem, "arbitrarily large integers K".** K is constrained to `K=2s+9G` with s prime in the stated classes. Write
   "for infinitely many K (of the form 2s+9G)".
3. **§5 after "The order of choices matters".** Add that `p≡1 mod 4M/s^e` forces `B ≤ (1+o(1)) log p`, so the separation
   is at most logarithmic in p by construction. Not only is no exclusion through `p^.06` claimed; this method cannot
   give one.
4. **§4 or §5, recommended.** Identify the payment as the Elsholtz–Tao Type II solution with `c=H`
   (`Hp=4DVHF−D−V`), so that `j=0 ⇔ ★ (c=1)`. This makes clear that §5 separates `c>1` from `c=1` at bounded `u+w`, and
   it supports the METHOD-CX triage.
5. **§4 statement, optional.** "Sufficiently large p" is uniform in `T ≤ p^.06`. The proof only uses `T⁸=o(p)` together
   with HINGE §2's range. A one-line note on this would help reuse.
6. **§0 Label, optional.** The BT/squarefree sieve is needed only for "arbitrarily large G". `G=1` alone gives every
   other §5 conclusion.
7. **§0 Review line.** Add this review (B, `865080ec6`, §§4–5) and review A (`292690e35`, §§1–3).

## 5. Triage

* **§§4–5:** METHOD-CX. It shows that no reduction "changed-slot nested transfer at old price K ⇒ ★ with `u+w ≤ f(K)`"
  exists, for any function f. It merges naturally with the HINGE §6 / EIGHTH FRONTIER §6 line.
* **§§1–3:** BARRIER-SCOPED (per review A).
* **STATUS delta:** none.
* **Labels:** §4 PROVED elementary rel. HINGE §2 — agree. §5 PROVED rel. CRT, Dirichlet (+PNT/BT for large G) — agree.
