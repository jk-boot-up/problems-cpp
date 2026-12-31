# 2563. Count the Number of Fair Pairs — v2: Count pairs below a limit twice

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-fair-pairs/)

## Problem

Return the number of pairs `i < j` with `lower <= nums[i] + nums[j] <= upper`.

**Example**
```
[0,1,7,4,4,5], lower = 3, upper = 6 → 6
[1,7,9,2,5], lower = 11, upper = 11 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Count pairs below a limit twice

> Pairs with a sum in the range = pairs up to upper minus pairs below lower.

**Sort, then two pointers.** The order of indices does not matter for a pair. To count pairs with a sum of at most `limit`, put one pointer at each end: if the sum of both is small enough, the left element fits with everything up to the right pointer; move left. Otherwise move right.

* Time: **O(n log n)** — sorting, then two linear passes.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_fair_pairs.hpp` | Solution |
| `tests/count_fair_pairs_test.cpp` | Tests |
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

* [v1-test-all-pairs](../v1-test-all-pairs/README.md): Test all pairs (`O(n²)` time, `O(1)` space)
