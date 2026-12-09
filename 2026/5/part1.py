import operator

PATH = "in.txt"

def app(num: int, a: int) -> int:
    return num * 10 + a

def mul(num: int, a: int) -> int:
    return num * a

def div(num: int, a: int) -> int:
    return num // a

def atob(num: int, a: int, b: int) -> int:
    return int(str(num).replace(str(a), str(b)))

def tooct(num: int) -> int:
    return int(oct(num)[2:])

def bksp(num: int) -> int:
    return num // 10

def ascmd(c: str):
    if c == "oct":
        return lambda n: tooct(n), False
    if c == "bksp":
        return lambda n: bksp(n), False
    if c[0] == "*":
        return lambda n: mul(n, int(c[1:])), False
    if c[0] == "/":
        return lambda n: div(n, int(c[1:])), False
    if "->" in c:
        a, b = c.split("->")
        return lambda n: atob(n, int(a), int(b)), int(a) == 0
    return lambda n: app(n, int(c)), True

def parse(cmd: list[str]):
    cmds = []
    for c in cmd:
        cmds.append(ascmd(c.strip("[]")))
    return cmds

res: set[int] = set()

def rec(n: int, cmds, d: int):
    if d <= 2:
        for (f, _) in cmds:
            nn = f(n)
            res.add(nn)
            rec(nn, cmds, d + 1)

def main():
    cmds = parse((open(PATH, "r", encoding="utf-8").read().split()))
    for (b, _) in filter(operator.itemgetter(1), cmds):
        n = b(0)
        res.add(n)
        rec(n, cmds, 1)
    print(sum(res))

if __name__ == "__main__":
    main()