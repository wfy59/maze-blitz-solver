import os
import sys

# Fastest-path solver for 64-Maze Blitz.
# Reads a batch of mazes and writes the shortest S->E step count per maze.
# Grading mode: reads /input/<id>.in, writes /output/<id>.out.
# Sample mode (stdin/stdout): used by the listing's free-sample check.

_TAB = bytes.maketrans(b"#", b"\x00")


def solve_all(data):
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + r]
        pos += r
        out.append(str(solve_maze(rows, r, c)))
    return out


def solve_maze(rows, r, c):
    w = c + 2
    # Padded grid, walls '#', then translate '#' -> 0 so a single
    # bytearray lookup tells open-and-unvisited.
    pad = b"#" * w
    grid = bytearray(pad)
    sr = sc = er = ec = -1
    for i, row in enumerate(rows):
        j = row.find(b"S")
        if j >= 0:
            sr, sc = i, j
        j = row.find(b"E")
        if j >= 0:
            er, ec = i, j
        grid += b"#"
        grid += row
        grid += b"#"
    grid += pad
    avail = bytearray(grid.translate(_TAB))
    s = (sr + 1) * w + sc + 1
    e = (er + 1) * w + ec + 1
    avail[s] = 0
    frontier = [s]
    level = 0
    av = avail
    while frontier:
        nxt = []
        ap = nxt.append
        for cell in frontier:
            n = cell - 1
            if av[n]:
                av[n] = 0
                ap(n)
            n = cell + 1
            if av[n]:
                av[n] = 0
                ap(n)
            n = cell - w
            if av[n]:
                av[n] = 0
                ap(n)
            n = cell + w
            if av[n]:
                av[n] = 0
                ap(n)
        level += 1
        if not av[e]:
            return level
        frontier = nxt
    return -1


def main():
    # The grader mounts the case at /input and collects /output; on the
    # process driver those mounts are host directories named by env vars.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    in_file = None
    for name in names:
        if name.endswith(".in"):
            in_file = name
            break
    if in_file is not None:
        with open(os.path.join(in_dir, in_file), "rb") as f:
            data = f.read()
        answers = solve_all(data)
        stem = in_file[:-3]
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
            f.write("\n".join(answers).encode())
            if answers:
                f.write(b"\n")
    else:
        data = sys.stdin.buffer.read()
        answers = solve_all(data)
        sys.stdout.write("\n".join(answers))
        if answers:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
