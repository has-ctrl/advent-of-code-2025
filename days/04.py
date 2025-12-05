from utils.get_day_input import get_input

data = [[pos for pos in row] for row in get_input(day=4).splitlines()]


def _has_many_adj_rolls(x: int, y: int) -> bool:
    count = 0
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for d_x, d_y in directions:
        n_x, n_y = x + d_x, y + d_y
        if 0 <= n_x < len(data) and 0 <= n_y < len(data[0]):
            if data[n_x][n_y] == "@":
                count += 1
    return count < 4


def one(state: list[list[str]], remove_rolls: bool = False) -> tuple[int, list[list[str]]]:
    """
    How many rolls of paper can be accessed by a forklift?
    """
    accessible_rolls = 0
    removed_rolls = []
    for j, row in enumerate(state):
        for i, pos in enumerate(row):
            if pos != "@":
                continue
            if _has_many_adj_rolls(j, i):
                accessible_rolls += 1
                removed_rolls.append((j, i))

    if remove_rolls:
        for j, i in removed_rolls:
            state[j][i] = "x"
    return accessible_rolls, state


def two(state: list[list[str]]) -> int:
    """
    How many rolls of paper in total can be removed by the Elves and their forklifts?
    """
    total = 0
    while True:
        accessible_rolls, state = one(state=state, remove_rolls=True)
        if accessible_rolls == 0:
            break
        total += accessible_rolls
    return total


print(f"1. {one(state=data)[0]}")
print(f"2. {two(state=data)}")