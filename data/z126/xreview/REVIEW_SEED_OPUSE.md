# REVIEW E: hostile cross-lab review of z126 SEED §10 (new), its §9 interfaces and the D dispositions

Reviewer: Claude Opus (side agent z126-rseede). Author: Astra. Pin: **`7cc6b7267`** (`notes/z126/SEED.md`; the diff
`f76dedaf9..7cc6b7267` touches only this note: no scripts or data were added).
Scope of this review: §10 (the Theorem, the proof via (16), the positive control, the corollary and "Remaining gap"),
§10's use of §9 (the band (13), the Proposition and the equality example), the §0/Screening/Label edits, and the
dispositions of review D (F1–F4 + optional). I did **not** re-review §§1–7, the A–C dispositions or the upstream
analytic inputs (OFFAXIS §§1,3, MINWIND §§6–7, STEER §4, Siegel, Theorem F constants). Those were taken as stated.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are wording or scope. I found no mathematical error in §10. The Theorem, the
corollary and the positive control are correct as stated. No CLAIMED proof of ES. Triage BARRIER-SCOPED / METHOD-CX
and "STATUS delta: none" remain right.

## 1. Hand checks, line by line (§10)

**Setup.** `S=x+y=nhr`, `u=nr³`: `β=n²r⁴h=uS`, `g=u²`, `gd=β²` ✓. The derivation holds at **either** end x (y the
other), with any exact (1), reduced or not, normalized or not. Only positivity, `(h,r)=1`, r odd and `(r,x)=1` are
used. r is odd: if r were even then `4|ph`, so h even, contradicting `(h,r)=1`. `(r,x)=1`: a common prime would divide
`ph`, cannot divide h, and `p|r,x` gives `p|y` and `p²|ph`, so `p|h`, a contradiction.

**`r²(β−U)=4x²(kU−hZ)`.** `hFU=(4kx²+r²)U` and `hFU=h(4x²Z+g)`, with `hg=r²β` ✓. Since `(r²,4x²)=1`,
`4x²|β−U` ✓; so `q=(β−U)/(4x)` is an integer multiple of x ✓.

**(16).**
* `mZ=q²` ⇔ `4m(FU−g)=(β−U)²`, because `FU−g=4x²Z` and `(β−U)²=16x²q²`. Put `TU=d+4m` in
  `F(TU−d)=gT+U−2β` and multiply by U. This gives `4mFU=gd+4mg+U²−2βU`, then use `gd=β²` ✓.
* `U=uy−wx` is the identity `wx=β−U−ux` with `β=u(x+y)` ✓.
* `px=Fy−u`: `Fy=nr(ph+r²)−py`, and `p(x+y)=pnhr` ✓. Then `pUx=yFU−uU=4x²yZ+u²y−uU`, with `uU=u²y−uwx` ✓.
* `q≠0`, since `m,Z>0`; `m>0` is §8's `j>0`, which uses `r²∤h`.

**Cases.**
* `w<0`: `U=uy+|w|x≥y+x=S` ✓.
* `w=0`: `q=u/4>0`, so `x≤q`, `U=uy≥max(x,y)` and `S≤2U` ✓.
* `w>0` forces `q>0`. From `sf(m)a²Z=q²`, compare valuations prime by prime (`v(Z)=v(sf)+2v(q′)−2v(a)≥0` with
  `q=sf(m)q′`). This gives `a|q′`, so `Z=sf(m)b²`, `q=sf(m)ab` and `aZ≥q` ✓. Then `apU>4aZxy≥4qxy=uyS−Uy`. Also
  `uy=U+wx>x` and `uy≥y` ✓, so `apU≥S²/2−US`.

Hence `S²≤2YS+2BXY` and `S≪Y+√(BXY)` ✓.

**Count.** For each S there are `τ₃(S)` splittings and at most Y values of U. `0≠β−U`, with `|β−U|≤S⁴+Y≪X⁴`, fixes x
up to `τ`. Then y, q and u, w are fixed, Z runs over at most `τ(q²)` values, and `p=(4Zxy+uw)/U`. The total is
`≪X^ε·Y·(Y+√(BXY))`, as claimed ✓.

