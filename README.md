# divisor-sum-pi

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/afman42/divisor-sum-pi/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/afman42/divisor-sum-pi/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Fast divisor-sum solver: for up to 128 integers below 2^62 it prints sigma(X), the sum of all positive divisors. Small factors are stripped with a primorial-GCD screen over the primes up to 1000, primality is the deterministic 7-base Miller-Rabin test proven below 2^64, perfect squares are reduced through their exact square root, and the rest is split with Pollard's rho in Brent's form with batched gcd and restart constants. Results are cached per distinct input.

## Run it

The grader places one case in `/input/<id>.in` and reads `/output/<id>.out`:

```sh
python3 main.py
```

For local testing, pipe a case on stdin instead:

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 main.py
# 28
# 999999938
# 1000000018000000080
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=zm1eyqf3&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
