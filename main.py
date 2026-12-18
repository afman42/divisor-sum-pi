"""Sigma(X) for up to 128 integers below 2^62, fast and exact."""

import os
import sys
from math import gcd, isqrt

# ---------------------------------------------------------------- small primes

_LIMIT = 1000
_is_small_prime = bytearray([1]) * (_LIMIT + 1)
_is_small_prime[0] = _is_small_prime[1] = 0
for _i in range(2, isqrt(_LIMIT) + 1):
    if _is_small_prime[_i]:
        _is_small_prime[_i * _i::_i] = bytearray(
            len(range(_i * _i, _LIMIT + 1, _i)))
SMALL_PRIMES = [i for i in range(2, _LIMIT + 1) if _is_small_prime[i]]
PRIMORIAL = 1
for _p in SMALL_PRIMES:
    PRIMORIAL *= _p

# ---------------------------------------------------------------- primality

_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin, valid for every n < 2^64."""
    if n < 2:
        return False
    if n <= _LIMIT:
        return bool(_is_small_prime[n])
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in _BASES:
        a %= n
        if a == 0:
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


# ---------------------------------------------------------------- Pollard-Brent

def pollard(n):
    """Return a nontrivial factor of composite n."""
    if not n & 1:
        return 2
    local_gcd = gcd
    c = 1
    while True:
        y = 2 + c  # vary the start on restart
        m = 128
        g = r = 1
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = local_gcd(q, n)
                k += m
            r <<= 1
        if g == n:  # backtrack one step at a time to isolate a factor
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = local_gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # this constant failed, retry with the next one


# ---------------------------------------------------------------- factoring

def _factor_rest(x, out):
    if x == 1:
        return
    if is_prime(x):
        out[x] = out.get(x, 0) + 1
        return
    root = isqrt(x)
    if root * root == x:  # perfect square: factor the root, double exponents
        sub = {}
        _factor_rest(root, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    root = round(x ** (1.0 / 3.0))  # float estimate, verified exactly below
    for cand in (root - 1, root, root + 1):
        if cand > 0 and cand * cand * cand == x:  # perfect cube
            sub = {}
            _factor_rest(cand, sub)
            for p, e in sub.items():
                out[p] = out.get(p, 0) + 3 * e
            return
    d = pollard(x)
    _factor_rest(d, out)
    _factor_rest(x // d, out)


def factor(x):
    """Return {prime: exponent} for x >= 1."""
    out = {}
    if x == 1:
        return out
    local_gcd = gcd
    if local_gcd(x, PRIMORIAL) > 1:
        for p in SMALL_PRIMES:
            if x % p == 0:
                e = 0
                while x % p == 0:
                    x //= p
                    e += 1
                out[p] = e
            if p * p > x:
                break
    _factor_rest(x, out)
    return out


def sigma(fac):
    s = 1
    for p, e in fac.items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


# ---------------------------------------------------------------- I/O

def solve(nums):
    n = nums[0]
    cache = {}
    lines = []
    for x in nums[1:1 + n]:
        v = cache.get(x)
        if v is None:
            v = cache[x] = sigma(factor(x))
        lines.append(str(v))
    return '\n'.join(lines) + '\n'


def main():
    try:
        names = sorted(n for n in os.listdir('/input') if n.endswith('.in'))
    except OSError:
        names = []
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
        text = solve(list(map(int, data.split())))
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + name[:-3] + '.out', 'w') as f:
            f.write(text)
        return
    data = sys.stdin.buffer.read()
    if not data.strip():
        return
    sys.stdout.write(solve(list(map(int, data.split()))))


if __name__ == '__main__':
    main()
