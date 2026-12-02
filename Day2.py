from pathlib import Path

class Day2:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [x[:-1] for x in self.data][0]

        self.sequence = 'roygbv'

        self.positions = {}

        for i in range(len(self.sequence)):
            self.positions[self.sequence[i]] = i

        self.distances = {}

        for c in self.sequence:
            tmp = []

            for d in self.sequence:
                step = self.positions[d] - self.positions[c]
                step = step + len(self.sequence) if step <= 0 else step

                tmp.append((d, step))

            tmp.sort(key=lambda x: x[1], reverse=True)
            self.distances[c] = tmp

    def choose_next(self, current_position, available):
        options = self.distances[current_position]

        for item in options:
            next_destination = item[0]
            steps = item[1]

            if next_destination in available and available[next_destination] > 0:
                available[next_destination] -= 1

                return next_destination, steps

        return -1, -1

    def part_one(self):
        result = 0
        current = 'r'

        for c in self.data:
            step = self.positions[c] - self.positions[current]

            step = step + len(self.sequence) if step <= 0 else step
            result += step
            current = c

        print(result)

    def part_two(self):
        result = 0
        current = 'r'

        available = {}

        for c in self.data:
            if c in available:
                available[c] += 1
            else:
                available[c] = 1

        for _ in range(len(self.data)):
            next_destination, step = self.choose_next(current, available)

            current = next_destination
            result += step

        print(result)

if __name__ == "__main__":
    d = Day2("data/day2.txt")

    d.part_two()