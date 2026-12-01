#!/usr/bin/env python3

import sys
import math

text = open(sys.argv[1]).read().strip()

found_ids = {}

for line in text.split('\n'):
    num = int(line)
    found_ids[num] = found_ids.get(num, 0) + 1

most_occurrences = sorted(found_ids, key=found_ids.get, reverse=True)[:3]
least_occurrences = sorted(found_ids, key=found_ids.get, reverse=False)[:3]

print(f"product of the three most common IDs {[most_occurrences]}: ", math.prod(most_occurrences))
print(f"product of the three least common IDs {[least_occurrences]}: ", math.prod(least_occurrences))

