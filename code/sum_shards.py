#!/usr/bin/env python3
"""Sum shard outputs (stdin lines from censusA/censusB) and compare
with data/claimed.json for the given n."""
import json, os, re, sys
from collections import Counter
n = int(sys.argv[1])
tot = 0; by_m = Counter(); by_sup = Counter(); shards = 0
for line in sys.stdin:
    if f"n={n} " not in line: continue
    shards += 1
    tot += int(re.search(r"total=(\d+)", line).group(1))
    for k, v in re.findall(r"(\d+):(\d+)", line.split("by_m:")[1].split("by_support:")[0]):
        by_m[int(k)] += int(v)
    for k, v in re.findall(r"(\d+):(\d+)", line.split("by_support:")[1]):
        by_sup[int(k)] += int(v)
print(f"sum n={n} shards={shards} total={tot} by_m={dict(sorted(by_m.items()))} by_support={dict(sorted(by_sup.items()))}")
here = os.path.dirname(os.path.abspath(__file__))
claimed = json.load(open(os.path.join(here, "..", "data", "claimed.json")))
assert tot == claimed["totals"][str(n)], (tot, claimed["totals"][str(n)])
assert {str(k): v for k, v in sorted(by_m.items())} == claimed["by_m"][str(n)]
assert {str(k): v for k, v in sorted(by_sup.items())} == claimed["by_support"][str(n)]
print(f"matches claimed.json n={n}")
