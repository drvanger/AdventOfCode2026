from pathlib import Path
import numpy as np
from scipy.signal import convolve2d
from Utils import Point2D, timer

class Day3:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [x[:-1] for x in self.data]

        self.data = [[1 if x == '#' else 0 for x in item] for item in self.data]
        self.data = np.array(self.data)

    class Square:
        def __init__(self, a: Point2D, b: Point2D, c: Point2D, d: Point2D):
            self.points = []
            self.points.append(a)
            self.points.append(b)
            self.points.append(c)
            self.points.append(d)

            self.x_min = 1e6
            self.x_max = -1e6
            self.y_min = 1e6
            self.y_max = -1e6

            for point in self.points:
                if point.x < self.x_min:
                    self.x_min = point.x

                if point.x > self.x_max:
                    self.x_max = point.x

                if point.y < self.y_min:
                    self.y_min = point.y

                if point.y > self.y_max:
                    self.y_max = point.y

            x_shift = -1 * self.x_min
            y_shift = -1 * self.y_min

            self.x_max += x_shift
            self.y_max += y_shift

            for point in self.points:
                point.x += x_shift
                point.y += y_shift

            self.points_set = set(self.points)

        def get_image(self):
            base = np.zeros((self.y_max + 1, self.x_max + 1))

            for p in self.points_set:
                base[p.y][p.x] = 1

            return base

        def __eq__(self, value: object, /) -> bool:
            if not isinstance(value, Day3.Square):
                return False

            return self.points_set == value.points_set

        def __repr__(self):
            return self.__str__()

        def __str__(self) -> str:
            return str(self.get_image())


    def __get_kernel(self, size: int):
        matrix = np.zeros((size, size))
        matrix[0][0] = 1
        matrix[0][-1] = 1
        matrix[-1][0] = 1
        matrix[-1][-1] = 1

        return matrix

    def __get_rotated_kernels(self, size: int):
        origin = Point2D(0, 0)

        squares = []

        for p1 in origin.get_every_point_in_distance(size):
            potential_p2s = [Point2D(p1.y, -1 * p1.x), Point2D(-1 * p1.y, p1.x)]

            for p2 in potential_p2s:
                if p1 != p2 and (p1.x * p2.x + p1.y * p2.y) == 0:
                    p3 = Point2D(p1.x + p2.x, p1.y + p2.y)

                    sq = Day3.Square(Point2D(0, 0), Point2D(p1.x, p1.y), Point2D(p2.x, p2.y), Point2D(p3.x, p3.y))
                    if sq not in squares:
                        squares.append(sq)

        return squares

    def part_one(self):
        result = 0

        for kernel_size in range(2, self.data.shape[0] + 1):
            kernel = self.__get_kernel(kernel_size)
            tmp = sum(sum((convolve2d(self.data, kernel, mode='valid') / 4).astype(int)))
            result += tmp

        print(result)


    @timer
    def part_two(self):
        result = 0

        for kernel_size in range(1, self.data.shape[0] + 1):
            kernels =  self.__get_rotated_kernels(kernel_size)

            for kernel in kernels:
                tmp = sum(sum((convolve2d(self.data, kernel.get_image(), mode='valid') / 4).astype(int)))
                result += tmp

        print(result)

if __name__ == "__main__":
    tmp = Day3("data/day3_test.txt")

    tmp.part_two()