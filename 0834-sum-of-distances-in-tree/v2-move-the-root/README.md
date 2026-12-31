# 834. Sum of Distances in Tree — v2: Move the root

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-distances-in-tree/)

## Problem

A tree has `n` nodes. Return for every node the sum of its distances to all others.

**Example**
```
n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]] → [8,12,6,10,10,10]
```

**Constraints**
* `1 <= n <= 3 * 10^4`

## Approach: Move the root

> Stepping from a parent to its child brings the child's subtree closer and everything else further away.

**Two passes.** Find an order in which parents come before children. Backwards, compute the size of each subtree and the sum of distances for the root. Forwards: from the parent to a child with subtree size `s`, `s` nodes get closer by 1 and `n - s` further away, so `answer[child] = answer[parent] + n - 2 · s`.

* Time: **O(n)** — one search and two passes.
* Space: **O(n)** — adjacency lists and arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/sum_of_distances.hpp` | Solution |
| `tests/sum_of_distances_test.cpp` | Tests |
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

* [v1-search-from-every-node](../v1-search-from-every-node/README.md): Search from every node (`O(n²)` time, `O(n)` space)
