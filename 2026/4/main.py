from pathlib import Path


def fits(barcode: str, pattern_len: int) -> bool:
    slots = {}

    for pos, color in enumerate(barcode):
        if color == "?":
            continue

        slot = pos % pattern_len

        # One slot can't print two different colors.
        if slot in slots and slots[slot] != color:
            return False

        slots[slot] = color

    return True


def min_instructions(barcode: str) -> int:
    # Try shorter patterns first so the first match is the minimum.
    for pattern_len in range(1, len(barcode)):
        if fits(barcode, pattern_len):
            return pattern_len

    # One instruction per barcode position always works.
    return len(barcode)


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    barcodes = input_path.read_text(encoding="utf-8").splitlines()

    total = 0
    for barcode in barcodes:
        total += min_instructions(barcode)

    print(f"Part 1: {total}")

    barcode = "".join(barcodes)
    print(f"Part 2: {min_instructions(barcode)}")


if __name__ == "__main__":
    main()
