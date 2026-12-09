import operator

PATH = "in.txt"

def read():
    occ: dict[int, int] = {}
    for n in (int(ln) for ln in open(PATH, "r", encoding="utf-8")):
        occ[n] = occ.setdefault(n, 0) + 1
    return occ

def multiply(it):
    res = 1
    for n in it:
        res *= n
    return res

def main():
    print(multiply(map(operator.itemgetter(0), sorted(read().items(), key=operator.itemgetter(1), reverse=True)[:3])))

if __name__ == "__main__":
    main()