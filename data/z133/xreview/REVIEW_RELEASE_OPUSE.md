# Hostile Opus review E of RELEASE: the Δ `2a483f9d0..8fd12e62b`

Reviewer: Claude Opus (cross-lab review of Astra work), side agent `z133-rreleasee`.
Pin: `notes/z133/RELEASE.md` at `8fd12e62b`, checked **only** against `2a483f9d0`. The Δ touches only the note
(12+/8−). It changes no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor wording and scope points and none blocks. I found no mathematical
error in the Δ. Three changes repair real weaknesses in the parent text: the lock cancellation in §3, the uniformity in
m in §3, and an unsupported sentence in §2. The new §4 paragraph is correct relative to COVER §§2–3 and HUB §5. Its scope
statement is honest. Triage is unchanged: **BARRIER-SCOPED**, STATUS delta none. No CLAIMED proof, no major flaw, no
service issue.

## 1. Δ map and line-by-line check

| # | location | change | assessment |
|---|---|---|---|
| 1 | §0 Label | adds the COVER §§2–3 dependence (and, via HUB, GRH/Hughes) for §4's optional 16-condition | Correct and needed. COVER is GRH-free (its §0), and HUB §0 lists GRH and Hughes. The labelling is accurate. |
| 2 | §1 | reduced-split convention; unreduced lifts are `(la,lb,lt,F/l²)` | Correct (§2 below). Minor overstatement (F1). |
| 3 | §2 | replaces "neither row suffices … with only shift price bounded" by an explicit non-claim, pointing to EIGHTH §§1–4 and its Schinzel-H examples | Good. The old sentence asserted something that was not proved here. EIGHTH §0/§§2–4 are indeed CONDITIONAL on Schinzel H. |
| 4 | §3 criterion | "Fix m, take p large" becomes "take p large, **any** `1≤m≤p^.02`" | Legitimate. All bounds are uniform in m: `t w=hmw≤m·h²w≤p^.08`, `E w≤y·hm·w·h≤p^.14` (from `α≤y`, `t=hm`), and the ratio `256·Y E⁵ w⁷/p≤O(p^−.06)` has an absolute constant. The old order of quantifiers was the defect. |
| 5 | §3 lock | the vanishing case in I is now `D Y=4J w l² z²` via `J l V=E D w`, so `w|D` | **Real fix.** The old route `w²|V ⇒ w|D` fails if `(w,E)>1`: from `V=EDw/(Jl)` one gets only `w|ED`. The new identity is pure algebra (multiply `YV=4Ew²lz²` by `Jl` and cancel E). I checked it by hand, together with `(D,w)=1` from `p=(4Ew−Y)D−w` and `w≥3` from `w=k′≡3 mod 4`. |
| 6 | §4 new ¶ | `16|c` can be imposed on HUB §5's good `(b,s,e)` by COVER §3 with `D=16` | Correct (§3 below). Precision nits in F2. |
| 7 | §9 | "occurs at most at" | Wording only. |

## 2. §1 unreduced lifts (Δ #2)

* **Hand check.**
  * `C=(F/l²)(la)(lt)` holds.
  * `n(lb)=p(lt)+la` holds.
  * `R′=Ca/t`, `k′=(la+lb)/(lt)` and `x′=(F/l²)(la)(lb)` are unchanged.
  * The credits become `(F/l²)·gcd(la,l²ab)=Fa/l` and `Fb/l`.
  * There is no other non-reduction: a prime dividing a and b divides `pt`, and `p∤a` since `a|C`, `p∤C`.
  * The loss `(Gd)/(Gd,Fa/l)` is at least `(Gd)/(Gd,Fa)`, and `y|Fa/l ⇒ y|Fa`. So "upper thresholds on the allowed
    loss work unchanged" holds.
  * The caveat that exact losses can change is correct. §3's "losing exactly m" is now explicitly reduced-split, and it
    agrees with (3): `t=hm`, `h|m` gives `t/(h,t)=m`.
* **Replay** (`/tmp/relrev.h7fXXs/chk.py`, under `ulimit -v 1e6` and `timeout 45`, one process):
  * The script took every prime `p≡1 (4)`, `p<4000`, every `2≤C<min(200,p/4)` with `n<p`, `p∤n`, and every factorization
    `C=F·a·t` (with no coprimality imposed) for which `n|pt+a`.
  * That gave 4,343 splits, 721 of them unreduced.
  * In every case `l²|F` held, the reduced `(a/l,b/l,t/l,Fl²)` reproduces the same `x′,k′,R′` and the last denominator,
    and both credits are divided exactly by l. There were **0 failures**.

## 3. §4 "What can be imposed after choosing the label?" (Δ #6)

