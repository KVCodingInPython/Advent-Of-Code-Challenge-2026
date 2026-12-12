import re

locations = {}

with open("day7_input", "r") as file:
    instructions = file.readlines()


while True:

    changed = False

    for instruction in instructions:

        instruction = instruction.strip()

        # Case 1 : Known coordinates
        match = re.fullmatch(
            r"(\w+) is at (-?\d+),\s*(-?\d+)",
            instruction
        )

        if match:
            name = match.group(1)
            x = int(match.group(2))
            y = int(match.group(3))

            coordinate = (x, y)

        else:
            # Case 2 : relative coordinates
            match = re.fullmatch(
                r"(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)",
                instruction
            )

            if match:
                name = match.group(1)
                dx = int(match.group(2))
                dy = int(match.group(3))
                reference = match.group(4)

                if reference not in locations:
                    continue

                x, y = locations[reference]
                coordinate = (x + dx, y + dy)

            else:
                # Case 3: Midpoint
                match = re.fullmatch(
                    r"(\w+) is between (\w+) and (\w+)",
                    instruction
                )

                if not match:
                    continue

                name = match.group(1)
                first = match.group(2)
                second = match.group(3)

                if first not in locations or second not in locations:
                    continue


                x1, y1 = locations[first]
                x2, y2 = locations[second]

                coordinate = (
                    (x1 + x2) // 2,
                    (y1 + y2) // 2
                )

        if name not in locations:
            locations[name] = coordinate
            changed = True

    if not changed:
        break


print("Resolved locations:", len(locations))

for name in ["X", "GBJ", "MQ", "JPPFVQ", "SRPJ", "TKVK"]:
    print(name, ":", locations.get(name))
print("SHOVEL:", locations.get("SHOVEL"))



import numpy as np

equations = []
names = set()

for instruction in instructions:
    instruction = instruction.strip()

    match = re.fullmatch(r"(\w+) is at (-?\d+),\s*(-?\d+)", instruction)

    if match:
        name = match.group(1)
        x, y = int(match.group(2)), int(match.group(3))

        equations.append(("fixed", name, x, y))
        names.add(name)
        continue

    match = re.fullmatch(r"(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)", instruction)

    if match:
        name = match.group(1)
        dx, dy = int(match.group(2)), int(match.group(3))
        reference = match.group(4)

        equations.append(("offset", name, reference, dx, dy))
        names.add(name)
        names.add(reference)
        continue

    match = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", instruction)

    if match:
        name, first, second = match.groups()

        equations.append(("midpoint", name, first, second))
        names.update([name, first, second])


# Give every location a column in our matrix
names = sorted(names)
index = {name: i for i, name in enumerate(names)}


def solve_coordinate(axis):
    rows = []

    for equation in equations:
        row = np.zeros(len(names) + 1)

        if equation[0] == "fixed":
            _, name, x, y = equation

            row[index[name]] = 1
            row[-1] = x if axis == "x" else y

        elif equation[0] == "offset":
            _, name, reference, dx, dy = equation

            row[index[name]] += 1
            row[index[reference]] -= 1
            row[-1] = dx if axis == "x" else dy

        elif equation[0] == "midpoint":
            _, name, first, second = equation

            row[index[name]] += 2
            row[index[first]] -= 1
            row[index[second]] -= 1

        rows.append(row)

    matrix = np.array(rows, dtype=float)

    # Gaussian elimination (reduced row echelon form)
    pivot_row = 0
    pivot_columns = []
    tolerance = 1e-9

    for col in range(len(names)):
        if pivot_row >= len(matrix):
            break

        best = pivot_row + np.argmax(
            np.abs(matrix[pivot_row:, col])
        )

        if abs(matrix[best, col]) < tolerance:
            continue

        matrix[[pivot_row, best]] = matrix[[best, pivot_row]]

        matrix[pivot_row] /= matrix[pivot_row, col]

        factors = matrix[:, col].copy()
        factors[pivot_row] = 0

        matrix -= factors[:, None] * matrix[pivot_row]

        pivot_columns.append(col)
        pivot_row += 1

    # Find variables that have unique values
    free_columns = set(range(len(names))) - set(pivot_columns)

    results = {}

    for row_num, col in enumerate(pivot_columns):
        dependencies = [
            free for free in free_columns
            if abs(matrix[row_num, free]) > tolerance
        ]

        if not dependencies:
            results[names[col]] = round(matrix[row_num, -1])

    return results


x_coordinates = solve_coordinate("x")
y_coordinates = solve_coordinate("y")

print("X:", x_coordinates.get("X"))
print("GBJ:", x_coordinates.get("GBJ"))

if "X" in x_coordinates and "X" in y_coordinates:
    print("X COORDINATES:", (
        x_coordinates["X"],
        y_coordinates["X"]
    ))

