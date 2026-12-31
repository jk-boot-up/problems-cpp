# 2099. Find Subsequence of Length K With the Largest Sum — v1: Remove the smallest repeatedly

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/)

## Problem

Return any subsequence of length `k` with the largest sum. The elements must keep their original order.

**Example**
```
[2,1,3,3], k = 2   → [3,3]
[-1,-2,3,4], k = 3 → [-1,3,4]
```

**Constraints**
* `1 <= k <= nums.length <= 1000`

## Approach: Remove the smallest repeatedly

> Delete the smallest element until k are left.

**Simple and in order.** Deleting from a list keeps the order of the others, so no sorting is needed at the end.

* Time: **O(n · (n - k))** — a scan and a deletion per removed element.
* Space: **O(n)** — the list.

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_sum_subsequence.hpp` | Solution |
| `tests/largest_sum_subsequence_test.cpp` | Tests |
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

* [v2-heap-with-the-k-largest](../v2-heap-with-the-k-largest/README.md): Heap with the k largest (`O(n log k)` time, `O(k)` space)
