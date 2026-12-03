from pathlib import Path


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    puzzle_input = input_path.read_text(encoding="utf-8")
    print(f"Loaded {len(puzzle_input.splitlines())} lines from {input_path.name}")


if __name__ == "__main__":
    main()
