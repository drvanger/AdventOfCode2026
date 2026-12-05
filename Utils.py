import time

def timer(fn):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = fn(*args, **kwargs)
        end = time.time()
        print(f"Runtime: {end - start} seconds")

        return result

    return wrapper

class Point2D:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Point2D):
            return False

        return self.x == value.x and self.y == value.y

    def __hash__(self) -> int:
        return (self.x, self.y).__hash__()

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return self.__str__()

    def distance_to(self, other: Point2D) -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)

    def get_every_point_in_distance(self, distance: int):
        points = set()

        for x in range(self.x - distance, self.x + distance):
            for y in range(self.y - distance, self.y + distance):
                test_point = Point2D(x, y)

                if self.distance_to(test_point) == distance:
                    points.add(test_point)

        return points