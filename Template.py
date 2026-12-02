from pathlib import Path

class Template:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

        self.data = [x[:-1] for x in self.data]

if __name__ == "__main__":
    tmp = Template("data/day1_test.txt")