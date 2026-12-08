#!/usr/bin/env python3

import sys
import math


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


def diag_coords_1(size):
    for start_row in range(2, size):
        row = start_row
        for col in range(0, start_row + 1):
            yield row, col
            row -= 1


def diag_coords_2(size):
    for start_col in range(1, size):
        col = start_col
        for row in range(size - 1, start_col - 1, -1):
            yield row, col
            col += 1


def target_coordinates(graph, target=2026, basis=None):
    corners = []
    for key, value in graph.items():
        if len(value) < 3:
            corners.append(key)

    size = int(math.sqrt(len(graph)))

    table = []
    for _ in range(size):
        table.append([-1 for _ in range(size)])


    table[0][0] = corners[0]
    edge_a, edge_b = tuple(graph[table[0][0]])

    table[0][1] = edge_a
    table[1][0] = edge_b
    
    index = 0

    for row, col in diag_coords_1(size):
        if col == 0:
            up = table[row - 1][col]
            up_up = table[row - 2][col]
            diag_options = (
                graph[up].intersection(graph[table[row - 2][col + 1]]) - {up_up}
            )
            options = graph[up] - {up_up} - diag_options
        elif row == 0:
            left = table[row][col - 1]
            left_left = table[row][col - 2]
            diag = table[row + 1][col - 1]
            options = graph[left] - {left_left, diag}
        else:
            left = table[row][col - 1]
            up = table[row - 1][col]
            diag_diag = table[row - 1][col - 1]
            options = graph[left].intersection(graph[up]) - {diag_diag}
            table[row][col] = tuple(options)[0]

        table[row][col] = tuple(options)[0]

    for row, col in diag_coords_2(size):
        left = table[row][col - 1]
        up = table[row - 1][col]
        diag_diag = table[row - 1][col - 1]
        options = graph[left].intersection(graph[up]) - {diag_diag}
        table[row][col] = tuple(options)[0]

    coordinates = {target: (-1, -1)}

    if basis:
        for key in basis:
            coordinates[key] = (-1, -1)

    for i in range(size):
        for j in range(size):
            if table[i][j] in coordinates:
                coordinates[table[i][j]] = (i, j)

    if not basis:
        return coordinates[target]

    basis_dx = basis[2][0] - basis[1][0]
    coord_dx = coordinates[2][0] - coordinates[1][0]

    if abs(basis_dx) != abs(coord_dx):
        for key, value in coordinates.items():
            coordinates[key] = (value[1], value[0])

    if basis_dx != coord_dx:
        for key, value in coordinates.items():
            coordinates[key] = (-value[0], value[1])

    basis_dy = basis[2][1] - basis[1][1]
    coord_dy = coordinates[2][1] - coordinates[1][1]

    if basis_dy != coord_dy:
        for key, value in coordinates.items():
            coordinates[key] = (value[0], -value[1])

    result = (
        basis[1][0] - coordinates[1][0] + coordinates[target][0],
        basis[1][1] - coordinates[1][1] + coordinates[target][1],
    )

    return result


def test_target_coordinates():
    lines = [
        '7-8',
        '6-9,8',
        '1-4,6',
        '5-7,6,2',
        '9-2,4',
        '3-1',
        '8-3',
    ]
    basis = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    }
    assert (12, 22) == target_coordinates(
        parse_lines(lines), target=7, basis=basis,
    )


def main():
    lines = sys.stdin
    basis = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    x, y = target_coordinates(parse_lines(lines), target=2026, basis=basis)
    print(f"{x},{y}")


if __name__ == '__main__':
    main()
