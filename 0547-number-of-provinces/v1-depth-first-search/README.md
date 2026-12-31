# 547. Number of Provinces — v1: Depth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-provinces/)

## Problem

`isConnected[i][j] = 1` means cities `i` and `j` are directly connected. A province is a group of directly or indirectly connected cities.
Return the number of provinces.

**Example**
```
[[1,1,0],[1,1,0],[0,0,1]] → 2,   [[1,0,0],[0,1,0],[0,0,1]] → 3
```

**Constraints**
* `1 <= n <= 200`

## Approach: Depth-first search

> Start at an unvisited city and visit everything connected with it.

**Count the starts.** Each search marks one whole province. The number of searches that begin at an unvisited city is the answer.

* Time: **O(n²)** — the row of each city is read once.
* Space: **O(n)** — marks and recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/number_of_provinces.hpp` | Solution |
| `tests/number_of_provinces_test.cpp` | Tests |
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

* [v2-union-find](../v2-union-find/README.md): Union-find (`O(n²·α(n))` time, `O(n)` space)
