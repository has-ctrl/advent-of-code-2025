from utils.get_day_input import get_input

data = get_input(day=1).splitlines()


def one(dial: int = 50, part_two: bool = False) -> int:
    """
    Analyze the rotations in your attached document. What's the actual password to open the door?
    """
    zero_counter = 0
    for rotation in data:
        old_dial = dial
        direction, amount = rotation[0], int(rotation[1:])
        dial += amount if direction == "R" else -amount
        rotations, dial = divmod(dial, 100)
        if dial == 0:
            zero_counter += 1
        if part_two:
            correction = 1 if (old_dial == 0 and direction == "L") or (dial == 0 and direction == "R") else 0
            zero_counter += abs(rotations) - correction
    return zero_counter


def two() -> int:
    """
    Using password method 0x434C49434B, what is the password to open the door?
    """
    return one(part_two=True)


print(f"1. {one()}")
print(f"2. {two()}")
