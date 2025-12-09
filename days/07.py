from utils.get_day_input import get_input

data = get_input(day=7).splitlines()


def one() -> int:
    """
    Analyze your manifold diagram. How many times will the beam be split?
    """
    count = 0
    beam_xs = {data[0].index("S")}
    for beam_y, line in enumerate(data[1:]):
        next_beam_xs = set()
        for beam_x in beam_xs:
            if line[beam_x] == "^":
                next_beam_xs.update([beam_x - 1, beam_x + 1])
                count += 1
            else:
                next_beam_xs.add(beam_x)
        beam_xs = next_beam_xs
    return count



def two() -> int:
    """
    """
    return 0


print(f"1. {one()}")
print(f"2. {two()}")
