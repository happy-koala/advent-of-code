#!/usr/bin/env python3

import sys
from collections import Counter

text = open(sys.argv[1]).read().strip()

tree = '#'
top_corners = {}


def find_top_corners(text):
    for i, line in enumerate(text.splitlines()):
        positions = [t for t, char in enumerate(line) if char == tree]

        for j in range(len(positions) - 1):
            for k in range(j + 1, len(positions)):
                top_corners[(i, j, k)] = {
                    'tl': (i, positions[j]),
                    'tr': (i, positions[k]),
                    'dist': positions[k] - positions[j]
                }

    return top_corners


def find_bottom_corners(top_corners, text):
    squares = []

    for top in top_corners.values():
        (top_row, left), (_, right) = top['tl'], top['tr']
        distance = right - left

        for bottom_row in range(top_row + 1, len(text.splitlines())):
            line = text.splitlines()[bottom_row]

            if left < len(line) and right < len(line):
                if line[left] == tree and line[right] == tree:
                    height = bottom_row - top_row

                    if height == distance:
                        squares.append({
                            'tl': (top_row, left),
                            'tr': (top_row, right),
                            'bl': (bottom_row, left),
                            'br': (bottom_row, right)
                        })

    return squares



top_corners = find_top_corners(text)

print(f'total number of squares: {len(find_bottom_corners(top_corners, text))}')


def find_first_corner(text):
    rows = text.strip('\n').splitlines()
    height = len(rows)

    squares = []
    seen = set()

    for i, line in enumerate(rows):
        positions = [t for t, char in enumerate(line) if char == tree]

        for first in positions:
            origin = (first, i)

            if first + 1 >= len(line) or i + 1 >= height:
                continue

            frac = [row[first + 1:] for row in rows]

            for y, row in enumerate(frac):
                for x, char in enumerate(row):
                    if char != tree:
                        continue

                    dx = x + 1
                    dy = y - i

                    p1 = (first + dx, i + dy)
                    p2 = (p1[0] - dy, p1[1] + dx)
                    p3 = (p2[0] - dx, p2[1] - dy)
                    p4 = (p3[0] + dy, p3[1] - dx)

                    corners = [origin, p1, p2, p3, p4]

                    valid = all(
                        0 <= py < height
                        and 0 <= px < len(rows[py])
                        and rows[py][px] == tree
                        for px, py in corners
                    )

                    if valid and p4 == origin:
                        sorted_corners = tuple(sorted(corners[:4]))

                        if sorted_corners not in seen:
                            seen.add(sorted_corners)

                            squares.append({
                                'origin': origin,
                                'corners': list(sorted_corners),
                                'vector': (dx, dy)
                            })

    return squares


print(f'total number of squares, including rotated squares: {len(find_first_corner(text))}')
