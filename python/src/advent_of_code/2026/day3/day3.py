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
    grid = []
    row = read_line()
    while row:
        grid.append(row)
        row = read_line()

    squares = 0
    rotated_squares = 0

    def is_tree(point: tuple[int, int]) -> bool:
        if 0 <= point[0] < len(grid) and 0 <= point[1] < len(grid[0]) and grid[point[0]][point[1]] == '#':
            return True
        return False

    def find_rotated_square(r: int, c: int, dr: int, dc: int, debug=False) -> int:
        p1 = (r + dr, c + dc)
        if not is_tree(p1):
            return 0
        dr, dc = dc, -dr
        p2 = (p1[0] + dr, p1[1] + dc)
        if not is_tree(p2):
            return 0
        dr, dc = -abs(dc), -abs(dr)
        p3 = (p2[0] + dr, p2[1] + dc)
        if not is_tree(p3):
            return 0
        return 1


    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '#':
                for side_length in range(1, min(len(grid) - r, len(grid[r]) - c)):
                    tr_r, tr_c = r, c + side_length
                    bl_r, bl_c = r + side_length, c
                    br_r, br_c = r + side_length, c + side_length
                    if grid[tr_r][tr_c] == '#' and grid[bl_r][bl_c] == '#' and grid[br_r][br_c] == '#':
                        squares += 1
                for dr in range(1, len(grid) - 1):
                    for dc in range(1, len(grid[dr]) - 1):
                        rotated_squares += find_rotated_square(r, c, dr, dc)
    print("Part 1:", squares)
    print("Part 2:", rotated_squares + squares)


if __name__ == '__main__':
    solve()
