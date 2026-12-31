# 322. Coin Change — v2: Bottom-up DP

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/coin-change/)

## Problem

Given coin denominations `coins` (unlimited supply of each) and an `amount`, return the fewest coins that add up to `amount`, or `-1`
if it is impossible.

**Example**
```
coins = [1,2,5], amount = 11 → 3 (5 + 5 + 1)
coins = [2],     amount = 3  → -1
coins = [1],     amount = 0  → 0
```

**Constraints**
* `1 <= coins.length <= 12`; `1 <= coins[i] <= 2^31 - 1`; `0 <= amount <= 10^4`

## Approach: Bottom-up DP

> dp[a] = 1 + the minimum of dp[a − coin] over all coins; build it up from amount 0.

**Unbounded knapsack.** `dp[0] = 0`, every other entry starts at "infinity" (`amount + 1`). For `a = 1..amount` and each coin `c <= a`,
`dp[a] = min(dp[a], dp[a - c] + 1)`.

* Time: **O(amount · coins)** — every amount tries every coin.
* Space: **O(amount)** — the dp array.

## Project layout

| Path | Contents |
|------|----------|
| `src/coin_change.hpp` | Solution |
| `tests/coin_change_test.cpp` | Tests |
| `tests/check.hpp` | Small test framework, no installation needed |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone project. It needs only a compiler with C++20 support (GCC 11, Clang 14 or newer).

```bash
make            # builds and runs the tests
make sanitize   # the same with the address and undefined behaviour sanitizers
```

Or with CMake:

```bash
cmake -B build && cmake --build build && ctest --test-dir build --output-on-failure
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-top-down-memoized-recursion](../v1-top-down-memoized-recursion/README.md): Top-down memoized recursion (`O(amount · coins)` time, `O(amount)` space)
