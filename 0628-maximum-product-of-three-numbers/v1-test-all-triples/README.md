# 628. Maximum Product of Three Numbers — v1: Test all triples

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-three-numbers/)

## Problem

Return the maximum product of three numbers in `nums`.

**Example**
```
[1,2,3] → 6,   [1,2,3,4] → 24,   [-1,-2,-3] → -6,   [-10,-10,1,3,2] → 300
```

**Constraints**
* `3 <= nums.length <= 10^4`; `-1000 <= nums[i] <= 1000`

## Approach: Test all triples

> Multiply each group of three numbers.

**Brute force.** No special thought about negative numbers is needed.

* Time: **O(n³)** — all groups of three.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_product_of_three.hpp` | Solution |
| `tests/maximum_product_of_three_test.cpp` | Tests |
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

* [v2-sort-and-compare-two-candidates](../v2-sort-and-compare-two-candidates/README.md): Sort and compare two candidates (`O(n log n)` time, `O(1)` space)
* [v3-track-top-three-and-bottom-two](../v3-track-top-three-and-bottom-two/README.md): Track top three and bottom two (`O(n)` time, `O(1)` space)
