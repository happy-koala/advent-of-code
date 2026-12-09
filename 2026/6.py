#!/usr/bin/env python3

import sys
from collections import defaultdict

text = open(sys.argv[1]).read().strip()

airfield = defaultdict(set)
for row in text.splitlines():
    row = row.strip()
    if not row:
        continue
    head, rest = row.split("-", 1)
    a = int(head)
    for part in rest.split(","):
        b = int(part)
        airfield[a].add(b)
        airfield[b].add(a)

categories = defaultdict(list)
for knots, neighbours in airfield.items():
    categories[len(neighbours)].append(knots)

for degree in (2, 3, 4):
    print(f"{degree} neighbours: {len(categories[degree])} IDs")


def finde_edge(airfield, categories):
    corners = set(categories[2])
    if not corners:
        return None
    start = categories[2][0]

    for erster in airfield[start]:
        if len(airfield[erster]) != 3:
            continue
        edge = [start, erster]
        previous, current = start, erster
        while True:
            candidates = [n for n in airfield[current]
                          if n != previous and len(airfield[n]) in (2, 3)]
            if not candidates:
                break
            following = candidates[0]
            edge.append(following)
            if following in corners:
                return edge
            previous, current = current, following
    return None


def build_rows(airfield, edge):
    corner = edge[0]
    rows = [edge]
    used = set(edge)

    while True:
        previous = rows[-1]
        start = [n for n in airfield[previous[0]] if n not in used]
        if not start:
            break
        new = [start[0]]
        used.add(start[0])

        for i in range(1, len(previous)):
            candidates = [n for n in airfield[new[-1]]
                          if n not in used
                          and n in airfield[previous[i]]]
            if not candidates:
                break
            new.append(candidates[0])
            used.add(candidates[0])

        rows.append(new)

        if len(airfield[new[-1]]) == 2 and len(airfield[new[0]]) == 2:
            break

    return rows


edge = finde_edge(airfield, categories)
rows = build_rows(airfield, edge)

print("dimensions:", len(rows), "x", len(rows[0]))
print("equal lenghts:", len({len(z) for z in rows}) == 1)

middle_coordinates = len(rows) // 2

print('center id is : ', rows[middle_coordinates][middle_coordinates])

