from pathlib import Path


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    puzzle_input = input_path.read_text(encoding="utf-8")

    colors = "roygbv"
    current = 0
    total_distance = 0

    for instruction in puzzle_input.strip():
        target = colors.index(instruction)
        distance = target - current
        if distance <= 0:
            distance += 6
        total_distance += distance
        current = target
    print(total_distance)

    # Part 2
    current = 0
    total_distance = 0
    reordered_colors = "rvbgyo"
    rearranged = sorted(puzzle_input.strip(), key=reordered_colors.index)
    for instruction in rearranged:
        target = colors.index(instruction)
        distance = target - current
        if distance <= 0:
            distance += 6
        total_distance += distance
        current = target
    print(total_distance)


if __name__ == "__main__":
    main()
