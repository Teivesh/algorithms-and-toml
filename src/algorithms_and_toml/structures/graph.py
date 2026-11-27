"""Пример простого неориентированного графа. Запуск: python graph.py."""

from pathlib import Path


class Graph:
    def __init__(self, vertex_count):
        if vertex_count < 0:
            raise ValueError("Число вершин не может быть отрицательным")
        self.vertices = range(vertex_count)
        self._edges = []

    def add_edge(self, first, second):
        if first not in self.vertices or second not in self.vertices:
            raise ValueError("Такой вершины нет")
        if first == second:
            raise ValueError("Петли запрещены")
        edge = (min(first, second), max(first, second))
        if edge not in self._edges:
            self._edges.append(edge)

    def edge_list(self):
        return self._edges.copy()

    def adjacency_list(self):
        neighbors = [[] for _ in self.vertices]
        for first, second in self._edges:
            neighbors[first].append(second)
            neighbors[second].append(first)
        return neighbors

    def adjacency_matrix(self):
        matrix = [[0] * len(self.vertices) for _ in self.vertices]
        for first, second in self._edges:
            matrix[first][second] = matrix[second][first] = 1
        return matrix

    def incidence_matrix(self):
        matrix = [[0] * len(self._edges) for _ in self.vertices]
        for column, (first, second) in enumerate(self._edges):
            matrix[first][column] = matrix[second][column] = 1
        return matrix

    def save_dot(self, filename):
        lines = ["graph G {"]
        for vertex in self.vertices:
            lines.append(f"    {vertex};")
        for first, second in self._edges:
            lines.append(f"    {first} -- {second};")
        lines.append("}")
        Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    graph = Graph(5)
    for first, second in [(0, 1), (1, 2), (2, 3), (0, 3)]:
        graph.add_edge(first, second)

    print("Список рёбер:", graph.edge_list())
    print("Список смежности:", graph.adjacency_list())
    print("Матрица смежности:")
    for row in graph.adjacency_matrix():
        print(*row)
    print("Матрица инцидентности:")
    for row in graph.incidence_matrix():
        print(*row)
    graph.save_dot("graph.dot")
