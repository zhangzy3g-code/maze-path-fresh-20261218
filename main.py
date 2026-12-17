import os


def solve_block(block):
    lines = block.split(b"\n")
    while lines and not lines[-1]:
        lines.pop()
    if not lines:
        return None
    rows = len(lines)
    cols = len(lines[0])
    width = cols + 2
    grid = bytearray(b"#" * (width * (rows + 2)))
    for r, line in enumerate(lines):
        start = (r + 1) * width + 1
        grid[start:start + cols] = line
    stride = cols + 1
    sp = block.find(b"S")
    ep = block.find(b"E")
    start = (sp // stride + 1) * width + sp % stride + 1
    goal = (ep // stride + 1) * width + ep % stride + 1
    size = len(grid)
    dist_a = [-1] * size
    dist_b = [-1] * size
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = -1
    while front_a and front_b:
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
            depth_a, depth_b = depth_b, depth_a
        nxt = []
        append = nxt.append
        nd = depth_a + 1
        for cell in front_a:
            for nb in (cell - width, cell + width, cell - 1, cell + 1):
                if grid[nb] == 35:
                    continue
                other = dist_b[nb]
                if other >= 0:
                    cand = nd + other
                    if best < 0 or cand < best:
                        best = cand
                elif dist_a[nb] < 0:
                    dist_a[nb] = nd
                    append(nb)
        front_a = nxt
        depth_a = nd
        if best >= 0 and depth_a + depth_b >= best:
            break
    return best


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    answers = []
    for block in data.split(b"\n\n"):
        if block.strip():
            answers.append(str(solve_block(block)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