Each input was checked against the cited text at `8fd12e62b`:

* **Exceptional set.** HUB §5 deletes "COVER §2's exceptions at `A=30,K=2`". COVER §2's theorem is simultaneous over all
  s, over all `1≤D≤L^K` coprime to n and over `j∈{±D,±D⁻¹}` (one union bound inside its proof). So `D=16≤L²`, odd n, needs
  no new deletion. The claim "no further exceptional set" is **correct**.
* **Hypotheses of COVER §3.** `s≤L^σ` with `σ≤.362<γ=.363`, `K=2`. The ⌊ρw⌋ exponent-one M′-primes are HUB §5's
  `ω_{M′}(n_s)=⌊ρw⌋` plus its deletion of M′-prime squares. HUB's e is a product of M′-primes of b with `−pe` square at
  `n_s`, and `τ=1−10⁻⁷` matches COVER's `η`. All are inherited.
* **Length.**
  * The requirement is `16 n L^−γ≤X L^−θ`, with `n<8X L^σ`. This needs `128 L^{σ+θ−.363}<1`, and `σ+θ` is `.36` or
    `.3622`, so it holds eventually.
  * For calibration (my computation): this needs `log L>1617` in row 1 and `>6065` in row 2. It is ineffective, but no
    more vacuous than HUB itself ("numerically vacuous", HUB §0).
  * The containment `(XL^−θ,2XL^−θ)⊂(1,b)` holds since `b>X`.
* **The lift.** With `c=16z` the lift of COVER §3 is unchanged. `nV=p+dc²` with n and p odd gives V odd, and `(V,c)=1`
  because a common prime would divide p. So the debt is exactly c and the minimum is unrestricted (CHARGE §3 as in COVER
  §3). "Not necessarily the same level" is correct, since k depends on c.
* **Reduction of (7) to `c|bs, 16|c`.** The quoted e consists of primes `>L²⁰`, so it is odd. `u=bs/c≤2L^{σ+θ}=O(L^.37)`,
  so `(e,u)=1`. Then `c|bs=uc` forces `e|c`, and `16e|c` follows. Correct.
* **Replay of (7) sufficiency** (`chk2.py`): small toy p (every 37th prime `≡1 mod 4` below 200,000), `e∈{1,3,5,7}`,
  `16e|c`, `u≤5`, `C=cu`, and `n|c²+4pe`. Taking `t=u`, `a=c/(16e)` gave `at|C` and `n|pt+a` in all 75 cases, with 0
  failures. Only sufficiency was tested, not necessity.

## 4. Required fixes (minor, by location)

* **F1, §1 convention sentence.** "the most credit available in the indicated orientation of this payment" is proved only
  among the split lifts `(la,lb,lt,F/l²)` of this triple with root a (resp. b). It is not proved over every Type II lift
  at level k′. Say "the most credit among the split lifts of this payment in the indicated orientation".
* **F2, §4 new ¶.**
  * (a) State explicitly that passing (7) needs `c|bs` and `16|c` **jointly**, hence also `16|bs`. Only the second
    condition is shown to be imposable, so the reader should not take the "selectable parity" (the commit title) to be a
    near-pass.
  * (b) Make "preserving the earlier transfers" precise: the first drop `H→b` and the second drop with `c` in the same
    interval (row 1 `b/c>L^.09/2`). The row-2 count of `(c,e)` pairs also survives, because HARMONIC's thinning does not
    use how c was chosen in the interval. Better to say this than to leave it implicit.
  * (c) Optionally mark the eventual length margin as ineffective (thresholds as in §3 above).
* **F3, §0 Review line.** It still says "none". Update it on integration to cite the RELEASE reviews (OPUS, OPUSB at
  `109214b5c`, and this one at `8fd12e62b`).

## 5. Coverage and what was not checked

* **Checked:** every hunk of the Δ, line by line. For context I also read §1 (2)–(3), the §3 criterion and lock, §4 (7)
  and its proof, COVER §§2–3 in full, HUB §0/§5 interfaces, and EIGHTH §0 (Schinzel-H scope).
* **Replayed:** the two toy scripts above (seconds, <1 GB, scratch in `mktemp -d`), and the margin exponents.
* **Not checked:**
  * the unchanged proofs of §§2, 5–9, and §3's necessity and separation;
  * COVER §1/§2 proofs and HUB §§1–5 proofs (taken as interfaces);
  * asymptotic tests, priority, or EIGHTH's Schinzel-H constructions;
  * fix requests in earlier reviews of `2a483f9d0` (none found in the repo).

Triage: BARRIER-SCOPED (merge with HINGE/EIGHTH), STATUS delta none, unchanged by the Δ.
