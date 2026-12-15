import math
import random


def X(n: int) -> float:
    return math.pow(random.randrange(0, 7) / 6, n)


def Y(n: int) -> float:
    return math.pow(2, X(n) - 1)


def main():
    for i in range(0, 600):
        print(X(i) * 6)


if __name__ == "__main__":
    main()
