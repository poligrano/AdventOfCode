PATH = "in.txt"
TREE = "#"

def parse_ln(ln: str) -> set[int]:
    return {p for p in range(len(ln)) if ln[p] == TREE}

def load_map():
    return [parse_ln(ln) for ln in open(PATH, "r")]

def main():
    m = load_map()
    count = 0
    for (i, row) in enumerate(map(sorted, m)):
        for (j, tree) in enumerate(row):
            for nxt_tree in row[j + 1:]:
                if i + (nxt_tree - tree) < len(m) and tree in m[i + (nxt_tree - tree)] and nxt_tree in m[i + (nxt_tree - tree)]:
                    count += 1
    print(count)

if __name__ == "__main__":
    main()