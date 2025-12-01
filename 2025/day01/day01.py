from __future__ import annotations
import argparse
import logging
from collections.abc import Generator, Sequence
from typing import TextIO

# Part 2:
#  * 5984 is too high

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


def load_input(fp: TextIO) -> Generator[tuple[str, int]]:
    for line in fp:
        line = line.strip()
        yield line[0], int(line[1:])


def puzzle1(data: Sequence[tuple[str, int]]) -> int:
    password = 0
    pos = 50
    for d, c in data:
        match d:
            case 'L':
                pos -= c
                while pos < 0:
                    pos = 100 + pos
            case 'R':
                pos += c
                while pos >= 100:
                    pos -= 100
            case _:
                raise ValueError(f"Unexpected direction: {d}")
        if pos == 0:
            password += 1
    return password


def puzzle2(data) -> int:
    password = 0
    pos = 50
    for d, c in data:
        match d:
            case 'L':
                if 0 < pos <= c:
                    c -= pos
                    pos -= pos
                    password += 1
                while c >= 100:
                    c -= 100
                    password += 1
                pos -= c
                while pos < 0:
                    pos = 100 + pos
            case 'R':
                if c >= 100 - pos:
                    c -= 100 - pos
                    pos = 0
                    password += 1
                while c >= 100:
                    c -= 100
                    password += 1
                pos += c
                while pos >= 100:
                    pos -= 100
            case _:
                raise ValueError(f"Unexpected direction: {d}")
    return password


def main(argv=None):
    args = parse_args(argv)

    # Init logging
    init_logging(args.debug)

    data = list(load_input(args.input))
    answer = puzzle1(data)
    logging.info('Puzzle 1: %r', answer)
    answer = puzzle2(data)
    logging.info('Puzzle 2: %r', answer)


if __name__ == '__main__':
    main()
