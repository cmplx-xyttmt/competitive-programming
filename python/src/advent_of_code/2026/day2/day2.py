from collections import defaultdict, Counter
from typing import List
import sys

input_ = sys.stdin.readline
print_ = sys.stdout.write
flush = sys.stdout.flush


def read_line() -> str:
    return input_().strip()


def read_int() -> int:
    return int(read_line())


def read_strings() -> List[str]:
    return list(read_line().split())


def read_ints():
    return list(map(int, read_line().split()))


def solve():
    program = read_line()
    colors = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    def dist_to_color(current_color, next_color):
        dist = (colors[next_color] + 6 - colors[current_color]) % 6
        return dist if dist != 0 else 6

    def calc_distance(prog: str):
        curr = 'r'
        distance = 0
        for c in prog:
            distance += dist_to_color(curr, c)
            curr = c
        return distance

    print_(f"Part 1: {calc_distance(program)}\n")

    counts = Counter(program)
    counts = dict(counts)
    new_program = []
    curr_color = 'r'
    while counts:
        _, nxt_color = max([(dist_to_color(curr_color, c), c) for c in colors.keys() if c in counts])
        new_program.append(nxt_color * counts[nxt_color])
        counts.pop(nxt_color)
        curr_color = nxt_color

    print_(f"Part 2: {calc_distance(''.join(new_program))}\n")


if __name__ == '__main__':
    solve()
