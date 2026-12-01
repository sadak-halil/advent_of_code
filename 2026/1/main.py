from math import prod
from pathlib import Path


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    puzzle_input = input_path.read_text(encoding="utf-8")
    lines = puzzle_input.splitlines()
    counts = {}
    for line in lines:
        number = int(line)
        counts[number] = counts.get(number, 0) + 1

    ranked_ids = sorted(counts, key=counts.get, reverse=True)
    top_three = ranked_ids[:3]
    least_three = ranked_ids[-3:]
    print(prod(top_three))
    print(prod(least_three))


if __name__ == "__main__":
    main()
