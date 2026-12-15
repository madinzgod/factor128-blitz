import os
from math import gcd, isqrt

# Small primes up to 1000 and their product, built by a tiny sieve.
def _sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if bs[i]:
            bs[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, v in enumerate(bs) if v]

SMALL = _sieve(1000)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p

# Deterministic Miller-Rabin base sets by size (all exact in range).
def is_prime(n):
    if n < 2:
        return False
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 1122004669633:
        bases = (2, 13, 23, 1662803)
    elif n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard_brent(n, c, y):
    m = 256
    g = 1
    r = 1
    q = 1
    ys = y
    x = y
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            lim = m if m < r - k else r - k
            for _ in range(lim):
                y = (y * y + c) % n
                q = (q * (x - y)) % n
            g = gcd(q, n)
            k += m
        r <<= 1
    if g == n:
        while True:
            ys = (ys * ys + c) % n
            g = gcd(x - ys, n)
            if g > 1:
                break
    return g

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    if n > 1000000000000:
        # A few Fermat steps: near-equal prime factors split instantly.
        a = r + 1
        for _ in range(256):
            b2 = a * a - n
            b = isqrt(b2)
            if b * b == b2 and a > b:
                factor(a - b, out)
                factor(a + b, out)
                return
            a += 1
    c = 1
    d = pollard_brent(n, c, 2)
    while d == n:
        c += 2
        d = pollard_brent(n, c, 2 + c)
    factor(d, out)
    factor(n // d, out)

def solve_one(n):
    out = []
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL:
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                while g % p == 0:
                    g //= p
                if g == 1:
                    break
    if n > 1:
        factor(n, out)
    out.sort()
    return " ".join(map(str, out))

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    count = int(data[0])
    cache = {}
    lines = []
    for tok in data[1:1 + count]:
        n = int(tok)
        line = cache.get(n)
        if line is None:
            line = solve_one(n)
            cache[n] = line
        lines.append(line)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
