# REVIEW_CHARGE_OPUSD — hostile cross-lab review of z129 CHARGE §5 (and §3 interface) at eed908813

Reviewer: Claude Opus (side agent z129-rcharged), independent of the Astra author.
Object: `git show eed908813:notes/z129/CHARGE.md`; diff `8c30c331b..eed908813` (only `notes/z129/CHARGE.md`: §0 edits, F1 screen and new §5; no scripts or data in the diff).

**Verdict: ACCEPT-WITH-FIXES** for §5 at careful-sketch level (analytic adaptations), line-by-line for the elementary parts (§3 lock, §5.2 gcd/Hamming lemma, compact uniqueness, chain bookkeeping). No CLAIMED proof, no major flaw. Triage **NULL** agreed; STATUS delta **none** agreed.

## 1. Coverage

Checked by hand:
* §3 unrestricted lock, the full proof (both cases, both types, the nonzero dividend in I, `Gu²=R ⇒ G=gb², bd|D`, the second-case contradiction `U | x/g = b²dv`). Correct.
* §3 interface to §5: `p=kt−4U²`, `g=1` (squarefree, divides x), `D=(U,x)`, `W=Bz>1`, both inequalities (2). With `t≤2p^{.05}`, `U<t/5`, `x/k<(t+1)/4`, the larger left side is `≤p^{.5+o(1)}` (the note's §4 bound `p^{.7}` is also safe), `k≥p^{.95−o(1)}`. Correct.
* `k` integral, `0<k<p`, `k≡3 mod 4` (uses `p≡1 mod 4`, true in the Mordell classes, and `t≡3 mod 4` from `t≡−1 mod 4D`).
* gcd identity: `x=k(t+1)/4−U²`; `(U,k)=1` because a common prime would divide p while `U<p` (the note uses this silently, see fix 4); then `(U,x)=(DBz,Ds)=D·(Bz,s)=D` given `(B,s)=1` (B<p^δ, s p^δ-rough, so s is odd even when B=2) and `(z,s)=1`.
* §5.1 exponents: atom mass `O(log L/L^19)` on `[Y,Y(1+1/L)]`; GRH mean `O(L^{−7})` (sharp ψ-bound with sign twist of conductor divisible by p, nonprincipal since `p∤A`); `(L^{−7})^{J−2}≤p^{−.00875+o(1)}` at `J=J₀/2`; class error `φ(A)p^{−.0087}≤p^{−.0067}` for `A≤p^{.002}`; `β(l)=1/l` (l|M), `1/(l−1)` otherwise, `β(2)=1/2<1` (this is why `2|M` matters), dimension one, `V(p^δ)≫1/L` uniformly in D; total remainder `≪L·p^{−.005}+L³ log L·L^{−19}`; sieve parameter `s=.001/δ>10`. Correct.
* §5.2 Fourier adaptation: the multiplier `(4DB)^{-1}` and division by 2 rescale each CRT coefficient by a fixed unit mod each prime, translation by `−1/2` is a phase; `PM≤p^{.00625+o(1)}` (worst J=J₀), remaining means `≤p^{−.00766}` (worst J=J₀/2); for each fixed J the ratio is `p^{−c}`, so `(1+o(1))/φ(PM)` holds. Mean |cos| `≤(1/2−1/(2(ρ−1)))^{1/2}`, `2^{−n/2}=e^{−.0433J}`; only `o(J)` retained primes divide `j≤e^{.005J}`. Markov/union/Erdős–Turán as in DEFECT §3. Failure mass `e^{−.015J}=o(1/L)` and repeats `O(J² log L/L^{19})=o(1/L)` against rough-s mass `≫1/L`. Correct.
* Interval: `z=1+2j`, `t/(6DB)<z<t/(5DB)` has normalized j-length exactly `1/(60DB)≥e^{−ηJ₀}/60`, beats discrepancy `e^{−.0025J₀}` for `η<.0025`.
* **Hamming gcd** (focus): s depends only on the tuple, not on signs, so no circularity. `ω(s)≤.05/δ`. Freezing all but `a=⌊δJ⌋` signs fixes z mod `t/Q`; `Q≤2p^{.05δ}<p^δ<l`; distinct z in a subcube satisfy `z−z′=2m·t/Q`, `0<|m|<Q`; `l∤2t` and `l>Q` give at most one z per subcube divisible by l. Excluded fraction `≤ω(s)2^{−a}≤O_δ(e^{−.3466δJ₀})`, negligible against `1/(60Z)` since `η<δ/100`. Correct (wording fix 2).
* Compact uniqueness against REMDESC §1's state definition (`G` squarefree, `u<v`, `k|u+v`, `x/G=uv+ke`, `e≥0`): `Gu≤2x/k<t`, `Gu²<k/4` forces `Gu²=U²`; with `G=b²`, `x≥G·uv+Gke` gives `jbU+Ge≤(t+1)/4`, so `jb=1` as `U>t/6`. Then `e=(t+1)/4−U∈(t/20+1/4, t/12+1/4)`; (6) holds (loosely).
* **Chain/adaptive quantifiers** (focus): the Theorem is `∀J∈[J₀/2,J₀] ∀D,B (DB≤Z) ∃lock`. Every error term I traced is uniform in J,D,B (M=4D≤4Z=p^{o(1)}; deleted primes `≤ηJ₀`; sieve density bounded by `1/(l−1)`; interval length `≥1/(60Z)`), so the large-p threshold is absolute and adaptive choice of `(D,B)` from the previous output is legitimate. Drop per step: `W′/W≤(12/5)L^{−20}` since `t′/t≤2L^{−20}` and D is nondecreasing; same for e. Doubling chain: `D=2^i`, `B=r=2`, `W=2z` (z odd) so r|W; length `min(J₀/2, log₂Z−2)≈ηJ₀/ln2`. Marker-prime chain: `m≤ηJ₀/log(2L)`. `W≥p^{.025}/(6Z)`. All correct.
* F1 screen rewrite: at `p=n²`, `(−p/q)=(−1/q)`, so split primes are `1 mod 4` and their product cannot be `−1 mod 4D`. Correct and also the operative obstruction for §5.

Independent replay (scratch `mktemp -d`, uv, `ulimit -v 2000000`, single process, <90 s; scripts not committed per instructions):
* `lock.py`: 60 random instances satisfying (2) with `t∈[7,80]` prime `3 mod 4`, `U=DW` (`D|(t+1)/4`, `W≤7`), squarefree `g|(t+1)/4` (42 with g=1, 18 with g>1), prime `p=kt−4gU²≡1 mod 4` up to ~10^12. Brute force over **all** `G|x` (nonsquarefree included), `d|x/G`, `h≤W`, both types: 60/60 have minimum exactly W, no lift with `h<W`, every minimizer Type II with `Gu²=R`, the exhibited `(g,U)` among them. gcd identity `(U,x)=(U,(t+1)/4)` 42/42. Three instances with `t/6<U<t/5` (p=5118111437, 421400465737, 908739552509): full REMDESC Type II state enumeration at k gives exactly one state, `(G,u,v,e)=(1,U,k−U,(t+1)/4−U)`.
* `ham.py`: 91,648 (subcube, prime l>Q, l∤t) checks with t a product of 5 split primes, a=2 unfrozen: zero violations, all `z=1+2j` odd roots of `4(DB)²z²≡−p`. This is a weak check (most l divide no z); the lemma rests on the hand proof.

Not checked: §§1,2,4 (unchanged in this diff; only the shared §3 used by §4/§5 was re-proved); DEFECT §3 itself, SWAP, GRH inputs, the fundamental-lemma constants; effective onset; priority beyond reading RETUNE §0. No analytic numerics (the regime is astronomical).

## 2. Substantive critique

1. **The chain has no dynamics.** Because the Theorem is uniform in arbitrary `D,B≤Z`, each level is built independently from the triple `(J,D,B)`; "choose a divisor r of the preceding W" only constrains the integer prescribed, as RETUNE §0 already says for its own chain ("choosing it after factoring the old root adds no strength"). The doubling chain is the one-parameter family `J↦(J, D=2^{J₀−J}, B=2)`, with no relation between consecutive roots, levels or debts. The note half-says this ("paid divisibility, not a label"), but the §0 Result line ("successive doublings of credit") invites a descent reading. The paid amount is `≤Z=p^{o(1)}` against debts `≥p^{.025−o(1)}`.
2. **"Not a way of funding any unmarked factor"** overstates the negative: r may be *any* divisor of W with `Dr≤Z`, including small unplanted factors of z if they exist. What fails is guaranteed funding of the unplanted part, or of anything larger than Z.
3. **Novelty relative to RETUNE** is the exact *unrestricted* minimum (all credits, both types) via §3 and the unique compact state, plus `≫L/log L` stages with GRH instead of `√(L/log L)`. That is a real but modest increment, correctly triaged NULL.
4. **Scale.** `δ<10^{−4}` and `η<δ/100` force `η<10^{−6}`; even `Z≥4` (one doubling) needs `J₀≳1.4·10^6`, i.e. `log p≳10^{10}`. The note gives no onset statement (DEFECT does).

## 3. Required fixes (by location)

1. **§0 Result** (and/or Scope): add that the §5 levels are independently constructed for prescribed `(J,D,B)`, the carried credit is `≤exp(η log p/(400 log log p))=p^{o(1)}` against debts `≥p^{.025−o(1)}`, and consecutive levels share nothing but the prescribed divisibility.
2. **§5.2 Hamming sentence**: "Two distinct representatives `0<z<t`…differ by a nonzero multiple of `t/Q`" → z ranges over `(0,2t)` as `1+2j`; state `z−z′=2m t/Q`, `0<|m|<Q`, and `l` odd, `l∤t`.
3. **§5 Theorem**: say explicitly "for all p beyond an absolute threshold, uniformly in J, D, B", since the Consequence applies it adaptively about `J₀/2` times.
4. **§5.2 gcd line**: insert `(U,k)=1` (a common prime divides `p`, `U<p`) before `(U,x)=(U,(t+1)/4)`.
5. **§5 Consequence**: replace "or a way of funding any unmarked factor" with "it does not guarantee funding of any unplanted factor, nor of any amount above Z", and add RETUNE's caveat that choosing r after the previous level adds no strength.
6. **§5 constants**: "Fix first `η≤.0001`" is superseded by `η<δ/100<10^{−6}`; state the final constraint once and add a no-effective-onset / astronomical-scale sentence as in DEFECT §0.
7. **§5 statement**: define "sorted compact Type II state" by pointer to REMDESC §1 (G squarefree, `u<v`, `k|u+v`, `e≥0`). Optionally tighten (6) to `t/20<e<t/12+1/4`.
8. **§5.1**: the prime variable `ρ` in `(−p/ρ)=1` clashes with `ρ=10^{−10}` of §§0,2; rename.
9. **§0 Label/Review**: add "careful-sketch level for the adapted equidistribution (§§5.1–5.2)" and update the Review line with this file.

Triage: NULL (partial descent only). STATUS delta: none. FRONTIER: at most merge into the existing RETUNE-type §6 line ("prescribed partial credits at independent levels"); no new barrier.
