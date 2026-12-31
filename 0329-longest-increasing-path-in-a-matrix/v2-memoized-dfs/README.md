# 329. Longest Increasing Path in a Matrix — v2: Memoized DFS

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/)

## Problem

Return the length of the longest strictly increasing path in an integer matrix, moving up, down, left or right.

**Example**
```
[[9,9,4],[6,6,8],[2,1,1]] → 4   (1 → 2 → 6 → 9)
```

**Constraints**
* `1 <= m, n <= 200`

## Approach: Memoized DFS

> DFS from each cell with memoization: the longest path from a cell is 1 + the best path from a larger neighbour.

**Memo DFS.** `len(r, c) = 1 + max(len(neighbour))` over neighbours with a larger value. Strictly increasing paths cannot cycle, so the
memo is safe; each cell is computed once.

* Time: **O(m·n)** — each cell computed once, four neighbours each.
* Space: **O(m·n)** — the memo and the recursion depth.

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

* [v1-search-without-memory](../v1-search-without-memory/README.md): Search without memory (`O(m · n · 2^(m+n))` time, `O(m · n)` space)
