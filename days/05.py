from utils.get_day_input import get_input

fresh_ranges, ingredients = get_input(day=5).split("\n\n")


def one() -> int:
    """
    How many of the available ingredient IDs are fresh?
    """
    count = 0
    for ingredient in ingredients.splitlines():
        for fresh_range in fresh_ranges.splitlines():
            start, end = fresh_range.split("-")
            if int(start) <= int(ingredient) <= int(end):
                count += 1
                break
    return count


def two() -> int:
    """
    """
    return 0


print(f"1. {one()}")
print(f"2. {two()}")