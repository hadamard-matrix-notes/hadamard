#!/usr/bin/env python3
"""Check the 18 quaternary Hadamard matrices using only Python 3.10+.

Run python3 verify.py for the collection, or python3 verify.py 718 for
one order. All calculations use integers. Rows and columns start at 1
in diagnostic messages.
"""
import argparse
from pathlib import Path
import sys


ORDERS = (446, 478, 506, 574, 598, 606, 622, 658, 682,
          694, 718, 826, 838, 886, 958, 974, 982, 986)
DATA = Path(__file__).resolve().parent / "0002-0998"
DIGITS = b"0123"

# For z = a + ib, let u = a + b and v = a - b. Each is +1 or -1.
# A set bit represents -1. The four digits stand for 1, i, -1, -i.
U = bytes.maketrans(DIGITS, b"0011")
V = bytes.maketrans(DIGITS, b"0110")


def encode(row, n):
    """Return the packed signs for a row and for i times that row."""
    u = int(row.translate(U), 2)
    v = int(row.translate(V), 2)
    # Multiplication by i takes (u, v) to (v, -u).
    mask = (1 << n) - 1
    return (u << n) | v, (v << n) | (mask ^ u)


def verify(path, n):
    """Verify the alphabet, dimensions and every entry of the row Gram matrix."""
    data = path.read_bytes().replace(b"\r\n", b"\n")
    lines = data.removesuffix(b"\n").split(b"\n")
    if len(lines) != n:
        raise ValueError(f"expected {n} rows, found {len(lines)}")
    rows = []
    for j, line in enumerate(lines, 1):
        if len(line) != n:
            raise ValueError(f"row {j} has length {len(line)}, expected {n}")
        if line.translate(None, DIGITS):
            k = next(k for k, digit in enumerate(line) if digit not in DIGITS)
            raise ValueError(f"invalid digit in row {j}, column {k + 1}")
        rows.append(encode(line, n))

    # The alphabet and row length imply squared norm n for each row.
    # Dotting the 2n signs of x and y gives twice Re(sum x_j conj(y_j)).
    # If d signs differ, that dot product is 2n - 2d. Using i*y instead
    # of y gives twice the imaginary part. Conjugate symmetry supplies
    # the other triangle of the Gram matrix.
    for j, (x, _) in enumerate(rows):
        for k in range(j):
            y, iy = rows[k]
            real = n - (x ^ y).bit_count()
            imag = n - (x ^ iy).bit_count()
            if real or imag:
                raise ValueError(
                    f"rows {j + 1} and {k + 1} have inner product "
                    f"{real}{imag:+d}i"
                )
    return n * (n - 1) // 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="*", type=int, metavar="N",
                        help="one or more orders (default is all 18)")
    args = parser.parse_args()
    orders = list(dict.fromkeys(args.orders)) or ORDERS
    for n in orders:
        if n not in ORDERS:
            parser.error(f"order {n} is outside this collection")

    total = 0
    for n in orders:
        path = DATA / f"BH{n}.txt"
        try:
            pairs = verify(path, n)
        except (OSError, ValueError) as error:
            print(f"FAIL  {path.name}  {error}", file=sys.stderr)
            return 1
        print(f"PASS  BH({n},4)  {pairs:,} row pairs")
        total += pairs
    print(f"Verified {len(orders)} file(s) and {total:,} row pairs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
