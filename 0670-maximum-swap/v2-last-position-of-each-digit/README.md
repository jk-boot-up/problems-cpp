# 670. Maximum Swap — v2: Last position of each digit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-swap/)

## Problem

Swap two digits of `num` at most once to get the largest possible number.

**Example**
```
2736 → 7236
9973 → 9973
```

**Constraints**
* `0 <= num <= 10^8`

## Approach: Last position of each digit

> For the first digit that has a larger one after it, swap with the last occurrence of the largest.

**Leftmost improvement.** Record the last position of every digit 0–9. Go from left to right; for each digit check from 9 downwards whether a larger digit still follows. The first hit is the best swap, and its last occurrence is best because the small digit then moves furthest right.

* Time: **O(n)** — up to nine checks for each of the `n` digits.
* Space: **O(n)** — the digits, at most nine.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_swap.hpp` | Solution |
| `tests/maximum_swap_test.cpp` | Tests |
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

* [v1-try-all-swaps](../v1-try-all-swaps/README.md): Try all swaps (`O(n³)` time, `O(n)` space)
