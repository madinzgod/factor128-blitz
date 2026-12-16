# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/madinzgod/factor128-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/madinzgod/factor128-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun bounty
[Crack 128 Big Numbers: Fastest Python Factorer](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb):
factor up to 128 integers (each at most 2^62 - 1) into primes, least CPU
time wins.

## Approach

- One `gcd` against the primorial of all primes up to 10000 strips every
  small factor in C speed, instead of 168 Python trial divisions.
- Deterministic Miller-Rabin with base sets tiered by size (3 bases below
  4.76e9, 4 below 1.13e12, 5 below 2.16e12, the known 7-base set above).
- Pollard's rho with Brent cycle search and gcd batching every 512 steps
  splits the hard composites; a perfect-square shortcut handles prime
  squares, and 256 Fermat steps (mod-16 filtered, so isqrt runs only on
  plausible squares) split near-equal prime factors instantly.
- v2 is 1831 bytes, half the 3663-byte v1, same algorithm family with
  the wider gcd batch and the Fermat filter added.

`main.py` reads the single `/input/<id>.in` file (or `MAKEFUN_INPUT_DIR`)
and writes prime factors, non-decreasing, one line per number, to
`/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).
