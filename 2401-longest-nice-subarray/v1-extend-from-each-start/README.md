# 2401. Longest Nice Subarray — v1: Extend from each start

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

## Approach: Extend from each start

> A nice subarray has at most 30 elements, so extending from every start is cheap.

**Short by nature.** Every element needs a bit of its own and numbers up to `10^9` have 30 bits. So each extension stops after at most 30 steps.

* Time: **O(30 · n)** — up to 30 steps per start.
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

* [v2-window-with-its-used-bits](../v2-window-with-its-used-bits/README.md): Window with its used bits (`O(n)` time, `O(1)` space)
