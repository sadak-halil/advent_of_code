from pathlib import Path


def parse_wires(puzzle_input: str) -> dict[int, set[int]]:
    neighbors = {}
    for line in puzzle_input.splitlines():
        left, right = line.split("-")
        light = int(left)
        for value in right.split(","):
            other = int(value)
            # A wire can be followed from either end.
            neighbors.setdefault(light, set()).add(other)
            neighbors.setdefault(other, set()).add(light)

    return neighbors


def find_center(neighbors: dict[int, set[int]]) -> int:
    remaining = set(neighbors)
    iteration = 0
    while len(remaining) > 1:
        # Identify the whole frame before removing any lights.
        frame = {
            light for light in remaining
            # A light is part of the frame if it has less than 4 neighbors
            if len(neighbors[light] & remaining) < 4
        }
        remaining -= frame

    return remaining.pop()


def distances_from(neighbors: dict[int, set[int]], start: int) -> dict[int, int]:
    # Start on this light, so getting here takes zero wire steps.
    distances = {start: 0}
    current_layer = [start]
    steps = 0

    while current_layer:
        # All lights in the current layer are the same distance from start.
        # Any new neighbor we find this round is one wire step farther away.
        next_layer = []
        steps += 1

        for light in current_layer:
            for neighbor in neighbors[light]:
                if neighbor in distances:
                    continue
                # Record the distance now so we add each light only once,
                # even if several lights in this layer connect to it.
                distances[neighbor] = steps
                next_layer.append(neighbor)

        current_layer = next_layer

    return distances


def find_airfield_position(
    neighbors: dict[int, set[int]], anchors: dict[int, tuple[int, int]], target: int
) -> tuple[int, int]:
    # Start with any corner as temporary (0, 0). The closest other corner
    # shares an edge with it, so we call that one the temporary top-right.
    corners = [light for light in neighbors if len(neighbors[light]) == 2]
    start = corners[0]
    from_left = distances_from(neighbors, start)
    other_corners = [corner for corner in corners if corner != start]
    right_corner = min(other_corners, key=from_left.get)
    from_right = distances_from(neighbors, right_corner)
    width = from_left[right_corner]  # 41 lights across means 40 wire steps.

    # We only need positions for the three known lights and the target.
    # The paths from the two top corners can both go sideways first and then
    # down the same column. The sideways steps add up to the full width,
    # and the downward steps get counted twice. Subtract the width and halve
    # what's left to get the row. The rest of the left path gives the column.
    temporary = {}
    for light in (*anchors, target):
        row = (from_left[light] + from_right[light] - width) // 2
        col = from_left[light] - row
        temporary[light] = (row, col)

    # Compare the move from light 1 to light 2 in both coordinate systems.
    # Their two step sizes are different (18 and 29 on the actual input),
    # so the sizes tell us which axes match. The signs tell us which flip.
    start_row, start_col = temporary[1]
    end_row, end_col = temporary[2]
    grid_move = (end_row - start_row, end_col - start_col)
    airfield_start = anchors[1]
    first_move = anchors[2][0] - airfield_start[0]
    second_move = anchors[2][1] - airfield_start[1]

    if abs(grid_move[0]) == abs(first_move):
        first_axis, second_axis = 0, 1
    else:
        first_axis, second_axis = 1, 0
    first_sign = 1 if grid_move[first_axis] == first_move else -1
    second_sign = 1 if grid_move[second_axis] == second_move else -1

    def to_airfield(position: tuple[int, int]) -> tuple[int, int]:
        # Measure the move from light 1 in our grid. Apply the axis mapping
        # and flips, then make that same move from light 1 on the airfield.
        origin = temporary[1]
        first_steps = position[first_axis] - origin[first_axis]
        second_steps = position[second_axis] - origin[second_axis]
        return (
            airfield_start[0] + first_sign * first_steps,
            airfield_start[1] + second_sign * second_steps,
        )

    # Check the orientation against the clues, including light 3, before
    # applying it to the target.
    for light, expected in anchors.items():
        if to_airfield(temporary[light]) != expected:
            raise ValueError(f"Orientation does not match light {light}.")
    return to_airfield(temporary[target])


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    puzzle_input = input_path.read_text(encoding="utf-8")
    neighbors = parse_wires(puzzle_input)
    print(find_center(neighbors))

    if 2026 in neighbors:
        anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        first, second = find_airfield_position(neighbors, anchors, 2026)
        print(f"{first},{second}")


if __name__ == "__main__":
    main()
