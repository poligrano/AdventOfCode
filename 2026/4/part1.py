TAGS = ["r", "o", "y", "g", "b", "v"]

PATH = "in.txt"

def only_one(ln: str) -> bool:
    return len((set(ln) - {"?"})) <= 1

def issubcomplete(ln: str, sub: str) -> bool:
    i = len(sub)
    while i <= len(ln):
        if ln[i - len(sub):i] != sub:
            return False
        i += len(sub)
    return True

def calc_substr(ln: str) -> int:
    for i in range(1, len(ln)):
        if issubcomplete(ln, ln[:i + 1]) and (len(ln) % (i + 1) == 0 or ln[-(len(ln) % (i + 1)):] == ln[:len(ln) % (i + 1)]):
            return i + 1
    return len(ln)

def rec_brute_calc(ln: str, questions: list[int], i: int) -> int:
    if i < len(questions):
        return min((rec_brute_calc(ln[:questions[i]] + c + ln[questions[i] + 1:], questions, i + 1) for c in TAGS))
    else:
        return calc_substr(ln)

def brute_calc(ln: str) -> int:
    return rec_brute_calc(ln, [i for i in range(len(ln)) if ln[i] == "?"], 0)

def main():
    nix = 0
    for ln in (lnt.strip() for lnt in open(PATH, "r", encoding="utf-8")):
        res = 0
        if only_one(ln):
            res =  1
        else:
            res = brute_calc(ln)
        print(f"{ln} gave {res}")
        nix += res
    print(nix)

if __name__ == "__main__":
    main()