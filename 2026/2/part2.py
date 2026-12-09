from typing import Iterator
from itertools import cycle, chain

PATH = "in.txt"
ORD = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
COLORS_REV = ["v", "b", "g", "y", "o", "r"]

def get_have():
    have = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for c in open(PATH, "r", encoding="utf-8").read():
        have[c] += 1
    return have

def get_dist(cur: int, dest: int):
    return dest - cur if cur < dest else (ORD["v"] - cur + 1) + (dest - ORD["r"])

def next_until(it: Iterator[str], target: str):
    while next(it) != target:
        pass
    return it

def next_best(cur: str, have: dict[str, int]) -> str:
    for c in chain(cur, next_until(cycle(COLORS_REV), cur)):
        if have[c] != 0:
            return c
    return ""

def main():
    have = get_have()
    cur = "r"
    dist = 0
    while sum(have.values()) > 0:
        best = next_best(cur, have)
        dist += get_dist(ORD[cur], ORD[best])
        have[best] -= 1
        cur = best
    print(dist)

if __name__ == "__main__":
    main()