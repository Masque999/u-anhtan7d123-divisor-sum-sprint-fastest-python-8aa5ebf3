import os
from math import gcd, isqrt

SMALL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
         53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 9080191:
        bases = (31, 73)
    elif n < 4759123141:
        bases = (2, 7, 61)
    else:
        bases = BASES
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        ys = y
        x = y
        while g == 1 and r <= 2097152:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 64:
                    lim = 64
                q = 1
                done = 0
                while done + 8 <= lim:
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    done += 8
                while done < lim:
                    y = (y * y + c) % n
                    q *= x - y
                    done += 1
                g = gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def sigma_of(value):
    n = value
    factors = []
    e = (n & -n).bit_length() - 1
    if e:
        factors.append((2, e))
        n >>= e
        if n == 1:
            return (1 << (e + 1)) - 1
    for p in SMALL:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors.append((p, e))
            if n == 1:
                break
        if n < 10000 and p * p > n:
            factors.append((n, 1))
            n = 1
            break
    if n > 1:
        stack = [(n, 1)]
        while stack:
            m, mult = stack.pop()
            if m == 1:
                continue
            root = isqrt(m)
            if root * root == m:
                stack.append((root, mult * 2))
                continue
            if is_prime(m):
                factors.append((m, mult))
                continue
            d = rho(m)
            stack.append((d, mult))
            stack.append((m // d, mult))
    factors.sort()
    total = 1
    i = 0
    nf = len(factors)
    while i < nf:
        p, e = factors[i]
        i += 1
        while i < nf and factors[i][0] == p:
            e += factors[i][1]
            i += 1
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    count = int(data[0])
    cache = {}
    lines = []
    for token in data[1:1 + count]:
        value = int(token)
        answer = cache.get(value)
        if answer is None:
            answer = sigma_of(value)
            cache[value] = answer
        lines.append(str(answer))
    text = "\n".join(lines) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    out_path = os.path.join(out_dir, out_name)
    with open(out_path, "w") as fh:
        fh.write(text)
    with open(out_path) as fh:
        if fh.read() != text:
            with open(out_path, "w") as fh2:
                fh2.write(text)


main()
