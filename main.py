"""Sum of positive divisors sigma(X) for up to 128 integers up to 2^62 - 1.

Each number is factored by trial division with the primes below 1000, a
deterministic Miller-Rabin test that decides primality for every integer
below 2^64, and Pollard's rho with Brent's cycle search for whatever
composite remains (retrying with a fresh constant whenever a cycle closes
without revealing a factor). Sigma then follows from the prime exponents:
the product over p^e || X of (1 + p + ... + p^e), in exact integers.
"""

import os
import sys
from math import gcd, isqrt


def _primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, marked in enumerate(sieve) if marked]


SMALL_PRIMES = _primes_below(1000)

# Testing these bases decides primality for every integer below 2^64, so
# strong pseudoprimes to small prime bases are still judged composite.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _miller_rabin(n):
    """Primality of an odd n with no prime factor below 1000."""
    d = n - 1
    s = ((d & -d).bit_length() - 1)  # exponent of 2 in n - 1
    d >>= s
    for a in MR_BASES:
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


def _rho(n):
    """One nontrivial factor of the odd composite n, via Brent's rho."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                batch = 128 if r - k > 128 else r - k
                for _ in range(batch):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += batch
            r <<= 1
        if g == n:
            # The batch caught both factors at once; retrace it step by
            # step to separate them.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        # This constant's cycle closed without a factor; try the next.
        c += 1


def _factor_into(n, mult, out):
    """Add the prime exponents of n, scaled by mult, into the dict out."""
    for p in SMALL_PRIMES:
        if p * p > n:
            # No prime at or below the square root divides what is left,
            # so the remainder itself is prime.
            out[n] = out.get(n, 0) + mult
            return
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = out.get(p, 0) + e * mult
            if n == 1:
                return
    # Every prime factor of the remainder exceeds 997; settle primality
    # with Miller-Rabin before reaching for rho.
    if _miller_rabin(n):
        out[n] = out.get(n, 0) + mult
        return
    root = isqrt(n)
    if root * root == n:
        # A perfect square (prime squares included): factor the root once
        # and double its exponents instead of running rho on n itself.
        _factor_into(root, mult * 2, out)
        return
    d = _rho(n)
    _factor_into(d, mult, out)
    _factor_into(n // d, mult, out)


def sigma(n):
    if n == 1:
        return 1
    factors = {}
    _factor_into(n, 1, factors)
    total = 1
    for p, e in factors.items():
        term = 1
        power = 1
        for _ in range(e):
            power *= p
            term += power
        total *= term
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in sorted(os.listdir(in_dir)):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        # No mounted input (local testing): read stdin, write stdout.
        data = sys.stdin.buffer.read()
        out_path = None
    else:
        with open(os.path.join(in_dir, name), "rb") as handle:
            data = handle.read()
        out_path = os.path.join(out_dir, name[:-3] + ".out")

    values = data.split()
    if not values:
        return
    count = int(values[0])
    cache = {}
    lines = []
    for token in values[1 : 1 + count]:
        x = int(token)
        answer = cache.get(x)
        if answer is None:
            answer = sigma(x)
            cache[x] = answer
        lines.append(str(answer))
    text = "\n".join(lines) + "\n"
    if out_path is None:
        sys.stdout.write(text)
    else:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
