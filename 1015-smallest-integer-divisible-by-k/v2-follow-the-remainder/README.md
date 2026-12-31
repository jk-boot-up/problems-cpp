# 1015. Smallest Integer Divisible by K — v2: Follow the remainder

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-integer-divisible-by-k/)

## Problem

Return the length of the smallest number that consists only of the digit 1 and is divisible by `k`, or -1.

**Example**
```
1 → 1
2 → -1
3 → 3   (111)
```

**Constraints**
* `1 <= k <= 10^5`

## Approach: Follow the remainder

> Appending a 1 changes only the remainder, and there are at most k of them.

**Keep the number small.** From `n` to `10n + 1`, the remainder goes from `r` to `(10r + 1) mod k`. After `k` steps without a 0, some remainder has occurred twice, so the sequence repeats and never reaches 0. This happens exactly if `k` is divisible by 2 or 5.

* Time: **O(k)** — at most `k` steps.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/smallest_repunit.hpp` | Solution |
| `tests/smallest_repunit_test.cpp` | Tests |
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

* [v1-remember-all-remainders](../v1-remember-all-remainders/README.md): Remember all remainders (`O(k)` time, `O(k)` space)
