from __future__ import annotations
import argparse
import logging
from collections.abc import Iterable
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
    return [line.strip() for line in fp]


def neighbors(plot: tuple[int, int]) -> list[tuple[int, int]]:
    r, c = plot
    return [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]


def build_region(grid: dict[tuple[int, int], str], start: tuple[int, int]) -> set[tuple[int, int]]:
    logging.info('Building region %r', start)
    region = set()
    visited = set()
    q = {start}
    plant = grid[start]
    while q:
        plot = q.pop()
        visited.add(plot)
        try:
            if grid[plot] == plant:
                region.add(plot)
                for n in neighbors(plot):
                    if n not in region and n not in visited:
                        q.add(n)
        except KeyError:
            pass
        logging.info("build_region queue length = %d", len(q))
    return region


def compute_perimeter(grid: dict[tuple[int, int], str], region: Iterable[tuple[int, int]]) -> int:
    perimeter = 0
    plant = grid[next(iter(region))]
    for plot in region:
        for n in neighbors(plot):
            try:
                if grid[n] != plant:
                    perimeter += 1
            except KeyError:
                perimeter += 1
    return perimeter


def puzzle1(data: list[str]) -> int:
    grid = {}
    for r in range(len(data)):
        for c in range(len(data[r])):
            grid[(r, c)] = data[r][c]
    in_region = set()
    regions = []
    for plot in grid.keys():
        if plot in in_region:
            continue
        region = build_region(grid, plot)
        in_region.update(region)
        regions.append(region)
    cost = 0
    for region in regions:
        area = len(region)
        perimeter = compute_perimeter(grid, region)
        cost += area * perimeter
        print("%s: area %d; perimeter %d; %r" % (grid[next(iter(region))], area, perimeter, region))
    return cost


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
