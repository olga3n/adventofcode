#!/usr/bin/env python3

import sys


def parse_lines(lines):
    graph = {}
    for line in lines:
        edge_a, conn_lst = line.strip().split('-')
        edge_a = int(edge_a)

        if edge_a not in graph:
            graph[edge_a] = set()

        for edge_b in conn_lst.split(','):
            edge_b = int(edge_b)
            graph[edge_a].add(edge_b)
            if edge_b not in graph:
                graph[edge_b] = set()
            graph[edge_b].add(edge_a)

    return graph


def middle_item(graph):
    corners = []
    for key, value in graph.items():
        if len(value) < 3:
            corners.append(key)

    visited = {x: 0 for x in corners}
    prev_options = set(corners)
    step = 0

    while len(prev_options):
        step += 1
        new_options = set()

        for option in prev_options:
            for next_option in graph[option]:
                if next_option not in visited:
                    visited[next_option] = step
                    new_options.add(next_option)

        prev_options = new_options

    return max(visited.items(), key=lambda x: x[1])[0]


def test_middle_item():
    lines = [
        '7-8',
        '6-9,8',
        '1-4,6',
        '5-7,6,2',
        '9-2,4',
        '3-1',
        '8-3',
    ]
    assert 6 == middle_item(parse_lines(lines))


def main():
    lines = sys.stdin
    result = middle_item(parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
