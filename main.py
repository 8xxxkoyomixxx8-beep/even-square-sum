import os


def solve(tokens):
    return sum(v * v for v in map(int, tokens) if v % 2 == 0)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    answer = solve(tokens)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
