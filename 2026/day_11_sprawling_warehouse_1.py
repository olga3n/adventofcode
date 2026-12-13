#!/usr/bin/env python3

import sys


def parse_lines(lines):
    operations = []

    for line in lines:
        line = line.rstrip()
        line = line.split(' = ')[1]
        if 'if' in line:
            left, right = line.split(' if ')
        else:
            left, right = line, ''

        if '<' in right:
            arg = int(right.split()[-1])
            condition = lambda x, arg=arg: x < arg
        elif '>' in right:
            arg = int(right.split()[-1])
            condition = lambda x, arg=arg: x > arg
        else:
            condition = lambda x: True

        tokens = left.split()
        if tokens[0] == 'acc':
            sign = 1
            arg = int(tokens[-1])
        else:
            sign = -1
            arg = int(tokens[0])
        operation = (
            lambda x, arg=arg, sign=sign, condition=condition:
            sign * x + arg if condition(x) else x
        )
        operations.append(operation)

    return operations


def acc_value(operations, start=2026):
    acc = start
    for operation in operations:
        acc = operation(acc)
    return acc


def test_most_acc_value():
    lines = [
        'acc = acc + 48 if acc < 460',
        'acc = 1538 - acc',
        'acc = 2109 - acc if acc > 1055',
        'acc = acc + 513',
        'acc = acc + -8 if acc > 1554',
        'acc = 3937 - acc',
        'acc = 4773 - acc if acc > 2385',
        'acc = acc + 1 if acc > 2380',
        'acc = 4765 - acc if acc < 2382',
        'acc = acc + -1 if acc < 2384',
        'acc = 4769 - acc if acc < 2385',
        'acc = acc + -359',
    ]
    assert 3545 == acc_value(parse_lines(lines))


def main():
    lines = sys.stdin
    result = acc_value(parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
