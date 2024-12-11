from __future__ import annotations
import argparse
import functools
import logging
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


def load_input(fp: TextIO):
    return [int(x) for x in fp.read().split()]


@functools.cache
def blink(stone, i) -> int:
    # print(f"blink({stone}, {i})")
    if i == 0:
        return 1
    if stone == 0:
        return blink(1, i - 1)
    name = f"{stone}"
    if len(name) % 2 == 0:
        return (blink(int(name[:len(name) // 2]), i - 1) +
                blink(int(name[len(name) // 2:]), i - 1))
    return blink(stone * 2024, i - 1)


def puzzle1(data) -> int:
    print(data)
    return sum([blink(s, 25) for s in data])


def puzzle2(data) -> int:
    print(data)
    return sum([blink(s, 75) for s in data])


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
