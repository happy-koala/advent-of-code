#!/usr/bin/env python3

import sys
from itertools import product
from collections import deque

text = open(sys.argv[1]).read().strip()

#text = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def make_button(label):
    button = label[1:-1] 

    if button == "bksp":
        return lambda x: x // 10
    if button == "oct":
        return lambda x: int(oct(x)[2:])
    if "->" in button:
        a, b = button.split("->")
        return lambda x: int(str(x).replace(a, b))
    if button.startswith("*"):
        n = int(button[1:])
        return lambda x: x * n
    if button.startswith("/"):
        n = int(button[1:])
        return lambda x: x // n
    return lambda x: int(str(x) + button)

buttons = [make_button(b) for b in text.split()]

reachable = set()
for length in (1, 2, 3):
    for combo in product(range(len(buttons)), repeat=length):
        v = 0
        for i in combo:
            v = buttons[i](v)
        reachable.add(v)

print(sorted(reachable))
print('sum of reachable numbers with 3 button presses : ', sum(reachable))

LIMIT = 9999

path = {0: ""}
queue = deque([0])
labels = text.split()

while queue:
    v = queue.popleft()
    for label, press in zip(labels, buttons):
        w = press(v)
        if w > LIMIT or w in path:
            continue
        path[w] = (path[v] + " " + label).strip()
        queue.append(w)

print(list(path.items())[:5])
print('sum of reachable 4 digit numbers : ', sum(path))
