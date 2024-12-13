from __future__ import annotations
import argparse
import logging
import re
from typing import TextIO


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


NUMBER_RE = re.compile(r"\d+")

def load_input(fp: TextIO):
    lines = [line for line in (line.strip() for line in fp) if line]
    data = []
    for i in range(0, len(lines), 3):
        print("----- Machine -----")
        data.append((tuple(int(x) for x in NUMBER_RE.findall(lines[i])),
                     tuple(int(x) for x in NUMBER_RE.findall(lines[i+1])),
                     tuple(int(x) for x in NUMBER_RE.findall(lines[i+2]))))
    return data


# https://www.reddit.com/r/adventofcode/comments/1hd7irq/2024_day_13_an_explanation_of_the_mathematics
def cramer(a: tuple[int, int], b: tuple[int, int], prize: tuple[int, int],
           a_cost: int, b_cost: int) -> int:
    a_x, a_y = a
    b_x, b_y = b
    p_x, p_y = prize
    det = a_x * b_y - a_y * b_x
    a_count = (p_x * b_y - p_y * b_x) // det
    b_count = (a_x * p_y - a_y * p_x) // det
    x_pos = a_x * a_count + b_x * b_count
    y_pos = a_y * a_count + b_y * b_count
    if p_x == x_pos and p_y == y_pos:
        return a_count * a_cost + b_count * b_cost
    return 0


def puzzle1(data) -> int:
    total_cost = 0
    for machine in data:
        print(machine)
        a, b, p = machine
        cost = cramer(a, b, p, 3, 1)
        total_cost += cost
    return total_cost


def puzzle2(data) -> int:
    offset = 10000000000000
    total_cost = 0
    for machine in data:
        print(machine)
        a, b, p = machine
        p = (p[0] + offset, p[1] + offset)
        cost = cramer(a, b, p, 3, 1)
        total_cost += cost
    return total_cost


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
