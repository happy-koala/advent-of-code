#!/usr/bin/env python3

import sys
from collections import Counter

text = open(sys.argv[1]).read().strip()

def barcodes(text, one_line):
    text = text.replace("\n", "") if one_line else text
    instructions = []
    for line in ([text] if one_line else text.splitlines()):
#        print(f" = = = = = line is : {line} = = = = =")
        line_length = len(line)

        for i in range(1, line_length + 1):
            chunks = [line[pos:pos + i] for pos in range(0, line_length, i)]

            counters = [
                Counter(c[col] for c in chunks
                        if col < len(c) and c[col] != '?')
                for col in range(i)
            ]
            counts = [len(c) for c in counters]

            pattern = ''.join(
                next(iter(c)) if len(c) == 1 else '?'
                for c in counters
            )

            valid = all(n <= 1 for n in counts)
            mark = "OK" if valid else "--"

#            print(f"{i:2d}: {chunks!s:52} {counts!s:30} {pattern!r:12} {mark}")

            if valid:
                instructions.append(i)
                break

#        print('\n')

#    print(instructions)
    print(sum(instructions))

print('sum(instructions) is : ', end='')
barcodes(text, 0)
print('instructions is      : ', end='')
barcodes(text, 1)
