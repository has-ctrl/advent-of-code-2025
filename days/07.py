from collections import defaultdict

from utils.get_day_input import get_input

data = get_input(day=7).splitlines()


def one(part_two: bool = False) -> int:
    """
    Analyze your manifold diagram. How many times will the beam be split?
    """
    count = 0
    beam_xs = {data[0].index("S"): 1}
    for beam_y, line in enumerate(data[1:]):
        next_beam_xs = defaultdict(int)
        for beam_x, timelines in beam_xs.items():
            if line[beam_x] == "^":
                next_beam_xs[beam_x - 1] += timelines
                next_beam_xs[beam_x + 1] += timelines
                count += 1
            else:
                next_beam_xs[beam_x] += timelines
        beam_xs = next_beam_xs
    return count if not part_two else sum(beam_xs.values())



def two() -> int:
    """
    In total, how many different timelines would a single tachyon particle end up on?
    """
    return one(part_two=True)


print(f"1. {one()}")
print(f"2. {two()}")
