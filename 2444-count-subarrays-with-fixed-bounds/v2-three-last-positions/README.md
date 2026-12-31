# 2444. Count Subarrays With Fixed Bounds — v2: Three last positions

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/)

## Problem

Return the number of contiguous subarrays of `nums` whose minimum is `minK` and whose maximum is `maxK`.

**Example**
```
[1,3,5,2,7,5], minK = 1, maxK = 5 → 2
[1,1,1,1],     minK = 1, maxK = 1 → 10
```

**Constraints**
* `2 <= nums.length <= 10^5`

## Approach: Three last positions

> A start works if it is after the last forbidden value and not after the last minK or the last maxK.

**Count the starts.** For every end, remember the last positions of `minK`, of `maxK`, and of a value outside the bounds. A start must include both bounds, so it is at most the smaller of the first two, and it must lie after the forbidden value.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/fixed_bound_subarrays.hpp` | Solution |
| `tests/fixed_bound_subarrays_test.cpp` | Tests |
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

* [v1-running-minimum-and-maximum](../v1-running-minimum-and-maximum/README.md): Running minimum and maximum (`O(n²)` time, `O(1)` space)
