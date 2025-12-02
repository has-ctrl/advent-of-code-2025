from utils.get_day_input import get_input

data = get_input(day=2).split(",")


def one() -> int:
    """
    What do you get if you add up all of the invalid IDs?
    """
    count = 0
    for line in data:
        first, last = line.split("-")
        n_first, n_last = max(1, len(first) // 2), max(1, len(last) // 2)
        l_first, l_last = first[:n_first], last[:n_last]
        if int(l_first) > int(l_last):
            l_last = last[:len(l_last) + 1]
        for i in range(int(l_first), int(l_last) + 1):
            repeated_digits = int(2 * str(i))
            if int(first) <= repeated_digits <= int(last):
                count += repeated_digits
    return count


def two() -> int:
    """
    """
    return 0


print(f"1. {one()}")
print(f"2. {two()}")