**Band (13).** By the §9 Proposition, `U=3` and m is prime, so `a=1`. `Y=3,B=1` gives `O_ε(X^(1/2+ε))` ✓. The
equality example lies in (13): `g/3>g/4` and `(β−3)²/12>(β−4)²/16`. Its `p≡169 (840)` is hard, so "cannot be pointwise"
is right ✓.

**Corollary** ("almost all p need `U³a>p^(1−ε)`"). Over dyadic `U~Y`, `a~B` with `Y³B≤X^(1−ε)`, the count is
`≪X^(ε′)(X^(2(1−ε)/3)+X^(1−ε/2))`, with `O(log²X)` dyads. Take `ε′<ε/2` ✓. The exceptional set is
`O(X^(1−ε/2+o(1)))`, which is elementary; only a Chebyshev lower bound is needed for "almost all".

**Positive control (r=11, n=x=1).**
* `Z≡−3/4≡2 (11)` gives `F≡4Z/3≡−1 (11)` ✓. `Z≡2 (3)` gives `3|4Z+r⁶` (`r⁶≡1 mod 3`) ✓. `9∤4Z+r⁶` ⇔
  `Z≢2 (9)`, because `r⁶≡1 (9)` ✓.
* Z odd gives `F≡7 (8)` ✓.
* At each odd `l≤B₀` other than 3 and 11, two digits are excluded and at least three remain ✓. The squarefree sieve
  for two affine forms with `≤2` classes mod `l²` is standard ✓. `(F,Z)|r⁶`, so `(F,Z)=1` ✓.
* `h=(p+r³+F)/(rF)` is integral by `p≡−r³ (F)`, `p≡−F (r)` and `(r,F)=1`. Modulo 4 we have `p+r³+F≡3` and `rF≡1`, so
  `h≡3 (4)` ✓. `Fh≡1≡r²`, so k is integral ✓.
* `4ky=(Fh−r²)(hr−1)=ph+r²` ⇔ `hrF=p+r³+F` ✓. `4W=4kr=p+F` ✓ and `Z|W` ✓.
* `16W²≡p²≡r⁶≡−4Z (F)`, and `(Z,F)=1`, so `4J≡−1` with `J=W²/Z` ✓. `U=(4Z+r⁶)/F=3` ✓, `q=(r⁴h−3)/4≍p` ✓,
  `a=q/Z` ✓.
* Theorem F needs `L` to be eight times an odd squarefree number, which the lift mod 121 breaks. The upper count passes
  to the mod-11 class, losing a factor of at most 11 ✓. Choose `B₀` first, then `Z,F`. The constant in (3) is
  independent of L, so the order of choices is legitimate ✓.

**§9 interfaces.** §10 uses from §9 only "(13) ⇒ `U=3`, m prime" ✓. The "Remaining gap" paragraph moved from §9 to
§10 consistently. §9's text after the move is unchanged apart from the `ℓ≥3` and CERTIFIED edits.

## 2. D dispositions

| D item | applied? | check |
|---|---|---|
| F1 `(F,pW)=1` | ✓ | A different proof from D's: `p∤Kn` by (2) at the reduced representative, which is invariant along the orbit. In the unnormalized convention `n_u=n/j` with `j|n`, so `p∤k n_u`. And `p∤x` because `p|x` would give `p|r²`. Valid, and simpler than D's. `(F,pW)=1⇔p∤W` ✓ |
| F2 wording | ✓ | "under (12)" in §0 and in Remaining gap; the trace is now MINWIND §7's `N=Y+Z` |
| F3 certificate / census | ✓ (label route) | The example is CERTIFIED, citing author and D replays. "Only two … (complete census)". No script was committed (see O1) |
| F4 Review line | ✓ | |
| optional `ℓ≥3` | ✓ | |

## 3. Independent replays

