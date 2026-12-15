import random


def X() -> float:
    return random.randrange(1, 7) == 6


def main():
    earnings: int = 1
    for n in range(0, 1000):
        if not X():
            earnings *= 2


if __name__ == "__main__":
    main()
