# REVIEW_SMALL_OPUSC — hostile cross-lab review of `notes/z131/SMALL.md` §§4–5 at `e9f9ad99a`

Reviewer: Claude Opus (Pi side agent z131-rsmallc), reviewing Astra-authored work. Fresh audit; the old §§4–5 at
`5ef6433e8` were ignored apart from reading the diff for context.

**Verdict: ACCEPT-WITH-FIXES** (fixes are wording and notation; I found no mathematical error in §§4–5).
**Triage: agree NULL.** Optionally one BARRIER-SCOPED line in FRONTIER §6 (see end). No CLAIMED proof, and nothing that
touches ES globally. STATUS delta `none` is correct.

## 1. Coverage

Checked by hand, line by line:
* §1 set-up as used by §4: (2) (`kλ=V+dh²`, `nV=pλ+dh²`, `(h,V)=(h,λ)=1`), the three-term identity, `p∤n`, and the
  §1 equivalence "(3) at t=1 ⇔ an ES completion retaining pC", including the converse without coprimality, and that p|C
  causes no trouble.
* §4 in full: the integrality of E, A and B; `AB=GwE²`; the sign argument; the 2-adic exclusion of `E=0`; (12); both
  orientations; the descent (11), its invariance (I re-derived that the form `DX²−DUXm−Um²` is preserved), its
  termination, the gcd and parity conclusions; sufficiency, including `aJ|m` along the orbit and `n|p+4R′` via
  `4R′≡16Gd² mod n`; uniqueness; and the cubic corollary (13) with its equality case.
* §5: Example 1 (`n=λ³−λ−1`, and a lift exists under the stated CRT: `λ³≡d mod n`); Example 2; "Every depth" (I checked
  that `p≡−4λ² mod n` is right at *every* orbit term, not only at depth one: (9) with `a=J=1` gives `λ²≡4Gd²`, hence
  `λ³≡d mod n`); the "all divisors of p+16" paragraph and its counterexample corollary (mod-8 bookkeeping).
* §0 claims, label, scope, and the F1 screen. I re-derived F1: `(r/n)=1` for every `r|C`, so `(p/n)=−1`.

