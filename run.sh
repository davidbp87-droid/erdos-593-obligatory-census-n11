#!/bin/bash
# Reproduce the census. A and B are independent implementations;
# n=11 is run in checkpointed shards (first-hyperedge index ranges).
# Expect several minutes of CPU for the two n=11 censuses.
set -euo pipefail
cd "$(dirname "$0")"
gcc -O3 -o /tmp/censusA_ad2 code/censusA.c
g++ -O3 -o /tmp/censusB_ad2 code/censusB.cpp
for n in 0 1 2 3 4 5 6 7 8 9 10; do /tmp/censusA_ad2 $n; done | tee data/censusA.log
/tmp/censusB_ad2 9 | tee data/censusB.log
/tmp/censusB_ad2 10 | tee -a data/censusB.log
for impl in A B; do
  : > data/shards${impl}_11.log
  for range in "0 10" "10 20" "20 30" "30 40" "40 55" "55 70" "70 90" "90 115" "115 140" "140 165"; do
    nice -n 10 /tmp/census${impl}_ad2 11 $range >> data/shards${impl}_11.log
  done
  cat data/shards${impl}_11.log
  python3 code/sum_shards.py 11 < data/shards${impl}_11.log
done
python3 code/verify.py
echo "ALL PASS"
