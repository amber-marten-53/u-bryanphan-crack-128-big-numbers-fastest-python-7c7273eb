import os
from math import gcd, isqrt

SMALL = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131,
    137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223,
    227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311,
    313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409,
    419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503,
    509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601, 607, 613,
    617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691, 701, 709, 719,
    727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809, 811, 821, 823, 827,
    829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941,
    947, 953, 967, 971, 977, 983, 991, 997,
)

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    bases = (2, 7, 61) if n < 4759123141 else BASES
    for a in bases:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    g = 1
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1:
            x = y
            rem = r
            while rem >= 8:
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                rem -= 8
            while rem:
                y = (y * y + c) % n
                rem -= 1
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                rem = 128 if r - k >= 128 else r - k
                while rem >= 8:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    rem -= 8
                while rem:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    rem -= 1
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n):
    out = []
    for p in SMALL:
        while n % p == 0:
            out.append(p)
            n //= p
        if p * p > n:
            if n > 1:
                out.append(n)
            return out
    if n == 1:
        return out
    stack = [n]
    while stack:
        v = stack.pop()
        if is_prime(v):
            out.append(v)
            continue
        r = isqrt(v)
        if r * r == v:
            stack.append(r)
            stack.append(r)
            continue
        d = brent(v)
        stack.append(d)
        stack.append(v // d)
    out.sort()
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    tokens = open(in_dir + "/" + name, "rb").read().split()
    count = int(tokens[0])
    cache = {}
    lines = []
    for token in tokens[1:1 + count]:
        raw = bytes(token)
        line = cache.get(raw)
        if line is None:
            fs = factor(int(raw))
            line = " ".join(map(str, fs))
            cache[raw] = line
        lines.append(line)
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    out_path = out_dir + "/" + name[:-3] + ".out"
    with open(out_path, "w") as handle:
        handle.write("\n".join(lines))
        if lines:
            handle.write("\n")


main()
