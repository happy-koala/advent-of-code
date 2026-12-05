#!/usr/bin/env python3

import sys
from collections import Counter

text = open(sys.argv[1]).read().strip()

waypoints = "roygbv"

def step_by_step(text, waypoints):
    steps = 0
    pos = 0
    for instruction in text:
        target = waypoints.index(instruction)
        step = (target - pos) % 6
        if step == 0:
            step = 6
        steps += step
        pos = target
    return steps

print(f"regular steps: {step_by_step(text, waypoints)}") 


custom_waypoints = waypoints[0::-1] + waypoints[:0:-1]


def custom_sort(chaos):
    cnt = Counter(chaos)
    return "".join(w * cnt[w] for w in custom_waypoints)


new_text = custom_sort(text)


print(f"extra steps: {step_by_step(new_text, waypoints)}")
