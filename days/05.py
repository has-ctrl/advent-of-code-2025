from utils.get_day_input import get_input

fresh_ranges, ingredients = get_input(day=5).split("\n\n")
fresh_ranges = sorted([tuple(map(int, r.split("-"))) for r in fresh_ranges.splitlines()])

def one() -> int:
    """
    How many of the available ingredient IDs are fresh?
    """
    count = 0
    for ingredient in ingredients.splitlines():
        for low, high in fresh_ranges:
            if low <= int(ingredient) <= high:
                count += 1
                break
    return count


def two() -> int:
    """
    How many ingredient IDs are considered to be fresh according to the fresh ingredient ID ranges?
    """
    count = 0
    current_low, current_high = fresh_ranges[0]
    for next_low, next_high in fresh_ranges[1:]:
        if current_high >= next_low:
            current_high = max(current_high, next_high)
            continue
        count += current_high - current_low + 1
        current_low, current_high = next_low, next_high
    return count + current_high - current_low + 1


print(f"1. {one()}")
print(f"2. {two()}")