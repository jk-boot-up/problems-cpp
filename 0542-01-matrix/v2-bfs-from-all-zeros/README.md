# 542. 01 Matrix — v2: BFS from all zeros

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/01-matrix/)

## Problem

For each cell of a binary matrix, return the distance to the nearest 0 (moving in four directions).

**Example**
```
[[0,0,0],[0,1,0],[1,1,1]] → [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints**
* `1 <= m * n <= 10^4`, at least one 0

## Approach: BFS from all zeros

> Start with every 0 in the queue; the distance grows by one with each ring.

**Many sources.** Put all zeros in the queue with distance 0. The first time a cell is reached is along a shortest path to its nearest 0.

* Time: **O(m · n)** — each cell enters the queue once.
* Space: **O(m · n)** — the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/zero_one_matrix.hpp` | Solution |
| `tests/zero_one_matrix_test.cpp` | Tests |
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

* [v1-search-from-each-cell](../v1-search-from-each-cell/README.md): Search from each cell (`O((m · n)²)` time, `O(m · n)` space)
* [v3-two-sweeps](../v3-two-sweeps/README.md): Two sweeps (`O(m · n)` time, `O(1)` space)
