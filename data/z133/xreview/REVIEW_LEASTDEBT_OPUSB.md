# Review B (Opus, cross-lab hostile) — z133 LEASTDEBT §§3–4 at `04882f632`

Reviewed: `git show 04882f632:notes/z133/LEASTDEBT.md` (§0 as amended, §3, §4). The diff `c535c22c9..04882f632`
touches only the note; no lane scripts or data exist. §§1–2 are not re-audited, except that I re-derived the
inputs §§3–4 use: the cost list (3), the arc lemma (4) and the cost identities behind them.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §§3–4 is correct as stated. I found no gap in any deduction. The
fixes are about scope and labels: §0 overstates the reach of §4 and leaves out where (6) applies. **Triage NULL agreed**
(necessary conditions at a hypothetical counterexample minimum). STATUS delta none agreed. No CLAIMED proof, no major
flaw.

## 1. Line-by-line check of §3

* **(5), first cost.** At `X:II` with `(b,a)=(f,d/f)` and `G=X/d`, we need `h²≡−f²/d`. Since `r²=−d`, we have
  `−1/d=1/r²`, so `h≡±f/r=±2ft`. The same holds at `Y:I` with `(c,a)=(f,d/f)`. ✓ The case f=1 recovers `1/r`; f=d
  recovers `r`.
* **(5), second cost.** (3) at `d/f²` with `r′=r/f` gives `t′=ft`. ✓ (`d/f²|N`, and it is still a unit.)
* **`3|d ⇒ q≥7J/2`.** `6t≡2A`, so `J≤|6t|_q≤2|A|≤2Δ=2q−6J`. ✓
* **`9|d ⇒ q≥4J`.** `|3t|_q=|A|_q≤Δ`. ✓
* **Bullet 1.** The claim `9∤N` below `7J/2` holds: every activating d is then prime to 3, so `9d|N` activates.
  For the span claim, note that `9∤N` makes `N/3` prime to 3. In the case "3e square", the toggle
  `d′=3·de/(d,e)²` is squarefree, divides N and activates. In the case "−3e square", `3e|N` directly. ✓ The
  conclusion for prime q: `J>1` and `q≥3J` exclude `q=3`. If `q≡2 mod 3` and `p≡1 mod 3`, then
  `p+q≡pq+1≡0 mod 3`, so `3|X` and `3|Y`. Modulo a prime, `±1` spans the square classes, which gives a
  contradiction. Hence `q≡7 mod 12`. ✓ The hard Mordell classes are `≡1 mod 24`, so the §0 wording "hard classes"
  is right.
* **Bullet 2.** `27∤N` for `q<4J`: take a squarefree activating d, so `v₃(d)≤1`. Then `9d|N` and `9|9d`. ✓ "3
  square and `3|N` ⇒ `9∤N`": toggling 3 keeps activation, so some activating d is prime to 3. If `9|N`, then `9d`
  activates. ✓ (This is terse in the note; see fix 4.) Reciprocity: for `q≡11 mod 12`,
  `(3/q)=−(q/3)=−(2/3)=1`. ✓
* **(6).** For each `P∥q` (q is odd) there are exactly two local roots, so the CRT orientations form a cube
  `{0,1}^S`.
  * A flip at P, taken from the fixed unflipped local value, changes t by `δ_P`. Here `δ_P≡−2t_P⁰ mod P`, which is a
    unit, and `δ_P≡0 mod q/P`. So `δ_P` has exact order P, and `3δ_P` has order `P/(P,3)`.
  * Every orientation is a genuine root, so (4) gives `A(ε)∈[−Δ,Δ]`.
  * `q<4J` gives `4Δ<q`. An edge difference lies in `[−2Δ,2Δ]`, an interval of length less than q, so it is a
    well-defined integer `e_P`, independent of the other coordinates. Hence `A(ε)=A(0)+Σε_P e_P`, and the width of
    the A-values is `Σ|e_P|≤2Δ`.
  * `e_P` is a nonzero multiple of `q(P,3)/P` when `P≠3`, and `e_3=0`. This gives (6). ✓
  * Remark: for prime q, (6) only says `Δ≥1`, that is `q≠3J`. This already follows from (4), because `A=0` forces
    `q|9`. So (6) has content only for composite q (fix 3).
* **Sharpness paragraph.** At `t=2/7`, the three costs are `2/7`, `3/7` and `2/7`. The upper bound is the continuous
  analogue of the `7J/2` deduction. ✓ The note correctly says this is not a sharpness example for the arithmetic
  constraints.

## 2. Line-by-line check of §4

* **Costs from §2 at `d=X`, `r=s/2`.** `(s/2)²=−p/4≡−X`. ✓ This gives `r=s/2`, `1/r=2/s` and `t=1/s`.
* **First changed level.** Take `G=C=(q+1)/4`, `a=c=1` and `b=(p+h²)/q` with `h=|s|_q`. Then:
  * `X_k=(p+k)/4=Cb` ✓
  * `k=(q+1)b−p=b+h²`, so `k·1=b+a h²` ✓
  * `k=(p+(q+1)h²)/q` ✓, `k≡−p≡3 mod 4` ✓
  * `0<k<p` follows from `(q+1)h²≤(q+1)(q−1)²/4<(q−1)q³≤(q−1)p`. ✓
* **Second changed level.** Take `G=c=1`, `a=C` and `b=(p+Ch′²)/q`. We have `Ch′²≡4s²/4≡−p` ✓, and
  `k′=4Cb−p=b+Ch′²=(p+4C²h′²)/q` ✓. `k′<p` follows from `(q+1)²q²/16<(q−1)q³`. ✓
