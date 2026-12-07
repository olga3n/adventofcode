#!/usr/bin/env python3

import sys


def parse_lines(lines):
    field = []
    for line in lines:
        field.append(line.rstrip())
    return field


def squares_from_point(field, row, col):
    result = 0
    max_square_size = max(len(field), len(field[0])) - max(row, col)
    for size in range(1, max_square_size):
        corners = (
            field[row + size][col],
            field[row][col + size],
            field[row + size][col + size]
        )
        if all(x == '#' for x in corners):
            result += 1
    return result


def squares_cnt(field):
    result = 0
    rows, cols = len(field), len(field[0])
    for row in range(rows - 1):
        for col in range(cols - 1):
            if field[row][col] != '#':
                continue
            result += squares_from_point(field, row, col)
    return result


def test_squares_cnt_1():
    data = [
        '#...#',
        '.....',
        '.....',
        '.....',
        '#...#',
    ]
    assert 1 == squares_cnt(data)
    data = [
        '.#..#',
        '.....',
        '.....',
        '.#..#',
        '.....',
    ]
    assert 1 == squares_cnt(data)
    data = [
        '.....',
        '.....',
        '.##..',
        '.##..',
        '.....',
    ]
    assert 1 == squares_cnt(data)
    data = [
        '#.###',
        '.##.#',
        '##.##',
        '.#.#.',
        '.##.#',
    ]
    assert 1 == squares_cnt(data)


def test_squares_cnt_2():
    data = [
        '#..#',
        '.##.',
        '.##.',
        '#..#',
    ]
    assert 2 == squares_cnt(data)
    data = [
        '#...#',
        '.....',
        '..#.#',
        '.....',
        '#.#.#',
    ]
    assert 2 == squares_cnt(data)
    data = [
        '#...#..',
        '.......',
        '..#...#',
        '.......',
        '#...#..',
        '.......',
        '..#...#',
    ]
    assert 2 == squares_cnt(data)
    data = [
        '.##..',
        '.##.#',
        '.....',
        '#.##.',
        '..##.',
    ]
    assert 2 == squares_cnt(data)


def test_squares_cnt_3():
    data = [
        '#.#.#',
        '.....',
        '#.#.#',
        '.....',
        '#.#.#',
    ]
    assert 5 == squares_cnt(data)
    data = [
        '#####',
        '#####',
        '#####',
        '#####',
        '#####',
    ]
    assert 30 == squares_cnt(data)



def main():
    lines = sys.stdin
    result = squares_cnt(parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
