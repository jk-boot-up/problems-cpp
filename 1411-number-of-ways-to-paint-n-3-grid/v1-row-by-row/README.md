# 1411. Number of Ways to Paint N × 3 Grid — v1: Row by row

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-paint-n-3-grid/)

## Problem

Paint an `n × 3` grid with three colors so that neighbouring cells differ, horizontally and vertically. Return the number of ways modulo `10^9 + 7`.

**Example**
```
n = 1    → 12
n = 5000 → 30228214
```

**Constraints**
* `1 <= n <= 5000`

## Approach: Row by row

> Keep the number of ways that end in each kind of row.

**Two numbers.** `aba = 3 · aba + 2 · abc` and `abc = 2 · aba + 2 · abc`. For example, below RGR fit GRG, GYG, YRY (kind ABA) and GRY, YRG (kind ABC).

* Time: **O(n)** — one step per row.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/paint_grid.hpp` | Solution |
| `tests/paint_grid_test.cpp` | Tests |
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

* [v2-matrix-power](../v2-matrix-power/README.md): Matrix power (`O(log n)` time, `O(1)` space)
