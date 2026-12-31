# 2210. Count Hills and Valleys in an Array — v1: Search both neighbours

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-hills-and-valleys-in-an-array/)

## Problem

Equal neighbours form one group. A group is a hill if the closest different values on both sides are smaller, and a valley if both are larger. Groups at the border do not count. Return the number of hills and valleys.

**Example**
```
[2,4,1,1,6,5] → 3
[6,6,5,5,4,1] → 0
```

**Constraints**
* `3 <= n <= 100`

## Approach: Search both neighbours

> For the first element of each group, go left and right to the next different value.

**Definition as code.** Equal values are skipped on both sides with loops. Only the first element of a group counts.

* Time: **O(n²)** — both searches can go through the whole array.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/hills_and_valleys.hpp` | Solution |
| `tests/hills_and_valleys_test.cpp` | Tests |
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

* [v2-remember-the-last-different-value](../v2-remember-the-last-different-value/README.md): Remember the last different value (`O(n)` time, `O(1)` space)
