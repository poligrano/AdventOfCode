PATH = "in.txt"

def check(ln: str, l: int) -> bool:
    f: list[str | None] = [None] * l
    for i in range(l):
        for j in range(i, len(ln), l):
            if ln[j] != "?":
                if f[i] == None:
                    f[i] = ln[j]
                elif f[i] != ln[j]:
                    return False
    return True

def calc(ln: str) -> int:
    for l in range(1, len(ln)):
        if check(ln, l):
            return l
    return len(ln)

def main():
    ln = open(PATH, "r", encoding="utf-8").read().replace("\n", "")
    print(calc(ln))

if __name__ == "__main__":
    main()