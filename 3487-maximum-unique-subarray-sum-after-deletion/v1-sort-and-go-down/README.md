# 3487. Maximum Unique Subarray Sum After Deletion — v1: Sort and go down

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-unique-subarray-sum-after-deletion/)

## Problem

Delete any numbers of the array, but not all. Then choose a subarray in which all values are different. Return its largest possible sum.

**Example**
```
[1,2,3,4,5]         → 15
[1,1,0,1,1]         → 1
[1,2,-1,-2,1,0,-1]  → 3
```

**Constraints**
* up to `100` numbers from `-100` to `100`

## Approach: Sort and go down

> In sorted order, equal numbers are neighbours.

**From the largest number down.** Always take the first one. Then add each further number as long as it is positive, and skip it if it equals the one before.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/unique_subarray_sum.hpp` | Solution |
| `tests/unique_subarray_sum_test.cpp` | Tests |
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

* [v2-sum-of-different-positive-numbers](../v2-sum-of-different-positive-numbers/README.md): Sum of different positive numbers (`O(n)` time, `O(1)` space)
