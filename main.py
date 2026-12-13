import os
import sys


def solve(data):
    """data: bytes of the whole batch. Returns bytes of answers, one per line."""
    pos = 0
    n = len(data)

    def read_int():
        nonlocal pos
        while pos < n and data[pos] <= 32:
            pos += 1
        v = 0
        while pos < n and 48 <= data[pos] <= 57:
            v = v * 10 + data[pos] - 48
            pos += 1
        return v

    t = read_int()
    out = []
    for _ in range(t):
        r = read_int()
        c = read_int()
        while pos < n and data[pos] != 10:
            pos += 1
        pos += 1
        stride = c + 2
        # Padded grid: wall border on every side, so neighbour checks
        # need no bounds tests. Cells are mutated to '#' when visited.
        grid = bytearray(b"#" * stride)
        start = -1
        goal = -1
        for _ in range(r):
            row = data[pos:pos + c]
            pos += c + 1  # skip the newline
            base = len(grid) + 1
            s = row.find(83)  # 'S'
            if s >= 0:
                start = base + s
            e = row.find(69)  # 'E'
            if e >= 0:
                goal = base + e
            grid += b"#"
            grid += row
            grid += b"#"
        grid += b"#" * stride

        if start < 0 or goal < 0:
            out.append("-1")
            continue

        # Level-by-level BFS with unrolled neighbours; the answer is
        # the level at which the goal cell is first reached.
        g = grid
        g[start] = 35  # '#'
        frontier = [start]
        dist = 0
        found = -1
        while frontier and found < 0:
            dist += 1
            nxt = []
            append = nxt.append
            for cell in frontier:
                nb = cell - 1
                if g[nb] != 35:
                    if nb == goal:
                        found = dist
                        break
                    g[nb] = 35
                    append(nb)
                nb = cell + 1
                if g[nb] != 35:
                    if nb == goal:
                        found = dist
                        break
                    g[nb] = 35
                    append(nb)
                nb = cell - stride
                if g[nb] != 35:
                    if nb == goal:
                        found = dist
                        break
                    g[nb] = 35
                    append(nb)
                nb = cell + stride
                if g[nb] != 35:
                    if nb == goal:
                        found = dist
                        break
                    g[nb] = 35
                    append(nb)
            frontier = nxt
        out.append(str(found))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is not None:
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        ans = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(ans)
    else:
        data = sys.stdin.buffer.read()
        if data.strip():
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
