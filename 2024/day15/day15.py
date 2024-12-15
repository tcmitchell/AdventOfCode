from __future__ import annotations
import argparse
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
    grid = []
    moves = []
    for line in fp:
        line = line.strip()
        if not line:
            continue
        if line.startswith('#'):
            grid.append(list(line))
        else:
            moves.extend(list(line))
    return grid, moves


def move(grid: list[list[str]], src_c, src_r, d_c, d_r) -> tuple[int, int]:
    match grid[src_r + d_r][src_c + d_c]:
        case '.':
            grid[src_r + d_r][src_c + d_c] = grid[src_r][src_c]
            grid[src_r][src_c] = '.'
            return d_c, d_r
        case '#':
            return 0, 0
        case 'O':
            d_c, d_r = move(grid, src_c + d_c, src_r + d_r, d_c, d_r)
            if d_c or d_r:
                grid[src_r + d_r][src_c + d_c] = grid[src_r][src_c]
                grid[src_r][src_c] = '.'
            return d_c, d_r


def make_move(grid: list[list[str]], instruction: str, src_c, src_r) -> tuple[int, int]:
    d_c, d_r = 0, 0
    match instruction:
        case '<':
            d_c, d_r = -1, 0
        case '>':
            d_c, d_r = 1, 0
        case '^':
            d_c, d_r = 0, -1
        case 'v':
            d_c, d_r = 0, 1
    d_c, d_r = move(grid, src_c, src_r, d_c, d_r)
    # print("Moved", d_c, d_r)
    return src_c + d_c, src_r + d_r


def print_grid(grid: list[list[str]]) -> None:
    for line in grid:
        print(''.join(line))


def find_robot(grid: list[list[str]]) -> tuple[int, int]:
    for r, row in enumerate(grid):
        try:
            c = row.index('@')
            return c, r
        except ValueError:
            pass


def sum_gps(grid: list[list[str]]) -> int:
    total = 0
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == 'O':
                total += 100 * r + c
    return total


def puzzle1(data) -> int:
    grid, moves = data
    # print_grid(grid)
    # print(moves)
    c, r = find_robot(grid)
    for instruction in moves:
        c, r = make_move(grid, instruction, c, r)
        # print("Move", instruction)
        # print(c, r)
        # print_grid(grid)
    return sum_gps(grid)


def puzzle2(data) -> int:
    return 0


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
