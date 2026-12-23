import os


def solve(tokens):
    total = 0
    for tok in tokens:
        value = int(tok)
        if value % 2 == 0:
            total += value * value
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    answer = solve(tokens)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
