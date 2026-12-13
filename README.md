# Tiny LIS: Shortest Python Subsequence Solver Wins

[![make.fun live](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/cryoras/makefun-tiny-lis-dec16/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/cryoras/makefun-tiny-lis-dec16/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Built for make.fun: https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

`main.py` (233 bytes, Python 3.13, standard library only) reads `/input/<id>.in` and writes `/output/<id>.out`. Input is `T`, then per case `N` and `N` signed 32-bit integers; output is one line per case, the length of its longest strictly increasing subsequence. It keeps the smallest possible tail of an increasing subsequence of each length and places each value by binary search (`bisect`), so each case is O(N log N) with fast `map(int, ...split())` parsing. Equal values replace, never extend, so the subsequence is strictly increasing.

Test: put the sample `3 / 6 / 10 9 2 5 3 7 / 5 / 7 7 7 7 7 / 8 / 0 1 0 3 2 3 8 4` (one group per line) in `/input/sample.in`, run `python3 main.py`, and `/output/sample.out` holds `3`, `1`, `5`. Verified against the public examples, 1,000 random sequences against an O(N^2) oracle, and 50x50,000 random values within the 4-second cap.

MIT; SPDX-License-Identifier: MIT.
