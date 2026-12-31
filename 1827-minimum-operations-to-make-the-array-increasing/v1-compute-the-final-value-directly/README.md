# 1827. Minimum Operations to Make the Array Increasing — v1: Compute the final value directly

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-make-the-array-increasing/)

## Problem

One operation adds 1 to an element. Return the smallest number of operations that make `nums` strictly increasing.

**Example**
```
[1,1,1]     → 3
[1,5,2,4,1] → 14
```

**Constraints**
* `1 <= nums.length <= 5000`

## Approach: Compute the final value directly

> The final value at i is the largest nums[j] + (i - j) among all j up to i.

**Prefix maximum.** Every earlier element forces at least its own value plus the distance. So keep the maximum of `nums[j] - j`; the final value is this maximum plus `i`. This removes the dependence on the changed neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/make_array_increasing.hpp` | Solution |
| `tests/make_array_increasing_test.cpp` | Tests |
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

* [v2-raise-only-what-is-necessary](../v2-raise-only-what-is-necessary/README.md): Raise only what is necessary (`O(n)` time, `O(1)` space)
