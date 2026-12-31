# 1492. The kth Factor of n — v2: Factors in pairs up to the root

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/the-kth-factor-of-n/)

## Problem

Return the `k`-th smallest factor of `n`, or -1 if there are fewer than `k`.

**Example**
```
n = 12, k = 3 → 3
n = 7, k = 2  → 7
n = 4, k = 4  → -1
```

**Constraints**
* `1 <= k <= n <= 1000`

## Approach: Factors in pairs up to the root

> Below the square root, count the small factors; then go back and count their partners.

**Pairs `d · (n / d)`.** The small factors come in rising order while `d` grows to `√n`. The large ones are their partners; for these to rise, `d` must fall again. A square root is its own partner and counts only once.

* Time: **O(√n)** — up and down once.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/kth_factor.hpp` | Solution |
| `tests/kth_factor_test.cpp` | Tests |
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

* [v1-test-all-numbers](../v1-test-all-numbers/README.md): Test all numbers (`O(n)` time, `O(1)` space)
