from pathlib import Path
import numpy as np
from scipy.signal import convolve2d

class Day3:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [x[:-1] for x in self.data]

        self.data = [[1 if x == '#' else 0 for x in item] for item in self.data]
        self.data = np.array(self.data)

    def __get_kernel(self, size: int):
        matrix = np.zeros((size, size))
        matrix[0][0] = 1
        matrix[0][-1] = 1
        matrix[-1][0] = 1
        matrix[-1][-1] = 1

        return matrix

    def part_one(self):
        result = 0

        for kernel_size in range(2, self.data.shape[0] + 1):
            kernel = self.__get_kernel(kernel_size)
            tmp = sum(sum((convolve2d(self.data, kernel, mode='valid') / 4).astype(int)))
            result += tmp

        print(result)

if __name__ == "__main__":
    tmp = Day3("data/day3_test.txt")

    tmp.part_one()