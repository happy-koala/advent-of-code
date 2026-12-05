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

print(f'total number of squares: {len(find_bottom_corners(find_top_corners(text), text))}')