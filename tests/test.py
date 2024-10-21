# 1. test the effect of *args
# 2. test the partials function

from functools import partial

def test(*args, baby: int, daby: str = "None"):
    r = 0
    for arg in args:
        r += arg
    print(f"{r = }")
    print(f"{baby = }")
    print(f"{daby = }")

if __name__ == "__main__":
    test(1, 2, baby=4, daby="5")
    t = partial(test, 10)
    t(1,2,3,4,5, baby="6")