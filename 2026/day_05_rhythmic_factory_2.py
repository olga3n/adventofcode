#!/usr/bin/env python3

import sys


def parse_line(line):
    buttons = []

    for token in line.rstrip().split():
        token = token.lstrip('[').rstrip(']')

        if token[0] == '*':
            arg = int(token[1:])
            func = lambda x, arg=arg: x * arg
        elif token[0] == '/':
            arg = int(token[1:])
            func = lambda x, arg=arg: x // arg
        elif '->' in token:
            left, right = token.split('->')
            func = lambda x, left=left, right=right: int(str(x).replace(left, right))
        elif token == 'oct':
            func = lambda x: int(oct(x)[2:])
        elif token == 'bksp':
            func = lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0
        else:
            arg = int(token)
            func = lambda x, arg=arg: int(str(x) + str(arg)) if x > 0 else arg

        buttons.append(func)

    return buttons


def reachable_number_sum(buttons, limit=10000):
    options = {0}
    prev_options = {0}

    while len(prev_options):
        new_options = set()
        for value in options:
            for x in range(len(buttons)):
                next_value = buttons[x](value)
                if next_value >= limit:
                    continue
                if next_value not in options:
                    new_options.add(next_value)
        for next_value in new_options:
            options.add(next_value)
        prev_options = new_options

    return sum(options)


def test_reachable_number_sum():
    line = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    assert 35332647 == reachable_number_sum(parse_line(line))


def main():
    line = sys.stdin.readline()
    result = reachable_number_sum(parse_line(line))
    print(result)


if __name__ == '__main__':
    main()
