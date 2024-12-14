from __future__ import annotations
import argparse
import logging
import re
import time
from typing import TextIO, NamedTuple


def parse_args(args=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=argparse.FileType('r'),
                        metavar="PUZZLE_INPUT")
    parser.add_argument('-d', '--debug', action='store_true')
    args = parser.parse_args(args)
    return args


def init_logging(debug=False):
    msg_format = '%(asctime)s %(levelname)s %(message)s'
    date_format = '%m/%d/%Y %H:%M:%S'
    level = logging.INFO
    if debug:
        level = logging.DEBUG
    logging.basicConfig(format=msg_format, datefmt=date_format, level=level)


class Robot:

    def __init__(self, px, py, dx, dy):
        self.px = px
        self.py = py
        self.dx = dx
        self.dy = dy

    def __repr__(self):
        return f"Robot(p={self.px},{self.py} v={self.dx},{self.dy})"

    def tick(self, max_x: int, max_y: int):
        self.px += self.dx
        if self.px < 0:
            self.px = max_x + self.px
        self.px = self.px % max_x

        self.py += self.dy
        if self.py < 0:
            self.py = max_y + self.py
        self.py = self.py % max_y


NUMBER_RE = re.compile(r"[\d-]+")
# SIZE_X = 11
# SIZE_Y = 7
SIZE_X = 101
SIZE_Y = 103


def load_input(fp: TextIO):
    return [NUMBER_RE.findall(line) for line in fp]


def print_grid(robots: list[Robot], max_x: int, max_y: int) -> None:
    grid: list[list[str | int]] = [['.'] * max_x for _ in range(max_y)]
    for robot in robots:
        if isinstance(grid[robot.py][robot.px], str):
            grid[robot.py][robot.px] = 1
        else:
            grid[robot.py][robot.px] += 1
    for y in range(max_y):
        print(*grid[y])


def compute_danger(robots: list[Robot], max_x: int, max_y: int) -> int:
    q1 = q2 = q3 = q4 = 0
    mid_x = max_x // 2
    mid_y = max_y // 2
    for r in robots:
        # print(r)
        if r.px < mid_x:
            if r.py < mid_y:
                q1 += 1
            elif r.py > mid_y:
                q3 += 1
        elif r.px > mid_x:
            if r.py < mid_y:
                q2 += 1
            elif r.py > mid_y:
                q4 += 1
    return q1 * q2 * q3 * q4


def puzzle1(data) -> int:
    robots = [Robot(*[int(x) for x in line]) for line in data]
    for i in range(100):
        for robot in robots:
            robot.tick(SIZE_X, SIZE_Y)
    print_grid(robots, SIZE_X, SIZE_Y)
    return compute_danger(robots, SIZE_X, SIZE_Y)


def print_grid2(robots: list[Robot], max_x: int, max_y: int) -> None:
    grid: list[list[str | int]] = [[' '] * max_x for _ in range(max_y)]
    for robot in robots:
        grid[robot.py][robot.px] = "\033[92m*\033[0m"
    for y in range(max_y):
        print(''.join(grid[y]))


# 94 70167400
# 115 131064960
# 197 68558400
# 216 127915200
# 300 67795200
# 317 132341616


def puzzle2(data) -> int:
    robots = [Robot(*[int(x) for x in line]) for line in data]
    for i in range(100000):
        for robot in robots:
            robot.tick(SIZE_X, SIZE_Y)
        if (i - 13) % 101 == 0 and (i - 93) % 103 == 0:
            print(i+1, compute_danger(robots, SIZE_X, SIZE_Y))
            print_grid2(robots, SIZE_X, SIZE_Y)
            return i + 1


def main(argv=None):
    args = parse_args(argv)

    # Init logging
    init_logging(args.debug)

    data = load_input(args.input)
    answer = puzzle1(data)
    logging.info('Puzzle 1: %r', answer)
    answer = puzzle2(data)
    logging.info('Puzzle 2: %r', answer)


if __name__ == '__main__':
    main()