These were run from `mktemp -d` (`/tmp/rseede.*`) with `uv run --offline --no-project --with sympy`, under
`ulimit -v 2000000` and `timeout ≤120`, as one process each, each finishing in under 50 s. No scripts were committed.

1. **Symbolic (SymPy).** Eliminating p via (1), I verified 12 identities as rational-function identities in
   `k,n,r,h,x,J`:
   * `hF=4kx²+r²`, `β=uS`, `gd=β²` and `px=Fy−u`;
   * §8's `F(TU−d)=gT+U−2β` and `(FT−1)(TU−d)=n²r²(r²T−h)²`;
   * `r²(β−U)=4x²(kU−hZ)`, `4m(FU−g)=(β−U)²` and all three identities of (16);
   * `4qxy=uyS−Uy`.
2. **Enumerative stress test.** The scope was every prime `p≡1 (4)` below 15000, every odd `r∈[3,45]`, every
   `h≡3 (4)` with `h≤240` and `(h,r)=1`, and every exact packet (1) with `x·y|(ph+r²)/4` and `hr|x+y`. Packets could
   be unreduced or unnormalized, and both ends were used. At each I enumerated **all** Type I completions at W over
   the divisors of `W²` with `F|4J+1`.
   * This gave **36,630 packets, 213,346 Type I landings and 849 primes**.
   * On each landing I asserted the following exactly in integers:
     * the ES triple sums to `4/p`, and U is integral;
     * `j=TU−d>0` with `4|j`, and `4x²|β−U`;
     * the identities (16) hold and `q≠0`;
     * `(sf(m)/p)=−1`;
     * the case claims hold: `w<0⇒U≥S` (1,930 cases), `w>0⇒sf(m)|Z, aZ≥q, apU≥4qxy, 2(apU+US)≥S²` (211,416 cases);
     * the final `S²≤2US+2apU`.
   * There were zero failures. The `w=0` case never occurred, since it needs `4|n`; it was checked by hand only.
   * Smaller runs (`p<600` and `p<4000`) are subsets and also passed.
3. **Positive control, built concretely** with `B₀=13`. The first admissible `(Z,F)` were `(167,590743)`,
   `(233,590831)` and `(563,591271)`.
   * For the first two I found three primes each in the full progression (`p≡1 (8)`, square digits at 3, 5, 7, 11 and
     13, `p+F≢0 (121)`). Their classes mod 840 were 1, 169, 169, 169, 529 and 169. One example is
     `p=956627946121, h=147215, k=21741557656`.
   * Each packet is exact and reduced. Each satisfies `Z|W` and `F|4J+1`, its triple sums exactly to `4/p` as a
     Type I triple, and `U=3`.
   * In each, `a=q/Z` with `a/p` constant: `3.373·10⁻⁶` for `Z=167` and `2.417·10⁻⁶` for `Z=233`. Both equal
     `r³/(4FZ)`, as predicted.
4. **§9 equality example, through §10's lens.** I reproduced `4kxy=ph+r²`, `4W−p=F`, `J|W²`, `U=3`, `m=17`, `mZ=q²`,
   `pU=4Zxy+uw` and `2(apU+US)≥S²`, and the triple sums to `4/p`. For the Lucas certificate:
   * the factorization of `p−1` is as stated;
   * trial division proves `20605873` (to 4539) and `3786869353` (to 61537) prime;
   * `17^(p−1)≡1`, and `17^((p−1)/l)≢1` at all six l;
   * the Euler test gives residues at 2, 3, 5, 7, 11 and 13, and a nonresidue at 17.

   All of this is ✓, and independent of D.
5. **3361 census.** I enumerated all ES triples for `4/3361` (`a∈[p/4,3p/4]`, all divisors of `(pa)²`). There are
   **15 triples, of which exactly 2 are Type II**, with coprime legs `{1,29}` and `{5,34}`. Neither has an odd square
   leg >1 together with a leg divisible by 4, so no (11) transfer exists ✓.

**Count of exact arithmetic checks:**
* about 2.56 M assertions: 213,346 landings × 12 assertions;
* 12 symbolic identities;
* 6 control instances × 10 checks;
* the §9 example (≈20 checks);
* the 3361 census (15 triples).

