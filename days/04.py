from utils.get_day_input import get_input

data = [[pos for pos in row] for row in get_input(day=4).splitlines()]


def one() -> int:
    """
    How many rolls of paper can be accessed by a forklift?
    """
    def _count_adj_rolls(x: int, y: int) -> int:
        count = 0
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for d_x, d_y in directions:
            n_x, n_y = x + d_x, y + d_y
            if 0 <= n_x < len(data) and 0 <= n_y < len(data[0]):
                if data[n_x][n_y] == "@" :
                    count += 1
        return 1 if count < 4 else 0

    accessible_rolls = 0
    for j, row in enumerate(data):
        for i, pos in enumerate(row):
            if pos != "@":
                continue
            accessible_rolls += _count_adj_rolls(j, i)
    return accessible_rolls


def two() -> int:
    """
    """
    return 0


print(f"1. {one()}")
print(f"2. {two()}")
# inpt = """..@@.@@@@.
# @@@.@.@.@@
# @@@@@.@.@@
# @.@@@@..@.
# @@.@@@@.@@
# .@@@@@@@.@
# .@.@.@.@@@
# @.@@@.@@@@
# .@@@@@@@@.
# @.@.@@@.@.""".splitlines()
# data = [[pos for pos in row] for row in inpt]