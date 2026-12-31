# 795. Number of Subarrays with Bounded Maximum — v3: Two positions decide

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum/)

## Problem

Return the number of non-empty subarrays whose maximum lies in `[left, right]`.

**Example**
```
[2,1,4,3], left = 2, right = 3   → 3
[2,9,2,5,6], left = 2, right = 8 → 7
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: Two positions decide

> For each end, only the last number that is too large and the last one that is large enough matter.

**Count by the end.** Let the subarray end at `i`. It must begin after the last number above `right` (`tooLarge`), and it must contain a number that is at least `left`, so it begins at or before the last such position (`enough`). This gives `enough - tooLarge` starts. A number that is too large sets both to `i`, so nothing is counted.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/bounded_maximum.hpp` | Solution |
| `tests/bounded_maximum_test.cpp` | Tests |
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

* [v1-all-subarrays](../v1-all-subarrays/README.md): All subarrays (`O(n²)` time, `O(1)` space)
* [v2-difference-of-two-counts](../v2-difference-of-two-counts/README.md): Difference of two counts (`O(n)` time, `O(1)` space)
