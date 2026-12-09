PATH = "in.txt"
TREE = "#"

def parse_ln(ln: str) -> set[int]:
    return {p for p in range(len(ln)) if ln[p] == TREE}

def load_map():
    return [parse_ln(ln) for ln in open(PATH, "r")]

def check_square(rot: int, mp: list[set[int]], i: int, tree: int):
    count = 0
    if i + rot < len(mp):
        for nxt_tree in sorted(filter(lambda nxt: nxt > tree, mp[i + rot])):
            l = nxt_tree - tree + rot
            if i + l < len(mp) and nxt_tree - rot in mp[i + l] and tree - rot in mp[i + l - rot]:
                count += 1
    return count


def main():
    mp = load_map()
    count = 0
    for (i, row) in enumerate(map(sorted, mp)):
        for tree in row:
            for rot in range(tree + 1):
                count += check_square(rot, mp, i, tree)
    print(count)

if __name__ == "__main__":
    main()