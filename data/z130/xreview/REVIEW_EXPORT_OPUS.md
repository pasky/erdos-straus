# Hostile Opus 5.5 audit of the z130 master export

Reviewer: Claude Opus 5.5 (side agent z130-rexport). Object: `7573b453a`, diff `17a4f6ec8..7573b453a` of `STATUS.md`,
`WAVES.md`, `FRONTIER.md`, `OPERATIONS.md`, checked against `notes/z130/{HEIR,TWIST,FAN}.md` and the five reports in
`data/z130/xreview/` at that pin. The placeholder "Export review pending" (WAVES z130 R) is ignored as instructed.

**Verdict: ACCEPT.** No serious problem. I found no CLAIMED proof of ES, no promotion of a NULL item, no label upgrade and
no change of scope. Every changed master-file claim matches its source note.

## Checks
* **STATUS.** Only the "Last wave included" line and "Paused after z130" change. That is correct: all three notes are
  triaged NULL for STATUS with delta none, and the gate (AGENTS §3) sends NULL to WAVES only. 250 lines, at the cap.
* **Review count.** "Five independent Opus 5.5 specialist reports" is correct: HEIR A+B, TWIST A+B, FAN. All are
  ACCEPT-WITH-FIXES, at `bdaa9c043`, `95967d104` and `10c22c875` respectively. The authors are Astra (HEIR, TWIST) and the
  director (FAN), so the reviews are cross-lab. HEIR is unchanged after `d876f4ba8`, which is the pin FAN and TWIST §4 use.
* **HEIR (FRONTIER §7, WAVES).**
  * R=⌊.04w/log w⌋ is ≍log₂p/log₃p. ✓
  * Its later rounds are conditional on the Jacobi tests (1), and (1) is equivalent to the existence of a Type II lift. ✓
  * Only the launch test is a single bit, and the launch happens on HEIR's own thinner Ω ("separately prepared"). ✓
  * The final debt X_{R+1}=p^(.05+o(1)), since ΣJ_i=O(L^.8). ✓
* **TWIST.**
  * Supply: outside o(|Ω|/w) of BIT's original Ω, at ≫|Ω|/log₂p arrivals. ✓
  * For s and M ≤ L^.0001, the classes are arbitrary. ✓
  * c∈(Y,2Y), Y=XL^(−.0001), so b/c∈(L^.0001/2, 2L^.0001). FRONTIER's "≍(log p)^.0001" is therefore exact. ✓
  * WAVES says "weaker drop than BIT". ✓
* **FAN.**
  * A≤X^.1=p^.005. ✓
  * The full previous price is paid for A≤exp(.001J). ✓
  * The credit is smaller than the first debt (b>X>A), so this is a rise and then a drop, not two drops. ✓
  * Both WAVES and FRONTIER say so.
* **OPERATIONS.** The pause, the authorization quote, the lanes, local-only status and the no-push/no-submission lines are
  consistent with WAVES. Usage of 50% Codex at export equals the normal stop, and the entry records that.
* **FAN §4 replay** (the only post-review addition). Scratch `mktemp -d`, `uv run --offline --no-project python -B`,
  `ulimit -v 680000`, `timeout 20`, exact integers, under 1 s.
  * Primality witness:
    * 840·2^140 | p−1 holds; in fact v₂(p−1)=144.
    * 11^((p−1)/2) ≡ −1 mod p.
    * p < 2^280; p has 176 bits.
    * So every prime q|p has 2^144 | q−1 > √p, and the Pocklington/Proth-type argument is valid. p≡1 mod 840.
  * Identities: n=4bs−1=119663=17·7039; t=103≡4A−1 mod 8A; ℓ=13 is odd.
  * Both rows (103,1,2,14958) and (119663,3,9972,11) give the following, with u=dh, R=Gu², k=(p+4R)/label:
    * k is integral, k≡3 mod 4 and 0<k<p;
    * 4 | p+k, G | x, g is squarefree, (u,x/G)=d and W=h>1.
  * Both strict inequalities of CHARGE §3 (2), cleared of k², hold for both rows.
  * Credits are 2 and 29916=bs; debts are 14958 and 11. This matches the note.

## Required fixes
None.

## Optional fixes
1. FRONTIER §7, "Force a second whole-debt move": after "FAN.md §§1–3 forces one such ready exit with prescribed incoming
   credit", add "(≤p^.005, at FAN-constructed b, not an actual arrival)". This would stop a reader from taking the exit
   as starting from an actual decreasing step. FAN §1 says this explicitly ("Our starting b need not be reached by any
   decreasing step").
2. FAN §4 could say "2^144" (the true valuation) or "2^140 (indeed 2^144)". The current text is correct as stated.

## Not checked
* I did not rederive HEIR, TWIST or FAN, or the inherited analytic inputs: GRH prime-character bounds, the BIT supply, the
  SIGN rank, the CHARGE lock proof.
* I made no onset, asymptotic-sampling or bank replay, and no priority check.
* Other FRONTIER sections and the unchanged parts of STATUS were spot-checked only.
* The "Export review pending" wording is left to the director.
