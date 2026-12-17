import os

# Bitset BFS: one bit per byte of the maze block, including the newline
# column. Newline and '#' map to 0 (wall), so horizontal shifts can never
# wrap into the next row -- the newline bit blocks them. A whole BFS layer
# is four big-int shifts and a mask, done in C.
#
# int(bytes, 2) puts the first byte at the most significant bit, so byte i
# of a block of length n lives at bit position n-1-i; no reversal needed.
T = bytes(49 if i in (46, 83, 69) else 48 for i in range(256))


def solve_one(m):
    nl = m.find(10)
    w = nl + 1 if nl >= 0 else len(m) + 1
    n = len(m)
    open_mask = int(m.translate(T), 2)
    frontier = 1 << (n - 1 - m.find(83))
    target = 1 << (n - 1 - m.find(69))
    open_mask &= ~frontier
    d = 0
    while True:
        if frontier & target:
            return d
        frontier = ((frontier << 1) | (frontier >> 1)
                    | (frontier << w) | (frontier >> w)) & open_mask
        if not frontier:
            return -1
        open_mask &= ~frontier
        d += 1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = [str(solve_one(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out) + "\n")


main()
