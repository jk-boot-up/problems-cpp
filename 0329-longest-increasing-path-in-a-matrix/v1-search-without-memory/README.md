# 329. Longest Increasing Path in a Matrix — v1: Search without memory

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/)

## Problem

Return the length of the longest strictly increasing path in an integer matrix, moving up, down, left or right.

**Example**
```
[[9,9,4],[6,6,8],[2,1,1]] → 4   (1 → 2 → 6 → 9)
```

**Constraints**
* `1 <= m, n <= 200`

## Approach: Search without memory

> Follow all increasing paths from every cell.

**Plain depth-first search.** The path length from a cell is 1 plus the best of its larger neighbours. No visited marks are needed because values must rise. The length of a cell is computed again for each path that leads to it.

* Time: **O(m · n · 2^(m+n))** — the number of rising paths can grow exponentially.
* Space: **O(m · n)** — longest path as recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_increasing_path.hpp` | Solution |
| `tests/longest_increasing_path_test.cpp` | Tests |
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

* [v2-memoized-dfs](../v2-memoized-dfs/README.md): Memoized DFS (`O(m·n)` time, `O(m·n)` space)
