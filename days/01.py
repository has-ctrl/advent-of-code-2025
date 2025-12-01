from utils.get_day_input import get_input

data = get_input(day=1).splitlines()

def one(dial: int = 50) -> int:
    """
    Analyze the rotations in your attached document. What's the actual password to open the door?
    """
    zero_counter = 0
    for i, rotation in enumerate(data):
        direction, amount = rotation[0], int(rotation[1:])
        dial += amount if direction == "R" else -amount
        dial %= 100
        if dial == 0:
            zero_counter += 1
    return zero_counter


print(f"1. {one()}")