# Tiny LIS

[![make.fun live](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/cryoras/makefun-tiny-lis-dec16/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/cryoras/makefun-tiny-lis-dec16/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Built for make.fun: https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

`main.py` (233 B, Python 3.13, stdlib only) reads `/input/<id>.in`, writes `/output/<id>.out`. Input: `T`, then per case `N` and `N` signed 32-bit ints. Output: per case, the longest strictly increasing subsequence length. It tracks the smallest possible tail for each length, placing values with `bisect` (O(N log N)); equal values replace, never extend.

Test: write `3 / 6 / 10 9 2 5 3 7 / 5 / 7 7 7 7 7 / 8 / 0 1 0 3 2 3 8 4` (one group per line) to `/input/sample.in`, run `python3 main.py`; `/output/sample.out` holds `3`, `1`, `5`, one per line.

MIT; SPDX-License-Identifier: MIT.
