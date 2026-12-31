# 1277. Count Square Submatrices with All Ones — v2: DP on the bottom-right corner

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-square-submatrices-with-all-ones/)

## Problem

Return how many square submatrices of a binary matrix contain only ones.

**Example**
```
[[0,1,1,1],[1,1,1,1],[0,1,1,1]] → 15
[[1,0,1],[1,1,0],[1,1,0]]       → 7
```

**Constraints**
* `1 <= m, n <= 300`

## Approach: DP on the bottom-right corner

> The largest square ending at a cell also tells how many squares end there.

**Side length per corner.** `side(r, c)` is the side of the largest all-one square whose bottom-right corner is `(r, c)`: 1 plus the minimum of the three neighbours above, left and diagonal. Exactly that many squares end at this cell, one for every size. Sum them up, keeping only one row.

* Time: **O(m · n)** — each cell once.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_square_submatrices.hpp` | Solution |
| `tests/count_square_submatrices_test.cpp` | Tests |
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

* [v1-grow-a-square-from-each-corner](../v1-grow-a-square-from-each-corner/README.md): Grow a square from each corner (`O(m · n · min(m, n)²)` time, `O(1)` space)
