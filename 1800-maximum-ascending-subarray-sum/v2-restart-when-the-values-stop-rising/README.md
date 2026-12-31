# 1800. Maximum Ascending Subarray Sum — v2: Restart when the values stop rising

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-ascending-subarray-sum/)

## Problem

Return the largest sum of a strictly ascending subarray of positive numbers.

**Example**
```
[10,20,30,5,10,50]     → 65
[10,20,30,40,50]       → 150
[12,17,15,13,10,11,12] → 33
```

**Constraints**
* `1 <= nums.length <= 100`

## Approach: Restart when the values stop rising

> Add while the numbers rise; otherwise begin a new sum.

**One pass.** All numbers are positive, so the longest possible run up to each index has the largest sum.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_ascending_sum.hpp` | Solution |
| `tests/maximum_ascending_sum_test.cpp` | Tests |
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

* [v1-extend-from-each-start](../v1-extend-from-each-start/README.md): Extend from each start (`O(n²)` time, `O(1)` space)
