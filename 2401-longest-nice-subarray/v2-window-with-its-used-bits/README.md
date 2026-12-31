# 2401. Longest Nice Subarray — v2: Window with its used bits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-nice-subarray/)

## Problem

A subarray is nice if the AND of any two of its elements is 0. Return the length of the longest one.

**Example**
```
[1,3,8,48,10]  → 3   ([3,8,48])
[3,1,5,11,13]  → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`

## Approach: Window with its used bits

> In a nice subarray no bit occurs twice, so one number holds all used bits.

**OR as a set of bits.** `used` holds all bits of the window. If the next element shares a bit with it, remove elements from the left by XOR until there is no conflict. Then add the element by OR.

* Time: **O(n)** — each element enters and leaves once.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_nice_subarray.hpp` | Solution |
| `tests/longest_nice_subarray_test.cpp` | Tests |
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

* [v1-extend-from-each-start](../v1-extend-from-each-start/README.md): Extend from each start (`O(30 · n)` time, `O(1)` space)
