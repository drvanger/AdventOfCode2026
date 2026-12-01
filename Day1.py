from pathlib import Path

class Day1:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [int(x) for x in self.data]

    def part_1(self, most_common = True):
        frequencies = {}

        for x in self.data:
            if x in frequencies:
                frequencies[x] += 1
            else:
                frequencies[x] = 1

        freq_ordered = sorted(list(frequencies), key=lambda x: frequencies[x], reverse=True)

        if most_common:
            print(freq_ordered[0] * freq_ordered[1] * freq_ordered[2])
        else:
            print(freq_ordered[-1] * freq_ordered[-2] * freq_ordered[-3])


if __name__ == "__main__":
    d = Day1("data/day1.txt")
    d.part_1(most_common=False)