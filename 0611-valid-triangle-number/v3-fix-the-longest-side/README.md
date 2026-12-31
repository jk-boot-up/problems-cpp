# 611. Valid Triangle Number — v3: Fix the longest side

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-triangle-number/)

## Problem

Return the number of index triplets of `nums` whose values can be the sides of a triangle.

**Example**
```
[2,2,3,4] → 3
[4,2,3,4] → 4
```

**Constraints**
* `1 <= nums.length <= 1000`, `0 <= nums[i] <= 1000`

## Approach: Fix the longest side

> With the longest side fixed, two pointers find all pairs whose sum is larger.

**One condition is enough.** After sorting, `a <= b <= c` form a triangle exactly if `a + b > c`. For each `c`, start with the smallest `a` and the largest `b`. If their sum is larger, every `a` up to `b` works with this `b`: add `hi - lo` and lower `b`. Otherwise raise `a`.

* Time: **O(n²)** — one two-pointer pass per longest side.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/valid_triangle_number.hpp` | Solution |
| `tests/valid_triangle_number_test.cpp` | Tests |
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

* [v1-test-all-triplets](../v1-test-all-triplets/README.md): Test all triplets (`O(n³)` time, `O(1)` space)
* [v2-binary-search-for-the-third-side](../v2-binary-search-for-the-third-side/README.md): Binary search for the third side (`O(n² log n)` time, `O(1)` space)
