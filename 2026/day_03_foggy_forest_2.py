#!/usr/bin/env python3

import sys


def parse_lines(lines):
    field = []
    for line in lines:
        field.append(line.rstrip())
    return field


def squares_from_point(field, row, col):
    result = 0
    max_square_diff = max(len(field), len(field[0])) - max(row, col)

    for size in range(1, max_square_diff):
        corners = (
            field[row + size][col],
            field[row][col + size],
            field[row + size][col + size]
        )
        if all(x == '#' for x in corners):
            result += 1

    for dx in range(1, max_square_diff):
        flag_1 = 0 <= col + dx < len(field[0])
        flag_1 = flag_1 & (0 <= col - dx < len(field[0]))

        flag_1 = flag_1 & (0 <= row + dx < len(field))
        flag_1 = flag_1 & (0 <= row + dx + dx < len(field))

        if not flag_1:
            continue

        corners = (
            field[row + dx][col + dx],
            field[row + dx][col - dx],
            field[row + dx + dx][col]
        )
        if all(x == '#' for x in corners):
            result += 1

    for dx in range(1, len(field)):
        for dy in range(1, len(field)):
            if dx == dy:
                continue

            flag_1 = (0 <= col + dy < len(field[0]))
            flag_1 = flag_1 & (0 <= col - dx < len(field[0]))
            flag_1 = flag_1 & (0 <= col - dx + dy < len(field[0]))

            flag_1 = flag_1 & (0 <= row + dx < len(field))
            flag_1 = flag_1 & (0 <= row + dy < len(field))
            flag_1 = flag_1 & (0 <= row + dy + dx < len(field))

            if not flag_1:
                continue

            corners = (
                field[row + dx][col + dy],
                field[row + dy][col - dx],
                field[row + dy + dx][col - dx + dy]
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
        '.#...',
        '....#',
        '.....',
        '#....',
        '...#.',
    ]
    assert 1 == squares_cnt(data)
    data = [
        '..#..',
        '.....',
        '#...#',
        '.....',
        '..#..',
    ]
    assert 1 == squares_cnt(data)
    data = [
        '....#..',
        '.......',
        '#......',
        '.......',
        '......#',
        '.......',
        '..#....',
    ]
    assert 1 == squares_cnt(data)


def test_squares_cnt_2():
    data = [
        '#..#..#',
        '.......',
        '.......',
        '#..#..#',
        '.......',
        '.......',
        '#..#..#',
    ]
    assert 6 == squares_cnt(data)
    data = [
        '..#....',
        '....#..',
        '.#....#',
        '...#...',
        '#....#.',
        '..#....',
        '....#..',
    ]
    assert 6 == squares_cnt(data)


def test_squares_cnt_3():
    """
    data = [
        '#.###',
        '.##.#',
        '##.##',
        '.#.#.',
        '.##.#',
    ]
    assert 5 == squares_cnt(data)
    """
    data = [
        '#######',
        '#######',
        '#######',
        '#######',
        '#######',
        '#######',
        '#######',
    ]
    assert 196 == squares_cnt(data)



def main():
    lines = sys.stdin
    result = squares_cnt(parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
