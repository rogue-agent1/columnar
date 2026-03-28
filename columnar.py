#!/usr/bin/env python3
"""columnar - Columnar transposition cipher."""
import sys, math
def encrypt(text, key):
    order = sorted(range(len(key)), key=lambda i: key[i])
    cols = len(key); rows = math.ceil(len(text) / cols)
    padded = text.ljust(rows * cols)
    grid = [padded[i*cols:(i+1)*cols] for i in range(rows)]
    return "".join("".join(grid[r][c] for r in range(rows)) for c in order)
def decrypt(text, key):
    order = sorted(range(len(key)), key=lambda i: key[i])
    cols = len(key); rows = math.ceil(len(text) / cols)
    col_data = [text[i*rows:(i+1)*rows] for i in range(cols)]
    reorder = [""] * cols
    for i, o in enumerate(order): reorder[o] = col_data[i]
    return "".join(reorder[c][r] for r in range(rows) for c in range(cols)).rstrip()
if __name__ == "__main__":
    if len(sys.argv) < 4: print("Usage: columnar <encrypt|decrypt> <key> <text>"); sys.exit(1)
    cmd, key, text = sys.argv[1], sys.argv[2], " ".join(sys.argv[3:])
    print(encrypt(text, key) if cmd == "encrypt" else decrypt(text, key))
