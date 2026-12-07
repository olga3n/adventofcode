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


def reachable_number_sum(buttons):
    options = {0}
    
    for x in range(len(buttons)):
        value_1 = buttons[x](0)
        options.add(value_1)
        for y in range(len(buttons)):
            value_2 = buttons[y](value_1)
            options.add(value_2)
            for z in range(len(buttons)):
                value_3 = buttons[z](value_2)
                options.add(value_3)

    return sum(options)


def test_reachable_number_sum():
    line = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    assert 4268 == reachable_number_sum(parse_line(line))


def main():
    line = sys.stdin.readline()
    result = reachable_number_sum(parse_line(line))
    print(result)


if __name__ == '__main__':
    main()