## 4. Debate and challenge

* **Substance.** §10 is a clean, correct elementary count. It converts §9's one-candidate rigidity into the statement
  that the whole band (13) is a measure-zero mechanism, `O(X^(1/2+ε))` primes, uniformly over all traces, factors and
  representatives. With the control it shows that bounded-U Type I exits at retained W need `a≍p`, and that this scale
  is attained. That is a genuine BARRIER-SCOPED item: it kills "aim for the last band / small U" strategies. It says
  nothing about other Type I landings (large U), which remain the generic case.
* **Strength of the corollary.** `U³a>p^(1−ε)` is not sharp in U. For `Y≫X^(1/3)` the theorem's bound is trivial
  anyway. Only the bounded-U endpoint is shown sharp, by the control. The note claims no more ("sharp scale for bounded
  U") ✓.
* **Quantifier order.** The control fixes F and Z and then chooses p. The note states the opposite order explicitly ✓.
  It is a lower-density statement in fixed progressions, not a construction at a prescribed p.
* **The "concrete remaining test"** (Remaining gap) is a **strict sub-case** of `U=3`, not a characterization.
  * In general `U=3` means `3F=4x²Z+n²r⁶` with `Z=W²/J`, `Z|W²`.
  * The test specializes to `n=x=1`, Z odd and `Z|W`. For `F≡3 (8)`, `n=x=1` forces even Z, which the test excludes.
  * Sufficiency is fine: I checked that the test's conditions reproduce the control computation, and `h≡3 (4)` is then
    automatic.
  * See F1.
* **Falsifier screens F1–F4:** no new exposure. No numerator-8 step, no composite or restricted-zero use. The 3361
  falsifier is used correctly and now with a complete census.

## 5. Required fixes

* **F1 (§10 Remaining gap, "A concrete remaining test…").** Scope it as the sufficient sub-case `n=x=1`, Z odd,
  `Z|W` of the general `U=3` condition `3F=4x²Z+n²r⁶`, `Z|W²`. Optionally note that `h≡3 (4)` is then automatic.
* **F2 (§0 Label).** "fixed-AP PNT (ineffective)" is misattributed, since fixed-modulus PNT is effective. The
  ineffectivity of the control comes from §7 (Siegel). Suggested wording: "…also uses §7 (ineffective) and fixed-AP
  PNT". State that the §10 Theorem and the corollary are elementary; the corollary needs only Chebyshev.
* **F3 (§0 Screening).** §10's Theorem is a count over primes, not a one-prime identity. Write e.g. "One-prime
  identities are §§2,5,8–9 and the per-tuple step of §10", and add §10 to the sentence on prime counts. These counts
  rule out strategies relying on the band (13) at every hard prime.
* **F4 (§0 Result, last sentence).** Add the scope "at retained W of `r>1` packets (any trace, representative or
  convention)", so that it is not read as all Type I ES triples.
* **F5 (§0 Review line).** Add this review: §10 and its §9 interfaces at `7cc6b7267`, with the coverage in §3 here.

**Optional.**
* O1: commit a replay script for the §9 example and the §10 control. The CERTIFIED label currently rests on uncommitted
  author/D replays plus this one.
* O2: notation clashes in §10.
  * `a` is also §8's ET leg and Theorem D's residue.
  * `q` is also §5's prime.
  * `Z` is also MINWIND's p-multiplier in §8's `N=Y+Z`.
  * Rename them, or add a one-line note.

## 6. Not checked

* §§1–7 and the analytic inputs: Theorem D/F's density constants, Siegel and the sieve.
* The squarefree-sieve lower bound in the control: I only exhibited instances. Positive density was not tested
  numerically.
* Asymptotic constants.
* The `w=0` branch of §10, by computation: it had zero instances in range, and I checked it by hand only.
* Packets with `p≥15000`, `h>240` or `r>45` in the stress test.
* Whether the corollary's exceptional set is actually small in data.
