# 703. Kth Largest Element in a Stream — v2: Min-heap of size k

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

## Problem

Implement `KthLargest(k, nums)` and `int add(val)`, which adds `val` to the stream and returns the current `k`-th largest element.

**Example**
```
KthLargest(3, [4,5,8,2]); add(3) → 4; add(5) → 5; add(10) → 5; add(9) → 8; add(4) → 8
```

**Constraints**
* `1 <= k <= 10^4`; at least `k` elements exist when `add` returns.

## Approach: Min-heap of size k

> A min-heap of size k keeps the k largest scores; its top is the k-th largest.

**Bounded heap.** Keep only the `k` largest values in a min-heap; after each add, pop while the size exceeds `k`. The top is the answer.

* Time: **O(log k)** — per add.
* Space: **O(k)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/kth_largest_in_stream.hpp` | Solution |
| `tests/kth_largest_in_stream_test.cpp` | Tests |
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

* [v1-sorted-list](../v1-sorted-list/README.md): Sorted list (`O(n)` time, `O(n)` space)
