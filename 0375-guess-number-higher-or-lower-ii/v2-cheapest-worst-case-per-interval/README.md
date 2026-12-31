# 375. Guess Number Higher or Lower II — v2: Cheapest worst case per interval

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/guess-number-higher-or-lower-ii/)

## Problem

A number from `1` to `n` is to be guessed. Each wrong guess `x` costs `x`, and you learn whether the number is higher or lower. Return the amount of money that is enough in every case.

**Example**
```
n = 10 → 16
n = 1  → 0
n = 2  → 1
```

**Constraints**
* `1 <= n <= 200`

## Approach: Cheapest worst case per interval

> For each interval, choose the guess whose worst case costs the least.

**Minimax interval DP.** With the numbers `lo … hi` left and the guess `x`, the worst case costs `x` plus the larger one of both remaining parts. Take the best `x`. The largest number of an interval never needs to be guessed, except when it is the only one, which is free.

* Time: **O(n³)** — `n²` intervals with up to `n` guesses.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/guess_number_two.hpp` | Solution |
| `tests/guess_number_two_test.cpp` | Tests |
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

* [v1-plain-recursion](../v1-plain-recursion/README.md): Plain recursion (`O(3^n)` time, `O(n)` space)
