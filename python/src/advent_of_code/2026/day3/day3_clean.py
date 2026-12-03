import sys


def read_trees(text: str) -> set:
    return {(r, c)
            for r, row in enumerate(text.split())
            for c, ch in enumerate(row) if ch == '#'}


def count_squares(trees: set, rotated: bool) -> int:
    """Count squares whose four corners are trees.

    Every square has four directed edges going around it (in one direction):
    v, rot(v), -v, -rot(v), where rot(dr, dc) = (dc, -dr) turns 90 degrees.
    Exactly one of those four has dr > 0 and dc >= 0, so if we only accept
    edges p -> q in that quadrant, each square is counted exactly once.
    """
    count = 0
    for (r, c) in trees:
        for (r2, c2) in trees:
            dr, dc = r2 - r, c2 - c
            if dr <= 0 or dc < 0:
                continue
            if not rotated and dc != 0:
                continue
            # the other two corners: step from p and q by rot(v) = (dc, -dr)
            if (r + dc, c - dr) in trees and (r2 + dc, c2 - dr) in trees:
                count += 1
    return count


if __name__ == '__main__':
    trees = read_trees(sys.stdin.read())
    print("Part 1:", count_squares(trees, rotated=False))
    print("Part 2:", count_squares(trees, rotated=True))
