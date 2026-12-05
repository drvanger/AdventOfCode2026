from pathlib import Path

class Day5:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [x[:-1] for x in self.data]
        self.buttons = [self.Button(x) for x in self.data[0].split()]

    class Button:
        def __init__(self, instruction: str):
            self.raw_instruction = instruction[1:-1]

        def __str__(self) -> str:
            return self.raw_instruction

        def perform_action(self, value: str, limit_digits = None):
            result = ""

            if self.raw_instruction[0] == '*':
                self_number = int(self.raw_instruction[1:])
                other_number = int(value)
                result = str(self_number * other_number)

            elif self.raw_instruction[0] == '/':
                self_number = int(self.raw_instruction[1:])
                other_number = int(value)
                result = str(other_number // self_number)

            elif len(self.raw_instruction.split('->')) > 1:
                args = self.raw_instruction.split('->')
                a, b = args[0], args[1]

                res = ""
                for c in value:
                    if c == a:
                        res += b
                    else:
                        res += c

                result = res
            elif self.raw_instruction == 'oct':
                result = oct(int(value))[2:]

            elif self.raw_instruction == 'bksp':
                if len(value) == 1:
                    result = "0"
                else:
                    result = value[:-1]

            else:
                result = str(int(value + self.raw_instruction))

            if limit_digits is None:
                return result
            else:
                if len(result) > limit_digits:
                    return value
                else:
                    return result

    def gather_numbers(self, numbers: set[int], remaining_depth: int):
        if remaining_depth <= 0:
            return numbers

        new_numbers = set()

        for number in numbers:
            for button in self.buttons:
                new_numbers.add(int(button.perform_action(str(number))))

        numbers = numbers.union(new_numbers)

        return self.gather_numbers(numbers, remaining_depth - 1)

    def gather_numbers_limited_digits(self, numbers: set[int], digit_limit: int, memo):
        new_numbers = set()

        for number in numbers:
            if number not in memo:
                new_numbers_per_init = set()

                for button in self.buttons:
                    result = int(button.perform_action(str(number), limit_digits=digit_limit))

                    new_numbers.add(result)
                    new_numbers_per_init.add(result)

                memo[number] = new_numbers_per_init

        before = len(numbers)
        numbers = numbers.union(new_numbers)
        after = len(numbers)

        if before == after:
            return numbers

        return self.gather_numbers_limited_digits(numbers, digit_limit, memo)

    def part_one(self):
        numbers = set()
        numbers.add(0)

        numbers = self.gather_numbers(numbers, 3)

        print(sum(numbers))

    def part_two(self):
        numbers = set()
        numbers.add(0)
        memo = dict()

        numbers = self.gather_numbers_limited_digits(numbers, 4, memo = memo)

        print(sum(numbers))

if __name__ == "__main__":
    tmp = Day5("data/day5.txt")

    tmp.part_two()