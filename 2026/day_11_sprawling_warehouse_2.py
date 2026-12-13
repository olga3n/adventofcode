#!/usr/bin/env python3

import sys


def parse_lines(lines):
    reverse_operations = []
    conditions = []

    for line in lines:
        line = line.rstrip()
        line = line.split(' = ')[1]
        if 'if' in line:
            left, right = line.split(' if ')
        else:
            left, right = line, ''

        tokens = left.split()
        if tokens[0] == 'acc':
            sign = 1
            arg = -int(tokens[-1])
        else:
            sign = -1
            arg = int(tokens[0])

        operation = lambda x, arg=arg, sign=sign: sign * x + arg
        reverse_operations.append(operation)

        if right:
            tokens = right.split()
            condition = (tokens[1], int(tokens[-1]))
        else:
            condition = ('', 0)
        conditions.append(condition)

    return reverse_operations[::-1], conditions[::-1]


def reduce_segments(segments):
    segments = sorted(segments)
    flag = True
    while flag:
        flag = False
        idx = -1
        for i in range(len(segments) - 1):
            left = segments[i]
            right = segments[i + 1]
            if left[1] >= right[0] or left[1] + 1 == right[0]:
                flag = True
                new_seg = (left[0], right[1])
                idx = i
        if flag:
            new_segments = []
            for i in range(len(segments)):
                if i == idx:
                    new_segments.append(new_seg)
                    continue
                if i == idx + 1:
                    continue
                new_segments.append(segments[i])
            segments = new_segments

    return segments


def acc_options_cnt(reverse_operations, conditions, end=2026):
    acc_options = [(end, end)]
    for i, operation in enumerate(reverse_operations):
        options = []
        for interval_1 in acc_options:
            acc_left, acc_right = interval_1
            interval_2 = (
                operation(acc_left),
                operation(acc_right),
            )
            new_acc_left = operation(acc_left)
            new_acc_right = operation(acc_right)
            if interval_2[1] < interval_2[0]:
                interval_2 = (
                    interval_2[1],
                    interval_2[0],
                )

            sign, arg = conditions[i]
            if not sign:
                options.append(interval_2)
            else:
                if sign == '<':
                    if interval_1[0] >= arg:
                        options.append(interval_1)
                    elif interval_1[0] <= arg <= interval_1[1]:
                        options.append((arg, interval_1[1]))

                    if interval_2[1] < arg:
                        options.append(interval_2)
                    elif interval_2[0] < arg < interval_2[1]:
                        options.append((interval_2[0], arg - 1))
                else:
                    if interval_1[1] <= arg:
                        options.append(interval_1)
                    elif interval_1[0] <= arg <= interval_1[1]:
                        options.append((interval_1[0], arg))

                    if interval_2[0] > arg:
                        options.append(interval_2)
                    elif interval_2[0] <= arg < interval_2[1]:
                        options.append((arg + 1, interval_2[1]))

        acc_options = reduce_segments(options)

    result = 0
    for left, right in acc_options:
        result += right - left + 1

    return result


def test_most_acc_options_cnt():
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
    assert 40 == acc_options_cnt(*parse_lines(lines))


def main():
    lines = sys.stdin
    result = acc_options_cnt(*parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
