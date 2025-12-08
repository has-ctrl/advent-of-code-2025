import math

from utils.get_day_input import get_input

data = get_input(day=6).splitlines()


def one() -> int:
    """
    What is the grand total found by adding together all of the answers to the individual problems?
    """
    lines = [x.split() for x in data]
    cols = [list(i) for i in zip(*lines)]

    total = 0
    for col in cols:
        symbol = col[-1]
        values = [int(v) for v in col[:-1]]
        match symbol:
            case "*":
                total += math.prod(values)
            case "+":
                total += sum(values)
    return total


def two() -> int:
    """
    What is the grand total found by adding together all of the answers to the individual problems?
    """
    transposed = [''.join(row[i] for row in data) for i in range(len(data[0]))]
    cols = [i for i in transposed if i != " "* len(i)]

    symbol = ""
    total = subtotal = 0
    for col in cols:
        if "+" in col or "*" in col:
            symbol = col[-1]
            col = col.replace(symbol, "")
            total += subtotal
            subtotal = 0
        num = int(col)
        match symbol:
            case "*":
                subtotal = subtotal * num if subtotal else num
            case "+":
                subtotal += num
    return total + subtotal


print(f"1. {one()}")
print(f"2. {two()}")
