#!/usr/bin/env python3

import sys


def instructions_cnt(line):
    result = len(line)

    for repeat_step in range(1, len(line)):
        flag = True
        for i in range(repeat_step):
            symbols_set = set(
                symbol for index, symbol in enumerate(line)
                if index % repeat_step == i
            )
            if len(symbols_set) > 2:
                flag = False
                break
            if len(symbols_set) == 2 and '?' not in symbols_set:
                flag = False
                break
        if flag:
            result = repeat_step
            break

    return result


def instructions_cnt_sum(lines):
    return sum(instructions_cnt(line.rstrip()) for line in lines)


def test_instructions_cnt_sum():
    lines = [
        'rgbrgbrgbr',
        '?rv',
        'o??v???y',
        '??bg?v??',
        '??b?????',
        '???',
    ]
    assert 16 == instructions_cnt_sum(lines)


def main():
    lines = sys.stdin
    result = instructions_cnt_sum(lines)
    print(result)


if __name__ == '__main__':
    main()
