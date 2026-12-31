# 1463. Cherry Pickup II — v2: Row by row for both robots

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cherry-pickup-ii/)

## Problem

Two robots start in the upper left and upper right corner and go down one row per step, each to one of the three cells below. Each cell is collected once, also if both stand on it. Return the largest number of cherries.

**Example**
```
[[3,1,1],[2,5,1],[1,5,5],[2,1,1]] → 24
```

**Constraints**
* up to `70 × 70` cells with up to `100` cherries

## Approach: Row by row for both robots

> Both robots are always in the same row, so the state is just their two columns.

**Move together.** `best[a][b]` is the largest number of cherries if the robots are in the columns `a` and `b` of the current row. It comes from the nine combinations of columns in the row above. If `a == b`, the cell counts once. Two tables are enough. The robots never need to cross, so only `a <= b` is computed.

* Time: **O(rows · cols²)** — nine predecessors per state.
* Space: **O(cols²)** — two tables.

## Project layout

| Path | Contents |
|------|----------|
| `src/cherry_pickup_two.hpp` | Solution |
| `tests/cherry_pickup_two_test.cpp` | Tests |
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

* [v1-recursion-with-memory](../v1-recursion-with-memory/README.md): Recursion with memory (`O(rows · cols²)` time, `O(rows · cols²)` space)
