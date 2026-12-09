PATH = "in.txt"
ORD = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def main():
    prog = "r" + open(PATH, "r", encoding="utf-8").read()
    dist = 0
    for i in range(len(prog) - 1):
        cur = ORD[prog[i]]
        dest = ORD[prog[i + 1]]
        if cur < dest:
            dist += dest - cur
        else:
            dist += (ORD["v"] - cur + 1) + (dest - ORD["r"])
    print(dist)

if __name__ == "__main__":
    main()