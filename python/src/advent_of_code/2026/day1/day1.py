from collections import Counter
from typing import List
import sys

input_ = sys.stdin.readline
print_ = sys.stdout.write
flush = sys.stdout.flush


def read_line() -> str | bytes:
    return input_().strip()


def read_int() -> int:
    return int(read_line())


def read_strings() -> List[str | bytes]:
    return list(read_line().split())


def read_ints():
    return list(map(int, read_line().split()))


def solve():
    ids = []
    line = read_line()
    while line:
        ids.append(int(line))
        line = read_line()
    counts = Counter(ids)
    top3 = counts.most_common(3)
    print_(f"Part 1: {top3[0][0] * top3[1][0] * top3[2][0]}\n")

    items = list(counts.items())
    items.sort(key=lambda item: item[1])
    print_(f"Part 2: {items[0][0] * items[1][0] * items[2][0]}\n")


if __name__ == '__main__':
    solve()
