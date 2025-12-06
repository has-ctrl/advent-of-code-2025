import math

from utils.get_day_input import get_input

lines = [x.split() for x in get_input(day=6).splitlines()]
data = [list(i) for i in zip(*lines)]


def one() -> int:
    """
    What is the grand total found by adding together all of the answers to the individual problems?
    """
    total = 0
    symbol_pos = 4
    for col in data:
        symbol = col[symbol_pos]
        values = [int(v) for v in col[:symbol_pos]]
        match symbol:
            case "*":
                total += math.prod(values)
            case "+":
                total += sum(values)
    return total


def two() -> int:
    """
    """
    return 0


print(f"1. {one()}")
print(f"2. {two()}")
