from pathlib import Path

class Template:
    def __init__(self, filename: Path):
        self.filename = filename

        with open(self.filename, 'r') as f:
            self.data = f.readlines()

if __name__ == "__main__":
    tmp = Template("data/day1_test.txt")