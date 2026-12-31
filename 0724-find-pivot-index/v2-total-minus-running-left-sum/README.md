# 724. Find Pivot Index — v2: Total minus running left sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-pivot-index/)

## Problem

Return the leftmost index where the sum of the elements to its left equals the sum of the elements to its right (an empty side sums to 0),
or `-1`.

**Example**
```
[1,7,3,6,5,6] → 3,   [1,2,3] → -1,   [2,1,-1] → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Approach: Total minus running left sum

> The pivot is where the sum to its left equals total − left − nums[i].

**One total, one running sum.** The right side's sum is `total - left - nums[i]`; check it equals `left`, then add `nums[i]` to `left`.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/find_pivot_index.hpp` | Solution |
| `tests/find_pivot_index_test.cpp` | Tests |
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

* [v1-sum-both-sides-each-time](../v1-sum-both-sides-each-time/README.md): Sum both sides each time (`O(n²)` time, `O(1)` space)
