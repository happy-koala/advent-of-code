#!/usr/bin/env python3

import sys
import math, time

text = open(sys.argv[1]).read().strip()

waypoints = "roygbv"*len(text)
steps = 0
pos = 0

for instruction in text:
    while True:
        wp = waypoints[pos % len(waypoints)]
        pos += 1

        if instruction == wp:
            steps += 6 if pos == 0 else 1
            break
        else:
            steps += 1 if pos >=2 else 0

print(steps)