* **The arc argument.** It gives `A≡3s` and `B≡3/s`, with `|A|,|B|≤Δ`.
  * Case `q≥4D`: `Δ≥q/4`, and `q≤9+q²/16` always holds (the discriminant is negative). ✓
  * Case `Δ<q/4`: `A′≡3s/2` comes from the pair `(s/2,s)`. Since `|A−2A′|≤3Δ<q`, we get `A=2A′`. Then `AB−9` is odd,
    nonzero and `≡0 mod q`, so `q≤|AB−9|≤Δ²+9`. ✓
  * Neither q prime nor `p≡1 mod 3` is used. s is a unit because `q<p`.
* **Final paragraph (no cube cutoff for large p).** This is correct as a deduction. `q≥4D` is automatic, and
  `q<4D≪p^{0.152+ε}` gives `q³≤p` for large p. But it rests on the §1 comparison, i.e. z127 LEAST §§1–3 with
  effective Burgess, Linnik, Mertens, Brun–Titchmarsh and reciprocity. It is not elementary and carries no
  label in §4 (fix 2).
* **Where (7) bites** (my computation). It is automatic for `q≥4D`. In `[3D,4D)` with `q≡3 mod 4` it excludes
  nothing for `D≤4`. For `D=5` it excludes only `q=15=3D`, which (4) already excludes since `Δ=0` forces `q|9`. The
  first new exclusion is at `D=6`, `q=19`. In general (7) is the statement `Δ≥√(q−9)`. The note's "largely silent at
  D=2" understates this: (7) is silent for all `D≤5`.

## 3. Independent replays

All replays were run with `uv`, `ulimit -v 2000000`, `timeout 45`, one process each, in the scratch directory
`/tmp/ldrev.PHJn`. Each run took under 45 s.

* **Exact identity check of every cost row.** Primes `p∈{1000081, 1000609, 1001041}` (all `≡1 mod 24`). Labels: all
  `q≡3 mod 4`, `q≤103`, plus 40 random `q<4000` per p. For each label I took every divisor d of X and of Y and every
  root r. For each, I built the rows behind (3) and (5): `X:II`/`X:I` with `(b,a)=(d,1),(1,d)`, `(X/d,1)`, and
  `(f,d/f)` for all `f|d`; `Y:I` with the four (3) shapes and `(f,d/f)`. I checked (1) exactly and (2) in `Fraction`
  arithmetic, with h equal to the stated least residue.
  * I also built both §4 changed levels `k` and `k′` for every split `q` with `q³≤p`. I checked `0<k,k′<p`,
    `≡3 mod 4`, their closed forms, and the row and (2) identities.
  * Result: **4,708 root instances, all passed.**
* **Local deduction test of §§2–3.** At a single label, put `J:=` the minimum of all listed costs, over all
  activating d, all orientations and all (5) costs. The theorems must then hold with this local J. This is a
  stronger requirement than the global one, so it is a falsifier test of the deductions.
  * Runs: 5,610 random `(q,N,X/Y)` cases, `q<260` (composite allowed), N a product of small primes. Then an
    exhaustive run: `q<152` and N in products of three entries from `{1,2,3,4,5,7,8,9,11,13,27}`, 8,394 cases.
  * Checked: the floor, `q≤9+2Δ²` at Y, §2 part 3 for every squarefree e, the bullet-1 and bullet-2 conclusions, and
    (6).
  * Result: **0 violations.** The near-floor regime is thinly populated: 74 cases with `q<4J`, 16 with `q<7J/2`, and
    7 composite (6) cases.
* **Local test of §4.** For every `q≡3 mod 4`, `q<400`, every unit class `−p` and every root s, I set
  `J=min(|s/2|,|1/s|,|2/s|,|s|,|2s|)`. Result: **16,224 cases, 338 with `q<4J`, 0 violations of (7).**
* **Actual primes.** I computed the true D for all 51 primes `p≡1 mod 8`, `p<1400`: D=1 in every case. So every
  claim is vacuously satisfied there. As expected, real instances cannot exercise §§3–4; only the local tests above
  can.

**Not checked:** §§1–2 beyond the inputs listed above; the z127 analytic inputs behind §4's last paragraph; priority
or literature; any large-p or composite-q regime beyond the stated ranges.

## 4. Required fixes (by location)

1. **§0 Result**, "the floor improves by a square-root term for split labels": add the scope.
   * Define a split label as `q≡3 mod 4`, composite allowed, with `−p` a square mod q.
   * State that (7) is elementary for `q³≤p`. Without the cutoff it holds only for sufficiently large p, rel. z127
     LEAST §§1–3, with no onset.
   * Optionally note that `q³<16p`-ish already suffices for `k,k′<p`.
2. **§4, last paragraph**: attach an explicit label: "PROVED rel. z127 LEAST §§1–3 (effective Burgess, Linnik,
   Mertens, BT, QR) via §1". The §0 Label should name §4 in this clause too.
3. **§0 Result and §3 (6)**: (6) holds for every active label with `q<4J`, not only below `7J/2`, so state its range
   there. Also add that for prime q it reduces to the already-known `q≠3J`; its content is for composite q.
4. **§3, bullet 2** (wording): expand "choose d with `v₃(d)=v₃(N)`" to "toggle 3 on a squarefree activating d to
   make it prime to 3, then multiply by 9".
5. **§4 closing** (Assessment accuracy): replace "largely silent at D=2" with "(7) excludes nothing new for `D≤5`;
   the first new exclusion is `q=19` at `D=6`".

Fixes 1–3 are scope and label fixes and are required. Fixes 4–5 are wording.
