# 378. Kth Smallest Element in a Sorted Matrix — v1: Min-heap over rows

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)

## Problem

In an `n × n` matrix where every row and every column is sorted ascending, return the `k`-th smallest element (counting duplicates).

**Example**
```
matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8 → 13
matrix = [[-5]], k = 1 → -5
```

**Constraints**
* `1 <= n <= 300`, `-10^9 <= matrix[i][j] <= 10^9`, `1 <= k <= n²`

## Approach: Min-heap over rows

> Merge the sorted rows with a heap and pop k times.

**k-way merge.** Push the first element of each row. Pop the smallest `k` times; after each pop, push the next element of the same row.
The `k`-th pop is the answer.

* Time: **O(k log n)** — `k` pops from a heap of at most `n` entries.
* Space: **O(n)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/kth_smallest_in_matrix.hpp` | Solution |
| `tests/kth_smallest_in_matrix_test.cpp` | Tests |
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

* [v2-binary-search-on-value](../v2-binary-search-on-value/README.md): Binary search on value (`O(n log R)` time, `O(1)` space)
