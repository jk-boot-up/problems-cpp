# 1827. Minimum Operations to Make the Array Increasing — v2: Raise only what is necessary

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

## Approach: Raise only what is necessary

> Each element needs to be at least one more than the final value before it.

**From left to right.** Keep the final value of the previous element. The current one becomes `max(value, previous + 1)`; more would only make the rest harder.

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

* [v1-compute-the-final-value-directly](../v1-compute-the-final-value-directly/README.md): Compute the final value directly (`O(n)` time, `O(1)` space)
