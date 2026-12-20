from collections import defaultdict

class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: list[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        result = 0

        for (x2, y2), freq in self.points.items():

            if abs(x2 - x) == abs(y2 - y) and x != x2:

                result += (
                    freq *
                    self.points.get((x, y2), 0) *
                    self.points.get((x2, y), 0)
                )

        return result