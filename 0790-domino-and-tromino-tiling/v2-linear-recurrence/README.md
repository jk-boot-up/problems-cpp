# 790. Domino and Tromino Tiling — v2: Linear recurrence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/domino-and-tromino-tiling/)

## Problem

Count the ways to tile a `2 × n` board with `2 × 1` dominoes and L-shaped trominoes (both may be rotated). Return the count modulo
`10^9 + 7`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Linear recurrence

> Counting tilings of a 2×n board satisfies f(n) = 2·f(n−1) + f(n−3).

**Recurrence.** Tracking full and half-filled boards leads to `f(n) = 2·f(n-1) + f(n-3)` with `f(0) = 1, f(1) = 1, f(2) = 2`. Compute it
iteratively modulo `10^9 + 7` using `long long`.

* Time: **O(n)** — one loop.
* Space: **O(n)** — the table (three values would also do).

## Project layout

| Path | Contents |
|------|----------|
| `src/domino_tromino_tiling.hpp` | Solution |
| `tests/domino_tromino_tiling_test.cpp` | Tests |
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

* [v1-full-and-partial-boards](../v1-full-and-partial-boards/README.md): Full and partial boards (`O(n)` time, `O(n)` space)
