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
airfield = build_rows(airfield, edge)

print("dimensions:", len(airfield), "x", len(airfield[0]))
print("equal lenghts:", len({len(z) for z in airfield}) == 1)

middle_coordinates = len(airfield) // 2

print('center id is : ', airfield[middle_coordinates][middle_coordinates])

def get_positions(grid, ids):
    """return the (row, column) position of each given ID"""
    positions = {
        id_: (row, column)
        for row, line in enumerate(grid)
        for column, id_ in enumerate(line)
    }
    result = {}
    for id_ in ids:
        row, column = positions[id_]
        result[id_] = (row, column)
    return result

#get_positions(airfield, range(1,4))

def rotate(grid):
    """rotate the grid by 90 degrees"""
    return [list(row) for row in zip(*grid[::-1])]


def flip(grid):
    """mirror the grid / reverse each row"""
    return [row[::-1] for row in grid]


def all_orientations(grid):
    """get all 8 orientations: rotate 4 times then flip the rotate 4 times"""
    result = []
    for base in (grid, flip(grid)):
        current = base
        for _ in range(4):
            result.append(current)
            current = rotate(current)
    return result


orientations = all_orientations(airfield)
    
#The light with ID 1 goes at coordinates 47,30.
#The light with ID 2 goes at coordinates 29,59.
#The light with ID 3 goes at coordinates 56,35.

for index, grid in enumerate(orientations):
#    print(f"orientation {index}: top-left = {grid[0][0]}, center = {grid[len(grid) // 2][len(grid) // 2]}")
    aim_one_two = (18, -29)
    aim_one_three = (-9, -5)
    diff_one_two = (get_positions(grid, [1])[1][1] - get_positions(grid, [2])[2][1], get_positions(grid, [1])[1][0] - get_positions(grid, [2])[2][0])
    diff_one_three = (get_positions(grid, [1])[1][1] - get_positions(grid, [3])[3][1], get_positions(grid, [1])[1][0] - get_positions(grid, [3])[3][0])
    if aim_one_two == diff_one_two and aim_one_three == diff_one_three:
        print(get_positions(grid, range(1,4)))
        print('distances between ids are found')
        print('position of 2026 is : ', get_positions(grid, [2026]))

#+20, +26
#32, 40
