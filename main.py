"""Convex hull corner count and twice-area for batches of point sets.

Reads the single .in file in the input directory and writes the matching
.out file in the output directory, one "H A" line per point set.

Method: parse every integer at once (the input layout is fixed: plain
decimal integers separated by single spaces and newlines, so translating
the separators to commas yields a JSON array that the C parser reads far
faster than splitting and converting token by token).  Each point is
packed into one integer key (x and y shifted by +10^6 into 21 bits each),
so sorting the keys sorts the points lexicographically.  One pass over
the sorted distinct points maintains the lower and upper hull chains
simultaneously (Andrew's monotone chain), with the top two points of
each chain cached in locals; turns are judged with exact integer cross
products, and collinear points on an edge are popped so only extreme
corners remain.  Twice the area follows from the shoelace sum over the
joined chains.  Shifted coordinates are safe throughout: cross products
and the closed-polygon shoelace sum are translation invariant.
"""

import json
import os
from operator import mul

_SEP_TO_COMMA = bytes.maketrans(b" \n", b",,")
_OFFSET = 1000000
_MASK = (1 << 21) - 1


def solve(data):
    if data[-1:] == b"\n":
        data = data[:-1]
    a = json.loads(b"[" + data.translate(_SEP_TO_COMMA) + b"]")
    out = []
    pos = 1
    offset = _OFFSET
    mask = _MASK
    for _ in range(a[0]):
        n = a[pos]
        pos += 1
        keys = [
            (x + offset) << 21 | (y + offset)
            for x, y in zip(a[pos : pos + 2 * n : 2], a[pos + 1 : pos + 2 * n : 2])
        ]
        pos += 2 * n
        keys.sort()

        lx = []
        ly = []
        ux = []
        uy = []
        lx_append, ly_append = lx.append, ly.append
        ux_append, uy_append = ux.append, uy.append
        lx_pop, ly_pop = lx.pop, ly.pop
        ux_pop, uy_pop = ux.pop, uy.pop
        lbx = lby = lax = lay = 0
        ubx = uby = uax = uay = 0
        ll = 0
        ul = 0
        prev = -1
        for k in keys:
            if k == prev:
                continue
            prev = k
            x = k >> 21
            y = k & mask
            while ll >= 2 and (lbx - lax) * (y - lay) <= (lby - lay) * (x - lax):
                lx_pop()
                ly_pop()
                ll -= 1
                lbx, lby = lax, lay
                if ll >= 2:
                    lax, lay = lx[-2], ly[-2]
            lax, lay = lbx, lby
            lbx, lby = x, y
            ll += 1
            lx_append(x)
            ly_append(y)
            while ul >= 2 and (ubx - uax) * (y - uay) >= (uby - uay) * (x - uax):
                ux_pop()
                uy_pop()
                ul -= 1
                ubx, uby = uax, uay
                if ul >= 2:
                    uax, uay = ux[-2], uy[-2]
            uax, uay = ubx, uby
            ubx, uby = x, y
            ul += 1
            ux_append(x)
            uy_append(y)

        if ll == 1:
            out.append("1 0")
            continue
        xs = lx + ux[-2:0:-1]
        ys = ly + uy[-2:0:-1]
        area = abs(
            sum(map(mul, xs, ys[1:] + ys[:1]))
            - sum(map(mul, ys, xs[1:] + xs[:1]))
        )
        out.append(f"{len(xs)} {area}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
