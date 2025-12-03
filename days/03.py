from utils.get_day_input import get_input

data = [[int(d) for d in line] for line in get_input(day=3).splitlines()]


def one(battery_count: int = 2) -> int:
    """
    Find the maximum joltage possible from each bank; what is the total output joltage?
    """
    count = 0
    for bank in data:
        index = -1
        joltages = ""
        for c in range(battery_count - 1, -1, -1):
            sub_bank = bank[index + 1: len(bank) - c]
            joltage = max(sub_bank)
            index = sub_bank.index(joltage) + index + 1
            joltages += str(joltage)
        count += int(joltages)
    return count


def two() -> int:
    """
    What is the new total output joltage?
    """
    return one(battery_count=12)


print(f"1. {one()}")
print(f"2. {two()}")
