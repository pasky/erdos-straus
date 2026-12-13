#!/usr/bin/env bash
# Replay of the Opus independent z99 P-walk verification (REVIEW_DESCENT_OPUS2.md).
# Run from the repository root:   bash data/z99/xreview/pwalk_opus_run.sh [full|quick] [nobox]
#   full  (default): short walks i=0..5, long walks L=1..39  (~420 s wall incl. controls, 2 procs)
#   quick: short i=0..4, long L=1..30 (mechanics check, seconds); the zero checks still apply
#   nobox: skip the optional box brute forces (most expensive control; core evidence unaffected)
# Every background job is waited on by PID; any nonzero exit, missing summary line or nonzero
# survivor/hit count aborts with an error.  At most 2 compute processes; ulimit -v 6000000.
set -euo pipefail
MODE=${1:-full}; BOX=${2:-box}
D=data/z99/xreview; O=${OUT:-/tmp/opus_replay}; mkdir -p "$O"
ulimit -v 6000000
die(){ echo "FAIL: $*" >&2; exit 1; }
g++ -O2 -std=c++17 -o "$O/pws" "$D/pwalk_opus_short.cpp" -lgmp
g++ -O2 -std=c++17 -o "$O/gen" "$D/pwalk_opus_gen.cpp" -lgmp
g++ -O2 -std=c++17 -o "$O/box" "$D/pwalk_opus_box.cpp"
gcc -O2 -std=c17 -o "$O/pwl" "$D/pwalk_opus_long.c" -lgmp
uv run --offline --no-project --with sympy python "$D/pwalk_opus_identities.py" > "$O/ident.log"
grep -q '] True$' "$O/ident.log" || die "symbolic identities"

if [ "$MODE" = quick ]; then IMAX=4; LA=1; LB=29; LC=30; else IMAX=5; LA=1; LB=38; LC=39; fi

# ---- short walks: both stop weights in parallel, waited by PID ----
: > "$O/short.log"
for i in $(seq 0 $IMAX); do
  timeout 1800 "$O/pws" "$i" 1 "$O/stops_${i}_1.txt" > "$O/s_${i}_1.log" & p1=$!
  timeout 1800 "$O/pws" "$i" 5 "$O/stops_${i}_5.txt" > "$O/s_${i}_5.log" & p5=$!
  wait "$p1" || die "short i=$i beta=1 exit $?"
  wait "$p5" || die "short i=$i beta=5 exit $?"
  for b in 1 5; do
    L="$O/s_${i}_${b}.log"
    grep -q "^i=$i .*beta=$b .*HITS=0 " "$L" || die "short i=$i beta=$b: missing summary or HITS!=0"
    grep -q "R0%17^5==0:0 R0/T0=17^k:" "$L" || die "short i=$i beta=$b: mod 17^5 survivor"
    # the only exact power-of-17 start allowed is the L=1 non-hit at i=1
    if grep '^POW17' "$L" | grep -qv ' L=1 '; then die "short i=$i beta=$b: power-of-17 start with L>1"; fi
    cat "$L" >> "$O/short.log"
  done
done
cat "$O"/stops_*_*.txt > "$O/stops_all.txt"

# ---- long walks ----
timeout 1800 "$O/pwl" $LA $LB > "$O/long_a.log" & pa=$!
timeout 1800 "$O/pwl" $LC $LC > "$O/long_b.log" & pb=$!
wait "$pa" || die "long $LA..$LB exit $?"
wait "$pb" || die "long $LC exit $?"
cat "$O/long_a.log" "$O/long_b.log" > "$O/long.log"
n=$(grep -c '^L=[0-9]* pairs=[0-9]* survivors=[0-9]* fullhits=0$' "$O/long.log") || true
[ "$n" -eq "$LC" ] || die "long: expected $LC summary lines with fullhits=0, got $n"
if grep -q '^HIT' "$O/long.log"; then die "long: HIT"; fi
# square-window survivors are allowed only below L=17 (L=2 has one, with non-integral e: no CAND line)
s17=$(awk -F'[ =]' '/^L=/{ if($2>=17 && $6!=0) c++ } END{print c+0}' "$O/long.log")
[ "$s17" -eq 0 ] || die "long: square-window survivor at L>=17"
if grep -q '^CAND' "$O/long.log"; then die "long: integral-e candidate (inspect)"; fi

# ---- completeness control 1: brute-force off-power instances, walked forward ----
if [ "$MODE" = quick ]; then G1="2000000 24 4 1"; G0="20000 200 6 0"; else G1="200000000 24 4 1"; G0="100000 1000 6 0"; fi
timeout 1800 "$O/gen" $G1 > "$O/gen1.out" & g1=$!
timeout 1800 "$O/gen" $G0 > "$O/gen0.out" & g0=$!
wait "$g1" || die "gen1 exit $?"
wait "$g0" || die "gen0 exit $?"
timeout 1800 "$O/gen" 2000000 48 8 1 > "$O/gen2.out" || die "gen2"
for f in gen0 gen1 gen2; do
  grep -q 'long_violating_(4)=0 stops_i>0_with_5∤C=0 bothtests=0$' "$O/$f.out" || die "$f summary"
done
cat "$O"/gen0.out "$O"/gen1.out "$O"/gen2.out | awk '/^STOP/{print $2,$3,$4,$5,$6,$7,$8}' | sort -u > "$O/genstops.txt"
awk '{print $1,$2,$3,$4,$5,$6,$7}' "$O/stops_all.txt" | sort -u > "$O/allenum.txt"
# generated stops with i>IMAX cannot be in a quick enumeration
awk -v M=$IMAX '$1<=M' "$O/genstops.txt" > "$O/genstops_in.txt"
comm -23 "$O/genstops_in.txt" "$O/allenum.txt" > "$O/missing.txt"
[ ! -s "$O/missing.txt" ] || die "generated stops missing from enumeration: $(cat "$O/missing.txt")"
echo "generated stops (i<=$IMAX): $(wc -l < "$O/genstops_in.txt"), all present in enumeration"

# ---- optional control 2: box brute force of the defining stop system ----
if [ "$BOX" != nobox ]; then
  for spec in "0 400 300 3000" "1 400 300 3000" "2 200 300 20000" "3 100 200 50000" "4 40 100 100000" "5 12 40 400000"; do
    set -- $spec
    [ "$1" -le "$IMAX" ] || continue
    timeout 1800 "$O/box" "$1" "$2" "$3" "$4" > "$O/bx$1.raw" 2> "$O/bx$1.err" || die "box i=$1 exit $?"
    sort "$O/bx$1.raw" > "$O/bx$1.txt"
    awk -v I="$1" -v MB="$2" -v HB="$3" -v XB="$4" '$1==I && $5<=MB && $6<=HB && $3<=XB {print $1,$2,$3,$4,$5,$6,$7}' "$O/stops_all.txt" | sort > "$O/en$1.txt"
    cmp -s "$O/bx$1.txt" "$O/en$1.txt" || die "box i=$1 differs"
    echo "box i=$1 m<=$2 H<=$3 x<=$4: brute=$(wc -l < "$O/bx$1.txt") = enum (identical)"
  done
fi
echo "ALL CHECKS PASSED ($MODE)"
