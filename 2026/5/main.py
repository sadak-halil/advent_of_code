from pathlib import Path


def apply_button(value: int, button: str) -> int:
    if button == "bksp":
        return value // 10
    if button == "oct":
        return int(format(value, "o"))
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        before, after = button.split("->")
        return int(str(value).replace(before, after))
    return int(str(value) + button)


def part_one(buttons: list[str]) -> int:
    reached = {0}
    frontier = {0}

    for _ in range(3):
        next_values = {
            apply_button(value, button)
            for value in frontier
            for button in buttons
        }
        frontier = next_values - reached
        reached.update(frontier)

    return sum(reached)


def part_two(buttons: list[str]) -> int:
    reached = {0}
    pending = [0]

    while pending:
        value = pending.pop()
        for button in buttons:
            next_value = apply_button(value, button)
            if next_value <= 9999 and next_value not in reached:
                reached.add(next_value)
                pending.append(next_value)

    return sum(reached)


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    puzzle_input = input_path.read_text(encoding="utf-8")
    buttons = [token.removeprefix("[").removesuffix("]") for token in puzzle_input.split()]
    print(f"Part 1: {part_one(buttons)}")
    print(f"Part 2: {part_two(buttons)}")


if __name__ == "__main__":
    main()