Not checked: §2 (Lemma (5)), §3 (drop formula (7) and "Global consequence"), the proof of CHARGE §3 (cited as a lock;
I checked only that its hypotheses (2) match SMALL's data with `R=4Gd², D=d, W=2`), Dirichlet/CRT (standard), the
★ solubility remark, the F2–F4 screens beyond reading them, and priority. Vieta-jumping descents of this kind are
classical, and no novelty claim is made.

## 2. Independent replay (scratch under `mktemp -d`, Python via uv, `ulimit -v 2e6`, each run under 25 s)

The completion test is a **direct brute force** of `n/(pC)=1/a+1/b` over `a∈[pC/n, 2pC/n]`, so it is independent of the §1
lemma. The exceptions are the two very large §5 instances (marked †). These use the coprime-divisor criterion
(`a′b′|N`, `num|a′+b′`), which I proved by hand in §1.

| test | scope | result |
|---|---|---|
| exhaustive h=2 lifts | all primes `p≡1 mod 4`, `p≤15000`; all `k≡3 mod 4<p`; all squarefree `G|x`; all `d|x/G` with `x/(Gd)` odd and `k|p+16Gd²` | 25,473 lifts: 7,686 predicted pay (7,673 initial `λ|d`, 13 noninitial), 17,787 predicted no-pay. **0 mismatches** against brute force. Every payer has exactly one unordered pair, containing `x−a`. Orbit form (10) agrees with (9) in every case. (13) is never violated. No case has the identity of (9) true and its inequality false. |
| orbit-constructed lifts | `G∈{1,2,3,5,6}`, `a∈{1,2,3}`, `J∈{1,3,5}`, depth ≤3, `n≤3·10⁵`, two primes `p≤4·10⁶` each with `pλ≡−4d mod n`, `p≡1 mod 4` | 28 lifts, **0 bad**: unique completion, containing `x−a`, with `(a,J)` recovered |
| random lifts | 302 lifts with random `G≤10`, odd `λ<40`, `d<4λ+5` | 50 predicted pay, 252 no-pay, **0 bad** |
| §5 p+16 | all Mordell-class primes `<2·10⁵`, every divisor `n≡3 mod 4` of `p+16` | 678 pairs: 296 with `n≡7 mod 8`, all pay; 382 with `n≡3 mod 8`, none pay |
| §5 Ex 1 † | `G=210, λ=841, d=842`, `n=594,822,479=λ³−λ−1`, p a 37-digit prime with `p≡1 mod 840` | unique split of `n/(pC)`, `x−1` among the denominators. At this p only the first inequality of CHARGE (2) holds, so the x-lock is **not** tested here; the note says "sufficiently large p" |
| §5 depth 2 † | `G=210`, `λ=708121`, `d=708963` | unique split, `x−1` among the denominators |
| §5 Ex 2 † | `G=1, λ=5, d=42, r=11`, `p=77523600000204633241` (≡1 mod 840, ≡−1 mod 11) | both CHARGE (2) inequalities hold; **zero** splits for `n/(pC)` and **zero** for `k/(px)` (x factored by Pollard rho) |
| simplified (9) | 299,500 triples `(G,λ,d)` | (9) ⇔ `a≥1 ∧ 4Gd·m = a((λ/J)²−1)`, `m=d−aλ`: 0 disagreements |

## 3. Line-by-line findings

**Mathematics.** I found no error. The points I attacked hardest all hold:
* *Negative orientation.* `m=λ−4βd≥1` is odd, which needs only `β<Gλ` (from `4wz²>0` and `λ<n`). Since `D=4β` is
  even, the descent preserves the parity of m and must end at `m=0`, so this orientation is empty.
* *The descent step `m′≤−1`.* `D>4Gm` gives `XX′<U(m+1)/(4G)≤Um/2<X`, using `G,m≥1`. This is correct.
* *Uniqueness.* A is forced to equal a. Then `wy²=4Gd²−an` and the ratio `y/z` are fixed, so the reduced coprime pair is
  fixed up to order. Brute force confirms exactly one unordered pair in all 7,686+28 payers.
* *`E=0` exclusion.* This needs `t=1, h=2`: `Gλ²=4wz²` with λ odd contradicts G squarefree. It is genuinely
  size-free, as claimed.
* *The cubic bound.* After `k≥1` updates, `4GJ²M≤L−1` (equality only at the first update) and `4c≤L−1`, so
  `n+1≤L³−L`. At `n=λ³−λ−1`, λ|d is impossible (it would force λ|λ²−1), so equality is exactly the one noninitial pattern.

**Required fixes (wording and notation):**
1. **§4 Theorem (9), redundancy.** The inequality `d/λ<a+1/4` and `a≥1` are both implied by the identity. With
   `m=d−aλ`, the identity reads `4Gd·m=a((λ/J)²−1)`, and (11) then forces `m<λ/(4GJ²)`. If `a=0`, the identity reads
   `4Gd²=0`. Either state (9) as the single identity `4Gd(d−aλ)=a((λ/J)²−1)` (I checked this equivalence on 299,500
   triples), or say "(the inequality is implied; listed as a cheap pre-filter)". As written, a reader might think that the
   inequality is an independent condition.
2. **§0 F2 row.** "integer steps on both orientations of (10)" is inaccurate. (10) is the positive orientation only; the
   negative one is (11) with `X=d, U=α, D=4β`. Reword to "both orientations of (11)".
3. **§4 notation collisions.** In one note, A, B, E, L, a, b, D, X and m each carry two to four unrelated meanings:
   * the §2 signed integers versus the §4 A, B, E;
   * §1's split `a,b`, §2's `a,b>0`, §4's `a=⌊d/λ⌋` and `b=GJ²`;
   * `B(v)` in §3;
   * `L` in §2 versus `L=λ/J` in (13);
   * D in (7) and (11).

   This makes the line-by-line check needlessly error-prone. At minimum rename §4's sign variables, for example to
   `A₂,B₂,E₂`, or state "symbols local to §4" at its head.
4. **§4 "Every completion yields the same A".** Add the half-sentence that the negative orientation is empty, so every
   completion is positive and `A=a` is forced. That is the actual reason.
5. **§5 Example 1.** "x has no completion" holds only for p beyond the CHARGE (2) threshold. At `G=210` this is roughly
   `p>10⁴⁰` (my 37-digit instance still fails the second inequality). Say "for p beyond the explicit CHARGE §3 (2)
   threshold", and note that the onset is effective, if astronomically large.
6. **§0 Review line.** Update it from `none` to list this and the other reviews. §§2–3 remain unreviewed here.

**Label and scope.** `PROVED (elementary)` is correct for §4. For §5 it is correct relative to Dirichlet and CHARGE
§3, with prime existence by Dirichlet only. The scope sentence ("not a proof of supply… or disproof of ES") is accurate.
§5's p+16 corollary is correctly confined to the static denominators `p(n+1)/4` for `n|p+16`. Nothing in §§4–5
constrains a global minimizer, and the note says so ("Remaining gap").

**Triage.** NULL is right for the classification itself: it is a pointwise criterion at one retained label. An optional
FRONTIER §6 one-liner, BARRIER-SCOPED and merged with any existing debt-two or complementary-label line, could say:
"At Type II debt two, the complementary label `p(n+1)/4` pays iff (9); in particular never when `d<λ` or when
`n>λ³−λ−1` and `λ∤d`; at a hard prime no divisor `n≡3 mod 8` of `p+16` pays there (SMALL §§4–5)."
