from itertools import combinations
from pathlib import Path


def count_all_squares(grid: list[list[str]]) -> int:
    trees = {
        (row, col)
        for row, cells in enumerate(grid)
        for col, cell in enumerate(cells)
        if cell == "#"
    }
    squares = set()

    for first, second in combinations(trees, 2):
        row_delta = second[0] - first[0]
        col_delta = second[1] - first[1]

        # Try one quarter turn in each direction from the starting side.
        for row_step, col_step in ((col_delta, -row_delta), (-col_delta, row_delta)):
            third = (first[0] + row_step, first[1] + col_step)
            fourth = (second[0] + row_step, second[1] + col_step)
            if third in trees and fourth in trees:
                squares.add(frozenset((first, second, third, fourth)))

    return len(squares)


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    puzzle_input = input_path.read_text(encoding="utf-8")
    grid = []
    for line in puzzle_input.splitlines():
        grid.append(list(line))

    square_count = 0

    for top, row in enumerate(grid):
        for left, cell in enumerate(row):
            if cell != "#":
                continue

            for right in range(left + 1, len(row)):
                side = right - left
                bottom = top + side

                if bottom >= len(grid):
                    break

                if (
                    row[right] == "#"
                    and grid[bottom][left] == "#"
                    and grid[bottom][right] == "#"
                ):
                    square_count += 1

    print(square_count)
    print(count_all_squares(grid))


if __name__ == "__main__":
    main()
