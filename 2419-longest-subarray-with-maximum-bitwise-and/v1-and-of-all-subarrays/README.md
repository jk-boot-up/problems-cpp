# 2419. Longest Subarray With Maximum Bitwise AND — v1: AND of all subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-subarray-with-maximum-bitwise-and/)

## Problem

Look at the subarrays whose bitwise AND is as large as possible. Return the length of the longest one.

**Example**
```
[1,2,3,3,2,2] → 2
[1,2,3,4]     → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: AND of all subarrays

> Compute the AND while extending from every start.

**Straight from the text.** Keep the largest AND and the length of its longest subarray.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_maximum_and.hpp` | Solution |
| `tests/longest_maximum_and_test.cpp` | Tests |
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

* [v2-longest-run-of-the-maximum](../v2-longest-run-of-the-maximum/README.md): Longest run of the maximum (`O(n)` time, `O(1)` space)
