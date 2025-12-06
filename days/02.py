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
        i_first, i_last = first[:n_first], last[:n_last]
        if int(i_first) > int(i_last):
            i_last = last[:len(i_last) + 1]
        for i in range(int(i_first), int(i_last) + 1):
            repeated_digits = int(2 * str(i))
            if int(first) <= repeated_digits <= int(last):
                count += repeated_digits
    return count


def two() -> int:
    """
    What do you get if you add up all of the invalid IDs using these new rules?
    """
    count = 0
    for line in data:
        invalid_ids = set()
        first, last = line.split("-")
        for x in range(int(first), int(last) + 1):
            x = str(x)
            for k in range(2, len(x) + 1):
                if len(x) % k == 0:
                    pattern = x[: len(x) // k]
                    if pattern * k == x:
                        invalid_ids.add(int(x))
        count += sum(invalid_ids)
    return count


print(f"1. {one()}")
print(f"2. {two()}")
