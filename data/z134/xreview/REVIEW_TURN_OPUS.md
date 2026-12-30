# Hostile cross-lab review — z134 TURN (Opus, side agent z134-rturn)

Target: `notes/z134/TURN.md` at `35940df7b` (diff `2585d112f..35940df7b`: the note only; **no scripts or data shipped**).
Author lab: Astra (GPT). Reviewer: Claude Opus. Read in full: TURN §§0–5; LOOP §§0–7 for the interface.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error in §§1–5. Every identity in §§1–2 was checked by hand and then replayed exactly (rational
arithmetic). The §3 barren-class argument, the §4 supply and both examples, and the §5 counting and density argument also
check out line by line. The fixes concern framing (prior-art identification of the output), one misleading sentence in §4,
terminology, and replayability. No CLAIMED proof of ES. Nothing here touches STATUS.

Triage: **BARRIER-SCOPED** (agree; merge with LOOP's FRONTIER §6 line). STATUS delta: none (agree).

## 1. Line-by-line checks (hand)

**§1 set-up and (1).** `EF=A²+nz`: `kAF=4A(AB+z)−A(4AB−A−B)`, so `EF=kAF−AB−z=A²+(4A−1)z`. ✓. `4E=kn−p`, `nm=1+4pF`. ✓.
Turn errors: `δ=eu−Q`, `−β=vf−Q` with `Q=(A²−ef)/n`, so `Q+δ=ue`, `Q−β=vf`, `H=ue−vf`. ✓
**(2).** `(T+2H)(T−2H)=uv`; with `c/d` in lowest terms, `d|u`, `c|v`; writing `u=gad, v=gbc`, `g=gcd(u/d,v/c)`, gives
`T+2H=gac`, `T−2H=gbd`, so `4H=g(ac−bd)`, `T=g(ac+bd)/2`. `T>2H` since `uv>0`. ✓

**Exit construction.** `s=4Gcd−1`, `G=(s+1)/(4cd)`, is a positive integer once `s≡−1 (4gcd)`. From `s|pd+c`, `4Gc(pd+c)≡p+4Gc² (s)`.
So `s|p+4E₀`, `E₀F₀=A₀²`, `16E₀F₀=(s+1)²≡1`, which gives the F-congruence. Then `x₀,B₀` are integers, `k₀=(p+4E₀)/s>0`, the
error is zero, and `p∤x₀`. ✓ The second ordering exchanges c and d. ✓

**§2 descent (5).** I verified `e(f−Du)=r²−Dδ`, `f(e−Dv)=r²+Dβ`, `(e−Dv)(f−Du)=r²−D(Q+δ−β−Duv)`, `D=4A−σ−16Q=4r−σ`,
and `16e'f'≡16r²≡σ²=1 (D)`. Positivity holds: `Q'−δ=vf'>0` gives `Q'>0`, then `e'>0`, and `r<A`. Termination: `f=Du`
forces `r²=Dδ`, then `(D,r)|σ` gives `D=1,r=0`, contradicting `δ>0`. ✓
**Orientation ("Pell orientation").** After a step, the positive error is β, at the first coordinate `e'` with partner `f'+uD`.
So the convention "positive error at the smaller first coordinate" is preserved, u and v are kept, and δ,β are swapped. H, T and
`(g,a,b,c,d)` are invariant, so resonance is a property of the whole chain. ✓

**The mark persists.** `nD=16ef−1≡−1 (16e)`. For `N≡−1 (16e)`: `(2/N)=1` since `N≡7 (8)`, and for odd `e'|e`,
`(e'/N)=(N/e')(−1/e')=1`. So `(e/n)=(e/D)`, and `e−Dv≡e (D)`. The initial `(e/n)=(−p/n)=+1` holds in both orderings, by
`(p/n)=(n/p)=−1` and `n≡3 (4)`. ✓
**(7)–(8).** `(4de−c)a=(4cf−d)b ⇔ 4(ade−bcf)=ac−bd=4H/g`. ✓ Also `X'=X+4gcdn`, `Y'=Y+4gabn`, `D'=n`,
`n'=X'Y'/n=(V+4gcdh)(W+4gabs)`, and `s''≡s (4gcd)`. ✓
**(9).** `bj=c−4dt`, `aj=4ci+d`, `(j,d)|c`, `j(a−4bi)=d(16it+1)`, and `it≡−r² (D)`, so `16it+1≡1−σ²=0 (D)`. ✓
`(D/V,j/V)=1`, so `W|J`. Also `s≥4gcd−j≥3c`, `h>1`, `X=Vs`, `Y=Wh`. ✓
Under (3): `V=j`, terminal `s≡−1`, `D≡1 (4)`, so `σ=−1` and the depth is even. The congruence lifts, then `s|4de−c` and
`s|pd+c` (or `pc+d`). ✓
**The immediate test.** `j<c/b≤2` gives `j=1`. A square `i` gives `(i/D)=1`, so `(−1/D)=1` and `D≡1 (4)`. ✓

**Size bound.** `s/h<cdD/(ab)` and `cdD≤(a−d)(c−b)+cd=a(c−b)+bd≤ab+(c−b)d`, because `(a−d)(c−2b)≤0`. The text's
`a≥33d` is true but needs a step the text omits: `c≤2b` gives `b≥4dt`, so `a−d=4i(4dt+b)≥32d`. Similarly `(c−b)d≤bd≤ab/33`.
Two applications of (8) give mediants. I checked `s''=(1+16uv)s+4gcdW`, `h''=(1+16uv)h+4gabV`, and the companion ratio. ✓

**§3.** Every step holds: `p/4<x<p/2`, `qk<3p`, the unique `w∈[1,n)`, `l>0 ⇒ B>p`, `E<C/2`, `0≤L<w`,
`(L−1)²≡L²(q+1)²≡0 (4E)`, `4E>p/n>n²`, `L=1`, `k(w/4)=A`. ✓
The argument itself shows that, without `p>n³`, an inverse-class triple can only have smaller label `n` or `(1+pw)/n` with
`w=(−1/p mod n)`, `4|w`. That justifies the "both possible smaller labels" step in the §4 replay.

**§4 supply.** I checked the pieces of (10) by hand: `j=1` (65 has no divisor in `(1,10/6)`), `c=10`, `a=65+96=161`,
`δ=(4e+1)/5=240g+1`, `β=(f−1)/5=161g−1`, `4H=1604g=g(1610−6)`, `T=808g`. The CRT design is consistent. For `g≡0 (q)` the
even-depth `n≡−13 (q)`, so each new n is coprime to all small primes and to earlier n's. For `g≡1 (13)`, choosing the
depth as a multiple of the mod-13 period is genuinely needed: see R7, where `n≡0 (13)` at the even depth 12. Primes
`≡1 (q)` for every `q≤R` (including 8 | 840) give least nonresidue `>R`. Labels are pairwise coprime, so the s's are
distinct. The slope argument gives distinct x's. ✓
**§5.** I checked: `u,v≥5`; `t<c/4≤vD/4`; `i<a/(4b)≤uD/4`; `Q≥uvD/2`; `n≍ΛD`; `Λ≥16(gbd)²it`; `P=gbdD≍n/H`;
`gbdit≪n/P`. Also the moment bound `Στ(w)τ(16w+1)²≪Z log⁹` (Cauchy, `τ^k≤τ_{2^k}`) and the Hölder steps:
`ΣD^{1/4}≍L^{5/4}`; `M^{2/3}(…)^{1/3}≪T L^{−1/4}U^{13}`; the dyadic tail from `U^{64}` is `≪T U^{−3}`. The non-terminal
count is `≪T^{1/2+ρ}`. Conditioning reuses the LOOP §5 argument, which had two prior audits. The weight
`2^ω(n)/φ(n)≪τ(n)loglog/n` gives a convergent dyadic sum, and the large-T range is `≪(log Z)^{−2}` per dyad. ✓

## 2. Independent replays

All replays used exact rational arithmetic, `uv run --offline --no-project python` in `mktemp -d`, one process, `timeout 45`,
under 100 MB.

* **R1, §4 (10) chains.** For `g=1..7`, depths 0–6: (4), (2), (7), the lifted splitting (8) with `s h=n`, `X=sV`, `Y=hW`,
  `VW=D`, the closed form `n₀=(200g−1)(3864g+13)`, the error formulas, `4e,4f<n`, `δ<e`, `β<f` and `(e/n)=1` at even depths.
  At even depths `s≡−1 (40g)` and `s²<34n/33`. Forward descent returns exactly to the terminal state. At the terminal,
  `s₀=200g−1` and `h₀=3864g+13`. All pass.
* **R2, small replay.** `p=4424683201` is prime (deterministic Miller–Rabin and trial division to 66518). Also `p≡1 (840)`,
  `n|p+4·301`, `(n/p)=−1`. All three packets reproduce exactly. Their `(F,z)` values are `(124216004,241)`,
  `(801,−160)` and `(5,0)`, and `4/p=1/1111729450+1/(50p)+1/(111172945p)` holds exactly. The construction from `s=199`
  reproduces this triple. `w=3204`, so `q=18374935` and `C=4593734`, which is the second packet's B. The residue pairs
  `(301,801)` and `(10106501,801)` and the remainders `(289,769)` and `(7868255,1)` all match.
* **R3, false variant.** Terminal `n=157397`, `e=136`, `f=217`, `Q=9837`, `δ=91`, `β=72`, `σ=+1`. One step gives
  `n=8273101411=29·5387·52957` (all three prime), `e=7083001`, `f=11490198`. The four divisors `≡3 (4)` and all eight
  remainders match the note. At `l=5387,156223` both least residues already exceed `C`.
* **R4, random terminal data (main falsifier).** I sampled 235k terminal tuples with `g≤3`, `b≤6`, `d≤4`, `i≤6`, `t≤4`,
  arbitrary `j,D|16it+1` and coprimality, keeping only those whose lift has `σ=−1`. Each was lifted 0–3 steps and realised at
  an actual prime `p≡1 (4)` in both orderings, `p>8n`. For each I verified the slot congruences and errors of both packets,
  then re-descended and checked (9) and the parity of the descent depth. On every (3)-case (130726, including 6906
  **unmarked**) I verified `s|pd+c` (or `pc+d`) and the exact Egyptian-fraction identity. Each marked case also had
  `(t/D)=(e/n)=1`. No failure.
* **R5, balanced cone.** 10341 cases (`g≤3`, `b<30`, `4dt≤b`, `i∈{1,4,9,16,25}`, all `D|16it+1` with `σ=−1`, depths 0, 2, 4).
  The worst `s²/n` was `1.02902`, against the bound `34/33=1.03030`. So the bound is essentially sharp and correct.
* **R6, §5 constants.** I sampled 820k terminal tuples. `u,v≥5`, the two-sided e/f bounds, `Q≥uvD/2` and `4e,4f<n` held at
  depths 0–1. `P/(n/H)∈[0.0126,0.0206]`, `n₀/(ΛD)∈[12.1,19.8]`, `n₁/Λ²≥194`. These are consistent with the ≍ claims.
* **R7, mod-13 period.** For `g=1` the period of (6) mod 13 is 14. `n≡0 (13)` at depths 5 and 12, so a naive even depth can
  fail. `g=14` returns to `n≡12`. At `g≡0 (q)` the n's alternate `−13,5 (q)` for `q∈{3,5,7,11,17,19}`.
* **Real-side search** (`t4/t5`: primes 100–1400, small slots, `u≤2000`): **no** resonant opposite turn found. This is
  consistent with §5's rarity, but it means the real-side check of §1 rests on R2 and R4, not on naturally occurring turns.

## 3. Required fixes

1. **§4, "The depth/sign test matters": the sentence is misleading.** In the balanced cone `j=1`, so (3) reduces to `D≡1 (4)`.
   For an original slot that is equivalent to even depth. A square `i` is only a device that certifies this from the original
   data. Dropping square-i while keeping even depth still pays (R4 covers many balanced cases with non-square `i`). The
   example (`i=2`, `D=3`, odd depth) fails because `D≡3 (4)`. Rephrase along these lines: "the parity condition `D≡1 (4)`
   (equivalently even depth; square `i` certifies it) cannot be dropped". "Square-i **or** even-depth" suggests two
   independent requirements.
2. **§0/§1 prior art.** The output `s=4Gcd−1 | pd+c` is the classical Elsholtz–Tao Type II witness `f=4acd−1 | cp+a`, with
   `(a,c,d)_{ET}=(c,d,G)`. Compare `BRAINSTORM/adv_new_drivers.md:27` and `B1_LINE.md`. Say so explicitly. The new content is
   that a resonant turn satisfying (3) at a barren slot supplies such a witness **whose modulus divides the slot label n**
   (with `s²<34n/33` in the cone), not a new payment form.
3. **§1, the role of the mark.** The (3)-exit does not use the mark. The mark only converts square `i` into `D≡1 (4)`. R4
   found 6906 unmarked turns satisfying (3) that pay. State this: it slightly strengthens §1 and clarifies §5's "marked".
4. **Terminology.** "Immediate test" (§1), "balanced test" (§0, §4) and "balanced cone" (§5) all mean `b<c≤2b` (plus
   square i). Unify, and define "inverse class" (labels `≡n^{±1} (p)`) at first use in §3, not only by LOOP reference.
5. **§2 size proof.** Insert the step `c≤2b ⇒ b≥4dt ⇒ a−d=4i(4dt+b)≥32d` behind "`a=d+4ci≥33d`". As written it reads as if
   it followed from `i≥1` alone, which it does not.
6. **Replayability (AGENTS §2).** The note ships no script. Add a small replay script for (10), the `p=4424683201` triple
   and the false variant (R1–R3 are about 60 lines). Otherwise label those numerics as hand-checkable data.
7. **§5 notation.** T is both the root in (2) and the scale (acknowledged in the text). M is used for the §4 multiplicity,
   for `Σc_n` and as `M₀`. Rename two of them.
8. **§0 Review line.** Update it to cite this review. The commit message says "Pell turns", but the note never uses the word
   "Pell". Either add a sentence connecting (2)/(6) to a Pell orbit or drop the word from future summaries.

## 4. Scope, labels, falsifiers

* **Labels.** PROVED elementary (§§1–3), plus Dirichlet (§4) and PNT, Brun–Titchmarsh and divisor moments (§5). These are
  appropriate. No overclaim: §0 says "sufficient only", "constructed progressions", "method obstruction", and "no fixed-p
  existence theorem follows" (§5, last paragraph). I agree with the remaining gap as stated.
* **Screens.** F1–F4 are as stated; nothing is claimed at odd squares, 131/241, 4545, 409/2521/3361.
* **Substantive weakness (not a fix).** §5 shows that at a positive density of primes, (3) can only fire on depth-0
  (terminal) turns with `max(δ,β)>n/(log n)^64`. Together with fix 2, this makes the mechanism a re-derivation of the ET
  criterion restricted to divisors of a turn label, and it is generically vacuous beyond depth zero. This is correctly
  triaged as BARRIER-SCOPED, not RECORD.

## 5. Coverage and what I did not check

* **Checked:** the whole note by hand. Replays R1–R7 as above.
* **Not checked:**
  * The LOOP §§1–2 slot identities beyond re-derivation, and the LOOP §5 conditioning argument (taken from its two
    prior audits).
  * The analytic inputs (PNT in APs, Brun–Titchmarsh, divisor-moment constants) beyond their stated use.
  * No numerical check of the §5 asymptotics; none is feasible.
  * The §4 supply was replayed only at `g≤7`, depth ≤6. The full CRT construction with large `R,M` was not executed.
  * No literature priority search beyond identifying the ET witness form (from the repository's own notes).
  * No Lean.
* Scratch scripts were kept outside the repository (`/tmp/turnrev.*`). Per the task, they are not committed.
