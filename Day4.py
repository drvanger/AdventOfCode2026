from pathlib import Path
from Utils import timer

class Day4:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [x[:-1] for x in self.data]
        self.possible_characters = ['r', 'g', 'b', 'y', 'o', 'v']

    def can_match(self, s, instructions):
        segments = []
        start = 0
        end = instructions

        while start < len(s):
            new_segment = s[start:end]

            while len(new_segment) < instructions:
                new_segment += '?'

            segments.append(new_segment)

            start += instructions
            end += instructions
            if end >= len(s):
                end = len(s)

        for i in range(len(segments[0])):
            chars = set()

            for seg in segments:
                if seg[i] != '?':
                    chars.add(seg[i])

            if len(chars) > 1:
                return False

        return True


    def count_instructions_even_faster(self, s):
        for instructions in range(1, len(s)):
            if self.can_match(s, instructions):
                return  instructions

        return len(s)

    #@timer
    def part_one(self):
        result = 0
        i = 0

        for line in self.data:
            result += self.count_instructions_even_faster(line)
            i += 1

        print(result)

    @timer
    def part_two(self):
        s = ""

        for line in self.data:
            s += line

        print(self.count_instructions_even_faster(s))

if __name__ == "__main__":
    tmp = Day4("data/day4.txt")

    tmp.part_one()
    tmp.part_two()
