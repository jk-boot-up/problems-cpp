# 518. Coin Change II — v2: Unbounded knapsack counting

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/coin-change-ii/)

## Problem

Return the number of **combinations** of coins (unlimited supply) that make up `amount`. Order does not matter.

**Example**
```
amount = 5, coins = [1,2,5] → 4,   amount = 3, coins = [2] → 0,   amount = 10, coins = [10] → 1
```

**Constraints**
* `0 <= amount <= 5000`; `1 <= coins.length <= 300`

## Approach: Unbounded knapsack counting

> Loop coins on the outside so each combination is counted once, in a fixed coin order.

**Coins outer, amounts inner.** `ways[0] = 1`. For each coin `c`, for `a` from `c` up to `amount`: `ways[a] += ways[a - c]`. Because
coins are processed one at a time, `1+2` and `2+1` are not both counted.

* Time: **O(coins · amount)** — every pair.
* Space: **O(amount)** — one array.

## Project layout

| Path | Contents |
|------|----------|
| `src/coin_change_ii.hpp` | Solution |
| `tests/coin_change_ii_test.cpp` | Tests |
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

* [v1-recursion-over-the-coins](../v1-recursion-over-the-coins/README.md): Recursion over the coins (`O(2^(c + a))` time, `O(c + a)` space)
