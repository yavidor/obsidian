import random

TRIALS = 1000000000


def X() -> float:
    return random.randrange(1, 7) != 6


def main():
    earnings: int = 1
    total: int = 0
    for n in range(1, TRIALS):
        while not X():
            earnings *= 2
        # print(f"Trial {n}: earnings {earnings}")
        total += earnings
        earnings = 1
        if TRIALS % n == 0:
            print(
                f"Over {n} trials: avg earnings was {total/n}, difference from expecation is: {abs(1.25 - (total/n))}"
            )
    print(
        f"Over {TRIALS} trials total: avg earnings was {total/TRIALS}, difference from expecation is: {abs(1.25 - (total/TRIALS))}"
    )


if __name__ == "__main__":
    main()
