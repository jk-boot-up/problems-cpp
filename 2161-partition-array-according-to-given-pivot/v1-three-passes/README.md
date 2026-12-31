# 2161. Partition Array According to Given Pivot — v1: Three passes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-array-according-to-given-pivot/)

## Problem

Rearrange `nums`: first all numbers below `pivot`, then those equal to it, then the larger ones. Smaller and larger numbers keep their relative order.

**Example**
```
[9,12,5,10,14,3,10], pivot = 10 → [9,5,3,10,10,12,14]
[-3,4,3,2], pivot = 2           → [-3,2,4,3]
```

**Constraints**
* up to `10^5` numbers

## Approach: Three passes

> Copy the smaller, then the equal, then the larger numbers.

**Group by group.** Each pass reads from left to right, so the order is kept automatically.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/pivot_partition.hpp` | Solution |
| `tests/pivot_partition_test.cpp` | Tests |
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

* [v2-fill-from-both-ends](../v2-fill-from-both-ends/README.md): Fill from both ends (`O(n)` time, `O(n)` space)
