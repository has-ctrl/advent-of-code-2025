from utils.get_day_input import get_input


data = [[int(d) for d in line] for line in get_input(day=3).splitlines()]


def one() -> int:
    """
    Find the maximum joltage possible from each bank; what is the total output joltage?
    """
    count = 0
    for bank in data:
        max_battery_1, index_battery_1 = max(bank[:-1]), bank.index(max(bank[:-1]))
        max_battery_2 = max(bank[index_battery_1 + 1 :])
        count += int(str(max_battery_1) + str(max_battery_2))
    return count


def two() -> int:
    """
    """
    return 0


print(f"1. {one()}")
print(f"2. {two()}")
