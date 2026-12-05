set -eu
r=/tmp/cw_root_chain
python3 structure/core_cosets.py data/seed640.hex "$r/cores" --sample 527 --seed 87 > "$r/spectrum.json"
cmp "$r/spectrum.json" structure/core_cosets.json
cmp "$r/cores/core_102.hex" structure/alternate_572.hex
c++ -O3 -march=native -std=c++17 structure/dual_search.cpp -o "$r/search"
"$r/search" "$r/cores/core_102.hex" "$r/640.hex" 36 700 7702
cmp "$r/640.hex" structure/alternate_640.hex
"$r/search" "$r/640.hex" "$r/641.hex" 86 650 9001 guided
cmp "$r/641.hex" structure/alternate_641.hex
"$r/search" "$r/641.hex" "$r/642.hex" 53 700 9003 guided
cmp "$r/642.hex" structure/alternate_642.hex
echo "PASS: rebuilt primary 642 byte for byte from Allen seed."
