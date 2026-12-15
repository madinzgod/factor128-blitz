# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/madinzgod/factor128-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/madinzgod/factor128-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun bounty
[Crack 128 Big Numbers: Fastest Python Factorer](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb):
factor up to 128 integers (each at most 2^62 - 1) into primes, least CPU
time wins.

## Approach

- One `gcd` against the primorial of all primes up to 1000 strips every
  small factor in C speed, instead of 168 Python trial divisions.
- Deterministic Miller-Rabin with base sets tiered by size (3 bases below
  4.76e9, 4 below 1.13e12, 5 below 2.16e12, the known 7-base set above).
- Pollard's rho with Brent cycle search and gcd batching every 256 steps
  splits the hard composites; a perfect-square shortcut handles prime
  squares directly.

`main.py` reads the single `/input/<id>.in` file (or `MAKEFUN_INPUT_DIR`)
and writes prime factors, non-decreasing, one line per number, to
`/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).
