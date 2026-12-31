# 2163. Minimum Difference in Sums After Removal of Elements — v2: Two heaps from both ends

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-difference-in-sums-after-removal-of-elements/)

## Problem

`nums` has `3n` elements. Remove `n` of them; of the rest (in order), the first `n` form the first part and the others the second. Return the smallest possible `sum(first) - sum(second)`.

**Example**
```
[3,1,2]       → -1
[7,9,5,8,1,3] → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Two heaps from both ends

> For each border, take the n smallest numbers on the left and the n largest on the right.

**Choose a border.** The first part lies left of some border between index `n` and `2n`, the second one right of it. A max-heap run from the left keeps the `n` smallest numbers and their sum for every border. A min-heap run from the right keeps the `n` largest. Combine both sums at each border.

* Time: **O(n log n)** — two runs with heap operations.
* Space: **O(n)** — heaps and sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/minimum_difference_after_removal.hpp` | Solution |
| `tests/minimum_difference_after_removal_test.cpp` | Tests |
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

* [v1-sort-both-sides-for-each-border](../v1-sort-both-sides-for-each-border/README.md): Sort both sides for each border (`O(n² log n)` time, `O(n)` space)
