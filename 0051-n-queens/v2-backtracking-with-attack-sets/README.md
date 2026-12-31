# 51. N-Queens — v2: Backtracking with attack sets

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-queens/)

## Problem

Return all distinct solutions to the `n`-queens puzzle as boards of strings, where `'Q'` is a queen and `'.'` an empty square.

**Example**
```
n = 4 → [[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]
```

**Constraints**
* `1 <= n <= 9`

## Approach: Backtracking with attack sets

> Row by row, place a queen in a column not attacked by column or either diagonal; record full boards.

**Backtracking.** Row by row, try each column whose `col[c]`, `d1[r + c]` and `d2[r - c + n - 1]` flags are free. When all rows are
filled, build the board strings.

* Time: **O(n!)** — at most n choices in the first row, n − 1 in the next, and so on.
* Space: **O(n)** — the flags and current placement (plus the output).

## Project layout

| Path | Contents |
|------|----------|
| `src/n_queens.hpp` | Solution |
| `tests/n_queens_test.cpp` | Tests |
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

* [v1-test-all-orders-of-columns](../v1-test-all-orders-of-columns/README.md): Test all orders of columns (`O(n! · n²)` time, `O(n)` space)
