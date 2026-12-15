# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=128-big-numbers-divisor-sum)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/arsalive-dot/128-big-numbers-divisor-sum/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=128-big-numbers-divisor-sum)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/arsalive-dot/128-big-numbers-divisor-sum/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=128-big-numbers-divisor-sum)

Entry for the [make.fun bounty "128 Big Numbers Divisor Sum: Fastest
Python"](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063):
given up to 128 integers X with 2 <= X <= 2^62 - 1, write sigma(X), the sum
of all positive divisors of X, one per line.

`main.py` (Python 3.13, standard library only) reads the test from
`/input/<id>.in` and writes answers to `/output/<id>.out` (the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables override
those directories; with no input file mounted it reads stdin and writes
stdout for local testing).

How it works: each number is factored by trial division with the primes
below 1000, a deterministic Miller-Rabin test whose seven bases decide
primality for every integer below 2^64 (so strong pseudoprimes to small
prime bases are still judged composite), a perfect-square shortcut that
factors the root once and doubles its exponents, and Pollard's rho with
Brent's cycle search and batched gcd for the remaining composites,
retrying with a fresh constant whenever a cycle closes without revealing
a factor. Sigma is then the exact-integer product of
`1 + p + ... + p^e` over the prime powers dividing X, so sums past 2^64
stay exact. Repeated inputs are answered from a cache, and the program is
fully deterministic: same input, same bytes, every run.
