# 973. K Closest Points to Origin — v2: Max-heap of size k

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-closest-points-to-origin/)

## Problem

Return the `k` points closest to the origin `(0, 0)` by Euclidean distance, in any order.

**Example**
```
points = [[1,3],[-2,2]], k = 1          → [[-2,2]]
points = [[3,3],[5,-1],[-2,4]], k = 2   → [[3,3],[-2,4]]
```

**Constraints**
* `1 <= k <= points.length <= 10^4`

## Approach: Max-heap of size k

> Keep a max-heap of the k closest points seen so far; a closer point replaces the farthest one.

**Bounded max-heap by squared distance.** Push each point; if the heap holds more than `k`, pop the farthest. Squared distances avoid
square roots and stay exact.

* Time: **O(n log k)** — n heap operations of size k.
* Space: **O(k)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/k_closest_points.hpp` | Solution |
| `tests/k_closest_points_test.cpp` | Tests |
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

* [v1-sort-all-points](../v1-sort-all-points/README.md): Sort all points (`O(n log n)` time, `O(n)` space)
* [v3-quickselect](../v3-quickselect/README.md): Quickselect (`O(n)` time, `O(1)` space)
